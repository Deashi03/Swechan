/**
 * Step 1 ("Lära sig orden") session plan.
 *
 * Words are introduced in small batches (default 5). 1.0 (rapporten från japanska appen, etapp 6):
 *   1. each word is introduced and asked about RIGHT AFTER its introduction (recognition: word or
 *      picture → meaning), then the next word is introduced;
 *   2. when the batch has at least three words: drag the words to their meanings (practice, not evidence);
 *   3. production round: listening to the word, or meaning → word (word → picture for picture words);
 *   4. context round: the word in a sentence, or listening to a sentence; spelling for active words;
 *   5. form/nuance round: inflection for active words, synonym nuance where a comparison exists.
 * So every word goes from the easiest exercise to the hardest. Within a round the same word comes
 * back only after other questions. A failed exercise comes back a few questions later, again and
 * again until it is answered right; only the first answer counts for the word's first rating.
 */
import { learnConfig } from '../config/appConfig';
import { quizImageFor } from '../content/images';
import type { ContentRepository } from '../content/repository';
import type { ModuleWord } from '../content/schema';
import { createRng, shuffle } from '../lib/random';
import type { Dimension, LearnOutcome, LearnPlanItem, LearnSessionState } from '../storage/types';
import { hasInflectionExercise } from './exercises/generate';
import type { ExerciseType } from './exercises/types';
import { DIMENSION_OF, isPractice } from './exercises/types';
import { canChooseGender } from '../content/genus';
import { spreadItems } from '../repetition/selection';

const ex = (senseId: string, exerciseType: ExerciseType): LearnPlanItem => ({ kind: 'exercise', senseId, exerciseType, dimension: DIMENSION_OF[exerciseType] });

export function buildLearnPlan(words: ModuleWord[], repo: ContentRepository, seed: number): LearnPlanItem[] {
  const rng = createRng(seed);
  const plan: LearnPlanItem[] = [];
  for (let b = 0; b < words.length; b += learnConfig.batchSize) {
    const batch = words.slice(b, b + learnConfig.batchSize).filter((w) => repo.getLex(w.senseId));
    const start = plan.length;
    const later: LearnPlanItem[][] = [[], [], []];
    batch.forEach((w, i) => {
      const ref = repo.getLex(w.senseId)!;
      const picture = !!quizImageFor(w.senseId);
      plan.push({ kind: 'intro', senseId: w.senseId });
      plan.push(ex(w.senseId, picture ? 'image_choice' : 'meaning_choice'));
      later[0]!.push(ex(w.senseId, i % 2 === 0 ? 'listen_choice' : picture ? 'image_pick' : 'reverse_choice'));
      later[1]!.push(ex(w.senseId, i % 2 === 0 ? 'context_choice' : 'listen_sentence'));
      if (w.active) later[1]!.push(ex(w.senseId, 'spelling'));
      if (w.active && hasInflectionExercise(ref.entry)) later[2]!.push(ex(w.senseId, 'inflection'));
      if (repo.comparisonsForSense(w.senseId).length) later[2]!.push(ex(w.senseId, 'synonym_choice'));
    });
    if (batch.length >= 3) plan.push({ kind: 'exercise', senseId: batch[0]!.senseId, exerciseType: 'match', dimension: 'meaning', partners: batch.slice(1).map((w) => w.senseId) });
    // en or ett (1.1): four nouns where the choice exists, the batch's own first, then earlier ones in the module.
    const nouns = [...batch, ...words.slice(0, b)].filter((w) => { const r = repo.getLex(w.senseId); return !!r && canChooseGender(r.entry); });
    const genderWords = [...new Map(nouns.map((w) => [repo.getLex(w.senseId)!.entry.lemma, w])).values()].slice(0, 4);
    if (genderWords.length === 4 && batch.some((w) => genderWords.includes(w)))
      plan.push({ kind: 'exercise', senseId: genderWords[0]!.senseId, exerciseType: 'gender_choice', dimension: 'meaning', partners: genderWords.slice(1).map((w) => w.senseId) });
    for (const round of later) plan.push(...spreadItems(shuffle(round, rng), { minGap: 2 }));
    const batchNo = b / learnConfig.batchSize;
    for (let i = start; i < plan.length; i++) plan[i] = { ...plan[i]!, batch: batchNo };
  }
  return plan;
}

