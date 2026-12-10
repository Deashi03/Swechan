/**
 * Review player for the daily mandatory review and optional extra reviews.
 * Each answer is persisted immediately (schedule + history + session index).
 *
 * 1.0: the session runs in the shared frame with sound, combo and the finish with music. The answer
 * box says when the word comes back, in days, and why (a preview of the same scheduler call that saves
 * the answer). Retries ("omprov"): after the day's plan every card answered wrong comes back until it
 * is answered right; only the first answer changes the schedule.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState } from 'react';
import { quizImageFor } from '../../content/images';
import { getContent } from '../../content/repository';
import { completeExtraReview, completeRetryItem, completeReviewItem, ensureDailySession, planExtraReviews } from '../../daily/dailySession';
import { fx } from '../../feedback/fx';
import { endSessionFx, startSessionFx, useTally } from '../../feedback/sessionFx';
import { generateExercise } from '../../learning/exercises/generate';
import { IMAGE_TYPES, LISTEN_TYPES, type ExerciseResult, type ExerciseType } from '../../learning/exercises/types';
import { now } from '../../lib/clock';
import { diffDays, toStudyDate } from '../../lib/date';
import { hashString } from '../../lib/random';
import { logRetryEvent, previewDue } from '../../repetition/reviewService';
import { getDb } from '../../storage/db';
import type { Dimension, ReviewCardRecord } from '../../storage/types';
import { navigate } from '../app/router';
import { useSettings } from '../app/hooks';
import { Jonathan } from '../components/Jonathan';
import { ExerciseView } from '../exercises/ExerciseView';
import { AnswerContext, type AnswerSession, type NextInfo } from '../exercises/AnswerBox';
import { exerciseSenseIds, preloadVisuals } from '../components/preloadVisual';
import { useSensesReady } from '../app/useSenses';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { SessionSummary } from '../session/SessionSummary';
import { useNoListen } from '../session/listening';
import { useSpeechReady } from '../session/useSpeechReady';

const MEANING_TYPES: ExerciseType[] = ['meaning_choice', 'reverse_choice', 'context_choice', 'synonym_choice', ...LISTEN_TYPES];
const MEANING_TYPES_WITH_PICTURE: ExerciseType[] = [...MEANING_TYPES, ...IMAGE_TYPES];

/**
 * The exercise type for a review card, deterministic per card and day. 1.1 (the pedagogical review):
 * meaning cards climb a ladder by how well the word sits (FSRS stability in days): recognition while it
 * is weak, production and listening in the middle, sentences and nuance when it is strong. Within a step
 * the type still varies. Without a stability (tests, previews) every meaning type can come.
 * Listening types fall back to a reading exercise when there is no voice or "Kan inte lyssna nu" is on.
 */
export function exerciseTypeFor(cardIdValue: string, dimension: Dimension, date: string, hasPicture = false, stability?: number): ExerciseType {
  if (dimension === 'spelling') return 'spelling';
  if (dimension === 'inflection') return 'inflection';
  const types = stability === undefined ? (hasPicture ? MEANING_TYPES_WITH_PICTURE : MEANING_TYPES)
    : stability < 7 ? ['meaning_choice', 'listen_choice', ...(hasPicture ? ['image_choice' as const] : [])] as ExerciseType[]
    : stability < 21 ? ['reverse_choice', 'context_choice', 'listen_choice', ...(hasPicture ? ['image_pick' as const] : [])] as ExerciseType[]
    : ['context_choice', 'listen_sentence', 'synonym_choice', 'reverse_choice'] as ExerciseType[];
  return types[hashString(cardIdValue + date) % types.length]!;
}

/** "i morgon", "om 4 dagar" – never hours for something that comes back another day (japanska appen 0.14). */
export function dueText(days: number): string {
  return days <= 1 ? 'Kommer igen i morgon' : `Kommer igen om ${days} dagar`;
}

