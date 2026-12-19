/**
 * 1.20.6 (product owner, 19 December): "When you practise with pictures there must always be a translation.
 * The pictures are support, not enough on their own." Every exercise in the app that shows a picture also shows
 * the Japanese: the prompt picture comes with a Japanese prompt or sub-prompt, and picture options each carry their
 * Japanese word.
 */
import { getContent } from './content/repository';
import { imageFor } from './content/images';
import { generateExercise } from './learning/exercises/generate';
import type { ExerciseType } from './learning/exercises/types';

const repo = getContent();
const TYPES: ExerciseType[] = ['meaning_choice', 'reverse_choice', 'context_choice', 'synonym_choice', 'image_choice', 'image_pick',
  'listen_choice', 'listen_sentence', 'match', 'gender_choice', 'spelling', 'inflection', 'dictation', 'sentence_write',
  'article_choice', 'preposition_choice', 'meaning_write'];
const MODULES = ['m.trojor-skjortor-och-blusar', 'm.sportiga-vardagsklader', 'm.att-beskriva-en-outfit'];

describe('1.20.6: no exercise is a picture alone', () => {
  it('every exercise with a picture shows the Japanese too', () => {
    const pool = MODULES.flatMap((m) => repo.getModule(m)!.words.map((w) => w.senseId));
    let pictures = 0;
    for (const id of pool) {
      if (!imageFor(id)) continue;
      for (const type of TYPES) {
        for (const canListen of [false, true]) {
          const ex = generateExercise(type, id, { repo, poolSenseIds: pool, seed: 7, canListen }) as unknown as Record<string, unknown> | null;
          if (!ex) continue;
          const where = `${type} ${id}`;
          if (ex.image) {
            pictures++;
            expect(ex.promptLang === 'ja' || ex.subPromptLang === 'ja', where).toBe(true);
          }
          const options = (ex.options ?? []) as { image?: string; ja?: string }[];
          if (options.some((o) => o.image)) {
            pictures++;
            for (const o of options) expect(o.ja, where).toBeTruthy();
          }
          // Any other place a picture could hide (pairs, items) must be covered by a rule above first.
          const rest = JSON.stringify({ ...ex, image: undefined, options: undefined });
          expect(rest.includes('"image"'), where).toBe(false);
        }
      }
    }
    expect(pictures).toBeGreaterThan(20);
  });
});
