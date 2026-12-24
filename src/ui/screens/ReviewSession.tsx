/**
 * Review player for the daily mandatory review and optional extra reviews.
 * Each answer is persisted immediately (schedule + history + session index).
 *
 * 1.0: the session runs in the shared frame with sound, combo and the finish with music. The answer
 * box says when the word comes back, in days, and why (a preview of the same scheduler call that saves
 * the answer). Retries ("omprov"): after the day's plan every card answered wrong comes back until it
 * is answered right; only the first answer changes the schedule.
 */
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState } from 'react';
import { quizImageFor } from '../../content/images';
import { getContent } from '../../content/repository';
import { completeExtraReview, completeRetryItem, completeReviewItem, ensureDailySession, planExtraReviews } from '../../daily/dailySession';
import { fx } from '../../feedback/fx';
import { endSessionFx, startSessionFx, useTally } from '../../feedback/sessionFx';
import { generateExercise } from '../../learning/exercises/generate';
import { type ExerciseResult, type ExerciseType } from '../../learning/exercises/types';
import { hasInflectionExercise } from '../../learning/exercises/generate';
import { dimensionOf, isProblem, pickExercise, retryExercise, skillOf } from '../../repetition/engine';
import { WordIntro } from '../exercises/WordIntro';
import { now } from '../../lib/clock';
import { diffDays, toStudyDate } from '../../lib/date';
import { createRng, hashString } from '../../lib/random';
import { ensureBank, reviewExamples } from '../../content/sentenceBank';
import { repetitionConfig } from '../../config/appConfig';
import { logRetryEvent, previewDue } from '../../repetition/reviewService';
import { saveWordPractice, type WordPractice } from '../../modules/wordPractice';
import { getDb } from '../../storage/db';
import type { ReviewCardRecord } from '../../storage/types';
import { leaveTo } from '../app/router';
import { useSettings } from '../app/hooks';
import { Avatar } from '../avatar/Avatar';
import { ExerciseView } from '../exercises/ExerciseView';
import { TYPED_TYPES } from '../../learning/exercises/types';
import { AnswerContext, type AnswerSession, type NextInfo } from '../exercises/AnswerBox';
import { exerciseSenseIds, preloadVisuals, preloadVisualsIdle } from '../components/preloadVisual';
import { useSensesReady } from '../app/useSenses';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { SessionSummary } from '../session/SessionSummary';
import { RecordLines, startMissedDrill } from './MissedDrill';
import { useNoListen } from '../session/listening';
import { useSpeechReady } from '../session/useSpeechReady';

/** Does the word have an inflection exercise (its card then also proves inflection)? */
function inflectsOf(senseId: string): boolean {
  const ref = getContent().getLex(senseId);
  return !!ref && hasInflectionExercise(ref.entry);
}

/**
 * The exercise type for a review (1.3, docs/REPETITION_PLAN_1.3.md 5.2): the engine picks the skill the
 * word needs (one card per sense, the skills take turns) and a type for it, deterministic per card and
 * day. A retry tests the same skill as the answer that failed: a misspelled word is written again.
 */
export function exerciseTypeFor(card: ReviewCardRecord, date: string, retry: boolean, canListen = true): ExerciseType {
  const hasPicture = !!quizImageFor(card.senseId);
  return retry ? retryExercise(card, hasPicture) : pickExercise(card, date, { inflects: inflectsOf(card.senseId), hasPicture, canListen });
}

/** "i morgon", "om 4 dagar" – never hours for something that comes back another day (japanska appen 0.14). */
export function dueText(days: number): string {
  return days <= 1 ? 'Kommer igen i morgon' : `Kommer igen om ${days} dagar`;
}

/** What the answer box says about the next review of `card` after `result`. */
export function describeReviewNext(card: ReviewCardRecord, result: ExerciseResult, at: Date, today: string, timeZone: string | null, retry: boolean): NextInfo {
  if (retry) {
    const days = Math.max(1, diffDays(today, toStudyDate(new Date(card.due), timeZone)));
    return { text: dueText(days), why: result.outcome === 'failed' ? 'Omprov: övningen kommer igen tills du svarat rätt. Schemat ändras inte av omprov.' : 'Omprov: schemat ändras inte, bara ditt första svar räknas.' };
  }
  const { due, rating } = previewDue(card, result, at, today, timeZone);
  const days = Math.max(1, diffDays(today, toStudyDate(new Date(due), timeZone)));
  const written = (TYPED_TYPES as string[]).includes(result.exerciseType);
  const why = result.outcome === 'failed' && written ? 'Du skrev fel, så ordet kommer igen i morgon. Du skriver det igen i slutet av passet, tills det blir rätt.'
    : result.outcome === 'failed' ? 'Du svarade fel, så ordet kommer igen i morgon. Övningen kommer också igen i slutet av passet, tills du svarat rätt.'
    : result.outcome === 'retry' ? 'Det första svaret var fel, så ordet kommer igen i morgon, även om andra försöket blev rätt.'
    : rating === 'hard' && result.hinted ? 'Med ledtråd räknas svaret som svårt, så ordet kommer snart igen.'
    : rating === 'hard' ? 'Förra gången glömde du ordet. Nu sitter det igen, men det kommer snart tillbaka en gång till.'
    : written ? undefined
    : days <= 2 ? 'Ordet är fortfarande nytt för dig, därför kommer det snart igen.'
    : undefined;
  return { text: dueText(days), why };
}

