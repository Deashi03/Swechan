/**
 * En eller ett (1.1, produktägarens beslut 10 december). Fyra substantiv, och för varje ord väljer man
 * "en" eller "ett". Svaret visas direkt på raden: rätt blir grönt, fel skakar och visar rätt genus.
 * När alla fyra är besvarade kommer en kort svarsruta. Övningen är träning: den räknas inte som bevis
 * för ordets första betyg, men kommer tillbaka senare i passet om något ord blev fel.
 */
import { useRef, useState } from 'react';
import { emit } from '../../feedback/events';
import { fx } from '../../feedback/fx';
import { getSpeech } from '../../audio/speech';
import type { ExerciseResult, GenderExercise } from '../../learning/exercises/types';
import { useSettings } from '../app/hooks';
import { Ja } from '../components/Ja';
import { FrameFoot } from '../session/SessionFrame';
import { useUncover } from '../session/useUncover';
import { useEnterToContinue } from './AnswerBox';
import { Instruction } from './ExerciseView';
import { DevAnswerButtons } from './DevAnswerButtons';
import { Icon } from '../components/Icon';

export function GenderView({ ex, onDone }: { ex: GenderExercise; onDone: (r: ExerciseResult) => void }) {
  const [picked, setPicked] = useState<Record<string, 'en' | 'ett'>>({});
  const s = useSettings();
  const doneRef = useRef(false);
  const answered = Object.keys(picked).length;
  const finished = answered === ex.words.length;
  const wrong = ex.words.filter((w) => picked[w.senseId] && picked[w.senseId] !== w.gender);

  const choose = (w: GenderExercise['words'][number], g: 'en' | 'ett') => {
    if (picked[w.senseId]) return;
    setPicked((p) => ({ ...p, [w.senseId]: g }));
    if (g === w.gender) { fx.pop(answered + 1); emit({ type: 'answer_correct', senseId: w.senseId, firstTry: true }); }
    else emit({ type: 'answer_incorrect', senseId: w.senseId });
    getSpeech().speak(`${w.gender} ${w.label}`, { rate: s.ttsRate });
  };

  // 1.4.3: developer shortcuts. "Test: rätt" answers every remaining word right, "Test: fel" the first one wrong and the rest right.
  const devAnswer = (firstWrong: boolean) => {
    let n = answered;
    const next = { ...picked };
    ex.words.filter((w) => !picked[w.senseId]).forEach((w, i) => {
      const g = firstWrong && i === 0 ? (w.gender === 'en' ? 'ett' : 'en') : w.gender;
      next[w.senseId] = g;
      if (g === w.gender) { fx.pop(++n); emit({ type: 'answer_correct', senseId: w.senseId, firstTry: true }); }
      else { n++; emit({ type: 'answer_incorrect', senseId: w.senseId }); }
    });
    setPicked(next);
  };

  const finish = () => {
    if (doneRef.current) return;
    doneRef.current = true;
    onDone({ senseId: ex.senseId, dimension: ex.dimension, exerciseType: 'gender_choice', outcome: wrong.length ? 'failed' : 'first', attempts: 1 });
  };

  return (
    <div className="exercise">
      <Instruction sv={ex.instructionSv} ja={ex.instructionJa} />
      <DevAnswerButtons off={finished} onRight={() => devAnswer(false)} onWrong={() => devAnswer(true)} />
      <div className="gender-list" role="group" aria-label="Substantiv">
        {ex.words.map((w, i) => {
          const p = picked[w.senseId];
          const state = !p ? '' : p === w.gender ? ' ok' : ' bad';
          return (
            <div key={w.senseId} className={`gender-row${state}`} style={{ '--i': i } as React.CSSProperties}>
              <div className="grow" style={{ minWidth: 0 }}>
                <div className="gender-word" lang="sv">{p && <span className="gender-art">{w.gender} </span>}{w.label}</div>
                <Ja text={w.ja} className="ja-gloss small" as="div" />
              </div>
              {(['en', 'ett'] as const).map((g) => (
                <button
                  key={g}
                  type="button"
                  className={`gender-btn${p === g ? (g === w.gender ? ' correct' : ' wrong') : p && g === w.gender ? ' correct' : ''}`}
                  disabled={!!p}
                  onClick={() => choose(w, g)}
                  aria-label={`${g} ${w.label}`}
                >{g}</button>
              ))}
            </div>
          );
        })}
      </div>
      <FrameFoot>
        {finished && <GenderDone wrong={wrong} total={ex.words.length} onContinue={finish} />}
      </FrameFoot>
    </div>
  );
}

function GenderDone({ wrong, total, onContinue }: { wrong: GenderExercise['words']; total: number; onContinue: () => void }) {
  useEnterToContinue(onContinue);
  const box = useRef<HTMLDivElement>(null);
  useUncover(box);
  const ok = wrong.length === 0;
  return (
    <>
      <div className="answer-spacer" aria-hidden />
      <div ref={box} className={`answer-box ${ok ? 'ok' : 'fail'}`} role="status" aria-live="polite">
        <div className="answer-title">
          <span className="answer-icon" aria-hidden><Icon name={ok ? 'check' : 'close'} size={16} /></span>
          <strong>{ok ? 'Alla rätt!' : `${total - wrong.length} av ${total} rätt`}</strong>
        </div>
        {!ok && <div className="small" lang="sv">Det heter {wrong.map((w, i) => <span key={w.senseId}>{i > 0 && ', '}<strong>{w.gender} {w.label}</strong> (du valde <em>{w.gender === 'en' ? 'ett' : 'en'}</em>)</span>)}. Övningen kommer igen senare i passet.</div>}
        <button type="button" className={`btn block ${ok ? 'success' : 'danger'}`} onClick={onContinue} autoFocus>Fortsätt</button>
      </div>
    </>
  );
}
