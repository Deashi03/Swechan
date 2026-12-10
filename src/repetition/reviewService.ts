/**
 * Repetition Engine – persistence-facing operations.
 */
import type { StudyDate } from '../lib/date';
import { getDb } from '../storage/db';
import type { Dimension, ExercisePhase, Rating, ReviewCardRecord, ReviewEventRecord } from '../storage/types';
import type { ExerciseResult, ExerciseType, Outcome } from '../learning/exercises/types';
import { difficultItems } from '../learning/knowledge';
import { getScheduler } from './fsrsScheduler';

export const cardId = (senseId: string, dim: Dimension) => `${senseId}|${dim}`;

export function outcomeToRating(o: Outcome): Rating {
  return o === 'first' ? 'good' : o === 'retry' ? 'hard' : 'again';
}

/**
 * Response time per exercise type: [fast, slow] in ms (1.0, after the Japanese app's srs.ts).
 * Typing has no "slow": how fast someone types on a phone says nothing about how well they know
 * the word (the Japanese app's mistake in 0.3).
 */
export const PACE: Record<ExerciseType, [number, number]> = {
  meaning_choice: [3000, 12000],
  reverse_choice: [3000, 12000],
  image_choice: [3000, 12000],
  image_pick: [3000, 12000],
  context_choice: [5000, 20000],
  synonym_choice: [6000, 25000],
  listen_choice: [5000, 15000],
  listen_sentence: [7000, 25000],
  match: [0, Infinity],
  gender_choice: [0, Infinity],
  spelling: [8000, Infinity],
  inflection: [8000, Infinity],
};

/** FSRS state "Review" (the card has left its learning steps). */
const STATE_REVIEW = 2;

/** Typed exercises: the answer cannot be a guess among options (1.1, Fable's review). */
const TYPED: ExerciseType[] = ['spelling', 'inflection'];

/**
 * The rating of a review answer. 1.0 (etapp 9) took response time and the hint into account; 1.1
 * (the pedagogical review, approved 10 December) makes two changes:
 *  - a wrong first answer is "again", also when the second try was right: in FSRS "hard" is a pass,
 *    and the second try in a choice question is one chance in three;
 *  - "easy" only for a typed answer, right on the first try without the hint, on a card that has left
 *    its learning steps and has not lapsed repeatedly. A quick choice answer may be a guess: at most "good".
 * Right with the hint, or slowly in a choice question → hard. Otherwise good.
 */
export function ratingFor(result: Pick<ExerciseResult, 'outcome' | 'ms' | 'hinted' | 'exerciseType'>, card?: Pick<ReviewCardRecord, 'sched'>): Rating {
  if (result.outcome !== 'first') return 'again';
  if (result.hinted) return 'hard';
  const [, slow] = PACE[result.exerciseType] ?? [3000, 12000];
  if (result.ms !== undefined && result.ms > slow) return 'hard';
  if (TYPED.includes(result.exerciseType) && card?.sched.state === STATE_REVIEW && card.sched.lapses < 2) return 'easy';
  return 'good';
}

export type NewWord = { senseId: string; dimensions: Dimension[]; ratings: Partial<Record<Dimension, Rating>> };

/**
 * Put words into the review pool. Existing cards (same sense learned in an
 * earlier module) are kept untouched – history is never reset.
 * The initial rating comes from the learner's performance during introduction.
 */
export async function addWordsToReview(words: NewWord[], source: ReviewCardRecord['source'], at: Date, today: StudyDate): Promise<number> {
  const db = getDb();
  const sch = getScheduler();
  let created = 0;
  await db.transaction('rw', db.cards, async () => {
    for (const w of words) {
      for (const dim of w.dimensions) {
        const id = cardId(w.senseId, dim);
        if (await db.cards.get(id)) continue;
        const st = sch.review(sch.initial(at), w.ratings[dim] ?? 'hard', at);
        await db.cards.add({ id, senseId: w.senseId, dimension: dim, createdDate: today, createdAt: at.getTime(), due: st.due, sched: st.sched, source });
        created++;
      }
    }
  });
  return created;
}

