/**
 * npm run tracks:order                 räknar fram ordningen (src/content/data/tracks/order.json) ur systems.json
 * npm run tracks:order -- --check      kontrollerar den inlagda ordningen: alla moduler med, trapporna hela,
 *                                      och antalet okända ordformer längs vägen inte högre än quality/track-path.json
 * npm run tracks:order -- --allow-worse "<skäl>"   godtar en avsiktlig försämring av måttet
 * npm run tracks:order -- --save-baseline   sparar måttet för den inlagda ordningen utan att räkna om den (etapp 6:
 *                                      ordningen är fryst medan texterna skrivs om; en ny ordning flyttar vad som är känt)
 *
 * npm run tracks:order -- --focus     etapp 8: visar vad varje inriktning gör med måttet (skriver inget). Inriktningen
 *                                      är ett val i appen; måttet och spärren gäller vägen utan inriktning.
 *
 * Arbetslistan (ett fall per rad: modul, text, okända ord) skrivs till quality/backlog/forhandsord.json.
 */
import fs from 'node:fs';
import path from 'node:path';
import mapping from '../../src/content/data/catalog/publishedMapping.json';
import configJson from '../../src/content/data/tracks/systems.json';
import { allModuleBodies } from '../../src/content/tooling';
import { TrackConfig, TrackOrderFile, TrackPath, type SystemId } from '../../src/content/tracks';
import { buildOrder, computeNeeds, orderModules, orderProblems, summarisePath, walkPath, type PathSummary } from '../../src/content/tools/trackOrder';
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
  const lead = new Set(config.systems.flatMap((s) => s.tracks.flatMap((t) => t.areas.filter((x) => x.lead).map((x) => x.area))));
  const isLead = (id: string) => lead.has(repo.getModule(id)?.categoryId.slice(0, 7) ?? '');
  const uni = config.systems.find((s) => s.id === 'universitet')!;
  const first = uni.courses[0]?.modules ?? 274;
  console.log(`Inriktning: tiomoduler i ämnet och okända ordformer i Universitetsords första ${first} moduler (${uni.courses[0]?.titleSv ?? 'första kursen'}), och på hela vägen.`);
  for (const t of [null, ...uni.tracks.map((x) => x.id)]) {
    const tp = new TrackPath(config, order, t ? { trackId: t, isLead } : null);
    const seq = tp.sequence().map((id) => ({ id, system: tp.placeOf(id)!.systemId }));
    const walked = walkPath(repo, core, seq);
    const u = walked.filter((m) => m.system === 'universitet').slice(0, first);
    const mine = tp.modulesOf('universitet').slice(0, first).filter((id) => t && tp.placeOf(id)?.trackId === t && !isLead(id)).length;
    console.log(`${(t ?? 'ingen').padEnd(18)} ${t ? `${mine} i ämnet, ` : ''}${u.reduce((n, m) => n + m.unknown.length, 0)} okända ordformer i ${u.filter((m) => m.unknown.length).length} moduler; hela vägen ${summarisePath(walked).unknownForms}`);
  }
  process.exit(0);
}

const tp = new TrackPath(config, order);
const sequence = tp.sequence().map((id) => ({ id, system: tp.placeOf(id)!.systemId }));
const walked = walkPath(repo, core, sequence);
const summary = summarisePath(walked);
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
