/**
 * Developer tools for the development phase (devConfig in appConfig.ts).
 * They make progress-gated systems testable without waiting days:
 * version reset, time travel, unlocking, and shortcuts.
 */
import { APP_VERSION, devConfig, streakConfig } from '../config/appConfig';
import { initialStreak, recordCompletion } from '../streak/streak';
import { devToolsOn } from './devSwitch';
import { getContent } from '../content/repository';
import { dimensionsForWord } from '../learning/learnPlan';
import { addDays, toStudyDate } from '../lib/date';
import { createRng, hashString } from '../lib/random';
import { dimensionOf, isProblem, pickExercise, skillOf } from '../repetition/engine';
import { isDue } from '../repetition/selection';
import { hasInflectionExercise } from '../learning/exercises/generate';
import type { ExerciseResult } from '../learning/exercises/types';
import { getSettings } from '../storage/settings';
import type { Rating, ReviewCardRecord, StreakState } from '../storage/types';
import { now, setClockOffsetDays, todayStudyDate } from '../lib/clock';
import { addWordsToReview, reviewedCard } from '../repetition/reviewService';
import { getDb, getMeta, setMeta, USER_TABLES } from '../storage/db';
import { exportBackup } from '../storage/backup';

/** answerButtons (1.4.1): "Rätt svar"/"Fel svar" in every question (ui/exercises/DevAnswerButtons.tsx). */
export type DevState = { clockOffsetDays: number; unlockAllSteps: boolean; answerButtons: boolean };
// 1.19 (B10): the test buttons are off on a new phone; switch them on in Utvecklarverktyg.
const DEFAULT_DEV: DevState = { clockOffsetDays: 0, unlockAllSteps: false, answerButtons: false };
let devState: DevState = { ...DEFAULT_DEV };

export const getDevState = () => devState;
export const isUnlockAll = () => devToolsOn() && devState.unlockAllSteps;

export async function loadDevState(): Promise<DevState> {
  devState = devToolsOn() ? { ...DEFAULT_DEV, ...((await getMeta<DevState>('dev')) ?? {}) } : { ...DEFAULT_DEV };
  setClockOffsetDays(devState.clockOffsetDays);
  return devState;
}

export async function updateDevState(patch: Partial<DevState>): Promise<DevState> {
  devState = { ...devState, ...patch };
  setClockOffsetDays(devState.clockOffsetDays);
  await setMeta('dev', devState);
  return devState;
}

/** Wipe all learning progress. Settings, onboarding and what the learner has written herself are kept (1.19: her
 *  word lists and word notes too). A restore point is saved first. */
export async function resetAllProgress(reason: string): Promise<void> {
  const db = getDb();
  const backup = await exportBackup(now());
  const keep = await db.meta.where('key').anyOf(['settings', 'onboarded', 'pronunciations', 'acceptedAnswers', 'wordNotes']).toArray();
  await db.transaction('rw', USER_TABLES.map((t) => db.table(t)), async () => {
    for (const t of USER_TABLES) if (t !== 'wordLists') await db.table(t).clear();
    await db.meta.bulkPut(keep);
    await db.meta.put({ key: 'restorePoint', value: { createdAt: Date.now(), data: backup.data } });
    await db.meta.put({ key: 'appVersion', value: APP_VERSION });
    await db.meta.put({ key: 'resetNotice', value: reason });
  });
  devState = { ...DEFAULT_DEV };
  setClockOffsetDays(0);
}

/**
 * Called once at startup. During development (resetProgressOnUpdate) every
 * new app version starts from zero. Returns true if a reset happened.
 */
export async function applyVersionReset(): Promise<boolean> {
  return applyVersionResetWith(devConfig);
}

/** Same as applyVersionReset with an explicit config (tests: resetProgressOnUpdate true/false). */
export async function applyVersionResetWith(cfg: { resetProgressOnUpdate: boolean }): Promise<boolean> {
  const stored = await getMeta<string>('appVersion');
  if (stored === APP_VERSION) return false;
  const db = getDb();
  const counts = await Promise.all([db.cards.count(), db.moduleProgress.count(), db.dailySessions.count(), db.savedWords.count(), db.reviewEvents.count()]);
  const hasData = counts.some((n) => n > 0);
  if (cfg.resetProgressOnUpdate && hasData) {
    await resetAllProgress(`Ny version ${APP_VERSION}: all progression har nollställts (utvecklingsläge).`);
    return true;
  }
  await setMeta('appVersion', APP_VERSION);
  return false;
}

