/**
 * Daily review selection (pure).
 *
 * Priority: (1) due cards, lowest retrievability first, known-difficult cards
 * boosted; (2) if fewer than the target are due, supplement with not-yet-due
 * cards with the lowest retrievability (early review – see fsrsScheduler.ts).
 * Prefers one card per sense so a session covers many different words, and
 * orders the result so the same word never appears twice in a row.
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
  difficultCardIds?: Set<string>;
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

function pickDistinct(sorted: ReviewCardRecord[], limit: number, already: ReviewCardRecord[]): ReviewCardRecord[] {
  const picked = [...already];
  const senses = new Set(picked.map((c) => c.senseId));
  const ids = new Set(picked.map((c) => c.id));
  for (const c of sorted) {
    if (picked.length >= limit) break;
    if (!senses.has(c.senseId)) { picked.push(c); senses.add(c.senseId); ids.add(c.id); }
  }
  for (const c of sorted) {
    if (picked.length >= limit) break;
    if (!ids.has(c.id)) { picked.push(c); ids.add(c.id); }
  }
  return picked;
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
  const difficult = input.difficultCardIds ?? new Set<string>();
  const exclude = input.excludeCardIds ?? new Set<string>();
  const eligible = input.cards.filter((c) => c.createdDate < today && !exclude.has(c.id));
  // Score and due-state are computed once per card: the comparator runs O(n log n) times, and both
  // retrievability and study-date conversion are too costly to repeat for large card pools.
  const scores = new Map<string, number>();
  for (const c of eligible) scores.set(c.id, input.retrievability(c) - (difficult.has(c.id) ? 0.15 : 0));
  const byScore = (a: ReviewCardRecord, b: ReviewCardRecord) => scores.get(a.id)! - scores.get(b.id)! || a.id.localeCompare(b.id);

  const due: ReviewCardRecord[] = [];
  const notDue: ReviewCardRecord[] = [];
  for (const c of eligible) (isDue(c, today, timeZone) ? due : notDue).push(c);
  // 1.1 (the pedagogical review): when more cards are due than fit today, the ones that fell due
  // earliest go first, and difficult cards get no head start – otherwise the session fills up with
  // words that are already forgotten while words that can still be saved slip away. When everything
  // fits, the order is as before: lowest retrievability first.
  if (due.length > limit) due.sort((a, b) => a.due - b.due || a.id.localeCompare(b.id));
  else due.sort(byScore);
  notDue.sort(byScore);

  let picked = pickDistinct(due, limit, []);
  const dueTaken = picked.length;
  if (picked.length < limit) picked = pickDistinct(notDue, limit, picked);

  const rng = createRng(input.seed ?? 1);
  const ordered = spreadItems(shuffle(picked, rng), { similar: similarCards(input.confusedPairs, input.topicOf) });
  return { cardIds: ordered.map((c) => c.id), dueCount: due.length, debt: Math.max(0, due.length - dueTaken), eligibleCount: eligible.length };
}
