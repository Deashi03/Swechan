/**
 * Step 2 – interactive reading + comprehension questions.
 * Tapping a word opens the dictionary sheet on top; the text and scroll
 * position stay exactly where they were. 1.6: the text and the questions are also used by the daily text
 * review (TextReview.tsx), and the words of the text are saved when it is read (the review's weights).
 */
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { getContent } from '../../content/repository';
import type { ReadingQuestion } from '../../content/schema';
import { getDictionaryIndex } from '../../dictionary/dictionaryService';
import { segmentText } from '../../dictionary/segmentText';
import { emit } from '../../feedback/events';
import { endSessionFx, startSessionFx } from '../../feedback/sessionFx';
import { completeStep, getModuleProgress, saveReadState } from '../../modules/moduleService';
import { getPendingRewards } from '../../rewards/rewards';
import { saveTextEntries } from '../../daily/textReview';
import { isNewInText, newWordContext, type NewWordContext } from '../../content/newWords';
import { navigate } from '../app/router';
import { useModuleBody } from '../app/useModuleBody';
import { useSettings, useTrackPath } from '../app/hooks';
import { stigRouteFor } from '../home/stigar';
import { showStigarNext } from './Explore';
import { TogetherAvatar } from '../avatar/Avatar';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { ProgressBar } from '../components/Progress';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { SvText } from '../components/SvText';

function useSwedishVoice() {
  const [ok, setOk] = useState<boolean | null>(null);
  useEffect(() => { getSpeech().isAvailable().then(setOk); return () => getSpeech().stop(); }, []);
  return ok;
}

function LessonLoadError({ error, retry }: { error: string; retry: () => void }) {
  return <div className="card stack-sm"><p>Lektionen kunde inte laddas.</p><p className="small muted">{error}</p><button className="btn secondary small" onClick={retry}>Försök igen</button></div>;
}
export { LessonLoadError };

export function ReadStep({ id }: { id: string }) {
  const repo = getContent();
  const meta = repo.getModule(id);
  const { body: m, error, retry } = useModuleBody(id);
  const progress = useLiveQuery(() => getModuleProgress(id), [id]);
  const [phase, setPhase] = useState<'text' | 'questions' | 'done' | null>(null);
  useEffect(() => {
    if (progress === undefined || phase !== null) return;
    const read = progress?.read;
    if (progress?.steps.read === 'completed') setPhase('done');
    else setPhase(read?.textRead ? 'questions' : 'text');
  }, [progress, phase]);
  if (!meta) return <p>Modulen finns inte.</p>;
  if (error && !m) return <LessonLoadError error={error} retry={retry} />;
  if (!phase || !m) return <PageSkeleton />;
  return (
    <div className="stack">
      <div className="session-bar">
        <button className="icon-btn" onClick={() => navigate({ name: 'module', id })} aria-label="Tillbaka till modulen"><Icon name="close" /></button>
        <strong className="grow">Steg 2 · Läsning</strong>
      </div>
      {phase === 'text' && <ReadingText moduleId={id} onDone={async (entryIds) => { await saveTextEntries(id, entryIds); await saveReadState(id, { answers: {}, questionIndex: 0, textRead: true }); setPhase('questions'); }} />}
      {phase === 'questions' && (
        <Questions
          questions={m.reading.questions}
          links={m.reading.senseLinks}
          initial={progress?.read}
          onAnswer={(answers, questionIndex) => saveReadState(id, { answers, questionIndex, textRead: true })}
          finishLabel="Klar med läsningen"
          onFinish={async () => {
            await completeStep(id, 'read');
            // 1.11 (etapp 8): a finished chapter or course opens its chest or trophy instead of the usual celebration.
            if ((await getPendingRewards().catch(() => [])).length) navigate({ name: 'reward' }, { replace: true });
            else setPhase('done');
          }}
        />
      )}
      {phase === 'done' && <ModuleDone id={id} conversation={!!m.conversation} onReread={() => setPhase('text')} />}
    </div>
  );
}

/** 1.18 (del 1, B1–B2): the celebration goes on to the stig by itself after 3 s, where Urara is stamped on and hops.
 *  A tap goes at once; choosing the optional conversation or the text again stays. */
