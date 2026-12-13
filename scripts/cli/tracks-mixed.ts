/**
 * Etapp 9 (docs/TRACKS_PLAN.md): blandmoduler.
 *
 * npm run tracks:mixed             räknar fram kandidaterna (minst sex ord ur ett och samma andra ämnesspår i
 *                                  Universitetsord, inlärda tidigare på vägen) och skriver dem till
 *                                  quality/backlog/blandmoduler.json med orden, för genomläsning
 * npm run tracks:mixed -- --check  kontrollerar den granskade listan src/content/data/tracks/mixed.json: varje
 *                                  godkänd modul har fortfarande sex av de granskade orden, kravet stämmer med
 *                                  orden, ingen blandmodul är låst när vägen når den, och inga kandidater är olästa
 */
import fs from 'node:fs';
import configJson from '../../src/content/data/tracks/systems.json';
import orderJson from '../../src/content/data/tracks/order.json';
import mixedJson from '../../src/content/data/tracks/mixed.json';
import { allModuleBodies } from '../../src/content/tooling';
import { MixedFile, TrackConfig, TrackOrderFile, TrackPath } from '../../src/content/tracks';
import { computeNeeds } from '../../src/content/tools/trackOrder';
import { mixedCandidates, mixedProblems, unreviewed } from '../../src/content/tools/mixedModules';
import { args, loadAll } from './_shared';

const BACKLOG = 'quality/backlog/blandmoduler.json';
const a = args();
const { repo, core } = loadAll();
const config = TrackConfig.parse(configJson);
const order = TrackOrderFile.parse(orderJson);
const mixed = MixedFile.parse(mixedJson);
const titles = new Map(config.systems.flatMap((s) => s.tracks.map((t) => [t.id, t.titleSv] as const)));

console.log('Räknar fram vilka ord modulernas texter behöver …');
const needs = computeNeeds(repo, core, allModuleBodies(repo));
const plain = new TrackPath(config, order);
const candidates = mixedCandidates(repo, config, plain, needs);
const uni = config.systems.find((s) => s.id === 'universitet')!;
const courseOf = (pos: number) => plain.coursesOf('universitet').find((c) => pos - 1 >= c.from && pos - 1 < c.to)?.titleSv ?? '';

if (a.includes('--check')) {
  const path = new TrackPath(config, order, null, mixed);
  const problems = mixedProblems(mixed, config, path, candidates);
  const open = unreviewed(mixed, candidates);
  for (const c of open) problems.push(`${c.moduleId}: ny kandidat som inte är genomläst (npm run tracks:mixed)`);
  if (problems.length) { console.error(problems.join('\n')); process.exit(1); }
  console.log(`Blandmodulerna: ${mixed.modules.length} godkända, ${mixed.rejected.length} bortvalda av ${candidates.length} kandidater. OK.`);
  process.exit(0);
}

const rows = candidates.map((c) => ({
  moduleId: c.moduleId,
  titleSv: c.titleSv,
  course: courseOf(c.position),
  position: c.position,
  track: titles.get(c.trackId),
  stepInTrack: c.stepInTrack,
  sources: c.sources.map((s) => ({ track: s.trackId, trackTitle: titles.get(s.trackId), step: s.step, words: s.senses.map((x) => `${x.lemma} (${x.senseId}, steg ${x.step}, «${x.token}»)`) })),
  status: mixed.modules.some((m) => m.moduleId === c.moduleId) ? 'godkänd' : mixed.rejected.some((m) => m.moduleId === c.moduleId) ? 'bortvald' : 'oläst',
}));
fs.mkdirSync('quality/backlog', { recursive: true });
fs.writeFileSync(BACKLOG, JSON.stringify({ _comment: 'GENERERAD av `npm run tracks:mixed`. Kandidaterna till blandmoduler med orden ur det andra ämnesspåret. Den granskade listan är src/content/data/tracks/mixed.json.', candidates: rows }, null, 1) + '\n');
const byCourse = new Map<string, number>();
for (const r of rows) byCourse.set(r.course, (byCourse.get(r.course) ?? 0) + 1);
// With an inriktning the subject comes faster than the other tracks: how many blandmoduler have to wait.
const lead = new Set(config.systems.flatMap((s) => s.tracks.flatMap((t) => t.areas.filter((x) => x.lead).map((x) => x.area))));
const isLead = (id: string) => lead.has(repo.getModule(id)?.categoryId.slice(0, 7) ?? '');
const waits: string[] = [];
for (const t of uni.tracks) {
  const raw = new TrackPath(config, order, { trackId: t.id, isLead });
  const seen = new Set<string>();
  let n = 0;
  const gate = new TrackPath(config, order, null, mixed);
  for (const id of raw.sequence()) { if (gate.isLocked(id, seen)) n++; seen.add(id); }
  waits.push(`${t.titleSv} ${n}`);
}
console.log(`Med inriktning skulle så här många blandmoduler vara låsta när de kommer (de väntar då tills de är öppna): ${waits.join(', ')}.`);
console.log(`${rows.length} kandidater (${[...byCourse].map(([k, v]) => `${k} ${v}`).join(', ')}) i ${uni.titleSv}; ${unreviewed(mixed, candidates).length} olästa. Skrivet: ${BACKLOG}`);