/** Put every module word into the review pool as if learned yesterday (so it can be reviewed today). */
/** `moduleLimit` (tests only) takes the words of the first n modules instead of all of them. */
export async function addAllWordsToReview(moduleLimit?: number): Promise<number> {
  const repo = getContent();
  const yesterday = addDays(await todayStudyDate(), -1);
  const at = new Date(now().getTime() - 86_400_000);
  const words = repo.modules.slice(0, moduleLimit ?? repo.modules.length).flatMap((m) => m.words.filter((w) => dimensionsForWord(w, repo).length).map((w) => ({ senseId: w.senseId, track: w.active ? 'active' as const : 'passive' as const, rating: 'good' as const })));
  const n = await addWordsToReview(words, 'module', at, yesterday);
  await recreateTodaysReview();
  return n;
}

/** Make every review card due now and rebuild today's review plan. */
export async function makeAllCardsDue(): Promise<number> {
  const db = getDb();
  const t = now().getTime() - 60_000;
  const cards = await db.cards.toArray();
  // Rewriting every row: clear + bulkAdd is far cheaper than bulkPut over existing keys (index updates).
  await db.transaction('rw', db.cards, async () => {
    await db.cards.clear();
    await db.cards.bulkAdd(cards.map((c) => ({ ...c, due: t })));
  });
  await recreateTodaysReview();
  return cards.length;
}

/** Throw away today's fixed review plan so it is planned again (module completions are kept). */
export async function recreateTodaysReview(): Promise<void> {
  const db = getDb();
  const today = await todayStudyDate();
  const rec = await db.dailySessions.get(today);
  await db.dailySessions.delete(today);
  const { ensureDailySession } = await import('../daily/dailySession');
  const fresh = await ensureDailySession(now());
  if (rec) {
    const merged = { ...fresh, modulesCompleted: rec.modulesCompleted, extraReviewsDone: rec.extraReviewsDone, ...(rec.learnPartsDone ? { learnPartsDone: rec.learnPartsDone } : {}) };
    await db.dailySessions.put(merged);
  }
}

/** Mark today's mandatory review as done without answering (counts toward the streak). */
export async function completeTodaysReviewInstantly(): Promise<void> {
  const db = getDb();
  const { ensureDailySession, registerModuleCompletion } = await import('../daily/dailySession');
  const rec = await ensureDailySession(now());
  await db.dailySessions.put({ ...rec, reviewIndex: rec.reviewPlan.length, reviewCompletedAt: now().getTime() });
  // re-run day completion check through a no-op module registration if a module is already done
  if (rec.modulesCompleted[0]) await registerModuleCompletion(rec.modulesCompleted[0], now());
}

/**
 * 1.3.1: "Simulera studier" – fills the review pool with a realistic history so that the repetition
 * engine can be tested right away: over the last `days` simulated days a module is learned every
 * `moduleEvery` days (the module the app would recommend that day, marked as completed) and the due cards are reviewed each
 * day with answers that are right with probability `accuracy` (writing a little less often). The answers
 * go through the app's own rules (`reviewedCard`) and are logged like real reviews, so cards end up with
 * different skills, intervals and problem words, and today's review has due words. 1.19: the simulated days are
 * written to the streak when no real study day has been counted yet (a real streak is never replaced). Daily
 * sessions of past days are not touched.
 */