/** What the answer box says about the next review of `card` after `result`. */
export function describeReviewNext(card: Pick<ReviewCardRecord, 'sched' | 'due'>, result: ExerciseResult, at: Date, today: string, timeZone: string | null, retry: boolean): NextInfo {
  if (retry) {
    const days = Math.max(1, diffDays(today, toStudyDate(new Date(card.due), timeZone)));
    return { text: dueText(days), why: result.outcome === 'failed' ? 'Omprov: övningen kommer igen tills du svarat rätt. Schemat ändras inte av omprov.' : 'Omprov: schemat ändras inte, bara ditt första svar räknas.' };
  }
  const { due, rating } = previewDue(card, result, at);
  const days = Math.max(1, diffDays(today, toStudyDate(new Date(due), timeZone)));
  const why = result.outcome === 'failed' ? 'Du svarade fel, så ordet kommer snart igen. Övningen kommer också igen i slutet av passet, tills du svarat rätt.'
    : result.outcome === 'retry' ? 'Det första svaret var fel, så ordet kommer snart igen, även om andra försöket blev rätt.'
    : rating === 'hard' && result.hinted ? 'Med ledtråd räknas svaret som svårt, så ordet kommer snart igen.'
    : rating === 'hard' ? 'Svaret tog lite tid, så ordet kommer snart igen.'
    : days <= 2 ? 'Ordet är fortfarande nytt för dig, därför kommer det snart igen.'
    : undefined;
  return { text: dueText(days), why };
}

type Extra = { ids: string[]; index: number; retries: string[]; rIndex: number };