export const AUTO_STIG_MS = 3200;
function ModuleDone({ id, conversation, onReread }: { id: string; conversation: boolean; onReread: () => void }) {
  const path = useTrackPath();
  const go = () => { showStigarNext(); navigate(path ? stigRouteFor(path, id) : { name: 'explore' }, { replace: true }); };
  const stay = useRef(false);
  useEffect(() => {
    const t = setTimeout(() => { if (!stay.current) go(); }, AUTO_STIG_MS);
    return () => clearTimeout(t);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [path]);
  return (
    <div className="celebrate stack">
      <TogetherAvatar />
      <h1>Modulen är klar!</h1>
      <p className="muted">Du kommer till stigen strax.</p>
      <button className="btn block" onClick={go}>Till stigen</button>
      {conversation && <button className="btn ghost block" onClick={() => { stay.current = true; navigate({ name: 'converse', id }, { replace: true }); }}>Prata om orden (frivilligt)</button>}
      <button className="btn ghost" onClick={() => { stay.current = true; onReread(); }}>Läs texten igen</button>
    </div>
  );
}

export function ReadingText({ moduleId, onDone, doneLabel = 'Jag har läst texten – till frågorna', hardEntryIds, intro }: { moduleId: string; onDone: (entryIds: string[]) => void; doneLabel?: string; hardEntryIds?: ReadonlySet<string>; intro?: string }) {
  const repo = getContent();
  const m = repo.getLoadedModuleBody(moduleId)!; // loaded by ReadStep before rendering
  const dict = useDictionarySheet();
  const settings = useSettings();
  const voice = useSwedishVoice();
  const [speaking, setSpeaking] = useState(false);
  const [active, setActive] = useState<string | null>(null);
  const targetEntries = useMemo(() => new Set(m.words.map((w) => repo.getLex(w.senseId)?.entry.id)), [m, repo]);
  const senseFor = (entryId: string) => m.words.find((w) => repo.getLex(w.senseId)?.entry.id === entryId)?.senseId;
  const paragraphs = useMemo(() => m.reading.paragraphs.map((p, i) => segmentText(p, getDictionaryIndex(), m.reading.senseLinks?.[`p${i}`])), [m]);
  // 1.7 (etapp 4): words the learner has not learned yet get a dashed underline.
  const [ctx, setCtx] = useState<NewWordContext | null>(null);
  useEffect(() => { let alive = true; newWordContext(moduleId).then((c) => alive && setCtx(c), () => {}); return () => { alive = false; }; }, [moduleId]);
  const anyNew = useMemo(() => !!ctx && paragraphs.some((spans) => spans.some((s) => s.isWord && isNewInText(s.entryIds, ctx, repo))), [ctx, paragraphs, repo]);

  const toggleSpeech = () => {
    const sp = getSpeech();
    if (speaking) { sp.stop(); setSpeaking(false); return; }
    setSpeaking(true);
    sp.speak(`${m.reading.titleSv}. ${m.reading.paragraphs.join(' ')}`, { rate: settings.ttsRate, onEnd: () => setSpeaking(false) });
  };

  return (
    <div className="stack">
      <div className="row between">
        <h1 style={{ margin: 0 }}>{m.reading.titleSv}</h1>
        {voice && (
          <button className="btn secondary small" onClick={toggleSpeech} aria-pressed={speaking}>
            <Icon name={speaking ? 'stop' : 'speaker'} size={18} /> {speaking ? 'Stoppa' : 'Lyssna'}
          </button>
        )}
      </div>
      {voice === false && <p className="xsmall faint">Uppläsning är inte tillgänglig: ingen svensk röst hittades på enheten. (På iPhone: Inställningar → Hjälpmedel → Uppläst innehåll → Röster → Svenska.)</p>}
      <p className="small muted">{intro ?? 'Tryck på ett ord för att slå upp det. Understrukna ord är modulens målord.'}{anyNew && <> <span className="new-word-key">Streckade ord</span> har du inte lärt dig än.</>}</p>
      <div className="card reading" lang="sv">
        {paragraphs.map((spans, pi) => (
          <p key={pi}>
            {spans.map((s, si) => {
              // 1.17 (punkt 7): a word whose link would be misleading has no entries (linkGuard) and is plain text.
              if (!s.isWord || !s.entryIds.length) return <span key={si}>{s.text}</span>;
              const key = `${pi}-${si}`;
              // A form of several headwords: the module's own word if it is one of them, otherwise the learner chooses.
              const entryId = s.entryIds.find((id) => targetEntries.has(id)) ?? (s.entryIds.length === 1 ? s.entryIds[0] : undefined);
              const isTarget = !!entryId && targetEntries.has(entryId);
              const isHard = !!entryId && !!hardEntryIds?.has(entryId);
              const isNewWord = !isTarget && !!ctx && s.isWord && isNewInText(s.entryIds, ctx, repo);
              return (
                <button
                  key={si}
                  className={`word-link ${isTarget ? 'target' : ''} ${isHard ? 'hard' : ''} ${isNewWord ? 'new-word' : ''} ${active === key ? 'active' : ''}`}
                  onClick={() => {
                    setActive(key);
                    if (entryId) dict.open({ entryId, senseId: s.senseId ?? (isTarget ? senseFor(entryId) : undefined) });
                    else dict.open({ choices: { text: s.text, entryIds: s.entryIds } });
                  }}
                >
                  {s.text}
                </button>
              );
            })}
          </p>
        ))}
      </div>
      <button className="btn block" onClick={() => { getSpeech().stop(); onDone([...new Set(paragraphs.flatMap((spans) => spans.flatMap((sp) => { const id = sp.isWord ? sp.entryIds.find((x) => targetEntries.has(x)) ?? (sp.entryIds.length === 1 ? sp.entryIds[0] : undefined) : undefined; return id ? [id] : []; })))]); }}>{doneLabel}</button>
    </div>
  );
}

/** The comprehension questions, one at a time. `onAnswer` saves after every answer (pause/resume safe). */
export function Questions({ questions, initial, onAnswer, onFinish, finishLabel, links }: {
  questions: ReadingQuestion[];
  /** 1.17 del 4: the module's sense notes (`<question id>.prompt` / `.expl`). */
  links?: Readonly<Record<string, Readonly<Record<string, string>>>>;
  initial?: { answers: Record<string, boolean>; questionIndex: number };
  onAnswer: (answers: Record<string, boolean>, nextIndex: number, questionId: string, correct: boolean) => Promise<unknown>;
  onFinish: () => Promise<void>;
  finishLabel: string;
}) {
  const [index, setIndex] = useState(initial?.questionIndex ?? 0);
  const [answers, setAnswers] = useState<Record<string, boolean>>(initial?.answers ?? {});
  const [picked, setPicked] = useState<number | null>(null);
  const q = questions[index];
  // 1.17 (punkt 8): the questions make the same sounds as the word exercises. The sound engine only listens
  // while a session runs, and the reading had none, so its "rätt" and "fel" were never heard.
  useEffect(() => { startSessionFx(); return () => endSessionFx(1500); }, []);

  if (!q) {
    const correct = Object.values(answers).filter(Boolean).length;
    return (
      <div className="stack celebrate">
        <h2>{correct} av {questions.length} rätt</h2>
        <p className="muted">{correct === questions.length ? 'Utmärkt läsförståelse!' : 'Bra! Läs gärna texten igen om något var oklart.'}</p>
        <button className="btn block" onClick={() => void onFinish()}>{finishLabel}</button>
      </div>
    );
  }
  const options = q.kind === 'choice' ? q.options : ['Sant', 'Falskt'];
  const correctIndex = q.kind === 'choice' ? q.correctIndex : q.correct ? 0 : 1;
  const answered = picked !== null;
  const next = async () => {
    const nextAnswers = { ...answers, [q.id]: picked === correctIndex };
    const nextIndex = index + 1;
    await onAnswer(nextAnswers, nextIndex, q.id, picked === correctIndex);
    setAnswers(nextAnswers);
    setPicked(null);
    setIndex(nextIndex);
  };
  return (
    <div className="stack">
      <ProgressBar value={index} max={questions.length} label={`Fråga ${index + 1} av ${questions.length}`} accent />
      <div className="small muted">Fråga {index + 1} av {questions.length} · {q.kind === 'truefalse' ? 'Sant eller falskt?' : 'Välj rätt svar'}</div>
      <div className="card"><strong><SvText text={q.kind === 'choice' ? q.promptSv : q.statementSv} links={links?.[`${q.id}.prompt`]} /></strong></div>
      <div className="options">
        {options.map((o, i) => (
          <button key={i} className={`option ${answered && i === correctIndex ? 'correct' : answered && i === picked ? 'wrong' : answered ? 'dim' : ''}`} disabled={answered}
            onClick={() => { setPicked(i); emit(i === correctIndex ? { type: 'answer_correct', senseId: '', firstTry: true } : { type: 'answer_incorrect', senseId: '' }); }}>
            {o}
          </button>
        ))}
      </div>
      {answered && (
        <div className={`feedback ${picked === correctIndex ? 'ok' : 'fail'} stack-sm`} aria-live="polite">
          <strong>{picked === correctIndex ? 'Rätt!' : 'Inte riktigt.'}</strong>
          <div className="small"><SvText text={q.explanationSv} links={links?.[`${q.id}.expl`]} /></div>
          {q.explanationJa && <Ja text={q.explanationJa} as="div" className="ja-word" />}
        </div>
      )}
      {answered && <button className="btn block" onClick={next} autoFocus>Fortsätt</button>}
    </div>
  );
}
