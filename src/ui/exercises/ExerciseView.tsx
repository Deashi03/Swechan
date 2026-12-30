/**
 * Exercise presentation + answer handling (UI System).
 *
 * 1.0 (rapporten från japanska appen, etapp 3–4 och 9): the question stands large and free in the
 * middle of the session frame, the options glide in one at a time and the digit keys choose them.
 * Everything that happens after an answer lands in the frame's foot (<FrameFoot>):
 *  - Swechan keeps its two attempts: after the first wrong answer the chosen option shakes and the
 *    hint is shown in the foot, where the eye already is (the answer is NOT revealed);
 *  - after a right answer or the second wrong one the answer box rises from the foot: the word with
 *    a speaker button, its Japanese meaning, an example sentence with translation, what the learner
 *    chose if it was wrong, when the word comes back, and Fortsätt (+ "Öppna i ordboken" after an error).
 * Ledtråd and "Jag vet inte" sit in a pull-out menu at the right edge in choice questions and next to
 * Kontrollera in typed ones (the product owner's decision 10 December). The result also carries the
 * response time and whether the hint was used (etapp 9: rating from response time and hint).
 */
import { letterMarks } from '../../feedback/letters';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { learnConfig } from '../../config/appConfig';
import { emit } from '../../feedback/events';
import { getTally, restoreTally, type Tally } from '../../feedback/sessionFx';
import { acceptedKey, addAcceptedAnswer, getAcceptedAnswers } from '../../learning/acceptedAnswers';
import { getSpeech } from '../../audio/speech';
import { checkJapaneseAnswer, checkTypedAnswer, type NearMiss } from '../../learning/answerCheck';
import { posJa, posSv } from '../../learning/exercises/generate';
import { isChoice, isGender, isMatch, type ChoiceExercise, type ExerciseInstance, type ExerciseResult, type TypedExercise } from '../../learning/exercises/types';
import { useSettings } from '../app/hooks';
import { Ja, LangText } from '../components/Ja';
import { stripFurigana } from '../../content/furigana';
import { fitWord } from '../components/fitWord';
import { Icon } from '../components/Icon';
import { useSlowPress } from '../components/SpeakButton';
import { WordImage } from '../components/WordImage';
import { EdgeDrawer, type DrawerItem } from '../session/EdgeDrawer';
import { FrameFoot } from '../session/SessionFrame';
import { AnswerBox } from './AnswerBox';
import { DevAnswerButtons } from './DevAnswerButtons';
import { GenderView } from './GenderView';
import { MatchView } from './MatchView';
import { pictureMode } from './pictureMode';

type Props = { exercise: ExerciseInstance; onDone: (r: ExerciseResult) => void };
type ViewProps<E> = { ex: E; onDone: (r: ExerciseResult) => void; onUndo: () => void };

/**
 * Ångra (1.1, japanska appen): an answer is only saved when Fortsätt is pressed, so undoing it shows the
 * same question again from the start and puts the combo back. Nothing in the schedule has changed yet.
 */
/** 1.18.11: the words that may stand in front of a written answer. */
const TYPED_PREFIXES = ['att', 'en', 'ett'];

export function ExerciseView({ exercise, onDone }: Props) {
  const [round, setRound] = useState(0);
  const tallyAtStart = useRef(getTally());
  const onUndo = () => { restoreTally(tallyAtStart.current); setRound((r) => r + 1); };
  if (isMatch(exercise)) return <MatchView ex={exercise} onDone={onDone} />;
  if (isGender(exercise)) return <GenderView ex={exercise} onDone={onDone} />;
  return isChoice(exercise) ? <ChoiceView key={round} ex={exercise} onDone={onDone} onUndo={onUndo} /> : <TypedView key={round} ex={exercise} onDone={onDone} onUndo={onUndo} tallyAtStart={tallyAtStart.current} />;
}

/** 1.4.1: the word class of the answer word under the question, e.g. "verb · 動詞" (produktägarens önskemål). */
export function WordClass({ pos }: { pos?: string }) {
  const s = useSettings();
  if (!pos) return null;
  return (
    <div className="ex-wordclass xsmall muted" aria-label={`Ordklass: ${posSv(pos)}`}>
      <span lang="sv">{posSv(pos)}</span>
      {s.jaInstruction && posJa(pos) && <> · <Ja text={posJa(pos)} /></>}
    </div>
  );
}