export function ReviewSession({ mode }: { mode: 'daily' | 'extra' }) {
  const [date, setDate] = useState<string | null>(null);
  const [extra, setExtra] = useState<Extra | null>(null);
  const [busy, setBusy] = useState(false);
  const settings = useSettings();
  const tally = useTally();
  const voice = useSpeechReady();
  const noListen = useNoListen();
  const canListen = !!voice && !noListen;
  useEffect(() => {
    ensureDailySession().then((d) => setDate(d.date));
    if (mode === 'extra') planExtraReviews(10).then((ids) => setExtra({ ids, index: 0, retries: [], rIndex: 0 }));
  }, [mode]);
  useEffect(() => { startSessionFx(); return () => endSessionFx(); }, []);
  const day = useLiveQuery(() => (date ? getDb().dailySessions.get(date) : undefined), [date]);
  const pool = useLiveQuery(async () => [...new Set((await getDb().cards.toArray()).map((c) => c.senseId))], [], []);

  const ids = mode === 'daily' ? day?.reviewPlan ?? [] : extra?.ids ?? [];
  const index = mode === 'daily' ? day?.reviewIndex ?? 0 : extra?.index ?? 0;
  const retries = mode === 'daily' ? day?.retryPlan ?? [] : extra?.retries ?? [];
  const rIndex = mode === 'daily' ? day?.retryIndex ?? 0 : extra?.rIndex ?? 0;
  const inRetry = index >= ids.length;
  const currentId = inRetry ? retries[rIndex] : ids[index];
  const step = index + rIndex;
  const card = useLiveQuery(() => (currentId ? getDb().cards.get(currentId) : undefined), [currentId]);
  // Kvalitetsplanen A4b: the card's full entry may still be loading (production build) – wait for it
  // instead of treating the word as missing.
  const senseIds = useMemo(() => (card ? [card.senseId] : null), [card]);
  const { ready: senseReady } = useSensesReady(senseIds);
  const seedFor = (id: string, d: string, s: number, retry: boolean) => hashString(id + d + (retry ? `r${s}` : ''));
  const exercise = useMemo(() => {
    if (!card || !date || card.id !== currentId || !senseReady) return null;
    return generateExercise(exerciseTypeFor(card.id, card.dimension, date, !!quizImageFor(card.senseId), card.sched.stability), card.senseId, { repo: getContent(), poolSenseIds: pool, seed: seedFor(card.id, date, step, inRetry), canListen });
  }, [card, date, pool, currentId, senseReady, step, inRetry, canListen]);

  // Kvalitetsplanen A3: preload the visuals of every word in the session, and the next two cards'
  // exercises (with their picture options), so a card never waits for its picture.
  const planKey = ids.join(',');
  useEffect(() => {
    if (!planKey) return;
    let alive = true;
    getDb().cards.bulkGet(planKey.split(',')).then((cards) => {
      if (!alive) return;
      const senses = cards.map((c) => c?.senseId).filter((s): s is string => !!s);
      preloadVisuals(senses);
      getContent().ensureSenses(senses).catch(() => undefined); // the whole session's entries (A4b)
    }).catch(() => undefined);
    return () => { alive = false; };
  }, [planKey]);
  useEffect(() => { preloadVisuals(exerciseSenseIds(exercise)); }, [exercise]);
  useEffect(() => {
    if (!date || !pool || !planKey) return;
    const upcoming = planKey.split(',').slice(index + 1, index + 3);
    if (!upcoming.length) return;
    let alive = true;
    getDb().cards.bulkGet(upcoming).then((cards) => {
      if (!alive) return;
      for (const c of cards) {
        if (!c) continue;
        try {
          const ex = generateExercise(exerciseTypeFor(c.id, c.dimension, date, !!quizImageFor(c.senseId), c.sched.stability), c.senseId, { repo: getContent(), poolSenseIds: pool, seed: hashString(c.id + date), canListen });
          preloadVisuals(exerciseSenseIds(ex));
        } catch { preloadVisuals([c.senseId]); }
      }
    }).catch(() => undefined);
    return () => { alive = false; };
  }, [planKey, index, date, pool, canListen]);

  // Counted in the session for the finish (first-try answers in the plan, retries).
  const stats = useRef({ answered: 0, first: 0, retries: 0 });

  const answers = useMemo<AnswerSession>(() => ({
    canAgain: !inRetry,
    // 1.1: a third lapse (or more) – the answer box offers the whole word card.
    relearn: !inRetry && !!card && card.sched.lapses >= 2,
    describeNext: (r) => (card && date ? describeReviewNext(card, r, now(), date, settings.timeZone, inRetry) : null),
  }), [card, date, settings.timeZone, inRetry]);

  const onDone = async (r: ExerciseResult) => {
    if (!currentId || !date || busy) return;
    setBusy(true);
    try {
      // The card's dimension decides which memory is updated, even if a fallback exercise type was shown.
      const result = { ...r, dimension: card!.dimension };
      if (inRetry) stats.current.retries++;
      else { stats.current.answered++; if (r.outcome === 'first') stats.current.first++; }
      fx.whoosh();
      if (mode === 'daily') {
        if (inRetry) await completeRetryItem(date, currentId, result);
        else await completeReviewItem(date, currentId, result);
      } else if (inRetry) {
        await logRetryEvent(currentId, result, 'extra', now(), date);
        setExtra((e) => (e ? { ...e, rIndex: e.rIndex + 1, retries: r.outcome === 'failed' ? [...e.retries, currentId] : e.retries } : e));
      } else {
        await completeExtraReview(currentId, result);
        setExtra((e) => (e ? { ...e, index: e.index + 1, retries: r.outcome === 'failed' || r.again ? [...e.retries, currentId] : e.retries } : e));
      }
    } finally {
      setBusy(false);
    }
  };

  const leave = () => navigate({ name: mode === 'daily' ? 'home' : 'review' });

  if (!date || (mode === 'daily' && !day) || (mode === 'extra' && !extra)) return <p className="muted">Laddar…</p>;
  if (!currentId) {
    if (ids.length === 0) {
      return (
        <div className="celebrate stack">
          <Jonathan mood="cheer" size={96} />
          <h1>Inget att repetera just nu</h1>
          <button className="btn block" onClick={() => navigate({ name: 'home' })}>Till startsidan</button>
        </div>
      );
    }
    const s = stats.current;
    return (
      <SessionSummary
        title={mode === 'daily' ? 'Dagens repetition är klar!' : 'Extra repetition klar!'}
        tiles={[
          { value: ids.length, label: 'uppgifter' },
          ...(s.answered ? [{ value: Math.round((s.first / s.answered) * 100), suffix: '%', label: 'rätt direkt' }] : []),
          { value: retries.length, label: 'omprov' },
          { value: tally.best, label: 'längsta svit' },
        ]}
        note={<p className="muted">{ids.length} uppgifter genomförda.</p>}
        doneLabel="Till startsidan"
        onDone={() => navigate({ name: 'home' })}
        actions={mode === 'extra' ? <button className="btn secondary block" onClick={() => planExtraReviews(10).then((n) => { stats.current = { answered: 0, first: 0, retries: 0 }; startSessionFx(); setExtra({ ids: n, index: 0, retries: [], rIndex: 0 }); })}>10 till</button> : undefined}
      />
    );
  }
  return (
    <AnswerContext.Provider value={answers}>
      <SessionFrame
        onExit={leave}
        exitLabel="Pausa"
        progress={(index + rIndex) / Math.max(1, ids.length + retries.length)}
        stepKey={`${currentId}-${step}`}
        listening={!!voice}
        notice={inRetry ? <div className="frame-notice retry">Omprov – övningen kommer igen tills du svarat rätt</div> : undefined}
      >
        {exercise ? <ExerciseView key={`${currentId}-${step}`} exercise={exercise} onDone={onDone} />
          : card && card.id === currentId && senseReady ? <div className="stack"><p className="muted">Det här ordet finns inte längre i innehållet och kan inte visas.</p><FrameFoot><button className="btn block" onClick={() => navigate({ name: 'home' })}>Till startsidan</button></FrameFoot></div>
          : <p className="muted">Laddar…</p>}
      </SessionFrame>
    </AnswerContext.Provider>
  );
}
