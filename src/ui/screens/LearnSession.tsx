/**
 * Step-1 session player. Used for module words and for personal words.
 * Progress is persisted after every item (pause/resume safe).
 *
 * 1.0: the session runs in the shared frame (SessionFrame): one progress bar for the whole session
 * with the parts as notches, the combo row, sound and particles, and the finish with music.
 * "Jag kan redan det här ordet" skips a word's exercises with a six-second undo row.
 */
import { excludeWord, includeWord } from '../../learning/excluded';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { getContent } from '../../content/repository';
import { getSpeech } from '../../audio/speech';
import { fx } from '../../feedback/fx';
import { endSessionFx, startSessionFx, useTally } from '../../feedback/sessionFx';
import { generateExercise } from '../../learning/exercises/generate';
import { isPractice, type ExerciseResult } from '../../learning/exercises/types';
import { advanceLearnSession, isLearnSessionDone, markWordKnown, sessionProgress } from '../../learning/learnPlan';
import { isWellBelowLevel } from '../../learning/placement';
import { now, todayStudyDate } from '../../lib/clock';
import { applyProbe, logLearnEvent } from '../../repetition/reviewService';
import { getSettings } from '../../storage/settings';
import { getMeta } from '../../storage/db';
import type { Dimension, LearnPlanItem, LearnSessionState, PlacementResult } from '../../storage/types';
import { Icon } from '../components/Icon';
import { ExerciseView } from '../exercises/ExerciseView';
import { FirstTip } from '../tour/FirstTip';
import { tipFor } from '../../tour/tips';
import { WordIntro } from '../exercises/WordIntro';
import { AnswerContext, type AnswerSession } from '../exercises/AnswerBox';
import { exerciseSenseIds, preloadVisuals } from '../components/preloadVisual';
import { createSaveQueue } from '../../lib/saveQueue';
import { SensesGate } from '../app/useSenses';
import { SessionFrame, FrameFoot } from '../session/SessionFrame';
import { SessionSummary } from '../session/SessionSummary';
import { useNoListen } from '../session/listening';
import { useSpeechReady } from '../session/useSpeechReady';

/** Developer shortcut: finish the session as if every exercise was answered correctly. */
function finishAllForDev(s: LearnSessionState): LearnSessionState {
  const results = { ...s.results };
  for (const it of s.plan) if (it.kind === 'exercise' && !isPractice(it.exerciseType) && !results[`${it.senseId}|${it.dimension}`]) results[`${it.senseId}|${it.dimension}`] = 'first';
  return { ...s, results, index: s.plan.length };
}

type Props = {
  state: LearnSessionState;
  poolSenseIds: string[];
  onSave: (s: LearnSessionState) => Promise<void>;
  onExit: () => void;
  onFinished: () => void;
  finishedLabel: string;
  /** 1.20.1: the tutorial module's pauses for the step that is shown, instead of the first-time tips. */
  overlay?: (item: LearnPlanItem | undefined) => ReactNode;
};

/**
 * Kvalitetsplanen A4b: the session's words need their full entries (definitions, examples). In the
 * production build they are loaded per subject group, so the session waits for them first.
 */
export function LearnSession(props: Props) {
  const ids = useMemo(() => [...new Set(props.state.plan.flatMap((it) => [it.senseId, ...(it.kind === 'exercise' ? it.partners ?? [] : [])]))], [props.state]);
  return <SensesGate ids={ids}><LearnSessionInner {...props} /></SensesGate>;
}

const UNDO_MS = 6000;

/** Short spoken/learned name of a word, for the undo row. */
const lemmaOf = (senseId: string) => getContent().getLex(senseId)?.entry.lemma ?? '';

const learnAnswers: AnswerSession = {
  canAgain: true,
  describeNext: (r) => r.outcome === 'failed'
    ? { text: 'Kommer igen strax', why: 'Övningen kommer igen i passet tills du svarat rätt. Ordet repeteras sedan från i morgon.' }
    : { text: 'Repeteras från i morgon' },
};

