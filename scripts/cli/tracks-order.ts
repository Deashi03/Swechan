/**
 * npm run tracks:order                 räknar fram ordningen (src/content/data/tracks/order.json) ur systems.json
 * npm run tracks:order -- --check      kontrollerar den inlagda ordningen: alla moduler med, trapporna hela,
 *                                      och antalet okända ordformer längs vägen inte högre än quality/track-path.json
 * npm run tracks:order -- --allow-worse "<skäl>"   godtar en avsiktlig försämring av måttet
 * npm run tracks:order -- --save-baseline   sparar måttet för den inlagda ordningen utan att räkna om den (etapp 6:
 *                                      ordningen är fryst medan texterna skrivs om; en ny ordning flyttar vad som är känt)
 *
 * npm run tracks:order -- --check --list /tmp/x.json   skriver också modulerna med okända ordformer till en fil
 *
 * npm run tracks:order -- --focus     etapp 11: visar per stig i fokus och kurs vad fokus gör med måttet och skriver arbetslistan
 *                                      quality/backlog/forhandsord-fokus.json och måttet quality/track-focus.json
 *                                      (--dry: skriver inget). Fokus är ett val i appen; spärren för vägen utan
 *                                      inriktning är quality/track-path.json.
 * npm run tracks:order -- --focus --check   etapp 11c: antalet texter över kursens gräns och de okända ordformerna
 *                                      per stig och kurs får inte bli fler än i quality/track-focus.json (omsorgspasset).
 *
 * Arbetslistan (ett fall per rad: modul, text, okända ord) skrivs till quality/backlog/forhandsord.json.
 */
import fs from 'node:fs';
import path from 'node:path';
import mapping from '../../src/content/data/catalog/publishedMapping.json';
import configJson from '../../src/content/data/tracks/systems.json';
import { allModuleBodies } from '../../src/content/tooling';
import mixedJson from '../../src/content/data/tracks/mixed.json';
import { MixedFile, TrackConfig, TrackOrderFile, TrackPath, type SystemId } from '../../src/content/tracks';
import { buildOrder, computeNeeds, orderModules, orderProblems, summarisePath, walkPath, type PathSummary } from '../../src/content/tools/trackOrder';
import { allForms } from '../../src/content/morphology';
import { args, loadAll } from './_shared';

const ORDER = 'src/content/data/tracks/order.json';
const BASELINE = 'quality/track-path.json';
const WORKLIST = 'quality/backlog/forhandsord.json';

const a = args();
const check = a.includes('--check');
const keepOrder = a.includes('--save-baseline');
const allowWorse = a.includes('--allow-worse') ? a[a.indexOf('--allow-worse') + 1] : undefined;

const { repo, core } = loadAll();
const config = TrackConfig.parse(configJson);
const placements = Object.fromEntries((mapping.compatibilityPlacements as { moduleId: string; catalogCategoryId: string }[]).map((p) => [p.moduleId, p.catalogCategoryId]));
const { modules, problems } = orderModules(repo, config, placements);
if (problems.length) { console.error(problems.join('\n')); process.exit(1); }

type Baseline = PathSummary & { _comment: string; allowed?: { from: number; to: number; reason: string }[] };
const baseline: Baseline | undefined = fs.existsSync(BASELINE) ? JSON.parse(fs.readFileSync(BASELINE, 'utf8')) : undefined;

const serialise = (o: TrackOrderFile) => {
  const rows = (id: SystemId) => o.systems[id].map((r) => `   ${JSON.stringify(r)}`).join(',\n');
  return `{\n "_comment": ${JSON.stringify(o._comment)},\n "configVersion": ${o.configVersion},\n "systems": {\n  "vardag": [\n${rows('vardag')}\n  ],\n  "universitet": [\n${rows('universitet')}\n  ]\n }\n}\n`;
};

let order: TrackOrderFile;
if (check || keepOrder || a.includes('--focus')) {
  if (!fs.existsSync(ORDER)) { console.error(`${ORDER} saknas – kör \`npm run tracks:order\`.`); process.exit(1); }
  order = TrackOrderFile.parse(JSON.parse(fs.readFileSync(ORDER, 'utf8')));
} else {
  console.log('Räknar fram vilka ord modulernas texter behöver …');
  const needs = computeNeeds(repo, core, allModuleBodies(repo));
  order = buildOrder(config, modules, needs);
}
const structural = orderProblems(config, modules, order);
if (structural.length) { console.error(structural.slice(0, 40).join('\n')); process.exit(1); }

