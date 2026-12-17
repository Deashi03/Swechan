/**
 * Etapp 7: how urgently Universitetsord needs each everyday module after Vardag 1.
 * Walks the committed path and, for every Vardagssvenska module after the first 274 days, finds the first
 * Universitetsord step whose texts use a form the module teaches while it is still unknown there.
 * Writes tools/production/vardag1/urgency.json { moduleId: uni index | null }; order.py uses it.
 * Run: npx vite-node tools/production/vardag1/demand2.ts
 */
import fs from 'node:fs';
import orderJson from '../../../src/content/data/tracks/order.json';
import configJson from '../../../src/content/data/tracks/systems.json';
import { TrackConfig, TrackOrderFile, TrackPath } from '../../../src/content/tracks';
import { walkPath } from '../../../src/content/tools/trackOrder';
import { allForms } from '../../../src/content/morphology';
import { loadAll } from '../../../scripts/cli/_shared';

const { repo, core } = loadAll();
const tp = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const seq = tp.sequence().map((id) => ({ id, system: tp.placeOf(id)!.systemId }));
const walked = walkPath(repo, core, seq);
const firstNeed = new Map<string, number>();
let ui = 0;
for (const m of walked) {
  if (m.system !== 'universitet') continue;
  for (const f of m.unknown) if (!firstNeed.has(f)) firstNeed.set(f, ui);
  ui++;
}
const vardag = orderJson.systems.vardag.map((r) => r[0] as string).slice(274);
const out: Record<string, { need: number | null; forms: number }> = {};
for (const id of vardag) {
  const body = repo.getLoadedModuleBody(id);
  let need: number | null = null; let forms = 0;
  const seen = new Set<string>();
  for (const w of body?.words ?? []) {
    const ref = repo.getSense(w.senseId); if (!ref) continue;
    for (const f of allForms(ref.entry)) {
      const k = f.toLowerCase(); if (seen.has(k)) continue; seen.add(k);
      const n = firstNeed.get(k);
      if (n !== undefined) { forms++; need = need === null ? n : Math.min(need, n); }
    }
  }
  out[id] = { need, forms };
}
fs.writeFileSync('tools/production/vardag1/urgency.json', JSON.stringify(out, null, 0));
const needed = Object.values(out).filter((x) => x.need !== null).length;
console.log(`${vardag.length} vardagsmoduler efter Vardag 1, ${needed} behövs i Universitetsord`);