export function Instruction({ sv, ja }: { sv: string; ja: string }) {
  const s = useSettings();
  return (
    <div className="ex-instruction">
      <h2 className="ex-instruction-sv">{sv}</h2>
      {s.jaInstruction && <Ja text={ja} className="ex-instruction-ja" as="div" />}
    </div>
  );
}

/** 1.20.4: the pause between the end of the reading and the options of a listening question (was a full second). */
export const LISTEN_PAUSE_MS = 350;

/** Wall-clock time; injectable through vi.useFakeTimers (Date.now). */
const clock = () => Date.now();

/** Is a dialog (dictionary, pronunciation, menu) open on top of the exercise? Keys then belong to it. */
export const dialogOpen = () => !!document.querySelector('[role="dialog"][aria-modal="true"]');

function RetryNote({ children, ref }: { children: React.ReactNode; ref?: React.Ref<HTMLDivElement> }) {
  return <div ref={ref} className="retry-note stack-sm" aria-live="polite">{children}</div>;
}

function ListenPrompt({ text, onReady }: { text: string; onReady: () => void }) {
  const s = useSettings();
  const [playing, setPlaying] = useState(false);
  const ready = useRef(false);
  const play = (rate = s.ttsRate) => {
    setPlaying(true);
    getSpeech().speak(text, {
      rate,
      onEnd: () => {
        setPlaying(false);
        // The options appear a moment after the reading, so that the learner listens first (japanska appen).
        if (!ready.current) setTimeout(() => { ready.current = true; onReady(); }, LISTEN_PAUSE_MS);
      },
    });
  };
  // Started in the same task as the tap that showed the question (iPhone only speaks in response to a tap).
  useLayoutEffect(() => { play(); return () => getSpeech().stop(); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  const slow = useSlowPress(play, s.ttsRate);
  return (
    <button type="button" className={`listen-btn${playing ? ' playing' : ''}`} {...slow} aria-label="Lyssna igen (håll inne för långsamt)">
      <Icon name="speaker" size={40} />
      <span>{playing ? 'Lyssna …' : 'Lyssna igen'}</span>
    </button>
  );
}

function ChoiceView({ ex, onDone, onUndo }: ViewProps<ChoiceExercise>) {
  const [wrong, setWrong] = useState<number[]>([]);
  const [state, setState] = useState<'answering' | 'correct' | 'revealed'>('answering');
  const [showHint, setShowHint] = useState(false);
  const [optionsReady, setOptionsReady] = useState(!ex.listen);
  const shownAt = useRef(clock());
  const firstMs = useRef<number | undefined>(undefined);
  const optRefs = useRef<(HTMLButtonElement | null)[]>([]);
  const doneRef = useRef(false);

  useEffect(() => { if (optionsReady) shownAt.current = clock(); }, [optionsReady]);

  const result = (): ExerciseResult => ({
    senseId: ex.senseId, dimension: ex.dimension, exerciseType: ex.type,
    outcome: state === 'revealed' ? 'failed' : wrong.length === 0 ? 'first' : 'retry',
    attempts: Math.max(1, wrong.length + (state === 'correct' ? 1 : 0)),
    ...(wrong.length ? { confusedWithSenseId: ex.options[wrong[0]!]!.senseId ?? undefined } : {}),
    ...(firstMs.current !== undefined ? { ms: firstMs.current } : {}),
    ...(showHint ? { hinted: true } : {}),
  });

  const finish = (again = false) => {
    if (doneRef.current) return;
    doneRef.current = true;
    onDone({ ...result(), ...(again ? { again: true } : {}) });
  };

  const choose = (i: number) => {
    if (state !== 'answering' || wrong.includes(i) || !optionsReady) return;
    firstMs.current ??= clock() - shownAt.current;
    if (i === ex.correctIndex) {
      setState('correct');
      emit({ type: 'answer_correct', senseId: ex.senseId, firstTry: wrong.length === 0 });
      return;
    }
    const next = [...wrong, i];
    setWrong(next);
    emit({ type: 'answer_incorrect', senseId: ex.senseId });
    if (next.length >= learnConfig.maxAttempts) setState('revealed');
  };

  const giveUp = () => {
    if (state !== 'answering') return;
    firstMs.current ??= clock() - shownAt.current;
    setState('revealed');
    emit({ type: 'answer_incorrect', senseId: ex.senseId });
  };

  // Digit keys choose an option (1–4), as in the Japanese app.
  useEffect(() => {
    if (state !== 'answering') return;
    const onKey = (e: KeyboardEvent) => {
      if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || dialogOpen()) return;
      const n = Number(e.key);
      if (Number.isInteger(n) && n >= 1 && n <= ex.options.length) { e.preventDefault(); choose(n - 1); }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  // 1.3.1: the answer box lies over the foot of the screen, so the picture and the question stay where they were.
  // 1.21.2: only when it would cover what was chosen does the middle scroll (session/useUncover.ts).

  const pictures = ex.options.some((o) => o.image);
  const wordCard = ex.promptLang === 'sv' && (ex.type === 'meaning_choice');
  const drawer: DrawerItem[] = state === 'answering' && wrong.length === 0 && optionsReady ? [
    ...(ex.hint && !showHint ? [{ key: 'hint', title: 'Ledtråd', note: 'Visar en ledtråd. Svaret räknas som lite svårare.', icon: 'search' as const, onSelect: () => setShowHint(true) }] : []),
    { key: 'idk', title: 'Jag vet inte', note: 'Visar rätt svar. Ordet kommer igen.', icon: 'close' as const, tone: 'bad' as const, onSelect: giveUp },
  ] : [];

  return (
    <div className="exercise">
      <Instruction sv={ex.instructionSv} ja={ex.instructionJa} />
      <DevAnswerButtons off={state !== 'answering' || !optionsReady} onRight={() => choose(ex.correctIndex)} onWrong={() => choose(ex.options.findIndex((_, i) => i !== ex.correctIndex && !wrong.includes(i)))} />
      <div className="ex-prompt">
        {ex.listen && <ListenPrompt text={ex.listen} onReady={() => setOptionsReady(true)} />}
        {ex.image && <div className="picture-prompt"><WordImage senseId={ex.image} size={180} mode={pictureMode(ex.type)} /></div>}
        {ex.prompt && (ex.promptLang === 'ja'
          ? <LangText text={ex.prompt} lang="ja" className="prompt-ja" />
          : <div className="fit-box"><LangText text={ex.prompt} lang="sv" className={wordCard || ex.type === 'image_pick' || ex.type === 'article_choice' ? 'prompt-word fit-word' : 'prompt-sentence'} {...fitWord(ex.prompt)} /></div>)}
        <WordClass pos={ex.pos} />
        {ex.subPrompt && (
          <div className="ex-subprompt">
            <LangText text={ex.subPrompt} lang={ex.subPromptLang ?? 'sv'} jaClassName="ja-word" />
          </div>
        )}
      </div>
      {/* 1.18.3 (system 8): while the question is read aloud, the options are laid out but invisible, so the
          question does not move when they appear – they fade in where they already stand. */}
      {(
        <div className={`options ${pictures ? 'image-grid' : ''}${optionsReady ? '' : ' options-hidden'}`} role="group" aria-label="Svarsalternativ" aria-hidden={!optionsReady || undefined} inert={!optionsReady}>
          {ex.options.map((o, i) => {
            const cls = (state !== 'answering' && i === ex.correctIndex) ? 'correct' : wrong.includes(i) ? 'wrong' : state !== 'answering' ? 'dim' : '';
            const answered = state !== 'answering' || wrong.includes(i);
            // 1.18 (del 2, A4): the check is drawn in the right option.
            const key = <span className="opt-key" aria-hidden>{cls === 'correct' ? <svg className="draw-check" viewBox="0 0 24 24" width={14} height={14}><path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} /></svg> : i + 1}</span>;
            return o.image ? (
              <button key={i} ref={(el) => { optRefs.current[i] = el; }} className={`option image-option ${cls}`} style={{ '--i': i } as React.CSSProperties} onClick={() => choose(i)} disabled={answered} aria-label={answered ? o.label : `Bild ${i + 1}${o.ja ? `: ${stripFurigana(o.ja)}` : ''}`}>
                <WordImage senseId={o.image} size={140} label={answered ? o.label : `Bild ${i + 1}`} />
                {o.ja && <LangText text={o.ja} lang="ja" jaClassName="ja-gloss opt-ja" />}
                {answered && <span className="opt-label" lang="sv">{o.label}</span>}
                {key}
              </button>
            ) : (
              <button key={i} ref={(el) => { optRefs.current[i] = el; }} className={`option ${cls}`} style={{ '--i': i } as React.CSSProperties} onClick={() => choose(i)} disabled={answered}>
                {key}
                <LangText text={o.label} lang={o.lang} jaClassName="ja-gloss" />
              </button>
            );
          })}
        </div>
      )}
      <FrameFoot>
        {state === 'answering' && wrong.length > 0 && (
          <RetryNote>
            <div><strong>Inte riktigt – försök igen!</strong> <Ja text="もう{一度|いちど}！" className="small" /></div>
            {ex.hint && <div className="small"><LangText text={ex.hint.text} lang={ex.hint.lang} jaClassName="ja-word" /></div>}
          </RetryNote>
        )}
        {state === 'answering' && wrong.length === 0 && showHint && ex.hint && (
          <RetryNote>
            <div className="xsmall muted" style={{ fontWeight: 800 }}>Ledtråd</div>
            <div className="small"><LangText text={ex.hint.text} lang={ex.hint.lang} jaClassName="ja-word" /></div>
          </RetryNote>
        )}
        {state !== 'answering' && (
          <AnswerBox
            ok={state === 'correct'}
            result={result()}
            exercise={ex}
            chosen={wrong.map((i) => ex.options[i]!)}
            onContinue={() => finish(false)}
            onAgain={() => finish(true)}
            onUndo={onUndo}
          />
        )}
      </FrameFoot>
      <EdgeDrawer items={drawer} label="Ledtråd och fler val" />
    </div>
  );
}

const NEAR_MISS_MSG: Record<Exclude<NearMiss, null>, { sv: string; ja: string }> = {
  diacritics: { sv: 'Nästan! Titta noga på å, ä och ö.', ja: 'おしい！å・ä・ö に{注意|ちゅうい}しましょう。' },
  'other-form': { sv: 'Rätt ord – men inte rätt form i den här meningen.', ja: '{単語|たんご}は{正|ただ}しいですが、この{文|ぶん}では{形|かたち}が{違|ちが}います。' },
  typo: { sv: 'Nästan! Kontrollera stavningen.', ja: 'おしい！つづりを{確認|かくにん}しましょう。' },
};

let formSeq = 0;

function TypedView({ ex, onDone, onUndo, tallyAtStart }: ViewProps<TypedExercise> & { tallyAtStart: Tally }) {
  const [value, setValue] = useState('');
  const [attempts, setAttempts] = useState(0);
  const [state, setState] = useState<'answering' | 'correct' | 'revealed'>('answering');
  const [near, setNear] = useState<NearMiss>(null);
  const [wrongOnce, setWrongOnce] = useState(false);
  const [showHint, setShowHint] = useState(false);
  /** "Jag hade rätt" (1.1): the answer the learner stands by, saved as accepted for this word and form. */
  const [learned, setLearned] = useState<string | null>(null);
  /** The submitted wrong answers, in order; "Jag hade rätt" turns the last one into a right answer. */
  const wrongAnswers = useRef<string[]>([]);
  /** 1.21.1: everything written in this question, for the answer box (which often covers the text field). */
  const written = () => {
    const all = [...wrongAnswers.current];
    const last = value.trim();
    if (last && last !== all[all.length - 1]) all.push(last);
    return all;
  };
  const input = useRef<HTMLInputElement>(null);
  const key = acceptedKey(ex.type, ex.senseId, ex.accepted[0] ?? '');
  const doneRef = useRef(false);
  const [formId] = useState(() => `typed-${++formSeq}`);

  useEffect(() => { input.current?.focus({ preventScroll: true }); }, []);

  const result = (): ExerciseResult => ({
    senseId: ex.senseId, dimension: ex.dimension, exerciseType: ex.type,
    outcome: state === 'revealed' ? 'failed' : wrongOnce ? 'retry' : 'first',
    attempts: Math.max(1, attempts),
    // Typing speed on a phone says nothing about how well the word is known (japanska appen 0.3): no time is recorded.
    ...(showHint ? { hinted: true } : {}),
  });

  const finish = (again = false) => {
    if (doneRef.current) return;
    doneRef.current = true;
    onDone({ ...result(), ...(again ? { again: true } : {}) });
  };

  // 1.21.1: on a small phone, or with the keyboard up, the message under the field ended up below the edge. The middle
  // scrolls just enough to show it, but never so far that the field with the answer leaves the screen.
  const note = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    const body = note.current?.closest<HTMLElement>('.frame-body');
    if (!attempts && !near) return;
    if (!body || !note.current || !input.current) return;
    const b = body.getBoundingClientRect();
    const below = note.current.getBoundingClientRect().bottom + 8 - b.bottom;
    const room = input.current.getBoundingClientRect().top - 8 - b.top;
    if (below > 0) body.scrollTop += Math.max(0, Math.min(below, room));
  }, [attempts, near]);

  const end = (s: 'correct' | 'revealed') => { input.current?.blur(); setState(s); };

  const submit = (answer = value) => {
    if (state !== 'answering' || !answer.trim()) return;
    if (answer !== value) setValue(answer);
    // 1.18.11 (produktägaren: en eller ett ska inte bestraffas): att, en or ett in front is never an error, in every
    // written exercise (until now only in Stava).
    const r = ex.answerLang === 'ja'
      ? checkJapaneseAnswer(answer, [...ex.accepted, ...getAcceptedAnswers(key)])
      : checkTypedAnswer(answer, [...ex.accepted, ...getAcceptedAnswers(key)], ex.otherForms, ex.optionalPrefixes ?? TYPED_PREFIXES);
    if (r.correct) { setAttempts((a) => a + 1); end('correct'); emit({ type: 'answer_correct', senseId: ex.senseId, firstTry: !wrongOnce }); return; }
    setNear(r.nearMiss);
    wrongAnswers.current.push(answer.trim());
    setWrongOnce(true);
    emit({ type: 'answer_incorrect', senseId: ex.senseId, ...(ex.answerLang === 'ja' ? {} : { letters: letterMarks(answer, ex.accepted) }) });
    const used = r.nearMiss === 'other-form' ? attempts : attempts + 1; // right word, wrong form: free retry
    setAttempts(used);
    if (used >= learnConfig.maxAttempts) end('revealed');
    else input.current?.select();
  };

  /** "Jag hade rätt": the last wrong answer meant the same thing. It counts as right (on the first try if it
   * was the first answer) and is accepted directly next time. Only offered after a typed answer. */
  const overrideCorrect = () => {
    const answer = wrongAnswers.current[wrongAnswers.current.length - 1];
    if (!answer) return;
    const first = wrongAnswers.current.length === 1;
    restoreTally(tallyAtStart);
    void addAcceptedAnswer(key, answer);
    setLearned(answer);
    setValue(answer);
    setWrongOnce(!first);
    setAttempts(wrongAnswers.current.length);
    setNear(null);
    end('correct');
    emit({ type: 'answer_correct', senseId: ex.senseId, firstTry: first });
  };

  const giveUp = () => { setAttempts((a) => Math.max(1, a)); end('revealed'); emit({ type: 'answer_incorrect', senseId: ex.senseId }); };

  const insert = (ch: string) => {
    const el = input.current;
    if (!el) return setValue((v) => v + ch);
    const s = el.selectionStart ?? value.length;
    const e = el.selectionEnd ?? value.length;
    setValue(value.slice(0, s) + ch + value.slice(e));
    requestAnimationFrame(() => { el.focus(); el.setSelectionRange(s + 1, s + 1); });
  };

  const cls = state === 'correct' ? 'correct' : state === 'revealed' ? 'wrong' : '';
  return (
    <div className="exercise">
      <Instruction sv={ex.instructionSv} ja={ex.instructionJa} />
      <DevAnswerButtons off={state !== 'answering'} onRight={() => submit(ex.accepted[0]!)} onWrong={() => submit('qqqqq')} />
      <div className="ex-prompt">
        {ex.listen && <ListenPrompt text={ex.listen} onReady={() => undefined} />}
        {ex.image && <div className="picture-prompt"><WordImage senseId={ex.image} size={150} /></div>}
        {ex.prompt && (ex.promptLang === 'ja'
          ? <LangText text={ex.prompt} lang="ja" className={ex.type === 'sentence_write' ? 'prompt-ja ja-sentence' : 'prompt-ja'} />
          : <div className="fit-box"><LangText text={ex.prompt} lang="sv" className="prompt-word fit-word" {...fitWord(ex.prompt)} /></div>)}
        <WordClass pos={ex.pos} />
        {ex.subPrompt && <div className="ex-subprompt small"><LangText text={ex.subPrompt} lang={ex.subPromptLang ?? 'sv'} jaClassName="ja-word" /></div>}
      </div>
      <form id={formId} className="stack-sm" onSubmit={(e) => { e.preventDefault(); if (state === 'answering') submit(); }}>
        <div className="row" style={{ flexWrap: 'wrap' }}>
          {ex.frame?.[0] && <span style={{ fontSize: 'var(--fs-lg)' }}>{ex.frame[0]}</span>}
          <input
            ref={input}
            className={`input ${cls}`}
            style={{ flex: '1 1 140px', minWidth: 120 }}
            value={value}
            onChange={(e) => setValue(e.target.value)}
            readOnly={state !== 'answering'}
            lang={ex.answerLang ?? 'sv'}
            autoCapitalize="off"
            autoCorrect="off"
            autoComplete="off"
            spellCheck={false}
            enterKeyHint="done"
            aria-label="Ditt svar"
          />
          {ex.frame?.[1] && <span style={{ fontSize: 'var(--fs-lg)' }}>{ex.frame[1]}</span>}
        </div>
        {state === 'answering' && ex.answerLang !== 'ja' && (
          <div className="keys" aria-label="Svenska bokstäver">
            {/* Buttons must not take the focus from the text field (the iPhone keyboard would close). */}
            {['å', 'ä', 'ö'].map((ch) => <button type="button" key={ch} className="key" onPointerDown={(e) => e.preventDefault()} onClick={() => insert(ch)} aria-label={`Skriv ${ch}`}>{ch}</button>)}
          </div>
        )}
      </form>
      {/* 1.1: the hint sits right under the text field, not in the foot: with the iPhone keyboard up the
          foot grew and pushed the field out of view. */}
      {state === 'answering' && wrongOnce && (
        <RetryNote ref={note}>
          <strong>{near ? NEAR_MISS_MSG[near].sv : 'Inte riktigt – försök igen!'}</strong>
          <Ja text={near ? NEAR_MISS_MSG[near].ja : 'もう{一度|いちど}！'} className="small" as="div" />
          <div className="small">Du skrev <strong lang={ex.answerLang ?? 'sv'}>{wrongAnswers.current[wrongAnswers.current.length - 1]}</strong></div>
          <div className="small">Ledtråd: {ex.hint}</div>
          <div><button type="button" className="btn ghost small" style={{ paddingLeft: 0 }} onPointerDown={(e) => e.preventDefault()} onClick={overrideCorrect}>Jag hade rätt</button></div>
        </RetryNote>
      )}
      {state === 'answering' && !wrongOnce && showHint && (
        <RetryNote><div className="small">Ledtråd: {ex.hint}</div></RetryNote>
      )}
      <FrameFoot>
        {state === 'answering' && (
          <div className="row typed-actions">
            {!wrongOnce && !showHint && <button type="button" className="btn ghost small" onPointerDown={(e) => e.preventDefault()} onClick={() => setShowHint(true)}>Ledtråd</button>}
            <button type="button" className="btn ghost small" onPointerDown={(e) => e.preventDefault()} onClick={giveUp}>Jag vet inte</button>
            <button type="submit" form={formId} className="btn grow" disabled={!value.trim()} onPointerDown={(e) => e.preventDefault()}>Kontrollera</button>
          </div>
        )}
        {state !== 'answering' && (
          <AnswerBox ok={state === 'correct'} result={result()} exercise={ex} onContinue={() => finish(false)} onAgain={() => finish(true)}
            onUndo={onUndo} onOverride={wrongAnswers.current.length ? overrideCorrect : undefined} learned={learned} written={learned ? written().slice(0, -1) : written()} />
        )}
      </FrameFoot>
    </div>
  );
}

