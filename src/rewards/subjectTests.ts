/**
 * Kapitelprov per underämne: building the questions of a test (see subjectTestState.ts for the rules). Kept apart
 * so that the recommendation does not load the exercise generator.
 */
import type { SubjectChapter } from '../content/chapters';
import type { ContentRepository } from '../content/repository';
import { generateExercise } from '../learning/exercises/generate';
import type { ExerciseInstance, ExerciseType } from '../learning/exercises/types';
import { createRng, shuffle } from '../lib/random';

export const WORD_QUESTIONS = 20;

/** The senses of a chapter: every word of its modules. */
export function chapterSenses(c: SubjectChapter, repo: ContentRepository): string[] {
  return [...new Set(c.modules.flatMap((m) => repo.getModule(m)?.words.map((w) => w.senseId) ?? []))];
}

const PLAN_TYPES: ExerciseType[][] = [
  ['meaning_choice', 'reverse_choice', 'context_choice'],
  ['listen_choice'],
  ['spelling'],
  ['inflection', 'article_choice'],
];
/** 20 questions: understanding 6, listening 5, spelling 5, inflection 4 (without a voice: understanding 11). */
function plan(canListen: boolean): number[] {
  const p = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3];
  return canListen ? p : p.map((k) => (k === 1 ? 0 : k));
}

export type WordQuestion = { senseId: string; exercise: ExerciseInstance };

/** The word questions of a test: one per word, different words, the kinds spread over the test. Deterministic per seed. */
export function buildWordQuestions(senseIds: readonly string[], repo: ContentRepository, opts: { seed: number; canListen: boolean; size?: number }): WordQuestion[] {
  const rng = createRng(opts.seed);
  const words = shuffle([...new Set(senseIds)], rng);
  const size = Math.min(opts.size ?? WORD_QUESTIONS, words.length);
  const out: WordQuestion[] = [];
  const used = new Set<string>();
  for (const [k, kind] of plan(opts.canListen).entries()) {
    if (out.length >= size) break;
    let made: WordQuestion | null = null;
    for (const id of words) {
      if (used.has(id)) continue;
      for (const type of PLAN_TYPES[kind]!) {
        const ex = generateExercise(type, id, { repo, poolSenseIds: senseIds as string[], seed: opts.seed + k * 7919, canListen: opts.canListen });
        if (ex && PLAN_TYPES[kind]!.includes(ex.type)) { made = { senseId: id, exercise: ex }; break; }
      }
      if (made) break;
    }
    if (!made) {
      const id = words.find((w) => !used.has(w));
      const ex = id ? generateExercise('meaning_choice', id, { repo, poolSenseIds: senseIds as string[], seed: opts.seed + k, canListen: false }) : null;
      if (ex && id) made = { senseId: id, exercise: ex };
    }
    if (!made) break;
    used.add(made.senseId);
    out.push(made);
  }
  return shuffle(out, rng);
}

