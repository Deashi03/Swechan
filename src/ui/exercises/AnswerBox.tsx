/**
 * Svarsrutan (1.0, etapp 4). Samma innehåll i samma ordning efter varje svar: bock eller kryss
 * som ritas och en kort rubrik; ordet på svenska med högtalare och den japanska betydelsen; en
 * exempelmening med översättning; vid fel vad man valde och vad det betyder; när ordet kommer
 * igen och varför; Fortsätt, och efter fel även "Öppna i ordboken". 1.3.1: rutan lägger sig över
 * skärmens nederkant (inget i mitten flyttar sig), och efter ett rätt svar är den kort: rubrik, ordet
 * och Fortsätt. Exempelmeningen visas efter fel, när den behövs. 1.21.1: rutan upprepar det man
 * skrev eller valde, direkt ovanför rätt svar. 1.21.2: mitten rullar så att svaret syns ovanför rutan (useUncover).
 */
import { spokenLemma } from '../../content/genus';
import { typedLetters } from '../../feedback/letters';
import { normalizeAnswer, normalizeJa } from '../../learning/answerCheck';
import { InflectionTable } from '../components/InflectionTable';
import { createContext, useContext, useEffect, useRef } from 'react';
import { getContent } from '../../content/repository';
import { isChoice, type ChoiceOption, type ExerciseInstance, type ExerciseResult } from '../../learning/exercises/types';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { Ja, LangText } from '../components/Ja';
import { Icon } from '../components/Icon';
import { PronunciationButton } from '../components/Pronunciation';
import { SpeakButton } from '../components/SpeakButton';
import { useUncover } from '../session/useUncover';

export type NextInfo = { text: string; why?: string } | null;

/** What the session can tell the answer box: when the word comes back, and whether "Öva igen" is offered. */
export type AnswerSession = {
  describeNext?: (r: ExerciseResult) => NextInfo; canAgain?: boolean;
  /** 1.1: the word has been forgotten again and again – offer the whole word card before the retry. */
  relearn?: boolean;
};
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

const inflOf = (senseId: string) => {
  const ref = getContent().getLex(senseId);
  return ref ? ref.sense.inflection ?? ref.entry.inflection : null;
};

const lemmaWithGender = (senseId: string) => {
  const ref = getContent().getLex(senseId);
  if (!ref) return null;
  const infl = ref.entry.inflection;
  return { lemma: ref.entry.lemma, gender: infl.kind === 'noun' ? infl.gender : null, ja: ref.sense.ja, say: spokenLemma(ref.entry) };
};

export function exampleFor(ex: ExerciseInstance): { sv: string; ja: string } | null {
  if (ex.type !== 'match' && ex.type !== 'gender_choice' && 'example' in ex && ex.example) return ex.example;
  if (ex.type === 'context_choice' && ex.explanation && ex.note) return { sv: ex.explanation.text, ja: ex.note.text };
  const ref = getContent().getSense(ex.senseId);
  const e = ref?.sense.examples[0];
  return e ? { sv: e.sv, ja: e.ja } : null;
}

/** 1.21.1: what the learner wrote, with the wrong letters marked (only in Swedish, and only when it is close to the answer). */
function Written({ text, accepted, lang }: { text: string; accepted: string[]; lang: 'sv' | 'ja' }) {
  const parts = lang === 'sv' ? typedLetters(text, accepted) : [{ text, wrong: false }];
  return <strong lang={lang} className="answer-written">{parts.map((p, i) => (p.wrong ? <mark key={i}>{p.text}</mark> : <span key={i}>{p.text}</span>))}</strong>;
}

/** 1.21.1: what the learner chose. The label is the one that stood on the option. */
function Chosen({ option }: { option: ChoiceOption }) {
  const word = option.senseId ? lemmaWithGender(option.senseId) : null;
  if (!word) return <LangText text={option.label} lang={option.lang} jaClassName="ja-gloss" />;
  return <><strong lang="sv">{option.lang === 'sv' ? option.label : word.lemma}</strong>, som betyder <Ja text={word.ja} className="ja-gloss" /></>;
}