if (a.includes('--focus')) {
  // Etapp 11: each path of Universitetssvenska in focus (two of three university days). Per path and course:
  // unknown word forms, and the texts that need more not-done modules before them than the course allows
  // (order.universitet.rewriteLimits). The worklist for the care pass is quality/backlog/forhandsord-fokus.json.
  const areaOf = (id: string) => repo.getModule(id)?.categoryId.slice(0, 7);
  const uni = config.systems.find((s) => s.id === 'universitet')!;
  const limits = config.order.universitet.rewriteLimits ?? {};
  const first = uni.courses[0]?.modules ?? 274;
  const plain = new TrackPath(config, order, null, null, areaOf);
  // Which module teaches a word form first on the path without focus.
  const teacher = new Map<string, string>();
  for (const id of plain.sequence()) {
    const m = repo.getModule(id);
    for (const w of m?.words ?? []) { const ref = repo.getSense(w.senseId); if (ref) for (const f of allForms(ref.entry)) if (!teacher.has(f)) teacher.set(f, id); }
  }
  const focusMetric: Record<string, Record<string, { unknownForms: number; over: number }>> = {};
  type Row = { focus: string; moduleId: string; path: string; course: string; unknown: string[]; needs: string[]; limit: number | null };
  const work: Row[] = [];
  console.log(`Fokus: okända ordformer i universitetsmodulerna (de första ${first} längs vägen), per stig och kurs. En text skrivs om när den kräver fler ogjorda moduler än kursens gräns (${Object.entries(limits).map(([k, v]) => `${k} ${v}`).join(', ') || 'inga gränser'}).`);
  for (const f of [null, ...plain.focusablePaths().map((p) => p.id)]) {
    // Etapp 11c: with the blandmoduler, as in the app (trackPathRuntime) – a locked blandmodul waits until its words are learned.
    const tp = new TrackPath(config, order, f, f ? MixedFile.parse(mixedJson) : null, areaOf);
    const seq = tp.sequence().map((id) => ({ id, system: tp.placeOf(id)!.systemId }));
    const walked = walkPath(repo, core, seq);
    const done = new Set<string>();
    const byKey = new Map<string, { forms: number; modules: number; over: number }>();
    focusMetric[f ?? 'ingen'] = {};
    let uniN = 0;
    let firstForms = 0;
    for (const m of walked) {
      if (m.system === 'universitet') {
        uniN++;
        if (uniN <= first) firstForms += m.unknown.length;
        const sp = tp.pathOf(m.moduleId)?.id ?? '?';
        const course = tp.courseOf(m.moduleId)?.id ?? '?';
        const needs = [...new Set(m.unknown.map((u) => teacher.get(u)).filter((x): x is string => !!x && !done.has(x) && x !== m.moduleId))];
        const limit = limits[course] ?? null;
        const k = `${sp}/${course}`;
        const e = byKey.get(k) ?? { forms: 0, modules: 0, over: 0 };
        e.forms += m.unknown.length;
        if (m.unknown.length) e.modules++;
        if (limit !== null && needs.length > limit) { e.over++; work.push({ focus: f ?? 'ingen', moduleId: m.moduleId, path: sp, course, unknown: m.unknown, needs, limit }); }
        byKey.set(k, e);
      }
      done.add(m.moduleId);
    }
    console.log(`\n${(f ?? 'ingen').padEnd(10)} ${firstForms} okända ordformer i de första ${first}; hela vägen ${summarisePath(walked).unknownForms}`);
    for (const [k, e] of [...byKey].sort()) {
      if (e.forms) console.log(`  ${k.padEnd(28)} ${String(e.forms).padStart(5)} ordformer i ${String(e.modules).padStart(4)} moduler, ${e.over} över gränsen`);
      focusMetric[f ?? 'ingen']![k] = { unknownForms: e.forms, over: e.over };
    }
  }
  // The metric of the care pass (etapp 11c): per focus, path and course, neither the texts over the limit nor the
  // unknown word forms may increase. Courses without a limit (Fördjupning) count only their forms.
  const FOCUS_BASELINE = 'quality/track-focus.json';
  const old: { focus: typeof focusMetric } | undefined = fs.existsSync(FOCUS_BASELINE) ? JSON.parse(fs.readFileSync(FOCUS_BASELINE, 'utf8')) : undefined;
  const worse: string[] = [];
  for (const [f, rows] of Object.entries(focusMetric)) for (const [k, e] of Object.entries(rows)) {
    const o = old?.focus[f]?.[k];
    if (!o) continue;
    if (e.over > o.over) worse.push(`${f} ${k}: ${o.over} → ${e.over} texter över gränsen`);
    if (e.unknownForms > o.unknownForms) worse.push(`${f} ${k}: ${o.unknownForms} → ${e.unknownForms} okända ordformer`);
  }
  if (worse.length && !allowWorse) {
    console.error(`\nFokusmåttet har blivit sämre (${FOCUS_BASELINE}):\n${worse.join('\n')}\nSkriv om texterna, eller ange --allow-worse "<skäl>".`);
    process.exit(1);
  }
  if (check) {
    if (!old) { console.error(`${FOCUS_BASELINE} saknas – kör \`npm run tracks:order -- --focus\`.`); process.exit(1); }
    console.log(`\n${work.length} fall över gränsen. Fokusmåttet har inte blivit sämre.`);
    process.exit(0);
  }
  if (!a.includes('--dry')) {
    fs.mkdirSync('quality/backlog', { recursive: true });
    fs.writeFileSync('quality/backlog/forhandsord-fokus.json', JSON.stringify({ _comment: 'GENERERAD av `npm run tracks:order -- --focus` (etapp 11). Texter som med en stig i fokus kräver fler ogjorda moduler än kursens gräns: underlaget för omsorgspasset.', rows: work }, null, 1) + '\n');
    fs.writeFileSync(FOCUS_BASELINE, JSON.stringify({ _comment: 'Kvalitetsmått för stigarna i fokus (etapp 11, omsorgspasset i 11c): per fokus, stig och kurs de okända ordformerna i universitetsmodulerna och antalet texter som kräver fler ogjorda moduler än kursens gräns. Får inte öka (`npm run tracks:order -- --focus --check`). Skrivs av `npm run tracks:order -- --focus`.', focus: focusMetric, ...(worse.length && allowWorse ? { allowed: [...((old as { allowed?: unknown[] } | undefined)?.allowed ?? []), { reason: allowWorse, changes: worse }] } : (old as { allowed?: unknown[] } | undefined)?.allowed ? { allowed: (old as { allowed?: unknown[] }).allowed } : {}) }, null, 1) + '\n');
    console.log(`\n${work.length} fall över gränsen. Skrev quality/backlog/forhandsord-fokus.json och ${FOCUS_BASELINE}.`);
  }
  process.exit(0);
}