export function newLearnSession(words: ModuleWord[], repo: ContentRepository, seed: number): LearnSessionState {
  return { seed, plan: buildLearnPlan(words, repo, seed), index: 0, results: {} };
}

const SEVERITY: Record<LearnOutcome, number> = { first: 0, retry: 1, failed: 2 };

/** Record an exercise outcome and advance. Pure: returns a new state. */
export function advanceLearnSession(state: LearnSessionState, outcome: LearnOutcome | 'seen', opts: { again?: boolean } = {}): LearnSessionState {
  const item = state.plan[state.index];
  if (!item) return state;
  const plan = [...state.plan];
  const results = { ...state.results };
  if (item.kind === 'exercise' && outcome !== 'seen') {
    // Only the first answer counts for the word's first rating; drag-to-meaning is practice, not evidence.
    if (!item.retry && !isPractice(item.exerciseType)) {
      const key = `${item.senseId}|${item.dimension}`;
      const prev = results[key];
      if (!prev || SEVERITY[outcome] > SEVERITY[prev]) results[key] = outcome;
    }
    // A failed exercise comes back until it is answered right (1.0); "Öva igen" brings back a right one once.
    if (outcome === 'failed' || opts.again) {
      plan.splice(Math.min(state.index + 4, plan.length), 0, { ...item, retry: true });
    }
  }
  return { ...state, plan, results, index: state.index + 1 };
}

/**
 * "Jag kan redan det här ordet" (1.0): the word's remaining exercises in this session are skipped and
 * its dimensions count as right on the first try, so it enters the review pool as usual. Pure; the
 * previous state is kept by the caller for the six-second undo.
 */
export function markWordKnown(state: LearnSessionState, senseId: string, dimensions: Dimension[]): LearnSessionState {
  const plan = state.plan.filter((it, i) => i < state.index || it.senseId !== senseId || (it.kind === 'exercise' && isPractice(it.exerciseType)));
  const results = { ...state.results };
  for (const d of dimensions) results[`${senseId}|${d}`] = 'first';
  return { ...state, plan, results };
}

export function isLearnSessionDone(state: LearnSessionState): boolean {
  return state.index >= state.plan.length;
}

export function learnProgress(state: LearnSessionState): { done: number; total: number } {
  return { done: Math.min(state.index, state.plan.length), total: state.plan.length };
}

/**
 * Progress inside the current part (batch of ~5 words). 1.0 shows one bar for the whole session
 * (`sessionProgress`) with the parts as notches; this is kept for the "Del x av y" label.
 */
export function batchProgress(state: LearnSessionState): { part: number; parts: number; doneInPart: number; sizeOfPart: number } {
  const batchOf = (i: number) => state.plan[i]?.batch ?? 0;
  const parts = state.plan.length ? Math.max(...state.plan.map((p) => p.batch ?? 0)) + 1 : 1;
  const idx = Math.min(state.index, state.plan.length - 1);
  const part = batchOf(idx);
  let first = idx;
  while (first > 0 && batchOf(first - 1) === part) first--;
  let last = idx;
  while (last + 1 < state.plan.length && batchOf(last + 1) === part) last++;
  return { part: part + 1, parts, doneInPart: Math.max(0, state.index - first), sizeOfPart: last - first + 1 };
}

/** Dimensions that get their own review card for a word. */
export function dimensionsForWord(word: ModuleWord, repo: ContentRepository): Dimension[] {
  const ref = repo.getLex(word.senseId);
  if (!ref) return [];
  if (!word.active) return ['meaning'];
  return ['meaning', 'spelling', ...(hasInflectionExercise(ref.entry) ? (['inflection'] as Dimension[]) : [])];
}

/**
 * Share of the session that is done, for the frame's progress bar (1.0, japanska appen 0.15): done
 * steps against done + remaining. Retries make the plan longer, so the frame shows it monotonically.
 */
export function sessionProgress(state: LearnSessionState): { value: number; notches: number[] } {
  const total = state.plan.length;
  if (!total) return { value: 1, notches: [] };
  const notches: number[] = [];
  for (let i = 1; i < total; i++) if ((state.plan[i]!.batch ?? 0) !== (state.plan[i - 1]!.batch ?? 0)) notches.push(i / total);
  return { value: Math.min(1, state.index / total), notches };
}
