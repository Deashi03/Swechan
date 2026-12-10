/**
 * Exercise model. Each exercise type has:
 *  - a generator (content → instance, may return null if not applicable),
 *  - a validator (instance + answer → result),
 *  - a presentation component (src/ui/exercises/*), registered in the UI registry.
 * All types produce the same `ExerciseResult`, so session engines never need
 * to know type-specific details.
 */
import type { Dimension } from '../../storage/types';

export type ExerciseType = 'meaning_choice' | 'reverse_choice' | 'context_choice' | 'synonym_choice' | 'image_choice' | 'image_pick'
  | 'listen_choice' | 'listen_sentence' | 'match' | 'spelling' | 'inflection';

/** Listening exercises (1.0): the word or a sentence is read aloud; they start as meaning exercises. */
export const LISTEN_TYPES: ExerciseType[] = ['listen_choice', 'listen_sentence'];

/** Picture exercises (0.6): picture → word, word → picture. */
export const IMAGE_TYPES: ExerciseType[] = ['image_choice', 'image_pick'];

/** `image`: sense id whose picture is the option (image_pick); the label is revealed with the result. */
export type ChoiceOption = { senseId: string | null; label: string; lang: 'sv' | 'ja'; image?: string };

type Base = { senseId: string; dimension: Dimension };

export type ChoiceExercise = Base & {
  type: 'meaning_choice' | 'reverse_choice' | 'context_choice' | 'synonym_choice' | 'image_choice' | 'image_pick' | 'listen_choice' | 'listen_sentence';
  /** Listening (1.0): this Swedish text is read aloud; the options appear a second after the reading. */
  listen?: string;
  /** Example sentence shown with the result (1.0: an example after every answer). */
  example?: { sv: string; ja: string };
  /** Sense id whose picture is shown as (part of) the prompt. */
  image?: string;
  /** Main prompt (Swedish text or Japanese markup). */
  prompt: string;
  promptLang: 'sv' | 'ja';
  /** Optional secondary line, e.g. disambiguating context or Japanese definition. */
  subPrompt?: string;
  subPromptLang?: 'sv' | 'ja';
  instructionSv: string;
  instructionJa: string;
  options: ChoiceOption[];
  correctIndex: number;
  /** Hint shown after the first wrong attempt (Japanese markup or Swedish). */
  hint?: { text: string; lang: 'sv' | 'ja' };
  /** Shown with the result. */
  explanation?: { text: string; lang: 'sv' | 'ja' };
  /** Extra line shown with the result (e.g. the Japanese translation of a context sentence). */
  note?: { text: string; lang: 'sv' | 'ja' };
  comparisonId?: string;
};

export type TypedExercise = Base & {
  type: 'spelling' | 'inflection';
  /** Sense id whose picture is shown with the prompt. */
  image?: string;
  prompt: string;
  promptLang: 'sv' | 'ja';
  subPrompt?: string;
  subPromptLang?: 'sv' | 'ja';
  instructionSv: string;
  instructionJa: string;
  /** Sentence frame around the answer slot, e.g. ["två ", ""] */
  frame?: [string, string];
  accepted: string[];
  /** Forms of the right word that are not the requested form. */
  otherForms: string[];
  hint: string;
  explanation?: { text: string; lang: 'sv' | 'ja' };
};

/** Drag (or tap) each word to its meaning (1.0). A wrong drag is not an error (japanska appen 0.12). */
export type MatchExercise = Base & {
  type: 'match';
  instructionSv: string;
  instructionJa: string;
  /** Swedish words in display order. */
  words: { senseId: string; label: string }[];
  /** Japanese meanings in display order (shuffled). */
  meanings: { senseId: string; label: string }[];
};

export type ExerciseInstance = ChoiceExercise | TypedExercise | MatchExercise;

export function isChoice(e: ExerciseInstance): e is ChoiceExercise {
  return e.type !== 'spelling' && e.type !== 'inflection' && e.type !== 'match';
}
export function isMatch(e: ExerciseInstance): e is MatchExercise {
  return e.type === 'match';
}

export const DIMENSION_OF: Record<ExerciseType, Dimension> = {
  meaning_choice: 'meaning',
  reverse_choice: 'meaning',
  context_choice: 'meaning',
  synonym_choice: 'meaning',
  image_choice: 'meaning',
  image_pick: 'meaning',
  listen_choice: 'meaning',
  listen_sentence: 'meaning',
  match: 'meaning',
  spelling: 'spelling',
  inflection: 'inflection',
};

export type Outcome = 'first' | 'retry' | 'failed';

/** Standard result format for every exercise type. */
export type ExerciseResult = {
  senseId: string;
  dimension: Dimension;
  exerciseType: ExerciseType;
  outcome: Outcome;
  attempts: number;
  confusedWithSenseId?: string;
  /** 1.0: milliseconds from the moment the question could be answered to the (first) answer. */
  ms?: number;
  /** 1.0: the hint was opened before the right answer. */
  hinted?: boolean;
  /** 1.0: "Öva igen" – the learner wants this exercise back in the session (does not change the schedule). */
  again?: boolean;
};
