/**
 * Repetition Engine – persistence-facing operations.
 */
import { excludedSet } from '../learning/excluded';
import { getDb } from '../storage/db';
import type { ExercisePhase, Rating, ReviewCardRecord, ReviewEventRecord } from '../storage/types';
import type { ExerciseResult, ExerciseType, Outcome } from '../learning/exercises/types';
import { toStudyDate, type StudyDate } from '../lib/date';
import { dimensionOf, firstDue, recordReview, ruledDue, skillOf } from './engine';
import { getScheduler } from './fsrsScheduler';

/** 1.3: one card per sense – the card id is the senseId. */
export const cardId = (senseId: string) => senseId;

export function outcomeToRating(o: Outcome): Rating {
  return o === 'first' ? 'good' : o === 'retry' ? 'hard' : 'again';
}

/**
 * Response time per exercise type: [fast, slow] in ms (1.0, after the Japanese app's srs.ts). 1.5: only a
 * reference for statistics; the rating no longer uses it (see ratingFor).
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
  dictation: [8000, Infinity],
  sentence_write: [8000, Infinity],
  article_choice: [2000, 8000],
  preposition_choice: [4000, 15000],
  meaning_write: [8000, Infinity],
};

/**
 * The rating of a review answer (docs/REPETITION_PLAN_1.3.md 5.3):
 *  - wrong on the first try → again, also when the second try was right, and also when a written answer
 *    was nearly right (product owner 10 December: spelling has to sit);
 *  - right with the hint → hard;
 *  - 1.5 (P1, product owner 12 December: "I princip ingen vikt bör läggas vid tid. Hitta andra strategier"):
 *    the answer time no longer counts. Instead, the first right answer after the word was forgotten is hard:
 *    the word is still shaky, so it comes back a little sooner and has to be right once more before the
 *    interval grows normally. The time is still logged (ms) as a measurement, never as a judgement;
 *  - otherwise good. 1.3 removes "easy" from the review: with one card per sense every second answer is
 *    written, and "easy" for each of them would stretch the intervals too fast.
 */
export function ratingFor(result: Pick<ExerciseResult, 'outcome' | 'hinted' | 'exerciseType'>, card?: Pick<ReviewCardRecord, 'recent'>): Rating {
  if (result.outcome !== 'first') return 'again';
  if (result.hinted) return 'hard';
  if (card?.recent?.length && card.recent[card.recent.length - 1] === 'again') return 'hard';
  return 'good';
}

/** A word entering the review pool: its track and its first rating from step 1. */
export type NewWord = { senseId: string; track: ReviewCardRecord['track']; rating: Rating };

/**
 * Put words into the review pool (S1: when step 1 is done). Existing cards (the same sense learned in an
 * earlier module) keep their schedule and history; a passive card becomes active when the word is
 * active in the new module. The first rating from step 1 sets FSRS's starting values, but the first
 * review is always the next study day (S2).
 */
export async function addWordsToReview(words: NewWord[], source: ReviewCardRecord['source'], at: Date, today: StudyDate, timeZone: string | null = null): Promise<number> {
  const db = getDb();
  const sch = getScheduler();
  let created = 0;
  // 1.5 (Q8): words the learner chose not to study never get a card.
  const excluded = await excludedSet();
  await db.transaction('rw', db.cards, async () => {
    for (const w of words) {
      if (excluded.has(w.senseId)) continue;
      const id = cardId(w.senseId);
      const old = await db.cards.get(id);
      if (old) {
        if (old.track === 'passive' && w.track === 'active') await db.cards.put({ ...old, track: 'active' });
        continue;
      }
      const st = sch.review(sch.initial(at), w.rating, at);
      await db.cards.add({
        id, senseId: w.senseId, track: w.track, createdDate: today, createdAt: at.getTime(),
        due: Math.min(st.due, firstDue(at, today, timeZone)), sched: st.sched, source,
        skills: {}, recent: [], reviews: 0,
      });
      created++;
    }
  });
  return created;
}