type Extra = { ids: string[]; index: number; retries: string[]; rIndex: number };

/**
 * 1.17 (del 3, punkt 12): "Öva på valda ord" repeats the chosen words in the same player. Words that were in the
 * review before count as an extra review; words learned in this round are practised without changing their
 * schedule (they come back from tomorrow, like module words).
 */
export type WordsMode = { practice: WordPractice; onFinished: (wp: WordPractice, stats: { answered: number; first: number }) => React.ReactNode; onExit: () => void };

export function ReviewSession({ mode, words }: { mode: 'daily' | 'extra' | 'words'; words?: WordsMode }) {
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
    if (mode === 'words' && words) { const p = words.practice; setExtra({ ids: p.reviewIds, index: p.index, retries: p.retries, rIndex: p.rIndex }); }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [mode]);
  // The words round is saved after each answer, so that "Pausa" and coming back continue where it stopped.
  const freshSet = useMemo(() => new Set(words?.practice.freshIds ?? []), [words]);
  useEffect(() => {
    if (mode !== 'words' || !words || !extra) return;
    void saveWordPractice({ ...words.practice, reviewIds: extra.ids, index: extra.index, retries: extra.retries, rIndex: extra.rIndex });
  }, [mode, words, extra]);
  useEffect(() => { startSessionFx(); return () => endSessionFx(); }, []);
  const day = useLiveQuery(() => (date ? getDb().dailySessions.get(date) : undefined), [date]);
  // 1.5 (buggrapporten 3): the pool of words for distractors is read once when the session starts. It does not
  // change during a session, and a live query re-read the whole table after every saved answer.
  const [pool, setPool] = useState<string[]>([]);
  useEffect(() => { void getDb().cards.toCollection().primaryKeys().then((keys) => setPool([...new Set(keys.map((k) => String(k)))])); }, []);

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
  // The type is fixed when a step starts: saving the answer updates the card (its last skill), and the
  // exercise must not change under the answer box before the session moves on.
  const typeCache = useRef(new Map<string, ExerciseType>());
  const stepKey = `${currentId}-${step}`;
  const exercise = useMemo(() => {
    if (!card || !date || card.id !== currentId || !senseReady) return null;
    let type = typeCache.current.get(stepKey);
    if (!type) { type = exerciseTypeFor(card, date, inRetry, canListen); typeCache.current.set(stepKey, type); }
    const seed = seedFor(card.id, date, step, inRetry);
    // Meningsbanken (24 december): a sentence at the level the word's stability calls for.
    const own = repetitionConfig.useSentenceBank ? reviewExamples(card.senseId, card.sched.stability, createRng(seed ^ 0x5eed)) : null;
    return generateExercise(type, card.senseId, { repo: getContent(), poolSenseIds: pool, seed, canListen, ...(own ? { examples: { [card.senseId]: own } } : {}) });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [card?.id, date, pool, currentId, senseReady, step, inRetry, canListen, stepKey]);
  // 1.3 (5.7): a problem word shows its word card before the retry.
  const [seenCard, setSeenCard] = useState<string | null>(null);
  const showCard = inRetry && !!card && card.id === currentId && isProblem(card) && seenCard !== stepKey;

  // Kvalitetsplanen A3: preload the visuals of every word in the session, and the next two cards'
  // exercises (with their picture options), so a card never waits for its picture.
  const planKey = ids.join(',');
  useEffect(() => {
    if (!planKey) return;
    let alive = true;
    getDb().cards.bulkGet(planKey.split(',')).then((cards) => {
      if (!alive) return;
      const senses = cards.map((c) => c?.senseId).filter((s): s is string => !!s);
      preloadVisualsIdle(senses);
      getContent().ensureSenses(senses).catch(() => undefined); // the whole session's entries (A4b)
      ensureBank(getContent(), senses).catch(() => undefined); // and their sentence banks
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
          const ex = generateExercise(exerciseTypeFor(c, date, false, canListen), c.senseId, { repo: getContent(), poolSenseIds: pool, seed: hashString(c.id + date), canListen });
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
    relearn: !inRetry && !!card && card.sched.lapses >= 2 && !isProblem(card),
    describeNext: (r) => (card && date ? describeReviewNext(card, r, now(), date, settings.timeZone, inRetry) : null),
  }), [card, date, settings.timeZone, inRetry]);

  const onDone = async (r: ExerciseResult) => {
    if (!currentId || !date || busy) return;
    setBusy(true);
    try {
      // The type actually shown decides which skill is proven (a listening type may fall back to reading).
      const result = { ...r, dimension: dimensionOf(skillOf(r.exerciseType)) };
      if (inRetry) stats.current.retries++;
      else { stats.current.answered++; if (r.outcome === 'first') stats.current.first++; }
      fx.whoosh();
      if (mode === 'daily') {
        if (inRetry) await completeRetryItem(date, currentId, result);
        else await completeReviewItem(date, currentId, result);
      } else if (inRetry || (mode === 'words' && freshSet.has(currentId))) {
        await logRetryEvent(currentId, result, 'extra', now(), date);
        if (!inRetry) setExtra((e) => (e ? { ...e, index: e.index + 1, retries: r.outcome === 'failed' || r.again ? [...e.retries, currentId] : e.retries } : e));
        else setExtra((e) => (e ? { ...e, rIndex: e.rIndex + 1, retries: r.outcome === 'failed' ? [...e.retries, currentId] : e.retries } : e));
      } else {
        await completeExtraReview(currentId, result);
        setExtra((e) => (e ? { ...e, index: e.index + 1, retries: r.outcome === 'failed' || r.again ? [...e.retries, currentId] : e.retries } : e));
      }
    } finally {
      setBusy(false);
    }
  };

  const leave = () => (mode === 'words' && words ? words.onExit() : leaveTo({ name: mode === 'daily' ? 'home' : 'review' }));

  if (!date || (mode === 'daily' && !day) || (mode !== 'daily' && !extra)) return <PageSkeleton />;
  if (!currentId) {
    if (ids.length === 0) {
      return (
        <div className="celebrate stack">
          <Avatar name="urara-vilar" size={132} label="Urara vilar" />
          <h1>Inget att repetera just nu</h1>
          <button className="btn block" onClick={() => leaveTo({ name: 'home' })}>Till startsidan</button>
        </div>
      );
    }
    const s = stats.current;
    if (mode === 'words' && words) return <>{words.onFinished(words.practice, s)}</>;
    return (
      <SessionSummary
        title={mode === 'daily' ? 'Dagens repetition är klar!' : 'Extra repetition klar!'}
        tiles={[
          { value: ids.length, label: 'ord' },
          ...(s.answered ? [{ value: Math.round((s.first / s.answered) * 100), suffix: '%', label: 'rätt direkt' }] : []),
          { value: retries.length, label: 'omprov' },
          { value: tally.best, label: 'längsta svit' },
        ]}
        note={<><p className="muted">{ids.length} ord repeterade.</p><RecordLines run={tally.best} answered={s.answered} first={s.first} /></>}
        doneLabel="Till startsidan"
        onDone={() => leaveTo({ name: 'home' })}
        actions={<>
          {/* 1.18 (del 2, Q8): the words that went wrong, once more – voluntary, and the schedule is not touched. */}
          {retries.length > 0 && <button className="btn secondary block" onClick={() => startMissedDrill([...new Set(retries)])}>Öva de {new Set(retries).size} orden du missade en gång till</button>}
          {mode === 'extra' && <button className="btn secondary block" onClick={() => planExtraReviews(10).then((n) => { stats.current = { answered: 0, first: 0, retries: 0 }; startSessionFx(); setExtra({ ids: n, index: 0, retries: [], rIndex: 0 }); })}>10 till</button>}
        </>}
      />
    );
  }
  return (
    <AnswerContext.Provider value={answers}>
      <SessionFrame
        onExit={leave}
        exitLabel="Pausa"
        progress={(index + rIndex) / Math.max(1, ids.length + retries.length)}
        stepKey={showCard ? `${stepKey}-card` : stepKey}
        listening={!!voice}
        notice={inRetry ? <div className="frame-notice retry">{showCard ? 'Ett svårt ord – titta på ordkortet innan omprovet' : 'Omprov – övningen kommer igen tills du svarat rätt'}</div> : undefined}
      >
        {showCard ? <WordIntro key={`${stepKey}-card`} senseId={card!.senseId} compact={false} onNext={() => setSeenCard(stepKey)} />
          : exercise ? <ExerciseView key={`${currentId}-${step}`} exercise={exercise} onDone={onDone} />
          : card && card.id === currentId && senseReady ? <div className="stack"><p className="muted">Det här ordet finns inte längre i innehållet och kan inte visas.</p><FrameFoot><button className="btn block" onClick={() => leaveTo({ name: 'home' })}>Till startsidan</button></FrameFoot></div>
          : <PageSkeleton />}
      </SessionFrame>
    </AnswerContext.Provider>
  );
}