export function AnswerBox({ ok, result, exercise, chosen = [], written = [], onContinue, onAgain, onUndo, onOverride, learned }: {
  ok: boolean; result: ExerciseResult; exercise: ExerciseInstance;
  /** The wrong options the learner chose, in order. */
  chosen?: ChoiceOption[];
  /** 1.21.1: everything the learner wrote, in order (the last one is the right answer when ok). */
  written?: string[];
  onContinue: () => void; onAgain?: () => void;
  /** 1.1: undo the answer and try again (nothing is saved before Fortsätt). */
  onUndo?: () => void;
  /** 1.1: "Jag hade rätt" – the typed answer meant the same thing. */
  onOverride?: () => void;
  /** 1.1: the answer that "Jag hade rätt" saved as accepted. */
  learned?: string | null;
}) {
  const session = useContext(AnswerContext);
  const dict = useDictionarySheet();
  const btn = useRef<HTMLButtonElement>(null);
  const box = useRef<HTMLDivElement>(null);
  useUncover(box);
  useEffect(() => { btn.current?.focus({ preventScroll: true }); }, []);
  useEnterToContinue(onContinue);
  const word = lemmaWithGender(exercise.senseId);
  const example = exampleFor(exercise);
  const next = session.describeNext?.(result) ?? null;
  const typed = !isChoice(exercise) && 'accepted' in exercise ? exercise : null;
  // The right option when the word below does not say it (a preposition, or another form of the word).
  const correct = isChoice(exercise) ? exercise.options[exercise.correctIndex] : undefined;
  const right = correct?.lang === 'sv' && word && !['', 'att ', 'en ', 'ett '].some((p) => p + word.lemma === correct.label) ? correct.label : null;
  // An answer that is letter for letter the right one is not repeated: the box already shows it.
  const lang = typed?.answerLang ?? 'sv';
  const norm = lang === 'ja' ? normalizeJa : normalizeAnswer;
  const shown = typed ? written.filter((w) => norm(w) !== norm(lang === 'ja' ? word?.ja ?? '' : typed.accepted[0] ?? '')) : [];
  // The Japanese meaning and an example are always shown; the exercise's own explanation only where it adds
  // something (the nuance of a synonym pair), so that the box stays short enough for a phone.
  const explanation = exercise.type === 'synonym_choice' && exercise.explanation ? exercise.explanation : null;
  const title = ok ? (result.outcome === 'first' ? 'Rätt!' : 'Rätt på andra försöket') : 'Rätt svar';
  return (
    <>
      <div className="answer-spacer" aria-hidden />
      <div ref={box} className={`answer-box ${ok ? 'ok' : 'fail'}`} role="status" aria-live="polite">
        <div className="answer-scroll">
        <div className="answer-title">
          <span className="answer-icon" aria-hidden><Icon name={ok ? 'check' : 'close'} size={20} /></span>
          <strong>{title}</strong> {ok ? <Ja text="{正解|せいかい}" className="small" /> : <Ja text="{正|ただ}しい{答|こた}え" className="small" />}
          {next && <span className="answer-due">{next.text}</span>}
        </div>
        {typed && shown.length > 0 && (
          <div className="answer-yours">
            <span className="muted">{ok && result.outcome === 'retry' ? 'Du skrev först' : 'Du skrev'}</span> {shown.map((w, i) => <span key={i}>{i > 0 && <span className="muted">, sedan </span>}<Written text={w} accepted={typed.accepted} lang={lang} /></span>)}
          </div>
        )}
        {typed?.frame && <div className="answer-frame" lang="sv">{typed.frame[0]}<strong>{typed.accepted[0]}</strong>{typed.frame[1]}</div>}
        {chosen.length > 0 && (
          <div className="answer-yours small">
            {chosen.map((o, i) => <div key={i}>{i === 0 ? 'Du valde' : 'Sedan valde du'} <Chosen option={o} /></div>)}
            {right && <div>Rätt svar är <strong lang="sv">{right}</strong></div>}
          </div>
        )}
        {word && (
          <div className="answer-word">
            <div className="grow" style={{ minWidth: 0 }}>
              <div className="answer-lemma" lang="sv">{word.gender && <span className="muted" style={{ fontWeight: 400 }}>{word.gender} </span>}{word.lemma}</div>
              <Ja text={word.ja} className="ja-gloss" as="div" />
            </div>
            <SpeakButton text={word.say} />
          </div>
        )}
        {exercise.type === 'inflection' && inflOf(exercise.senseId) && <InflectionTable inflection={inflOf(exercise.senseId)!} notes={false} />}
        {explanation && <div className="small"><LangText text={explanation.text} lang={explanation.lang} jaClassName="ja-word" /></div>}
        {example && !ok && (
          <div className="answer-example">
            <div className="grow" style={{ minWidth: 0 }}>
              <div lang="sv">{example.sv}</div>
              <Ja text={example.ja} className="ja-word ja-example" as="div" />
            </div>
            <SpeakButton text={example.sv} label="Lyssna på meningen" />
          </div>
        )}
        {!ok && session.relearn && (
          <div className="answer-relearn small stack-sm">
            <div>Det här ordet har glömts flera gånger. Titta igenom det igen innan omprovet. <Ja text="{何度|なんど}も{忘|わす}れた{言葉|ことば}です。もう{一度|いちど}{見直|みなお}しましょう。" as="span" /></div>
            <button type="button" className="btn secondary small" onClick={() => dict.open({ senseId: exercise.senseId })}><Icon name="book" size={16} /> Lär om ordet</button>
          </div>
        )}
        {learned && <div className="answer-note small">”<span lang="sv">{learned}</span>” är sparat som godkänt svar.</div>}
        {next?.why && <div className="answer-note small">{next.why}</div>}
        <div className="answer-actions">
          {onUndo && !learned && <button type="button" className="btn ghost small" onClick={onUndo} title="Ångra svaret och försök igen"><Icon name="undo" size={16} /> Ångra</button>}
          {!ok && onOverride && <button type="button" className="btn ghost small" onClick={onOverride}>Jag hade rätt</button>}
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