function eventFrom(result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate): ReviewEventRecord {
  const skill = skillOf(result.exerciseType);
  return {
    senseId: result.senseId, dimension: phase === 'learn' ? result.dimension : dimensionOf(skill), exerciseType: result.exerciseType, phase,
    correct: result.outcome !== 'failed', attempts: result.attempts, at: at.getTime(), date: today, skill,
    ...(result.confusedWithSenseId ? { confusedWithSenseId: result.confusedWithSenseId } : {}),
    ...(result.ms !== undefined ? { ms: Math.round(result.ms) } : {}),
    ...(result.hinted ? { hinted: true } : {}),
  };
}

/** Log an exercise done while learning a module (does not touch the schedule). */
export async function logLearnEvent(result: ExerciseResult, at: Date, today: StudyDate): Promise<void> {
  await getDb().reviewEvents.add(eventFrom(result, 'learn', at, today));
}

/** The card after a review, and what to log: FSRS's schedule with the rules S2–S4, and the card's bookkeeping. Pure. */
export function reviewedCard(card: ReviewCardRecord, result: ExerciseResult, at: Date, today: StudyDate, timeZone: string | null): { card: ReviewCardRecord; rating: Rating; measure: Pick<ReviewEventRecord, 'predicted' | 'stabilityBefore' | 'difficultyBefore' | 'elapsedDays'> } {
  const sch = getScheduler();
  const rating = ratingFor(result, card);
  const before = { sched: card.sched, due: card.due };
  const next = sch.review(before, rating, at);
  const due = ruledDue(next.due, rating, card, next.sched.lapses, at, today, timeZone);
  const last = card.sched.lastReview ?? card.createdAt;
  const measure = {
    predicted: Math.round(sch.retrievability(before, at) * 1000) / 1000,
    stabilityBefore: Math.round(card.sched.stability * 100) / 100,
    difficultyBefore: Math.round(card.sched.difficulty * 100) / 100,
    elapsedDays: Math.max(0, Math.round((at.getTime() - last) / 86_400_000)),
  };
  return { card: recordReview({ ...card, sched: next.sched, due }, result.exerciseType, rating, at), rating, measure };
}

/** Apply a review result to the card's schedule and log the event. Must run inside a transaction covering cards + reviewEvents. */
export async function applyReview(cardIdValue: string, result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate, timeZone: string | null = null, extra: Partial<ReviewEventRecord> = {}): Promise<ReviewCardRecord | undefined> {
  const db = getDb();
  const card = await db.cards.get(cardIdValue);
  if (!card) return undefined;
  const r = reviewedCard(card, result, at, today, timeZone);
  await db.cards.put(r.card);
  await db.reviewEvents.add({ ...eventFrom(result, phase, at, today), ...r.measure, ...extra, cardId: card.id, rating: r.rating, nextDue: r.card.due });
  return r.card;
}

/** Preview of the next due time for an answer, without saving anything (the answer box says when the word comes back). */
export function previewDue(card: ReviewCardRecord, result: ExerciseResult, at: Date, today: StudyDate, timeZone: string | null = null): { due: number; rating: Rating } {
  const r = reviewedCard(card, result, at, today, timeZone);
  return { due: r.card.due, rating: r.rating };
}

/** A retry in the same session ("omprov", 1.0): logged, but the schedule is left as the first answer set it. */
export async function logRetryEvent(cardIdValue: string, result: ExerciseResult, phase: ExercisePhase, at: Date, today: StudyDate): Promise<void> {
  await getDb().reviewEvents.add({ ...eventFrom(result, phase, at, today), cardId: cardIdValue, retry: true });
}

/**
 * 1.3 (5.6): the answer to a probe in step 1 (a word that already has a review card) counts as a real
 * review – unless the card was created or reviewed today, when it is only logged (FSRS gains nothing
 * from a second answer the same day).
 */
export async function applyProbe(result: ExerciseResult, at: Date, today: StudyDate, timeZone: string | null = null): Promise<void> {
  const db = getDb();
  await db.transaction('rw', db.cards, db.reviewEvents, async () => {
    const card = await db.cards.get(cardId(result.senseId));
    const fresh = !card || card.createdDate >= today || (card.sched.lastReview !== undefined && toStudyDate(new Date(card.sched.lastReview), timeZone) >= today);
    if (fresh) await db.reviewEvents.add({ ...eventFrom(result, 'learn', at, today), probe: true });
    else await applyReview(card.id, result, 'review', at, today, timeZone, { probe: true });
  });
}

