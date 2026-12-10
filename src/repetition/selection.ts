/**
 * Daily review selection (pure), 1.3 (docs/REPETITION_PLAN_1.3.md 5.5).
 *
 * Only due cards are reviewed: the daily count is a ceiling, not a target. When more are due than
 * fit, the ones that fell due earliest go first and cards due on the same day are shuffled with the
 * day's seed. A small floor (`floor`, 10) is filled with the weakest not-yet-due cards so a day with
 * almost nothing due still has a short review. One card per sense, so every card is a different word.
 * Cards created today (today's new module words) are excluded.
 */
import { createRng, shuffle } from '../lib/random';
import { toStudyDate, type StudyDate } from '../lib/date';
import type { ReviewCardRecord } from '../storage/types';

export type SelectionInput = {
  cards: ReviewCardRecord[];
  now: Date;
  today: StudyDate;
  timeZone: string | null;
  limit: number;
  retrievability: (c: ReviewCardRecord) => number;
  /** Least number of cards in a session when enough cards exist (filled with the weakest not-due cards). */
  floor?: number;
  /** 1.0: sense pairs the learner has confused (kept apart in the order), as `a|b` with a < b. */
  confusedPairs?: Set<string>;
  /** 1.0: topic of a sense (the first tag), for spreading similar words. */
  topicOf?: (senseId: string) => string | undefined;
  /** Cards that must not be picked (e.g. already reviewed today). */
  excludeCardIds?: Set<string>;
  seed?: number;
};

export type SelectionResult = { cardIds: string[]; dueCount: number; debt: number; eligibleCount: number };

export function isDue(card: ReviewCardRecord, today: StudyDate, timeZone: string | null): boolean {
  return toStudyDate(new Date(card.due), timeZone) <= today;
}

export const pairKey = (a: string, b: string) => (a < b ? `${a}|${b}` : `${b}|${a}`);

/** Two review cards are "similar" if the learner has confused them, they are the same headword, or share a topic. */
export function similarCards(confused?: Set<string>, topicOf?: (senseId: string) => string | undefined) {
  const entryOf = (senseId: string) => senseId.replace(/\.\d+$/, '');
  return (a: { senseId: string }, b: { senseId: string }) => {
    if (a.senseId === b.senseId) return false;
    if (entryOf(a.senseId) === entryOf(b.senseId)) return true;
    if (confused?.has(pairKey(a.senseId, b.senseId))) return true;
    const ta = topicOf?.(a.senseId);
    return !!ta && ta === topicOf?.(b.senseId);
  };
}

/** Reorder so consecutive items have different senses where possible. */
export function spreadBySense<T extends { senseId: string }>(items: T[]): T[] {
  const rest = [...items];
  const out: T[] = [];
  while (rest.length) {
    const prev = out[out.length - 1];
    const idx = rest.findIndex((x) => x.senseId !== prev?.senseId);
    out.push(rest.splice(idx === -1 ? 0 : idx, 1)[0]!);
  }
  return out;
}

/**
 * Spread a session so that the same word comes back only after at least `minGap` other questions,
 * and similar words (`similar`: confused pairs, the same headword, the same topic) are not placed next
 * to each other (1.0, after the Japanese app). Only the nearest `window` items are considered at each
 * step – the Japanese app became slow when the whole queue was reordered after every answer (0.13) –
 * so the cost grows linearly with the length of the session. Where the rules cannot all be kept
 * (a session with few words) they are relaxed in order: similarity first, then the gap.
 */
export function spreadItems<T extends { senseId: string }>(items: T[], opts: { minGap?: number; similar?: (a: T, b: T) => boolean; window?: number } = {}): T[] {
  const minGap = opts.minGap ?? 3;
  const win = opts.window ?? 12;
  const similar = opts.similar;
  const rest = [...items];
  const out: T[] = [];
  const recentClash = (x: T, gap: number) => {
    for (let k = out.length - 1; k >= 0 && k >= out.length - gap; k--) if (out[k]!.senseId === x.senseId) return true;
    return false;
  };
  while (rest.length) {
    const prev = out[out.length - 1];
    const n = Math.min(win, rest.length);
    let pick = -1;
    for (let i = 0; i < n && pick < 0; i++) if (!recentClash(rest[i]!, minGap) && !(prev && similar?.(prev, rest[i]!))) pick = i;
    for (let i = 0; i < n && pick < 0; i++) if (!recentClash(rest[i]!, minGap)) pick = i;
    for (let i = 0; i < n && pick < 0; i++) if (!recentClash(rest[i]!, 1)) pick = i;
    out.push(rest.splice(pick < 0 ? 0 : pick, 1)[0]!);
  }
  return out;
}

export function selectReviewCards(input: SelectionInput): SelectionResult {
  const { today, timeZone, limit } = input;
  const floor = Math.min(limit, input.floor ?? 0);
  const exclude = input.excludeCardIds ?? new Set<string>();
  const eligible = input.cards.filter((c) => c.createdDate < today && !exclude.has(c.id));
  const rng = createRng(input.seed ?? 1);
  const due: ReviewCardRecord[] = [];
  const notDue: ReviewCardRecord[] = [];
  for (const c of eligible) (isDue(c, today, timeZone) ? due : notDue).push(c);
  // Oldest due date first; cards due on the same study date in the day's random order.
  const dueDate = new Map(due.map((c) => [c.id, toStudyDate(new Date(c.due), timeZone)]));
  const tie = new Map(shuffle(due, rng).map((c, i) => [c.id, i]));
  due.sort((a, b) => dueDate.get(a.id)!.localeCompare(dueDate.get(b.id)!) || tie.get(a.id)! - tie.get(b.id)!);
  const picked = due.slice(0, limit);
  if (picked.length < floor && notDue.length) {
    const scores = new Map(notDue.map((c) => [c.id, input.retrievability(c)]));
    notDue.sort((a, b) => scores.get(a.id)! - scores.get(b.id)! || a.id.localeCompare(b.id));
    picked.push(...notDue.slice(0, floor - picked.length));
  }
  const ordered = spreadItems(shuffle(picked, rng), { similar: similarCards(input.confusedPairs, input.topicOf) });
  return { cardIds: ordered.map((c) => c.id), dueCount: due.length, debt: Math.max(0, due.length - limit), eligibleCount: eligible.length };
}

