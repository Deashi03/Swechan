/**
 * 1.18 (del 2, R9): personal records, shown in the summary after a pass when one is beaten. Stored in meta
 * `records` (so they follow the backup). Never a reason to feel bad: only a new record is mentioned.
 */
import { getMeta, setMeta } from '../storage/db';

export type Records = { bestRun?: number; firstPct?: number; perfectPasses?: number };
export type PassResult = { bestRun: number; answered: number; first: number };

/** The records this pass beat (as Swedish lines), and saves them. */
export async function checkRecords(r: PassResult): Promise<string[]> {
  const old = (await getMeta<Records>('records')) ?? {};
  const next: Records = { ...old };
  const lines: string[] = [];
  if (r.bestRun >= 5 && r.bestRun > (old.bestRun ?? 0)) { next.bestRun = r.bestRun; if (old.bestRun) lines.push(`Längsta rad rätt hittills: ${r.bestRun} i rad`); }
  if (r.answered >= 10) {
    const pct = Math.round((r.first / r.answered) * 100);
    if (pct > (old.firstPct ?? 0)) { next.firstPct = pct; if (old.firstPct !== undefined) lines.push(`Mest rätt direkt hittills: ${pct} %`); }
    if (r.first === r.answered) { next.perfectPasses = (old.perfectPasses ?? 0) + 1; if (!old.perfectPasses) lines.push('Första passet helt utan fel!'); }
  }
  // The first pass only sets the records; there is nothing to beat yet.
  if (old.bestRun === undefined && next.bestRun === undefined && r.bestRun > 0) next.bestRun = r.bestRun;
  await setMeta('records', next);
  return lines;
}
