/**
 * Etapp 7 (docs/TRACKS_PLAN.md), step 0: which everyday words the Grundkurs in Universitetsord leans on.
 *
 * The Grundkurs (etapp 6) was written so that its texts use nothing that is not learned earlier on the path – in
 * both systems. Its texts therefore use words that Vardagssvenska teaches before them. When Vardag 1 is cut into
 * ten-word modules those words must still come in time. This script follows the committed path without the
 * everyday modules and lists, for every word form the Grundkurs then misses, the first university step that
 * needs it and the everyday senses that would teach it.
 *
 * Run once, before the cut: npx vite-node tools/production/vardag1/demand.ts
 * Output: tools/production/vardag1/demand.json (committed; cut.py reads it).
 */
import fs from 'node:fs';
import path from 'node:path';
import orderJson from '../../../src/content/data/tracks/order.json';
import configJson from '../../../src/content/data/tracks/systems.json';
import { allForms } from '../../../src/content/morphology';
import { TrackConfig, TrackOrderFile, TrackPath } from '../../../src/content/tracks';
import { walkPath } from '../../../src/content/tools/trackOrder';
import { loadAll } from '../../../scripts/cli/_shared';

const { repo, core } = loadAll();
const tp = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const seq = tp.sequence().map((id) => ({ id, system: tp.placeOf(id)!.systemId }));
const gk = seq.filter((s) => s.system === 'universitet').slice(0, 275).map((s) => s.id);
const gkSet = new Set(gk);
const last = Math.max(...seq.map((s, i) => (gkSet.has(s.id) ? i : -1)));

const withV = walkPath(repo, core, seq.slice(0, last + 1));
const before = withV.filter((m) => gkSet.has(m.moduleId)).reduce((n, m) => n + m.unknown.length, 0);
const noV = walkPath(repo, core, seq.slice(0, last + 1).filter((s) => s.system === 'universitet'));

// every everyday sense that teaches a form
const providers = new Map<string, Set<string>>();
for (const st of seq) {
  if (st.system !== 'vardag') continue;
  const m = repo.getModule(st.id);
  if (!m) continue;
  for (const w of m.words) {
    const ref = repo.getSense(w.senseId);
    if (!ref) continue;
    for (const f of allForms(ref.entry)) { let s = providers.get(f); if (!s) providers.set(f, (s = new Set())); s.add(w.senseId); }
  }
}
const uStep = new Map(gk.map((id, i) => [id, i + 1]));
const first = new Map<string, { form: string; step: number; module: string; providers: string[] }>();
const unresolved: { form: string; step: number; module: string }[] = [];
for (const m of noV) {
  if (!gkSet.has(m.moduleId)) continue;
  const step = uStep.get(m.moduleId)!;
  for (const f of m.unknown) {
    if (first.has(f)) continue;
    const p = providers.get(f);
    if (!p) { if (!unresolved.some((u) => u.form === f)) unresolved.push({ form: f, step, module: m.moduleId }); continue; }
    first.set(f, { form: f, step, module: m.moduleId, providers: [...p].sort() });
  }
}
const out = {
  _comment: 'Etapp 7: ordformer som Grundkursens texter använder och som Vardagssvenska lär ut. step = det första universitetssteget (1–275) som behöver formen; providers = vardagsbetydelser som lär ut den. unresolved: former som bara blir kända genom en sammansättning av två ord eller ett uttryck (kontrolleras efter omskärningen med path:check). Framtagen med demand.ts ur den inlagda ordningen före etapp 7.',
  unknownWithEveryday: before,
  unknownWithoutEveryday: noV.filter((m) => gkSet.has(m.moduleId)).reduce((n, m) => n + m.unknown.length, 0),
  forms: [...first.values()].sort((a, b) => a.step - b.step || a.form.localeCompare(b.form)),
  unresolved,
};
fs.writeFileSync(path.join('tools/production/vardag1/demand.json'), JSON.stringify(out, null, 1) + '\n');
console.log(`${out.forms.length} former med vardagsbetydelser, ${unresolved.length} övriga; Grundkursen ${before} okända med vardagen, ${out.unknownWithoutEveryday} utan.`);