const tp = new TrackPath(config, order);
const sequence = tp.sequence().map((id) => ({ id, system: tp.placeOf(id)!.systemId }));
const walked = walkPath(repo, core, sequence);
const summary = summarisePath(walked);
// --list <fil>: skriver modulerna med okända ordformer (som arbetslistan) även vid --check, utan att röra något annat.
if (a.includes('--list')) fs.writeFileSync(a[a.indexOf('--list') + 1]!, JSON.stringify(walked.filter((m) => m.cases.length).map((m) => ({ moduleId: m.moduleId, system: m.system, unknown: m.unknown, cases: m.cases })), null, 1) + '\n');
const line = (id: SystemId) => { const s = summary.bySystem[id]; return `${id}: ${s.modules} moduler, ${s.unknownForms} okända ordformer (${(s.unknownForms / s.modules).toFixed(2)} per modul), ${s.withoutUnknown} moduler utan; de första ${s.firstModules}: ${(s.firstUnknownForms / Math.max(1, s.firstModules)).toFixed(2)} per modul`; };
console.log(`Vägen: ${summary.modules} moduler, ${summary.unknownForms} okända ordformer.\n${line('vardag')}\n${line('universitet')}`);

if (check) {
  if (!baseline) { console.error(`${BASELINE} saknas – kör \`npm run tracks:order\`.`); process.exit(1); }
  if (summary.unknownForms > baseline.unknownForms) {
    console.error(`Okända ordformer längs den rekommenderade vägen har ökat: ${baseline.unknownForms} → ${summary.unknownForms}. Skriv om texterna, eller kör \`npm run tracks:order -- --allow-worse "<skäl>"\`.`);
    process.exit(1);
  }
  if (summary.unknownForms < baseline.unknownForms) console.log(`Måttet har blivit bättre (${baseline.unknownForms} → ${summary.unknownForms}). Kör \`npm run tracks:order\` för att spara den nya nivån.`);
  console.log('Ordningen är hel och måttet har inte blivit sämre.');
  process.exit(0);
}

if (baseline && summary.unknownForms > baseline.unknownForms && !allowWorse) {
  console.error(`Den nya ordningen ger fler okända ordformer än den inlagda (${baseline.unknownForms} → ${summary.unknownForms}). Inget skrevs. Ange --allow-worse "<skäl>" om det är avsiktligt.`);
  process.exit(1);
}
if (!keepOrder) fs.writeFileSync(ORDER, serialise(order));
const allowed = [...(baseline?.allowed ?? []), ...(baseline && allowWorse && summary.unknownForms > baseline.unknownForms ? [{ from: baseline.unknownForms, to: summary.unknownForms, reason: allowWorse }] : [])];
const next: Baseline = {
  _comment: 'Kvalitetsmått för den rekommenderade vägen (två system, 1.6): ordformer i modulernas texter som varken är grundord eller inlärda tidigare på vägen. unknownForms får inte öka (`npm run tracks:order -- --check`). Skrivs av `npm run tracks:order`.',
  ...summary,
  ...(allowed.length ? { allowed } : {}),
};
fs.writeFileSync(BASELINE, JSON.stringify(next, null, 1) + '\n');
fs.mkdirSync(path.dirname(WORKLIST), { recursive: true });
fs.writeFileSync(WORKLIST, JSON.stringify(walked.filter((m) => m.cases.length).map((m) => ({ moduleId: m.moduleId, system: m.system, unknown: m.unknown, cases: m.cases })), null, 1) + '\n');
console.log(`Skrev ${keepOrder ? '' : `${ORDER}, `}${BASELINE} och arbetslistan ${WORKLIST}.`);