export async function simulateStudyHistory(opts: { days?: number; moduleEvery?: number; accuracy?: number; seed?: number } = {}): Promise<{ modules: number; cards: number; reviews: number; dueToday: number }> {
  const days = opts.days ?? 14;
  const moduleEvery = opts.moduleEvery ?? 2;
  const accuracy = opts.accuracy ?? 0.85;
  const rng = createRng(opts.seed ?? hashString(String(now().getTime())));
  const repo = getContent();
  const db = getDb();
  const { timeZone, dailyReviewCount } = await getSettings();
  const done = new Set((await db.moduleProgress.toArray()).map((p) => p.moduleId));
  const fallback = [...repo.modules].sort((a, b) => a.recommendedOrder - b.recommendedOrder).filter((m) => !done.has(m.id));
  const { recommendedModule } = await import('../modules/moduleService');
  const studied: string[] = [];
  const inflects = (senseId: string) => { const ref = repo.getLex(senseId); return !!ref && hasInflectionExercise(ref.entry); };
  let modules = 0;
  let reviews = 0;
  for (let d = days; d >= 1; d--) {
    const at = new Date(now().getTime() - d * DAY_MS);
    const today = toStudyDate(at, timeZone);
    const due = (await db.cards.where('due').below(at.getTime() + 2 * DAY_MS).toArray())
      .filter((c) => c.createdDate < today && isDue(c, today, timeZone) && repo.hasSense(c.senseId))
      .sort((a, b) => a.due - b.due)
      .slice(0, dailyReviewCount);
    for (const card of due) {
      const type = pickExercise(card, today, { inflects: inflects(card.senseId), hasPicture: false });
      const right = rng() < accuracy * (type === 'spelling' || type === 'inflection' ? 0.9 : 1);
      const result: ExerciseResult = { senseId: card.senseId, dimension: 'meaning', exerciseType: type, outcome: right ? 'first' : 'failed', attempts: right ? 1 : 2, ms: 4000 };
      const r = reviewedCard(card, result, at, today, timeZone);
      await db.transaction('rw', db.cards, db.reviewEvents, async () => {
        await db.cards.put(r.card);
        await db.reviewEvents.add({
          senseId: card.senseId, dimension: dimensionOf(skillOf(type)), exerciseType: type, phase: 'review', correct: right, attempts: result.attempts,
          at: at.getTime(), date: today, skill: skillOf(type), ms: 4000, ...r.measure, cardId: card.id, rating: r.rating, nextDue: r.card.due,
        });
      });
      reviews++;
    }
    if (due.length) studied.push(today);
    // 1.19: the module the app itself would recommend (the stigar taking turns), not the old flat order.
    const m = (days - d) % moduleEvery === 0 ? (await recommendedModule()) ?? fallback.find((x) => !done.has(x.id)) : undefined;
    if (m && !done.has(m.id)) {
      done.add(m.id);
      if (!due.length) studied.push(today);
      const words = m.words.filter((w) => dimensionsForWord(w, repo).length).map((w) => {
        const u = rng();
        return { senseId: w.senseId, track: w.active ? 'active' as const : 'passive' as const, rating: (u < 0.7 ? 'good' : u < 0.9 ? 'hard' : 'again') as Rating };
      });
      await addWordsToReview(words, 'module', at, today, timeZone);
      await db.moduleProgress.put({
        moduleId: m.id, contentVersion: m.contentVersion, status: 'completed', startedAt: at.getTime(), completedAt: at.getTime(), completedDate: today,
        steps: { learn: 'completed', read: 'completed', converse: 'not_started' },
      });
      modules++;
    }
  }
  const stored = await getMeta<StreakState>('streak');
  if (studied.length && !stored?.totalCompletedDays) {
    let streak = initialStreak(studied[0]!, streakConfig);
    for (const date of studied) streak = recordCompletion(streak, date, streakConfig).state;
    await setMeta('streak', streak);
    const install = await getMeta<string>('installDate');
    if (!install || install > studied[0]!) await setMeta('installDate', studied[0]!);
  }
  await recreateTodaysReview();
  const realToday = await todayStudyDate();
  const dueToday = (await db.cards.where('due').below(now().getTime() + 2 * DAY_MS).toArray()).filter((c) => c.createdDate < realToday && isDue(c, realToday, timeZone)).length;
  return { modules, cards: await db.cards.count(), reviews, dueToday };
}

const DAY_MS = 86_400_000;

/** 1.3.1: one card's state, for the dictionary's developer row. */
export function describeCard(c: ReviewCardRecord, timeZone: string | null): string {
  const skills = (['text', 'listen', 'write', 'inflect'] as const).map((s) => {
    const e = c.skills?.[s];
    return e ? `${s} ${e.ok ? toStudyDate(new Date(e.ok), timeZone) : '–'}${e.miss ? `/fel ${toStudyDate(new Date(e.miss), timeZone)}` : ''}` : null;
  }).filter(Boolean).join(', ');
  return [
    `${c.track === 'active' ? 'aktivt' : 'passivt'} kort, skapat ${c.createdDate}`,
    `förfaller ${toStudyDate(new Date(c.due), timeZone)}`,
    `stabilitet ${c.sched.stability.toFixed(1)} d, svårighet ${c.sched.difficulty.toFixed(1)}, glömt ${c.sched.lapses} ggr`,
    `${c.reviews} repetitioner, senaste betyg: ${c.recent.join(' ') || '–'}`,
    `bevisat: ${skills || 'inget ännu'}`,
    isProblem(c) ? 'svårt ord (S4)' : '',
  ].filter(Boolean).join(' · ');
}
