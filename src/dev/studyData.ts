/**
 * 1.18 (del 5, Ö6): "Exportera studiedata" – the answers per exercise type and per word, for analysis. No personal
 * data: no notes, no reports, no settings, no dates finer than the study day, only content ids and counts.
 */
import type { ReviewEventRecord } from '../storage/types';

export const STUDY_DATA_FORMAT = 'swechan-studiedata-1';
type Row = { answers: number; right: number; wrong: number; hinted: number; ms: number[] };
const median = (xs: number[]) => { if (!xs.length) return null; const s = [...xs].sort((a, b) => a - b); return s[Math.floor(s.length / 2)]!; };
const out = (r: Row) => ({ answers: r.answers, right: r.right, wrong: r.wrong, hinted: r.hinted, rightShare: r.answers ? Math.round((r.right / r.answers) * 1000) / 1000 : null, medianMs: median(r.ms) });

export function buildStudyData(events: readonly ReviewEventRecord[], lemmaOf: (senseId: string) => string | undefined, meta: { appVersion: string; contentVersion?: string }) {
  const byType = new Map<string, Row>();
  const byWord = new Map<string, Row & { types: Map<string, Row> }>();
  const days = new Set<string>();
  const add = (r: Row, e: ReviewEventRecord) => { r.answers++; if (e.correct && e.attempts <= 1) r.right++; else r.wrong++; if (e.hinted) r.hinted++; if (e.ms) r.ms.push(e.ms); };
  const fresh = (): Row => ({ answers: 0, right: 0, wrong: 0, hinted: 0, ms: [] });
  for (const e of events) {
    if (e.retry || e.implied) continue;
    days.add(e.date);
    const key = `${e.phase}:${e.exerciseType}`;
    add(byType.get(key) ?? byType.set(key, fresh()).get(key)!, e);
    const w = byWord.get(e.senseId) ?? byWord.set(e.senseId, { ...fresh(), types: new Map() }).get(e.senseId)!;
    add(w, e);
    add(w.types.get(e.exerciseType) ?? w.types.set(e.exerciseType, fresh()).get(e.exerciseType)!, e);
  }
  return {
    format: STUDY_DATA_FORMAT,
    appVersion: meta.appVersion,
    contentVersion: meta.contentVersion,
    studyDays: days.size,
    answers: [...byType.values()].reduce((n, r) => n + r.answers, 0),
    perExerciseType: Object.fromEntries([...byType].sort().map(([k, r]) => [k, out(r)])),
    perWord: [...byWord].sort((a, b) => b[1].wrong - a[1].wrong || a[0].localeCompare(b[0])).map(([senseId, r]) => ({
      senseId, lemma: lemmaOf(senseId) ?? null, ...out(r), perType: Object.fromEntries([...r.types].map(([k, t]) => [k, out(t)])),
    })),
  };
}
