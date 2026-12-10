/**
 * Personal knowledge model – documented criteria (see PEDAGOGY.md), 1.3: read from the word's one
 * review card (docs/REPETITION_PLAN_1.3.md 5.9), not from the whole history.
 *
 * introduced    – the word has been met (it has a card, or only exercises while learning).
 * understood    – understood in text or in speech in a review (a review is always on a later study day).
 * active        – understood + written right in a review, and, once inflection has been tested,
 *                 its latest inflection answer is right.
 * consolidated  – FSRS stability ≥ 21 days AND a right review answer ≥ 21 days after the word
 *                 entered the review pool. Nothing is ever called "permanent".
 */
import { repetitionConfig } from '../config/appConfig';
import { isProblem } from '../repetition/engine';
import type { ReviewCardRecord, ReviewEventRecord, Skill, SkillEvidence } from '../storage/types';

export type KnowledgeLevel = 'introduced' | 'understood' | 'active' | 'consolidated';
export const KNOWLEDGE_ORDER: KnowledgeLevel[] = ['introduced', 'understood', 'active', 'consolidated'];

const proven = (e?: SkillEvidence) => !!e?.ok && (!e.miss || e.ok > e.miss);

export function knowledgeLevel(cards: ReviewCardRecord[], events: Pick<ReviewEventRecord, 'senseId'>[] = []): KnowledgeLevel | null {
  const card = cards[0];
  if (!card) return events.length ? 'introduced' : null;
  const sk = card.skills ?? {};
  const understood = !!sk.text?.ok || !!sk.listen?.ok;
  const active = understood && proven(sk.write) && (!sk.inflect || proven(sk.inflect));
  const days = repetitionConfig.consolidatedStabilityDays;
  const lastOk = Math.max(0, ...Object.values(sk).map((e) => e?.ok ?? 0));
  if (understood && card.sched.stability >= days && lastOk - card.createdAt >= days * 86_400_000) return 'consolidated';
  if (active) return 'active';
  if (understood) return 'understood';
  return 'introduced';
}

export type DifficultItem = { senseId: string; skill?: Skill; failures: number; total: number };

/** "Svåra ord" (1.3): problem words and words forgotten at least twice, from the cards; the skill missed last is shown. */
export function difficultItems(cards: ReviewCardRecord[]): DifficultItem[] {
  return cards
    .filter((c) => isProblem(c) || c.sched.lapses >= 2)
    .map((c) => {
      const missed = (Object.entries(c.skills ?? {}) as [Skill, SkillEvidence][]).filter(([, e]) => e.miss).sort((a, b) => b[1].miss! - a[1].miss!)[0];
      return { senseId: c.senseId, ...(missed ? { skill: missed[0] } : {}), failures: c.sched.lapses, total: c.reviews };
    })
    .sort((a, b) => b.failures - a.failures || b.total - a.total);
}

/** Pairs of senses the learner has confused at least twice in choice exercises. */
export function confusedPairs(events: ReviewEventRecord[]): { a: string; b: string; count: number }[] {
  const m = new Map<string, number>();
  for (const e of events) {
    if (!e.confusedWithSenseId) continue;
    const [a, b] = [e.senseId, e.confusedWithSenseId].sort() as [string, string];
    m.set(`${a}|${b}`, (m.get(`${a}|${b}`) ?? 0) + 1);
  }
  return [...m.entries()].filter(([, n]) => n >= 2).map(([k, count]) => { const [a, b] = k.split('|') as [string, string]; return { a, b, count }; });
}
