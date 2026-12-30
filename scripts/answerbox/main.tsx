/**
 * 1.21.1: test page for the answer box (only served by the dev server, never built). `npm run e2e:answers`
 * opens it in phone sizes, answers every exercise type wrong and right, and checks that what the learner wrote
 * or chose can be read next to the right answer. `window.__answers.list` names the exercises.
 */
import { createRoot } from 'react-dom/client';
import { getContent } from '../../src/content/repository';
import { generateExercise } from '../../src/learning/exercises/generate';
import type { ExerciseInstance, ExerciseType } from '../../src/learning/exercises/types';
import { DictionarySheetProvider } from '../../src/ui/dictionary/DictionarySheet';
import { AnswerContext } from '../../src/ui/exercises/AnswerBox';
import { ExerciseView } from '../../src/ui/exercises/ExerciseView';
import { SessionFrame } from '../../src/ui/session/SessionFrame';
import '../../src/ui/styles/global.css';
import '../../src/ui/styles/session.css';

const TYPES: ExerciseType[] = ['meaning_choice', 'reverse_choice', 'context_choice', 'synonym_choice', 'image_choice', 'image_pick', 'listen_choice',
  'listen_sentence', 'match', 'gender_choice', 'spelling', 'inflection', 'dictation', 'sentence_write', 'article_choice', 'preposition_choice', 'meaning_write'];
const PER_TYPE = 3;
const WHY = 'Du skrev fel, så ordet kommer igen i morgon. Du skriver det igen i slutet av passet, tills det blir rätt.';

async function main() {
  const repo = getContent();
  await repo.ensureAll();
  const exercises: ExerciseInstance[] = [];
  for (const type of TYPES) {
    let n = 0;
    // Spread over the course, so that nouns, verbs and adjectives of different length are covered.
    for (let m = 0; m < repo.modules.length && n < PER_TYPE; m += 37) {
      const pool = repo.modules[m]!.words.map((w) => w.senseId);
      for (const id of pool) {
        const ex = generateExercise(type, id, { repo, poolSenseIds: pool, partners: pool.filter((x) => x !== id), canListen: true, seed: 7 + m });
        if (ex && ex.type === type) { exercises.push(ex); n++; break; }
      }
    }
  }
  const root = createRoot(document.getElementById('root')!);
  // `shown` lets the script wait for the new exercise instead of answering the one that is about to go away.
  let shown = 0;
  const draw = (i: number, n: number) => root.render(
    <DictionarySheetProvider>
      <AnswerContext.Provider value={{ describeNext: (r) => ({ text: 'Kommer igen i morgon', ...(r.outcome === 'failed' ? { why: WHY } : {}) }) }}>
        <SessionFrame key={n} onExit={() => {}} progress={0.3} stepKey={i}>
          <div data-shown={n}><ExerciseView exercise={exercises[i]!} onDone={() => {}} /></div>
        </SessionFrame>
      </AnswerContext.Provider>
    </DictionarySheetProvider>,
  );
  const show = (i: number) => { draw(i, ++shown); return shown; };
  Object.assign(window, { __answers: { list: exercises, show } });
}
void main();