function eventFrom(result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate): ReviewEventRecord {
  return {
    senseId: result.senseId, dimension: result.dimension, exerciseType: result.exerciseType, phase,
    correct: result.outcome !== 'failed', attempts: result.attempts, at: at.getTime(), date: today,
    ...(result.confusedWithSenseId ? { confusedWithSenseId: result.confusedWithSenseId } : {}),
    ...(result.ms !== undefined ? { ms: Math.round(result.ms) } : {}),
    ...(result.hinted ? { hinted: true } : {}),
  };
}

/** Log an exercise done while learning a module (does not touch the schedule). */
export async function logLearnEvent(result: ExerciseResult, at: Date, today: StudyDate): Promise<void> {
  await getDb().reviewEvents.add(eventFrom(result, 'learn', at, today));
}

/** Apply a review result to the card's schedule and log the event. Must run inside a transaction covering cards + reviewEvents. */
export async function applyReview(cardIdValue: string, result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate): Promise<ReviewCardRecord | undefined> {
  const db = getDb();
  const card = await db.cards.get(cardIdValue);
  if (!card) return undefined;
  const rating = ratingFor(result, card);
  const next = getScheduler().review({ sched: card.sched, due: card.due }, rating, at);
  const updated: ReviewCardRecord = { ...card, sched: next.sched, due: next.due };
  await db.cards.put(updated);
  await db.reviewEvents.add({ ...eventFrom(result, phase, at, today), cardId: card.id, rating, nextDue: next.due });
  return updated;
}

/** How far ahead a meaning card may be due and still be passed by a right spelling (1.1). */
export const IMPLIED_WITHIN_MS = 3 * 86_400_000;

/**
 * 1.1 (the pedagogical review): spelling a word right on the first try, without the hint, shows that its
 * meaning is known too – active recall needs the easier steps (Laufer & Goldstein 2004). The word's
 * meaning card then gets "good" if it is due or falls due within three days. Never the other way:
 * a choice question proves nothing about spelling. Must run inside a transaction covering cards + reviewEvents.
 * Returns the meaning card's id when it was passed.
 */
export async function applyImpliedMeaning(spellingCardId: string, result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate): Promise<string | null> {
  if (result.outcome !== 'first' || result.hinted || !spellingCardId.endsWith('|spelling')) return null;
  const db = getDb();
  const id = cardId(result.senseId, 'meaning');
  const card = await db.cards.get(id);
  if (!card || card.due > at.getTime() + IMPLIED_WITHIN_MS) return null;
  const next = getScheduler().review({ sched: card.sched, due: card.due }, 'good', at);
  await db.cards.put({ ...card, sched: next.sched, due: next.due });
  await db.reviewEvents.add({ ...eventFrom({ ...result, dimension: 'meaning' }, phase, at, today), cardId: id, rating: 'good', nextDue: next.due, implied: true });
  return id;
}

/** Preview of the next due time for an answer, without saving anything (the answer box says when the word comes back). */
export function previewDue(card: Pick<ReviewCardRecord, 'sched' | 'due'>, result: ExerciseResult, at: Date): { due: number; rating: Rating } {
  const rating = ratingFor(result, card);
  return { due: getScheduler().review({ sched: card.sched, due: card.due }, rating, at).due, rating };
}

/** A retry in the same session ("omprov", 1.0): logged, but the schedule is left as the first answer set it. */
export async function logRetryEvent(cardIdValue: string, result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate): Promise<void> {
  await getDb().reviewEvents.add({ ...eventFrom(result, phase, at, today), cardId: cardIdValue, retry: true });
}

export async function getDifficultCardIds(): Promise<Set<string>> {
  const db = getDb();
  const items = difficultItems(await db.reviewEvents.toArray(), await db.cards.toArray());
  return new Set(items.map((i) => cardId(i.senseId, i.dimension as Dimension)));
}
