/**
 * Data version 3 (1.3, docs/REPETITION_PLAN_1.3.md 6): one review card per sense instead of one per
 * sense and dimension. Pure functions, shared by the database upgrade (db.ts) and the backup
 * migration (backup.ts), so that both give exactly the same result.
 *
 * Per sense: the schedule of the spelling card if there is one (writing is the harder skill, so its
 * schedule is the cautious one), otherwise the meaning card; the earliest due time of the old cards; the
 * earliest creation; the track active when the word had a spelling or inflection card. The proof per
 * skill, the last five ratings and the review count come from the logged review events.
 */
import { skillOf } from '../repetition/engine';
import type { Rating, ReviewCardRecord, Skill, SkillEvidence } from './types';

type OldCard = {
  id: string; senseId: string; dimension?: string; createdDate: string; createdAt: number; due: number;
  sched: ReviewCardRecord['sched']; source: ReviewCardRecord['source'];
} & Partial<ReviewCardRecord>;
type OldEvent = { cardId?: string; senseId: string; exerciseType: string; phase: string; correct: boolean; attempts: number; rating?: Rating; at: number; retry?: boolean; skill?: Skill };

const isOld = (c: OldCard) => typeof c.dimension === 'string' || c.id !== c.senseId;

export function mergeCards(cards: OldCard[], events: OldEvent[]): ReviewCardRecord[] {
  if (!cards.some(isOld)) return cards as ReviewCardRecord[];
  const bySense = new Map<string, OldCard[]>();
  for (const c of cards) (bySense.get(c.senseId) ?? bySense.set(c.senseId, []).get(c.senseId)!).push(c);
  const reviews = new Map<string, OldEvent[]>();
  for (const e of events) {
    if (e.phase === 'learn' || e.retry || !e.cardId) continue;
    (reviews.get(e.senseId) ?? reviews.set(e.senseId, []).get(e.senseId)!).push(e);
  }
  const out: ReviewCardRecord[] = [];
  for (const [senseId, group] of bySense) {
    const base = group.find((c) => c.dimension === 'spelling') ?? group.find((c) => c.dimension === 'meaning') ?? group[0]!;
    const evs = (reviews.get(senseId) ?? []).sort((a, b) => a.at - b.at);
    const skills: Partial<Record<Skill, SkillEvidence>> = {};
    const recent: Rating[] = [];
    let lastType: string | undefined;
    for (const e of evs) {
      const skill = e.skill ?? skillOf(e.exerciseType);
      const rating: Rating = e.rating ?? (e.correct && e.attempts <= 1 ? 'good' : 'again');
      const ev = { ...skills[skill] };
      if (rating === 'again') ev.miss = e.at; else ev.ok = e.at;
      skills[skill] = ev;
      recent.push(rating);
      lastType = e.exerciseType;
    }
    out.push({
      id: senseId, senseId,
      track: group.some((c) => c.dimension === 'spelling' || c.dimension === 'inflection' || c.track === 'active') ? 'active' : 'passive',
      createdDate: group.reduce((m, c) => (c.createdDate < m ? c.createdDate : m), base.createdDate),
      createdAt: Math.min(...group.map((c) => c.createdAt)),
      due: Math.min(...group.map((c) => c.due)),
      sched: base.sched, source: base.source,
      skills, recent: recent.slice(-5), reviews: evs.length,
      ...(lastType ? { lastType, lastSkill: skillOf(lastType) } : {}),
    });
  }
  return out;
}

/** Old card ids (`senseId|dimension`) in a list become sense ids, the first occurrence kept. */
function dedupe(ids: string[], upTo: number): { ids: string[]; index: number } {
  const seen = new Set<string>();
  const out: string[] = [];
  let index = 0;
  ids.forEach((id, i) => {
    const s = id.replace(/\|(meaning|spelling|inflection)$/, '');
    if (seen.has(s)) return;
    seen.add(s);
    out.push(s);
    if (i < upTo) index = out.length;
  });
  return { ids: out, index: Math.min(index, out.length) };
}

/** A daily session's plans with the new card ids. */
export function migrateDailyV3<D extends { reviewPlan: string[]; reviewIndex: number; reviewTarget: number; retryPlan?: string[]; retryIndex?: number }>(d: D): D {
  if (!Array.isArray(d.reviewPlan)) return d;
  const plan = dedupe(d.reviewPlan, d.reviewIndex);
  const retry = dedupe(d.retryPlan ?? [], d.retryIndex ?? 0);
  return { ...d, reviewPlan: plan.ids, reviewIndex: plan.index, reviewTarget: plan.ids.length, retryPlan: retry.ids, retryIndex: retry.index };
}