function LearnSessionInner({ state: initial, poolSenseIds, onSave, onExit: exitNow, onFinished: finishNow, finishedLabel, overlay }: Props) {
  const [state, setState] = useState(initial);
  // Kvalitetsplanen A3: the next card is shown at once; answers are saved in the background, in order.
  const saves = useMemo(() => createSaveQueue(), []);
  const handled = useRef<LearnSessionState | null>(null);
  const [undo, setUndo] = useState<{ prev: LearnSessionState; word: string; excluded?: string } | null>(null);
  const tally = useTally();
  useEffect(() => { startSessionFx(); void getSpeech().isAvailable(); return () => endSessionFx(); }, []);
  const onExit = () => { void saves.flush().then(exitNow); };
  const onFinished = () => { void saves.flush().then(finishNow); };
  const placement = useLiveQuery(() => getMeta<PlacementResult>('placement'), []);
  const repo = getContent();
  const voice = useSpeechReady();
  const noListen = useNoListen();
  const canListen = !!voice && !noListen;
  const item = state.plan[state.index];
  const prog = sessionProgress(state);
  // 1.18 (del 2, U9): the words of the session in order; a word is done when its last step is behind.
  const words = useMemo(() => {
    const own = new Set(state.plan.filter((it) => it.kind === 'intro' || (it.kind === 'exercise' && it.probe)).map((it) => it.senseId));
    const last = new Map<string, number>();
    state.plan.forEach((it, i) => { if (own.has(it.senseId)) last.set(it.senseId, i); });
    const ids = [...own];
    const done = ids.map((id) => last.get(id)! < state.index);
    const cur = item ? ids.indexOf(item.senseId) : -1;
    return { done, current: cur >= 0 ? cur + 1 : Math.min(ids.length, done.filter(Boolean).length + 1) };
  }, [state.plan, state.index, item]);

  const genFor = (it: typeof item, index: number) => {
    if (!it || it.kind !== 'exercise') return null;
    return generateExercise(it.exerciseType as never, it.senseId, { repo, poolSenseIds, seed: state.seed + index * 7919, canListen, partners: it.partners });
  };
  const exercise = useMemo(() => genFor(item, state.index), [item, repo, poolSenseIds, state.seed, state.index, canListen]); // eslint-disable-line react-hooks/exhaustive-deps

  // Preload every word's visual when the session starts, and the next card's (with its picture options).
  useEffect(() => { preloadVisuals(initial.plan.map((it) => it.senseId)); }, [initial]);
  useEffect(() => { preloadVisuals(exerciseSenseIds(exercise)); }, [exercise]);
  useEffect(() => {
    const nx = state.plan[state.index + 1];
    if (!nx) return;
    if (nx.kind !== 'exercise') { preloadVisuals([nx.senseId]); return; }
    try { preloadVisuals(exerciseSenseIds(genFor(nx, state.index + 1))); } catch { preloadVisuals([nx.senseId]); }
  }, [state.plan, state.index, state.seed, repo, poolSenseIds]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (!undo) return;
    const t = setTimeout(() => setUndo(null), UNDO_MS);
    return () => clearTimeout(t);
  }, [undo]);

  const commit = (next: LearnSessionState, result?: ExerciseResult) => {
    const at = now();
    const probe = item?.kind === 'exercise' && !!item.probe;
    setState(next);
    void saves.push(async () => {
      if (result && probe) await applyProbe(result, at, await todayStudyDate(), (await getSettings()).timeZone);
      else if (result) await logLearnEvent(result, at, await todayStudyDate());
      await onSave(next);
    });
  };

  const advance = (outcome: Parameters<typeof advanceLearnSession>[1], result?: ExerciseResult) => {
    if (handled.current === state) return; // a second tap on the same card
    handled.current = state;
    const next = advanceLearnSession(state, outcome, { again: result?.again });
    if (next.plan[next.index]?.kind === 'intro') fx.newWord();
    else if (next.index < next.plan.length) fx.whoosh();
    commit(next, result);
  };

  // 1.5 (Q8): "Studera inte det här ordet" – the word's exercises are skipped as for a known word, and the word
  // is excluded, so it never gets a review card. The undo row brings both back.
  const exclude = async () => {
    if (!item || item.kind !== 'intro') return;
    const id = item.senseId;
    await excludeWord(id);
    known(id);
  };

  const known = (excluded?: string) => {
    if (!item || item.kind !== 'intro') return;
    const dims = [...new Set(state.plan.filter((it) => it.senseId === item.senseId && it.kind === 'exercise' && !isPractice(it.exerciseType)).map((it) => (it as { dimension: Dimension }).dimension))];
    const marked = markWordKnown(state, item.senseId, dims.length ? dims : ['meaning']);
    const next = { ...marked, index: marked.index + 1 };
    handled.current = state;
    setUndo({ prev: state, word: lemmaOf(item.senseId), ...(excluded ? { excluded } : {}) });
    if (next.plan[next.index]?.kind === 'intro') fx.newWord();
    commit(next);
  };

  if (isLearnSessionDone(state)) {
    const results = Object.values(state.results);
    const first = results.filter((r) => r === 'first').length;
    const words = new Set(state.plan.filter((it) => it.kind === 'intro').map((it) => it.senseId)).size;
    return (
      <SessionSummary
        title="Bra jobbat!"
        tiles={[
          { value: words, label: 'nya ord' },
          { value: results.length ? Math.round((first / results.length) * 100) : 100, suffix: '%', label: 'rätt direkt' },
          { value: results.length, label: 'övningar' },
          { value: tally.best, label: 'längsta svit' },
        ]}
        note={<p className="muted">{first} av {results.length} övningar rätt på första försöket.</p>}
        doneLabel={finishedLabel}
        onDone={onFinished}
      />
    );
  }

  const compact = item?.kind === 'intro' && !!placement?.estimatedLevel && (() => {
    const ref = repo.getSense(item.senseId);
    return !!ref && isWellBelowLevel(ref.entry.level, placement.estimatedLevel);
  })();

  return (
    <AnswerContext.Provider value={learnAnswers}>
      <SessionFrame
        onExit={onExit}
        progress={prog.value}
        notches={prog.notches}
        words={words}
        stepKey={state.index}
        listening={!!voice}
        devItems={[{ label: 'Hoppa över steget (utvecklare)', onSelect: () => { const fin = finishAllForDev(state); setState(fin); void saves.push(() => onSave(fin)); } }]}
        notice={item?.kind === 'exercise' && item.retry ? <div className="frame-notice retry">Omprov – övningen kommer igen tills du svarat rätt</div>
          : item?.kind === 'exercise' && item.probe ? <div className="frame-notice">Ett ord du redan har lärt dig – kan du det hoppar vi över resten</div> : undefined}
      >
        {item?.kind === 'intro' && <WordIntro key={`${state.index}`} senseId={item.senseId} compact={compact} onNext={() => advance('seen')} onKnown={() => known()} onExclude={() => void exclude()} />}
        {item?.kind === 'exercise' && exercise && (
          <ExerciseView key={`${state.index}`} exercise={exercise} onDone={(r) => advance(r.outcome, r)} />
        )}
        {item?.kind === 'exercise' && !exercise && (
          <div className="stack"><p className="muted">Övningen kunde inte skapas för det här ordet.</p><FrameFoot><button className="btn block" onClick={() => advance('seen')}>Hoppa över</button></FrameFoot></div>
        )}
        {overlay ? overlay(item) : <FirstTip key={`tip-${state.index}`} tip={tipFor(item)} />}
        {undo && (
          <div className="undo-bar" role="status">
            <span><strong lang="sv">{undo.word}</strong> {undo.excluded ? 'studeras inte.' : 'markerat som känt.'}</span>
            <button className="btn small secondary" onClick={() => { const { prev, excluded } = undo; setUndo(null); handled.current = null; if (excluded) void includeWord(excluded); commit(prev); }}><Icon name="undo" size={16} /> Ångra</button>
          </div>
        )}
      </SessionFrame>
    </AnswerContext.Provider>
  );
}

