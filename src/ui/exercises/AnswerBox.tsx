/**
 * Svarsrutan (1.0, etapp 4). Samma innehåll i samma ordning efter varje svar: bock eller kryss
 * som ritas och en kort rubrik; ordet på svenska med högtalare och den japanska betydelsen; en
 * exempelmening med översättning; vid fel vad man valde och vad det betyder; när ordet kommer
 * igen och varför; Fortsätt, och efter fel även "Öppna i ordboken". Rutan ligger i ramens fot och
 * trycker ihop mitten i stället för att lägga sig ovanpå svaren.
 */
import { createContext, useContext, useEffect, useRef } from 'react';
import { getContent } from '../../content/repository';
import type { ChoiceOption, ExerciseInstance, ExerciseResult } from '../../learning/exercises/types';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { Ja, LangText } from '../components/Ja';
import { Icon } from '../components/Icon';
import { PronunciationButton } from '../components/Pronunciation';
import { SpeakButton } from '../components/SpeakButton';

export type NextInfo = { text: string; why?: string } | null;

/** What the session can tell the answer box: when the word comes back, and whether "Öva igen" is offered. */
export type AnswerSession = { describeNext?: (r: ExerciseResult) => NextInfo; canAgain?: boolean };
export const AnswerContext = createContext<AnswerSession>({});

/** Enter continues after an answer (keys inside dialogs and on focused buttons are left alone). */
export function useEnterToContinue(onContinue: () => void) {
  const cb = useRef(onContinue);
  cb.current = onContinue;
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== 'Enter' || e.repeat || e.defaultPrevented) return;
      if (e.target instanceof HTMLButtonElement || e.target instanceof HTMLTextAreaElement) return;
      if (document.querySelector('[role="dialog"][aria-modal="true"]')) return;
      e.preventDefault();
      cb.current();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, []);
}

const lemmaWithGender = (senseId: string) => {
  const ref = getContent().getLex(senseId);
  if (!ref) return null;
  const infl = ref.entry.inflection;
  return { lemma: ref.entry.lemma, gender: infl.kind === 'noun' ? infl.gender : null, ja: ref.sense.ja };
};

export function exampleFor(ex: ExerciseInstance): { sv: string; ja: string } | null {
  if (ex.type !== 'match' && 'example' in ex && ex.example) return ex.example;
  if (ex.type === 'context_choice' && ex.explanation && ex.note) return { sv: ex.explanation.text, ja: ex.note.text };
  const ref = getContent().getSense(ex.senseId);
  const e = ref?.sense.examples[0];
  return e ? { sv: e.sv, ja: e.ja } : null;
}

export function AnswerBox({ ok, result, exercise, chosen, onContinue, onAgain }: {
  ok: boolean; result: ExerciseResult; exercise: ExerciseInstance; chosen?: ChoiceOption;
  onContinue: () => void; onAgain?: () => void;
}) {
  const session = useContext(AnswerContext);
  const dict = useDictionarySheet();
  const btn = useRef<HTMLButtonElement>(null);
  useEffect(() => { btn.current?.focus({ preventScroll: true }); }, []);
  useEnterToContinue(onContinue);
  const word = lemmaWithGender(exercise.senseId);
  const example = exampleFor(exercise);
  const next = session.describeNext?.(result) ?? null;
  const confused = chosen?.senseId ? lemmaWithGender(chosen.senseId) : null;
  const typed = exercise.type === 'spelling' || exercise.type === 'inflection' ? exercise : null;
  // The Japanese meaning and an example are always shown; the exercise's own explanation only where it adds
  // something (the nuance of a synonym pair), so that the box stays short enough for a phone.
  const explanation = exercise.type === 'synonym_choice' && exercise.explanation ? exercise.explanation : null;
  const title = ok ? (result.outcome === 'first' ? 'Rätt!' : 'Rätt på andra försöket') : 'Rätt svar';
  return (
    <>
      <div className="answer-spacer" aria-hidden />
      <div className={`answer-box ${ok ? 'ok' : 'fail'}`} role="status" aria-live="polite">
        <div className="answer-scroll">
        <div className="answer-title">
          <span className="answer-icon" aria-hidden><Icon name={ok ? 'check' : 'close'} size={20} /></span>
          <strong>{title}</strong> {ok ? <Ja text="{正解|せいかい}" className="small" /> : <Ja text="{正|ただ}しい{答|こた}え" className="small" />}
          {next && <span className="answer-due">{next.text}</span>}
        </div>
        {word && (
          <div className="answer-word">
            <div className="grow" style={{ minWidth: 0 }}>
              <div className="answer-lemma" lang="sv">{word.gender && <span className="muted" style={{ fontWeight: 400 }}>{word.gender} </span>}{word.lemma}</div>
              <Ja text={word.ja} className="ja-gloss" as="div" />
            </div>
            <SpeakButton text={word.lemma} />
          </div>
        )}
        {typed?.frame && <div className="small" lang="sv">{typed.frame[0]}<strong>{typed.accepted[0]}</strong>{typed.frame[1]}</div>}
        {!ok && confused && <div className="answer-confusion small">Du valde <strong lang="sv">{confused.lemma}</strong>, som betyder <Ja text={confused.ja} className="ja-gloss" />.</div>}
        {explanation && <div className="small"><LangText text={explanation.text} lang={explanation.lang} jaClassName="ja-word" /></div>}
        {example && (
          <div className="answer-example">
            <div className="grow" style={{ minWidth: 0 }}>
              <div lang="sv">{example.sv}</div>
              <Ja text={example.ja} className="ja-word ja-example" as="div" />
            </div>
            <SpeakButton text={example.sv} label="Lyssna på meningen" />
          </div>
        )}
        {next?.why && <div className="answer-note small">{next.why}</div>}
        <div className="answer-actions">
          {word && <PronunciationButton word={word.lemma} />}
          {!ok && <button type="button" className="btn ghost small" onClick={() => dict.open({ senseId: exercise.senseId })}>Öppna i ordboken</button>}
          {ok && session.canAgain && onAgain && <button type="button" className="btn ghost small" onClick={onAgain} title="Övningen kommer igen senare i passet. Schemat ändras inte.">Öva igen</button>}
        </div>
        </div>
        <button ref={btn} type="button" className={`btn block ${ok ? 'success' : 'danger'}`} onClick={onContinue}>Fortsätt</button>
      </div>
    </>
  );
}
