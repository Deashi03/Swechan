/**
 * Daily Session System.
 *
 * A study day = (A) the review of earlier-learned words and (B) one module with steps 1 and 2 done
 * (1.3: the conversation is optional). From 1.5 either part completes the day (`dayIsDone`). Today's review plan is fixed when the day
 * starts so progress like "7/25" survives app restarts. Words learned today
 * are never part of today's mandatory review.
 */
import { spreadAfterVacation } from './vacation';
import { sessionConfig } from '../config/appConfig';
import { getContent } from '../content/repository';
import { emit } from '../feedback/events';
import type { ExerciseResult } from '../learning/exercises/types';
import { now as clockNow, todayStudyDate } from '../lib/clock';
import { hashString } from '../lib/random';
import { applyReview, logRetryEvent } from '../repetition/reviewService';
import { engineConfig } from '../repetition/engine';
import { getScheduler } from '../repetition/fsrsScheduler';
import { selectReviewCards, isDue, pairKey } from '../repetition/selection';
import { addDays } from '../lib/date';
import { markDayCompleted, loadStreak } from '../streak/streakService';
import { getDb } from '../storage/db';
import { getSettings } from '../storage/settings';
import type { DailySessionRecord } from '../storage/types';

/**
 * Cards whose sense still exists in the content. A sense can disappear from a
 * release (e.g. a misspelt duplicate merged into the correct entry); its old
 * cards may come back through a restore point or a backup and must never block
 * a review session.
 */
async function liveCards() {
  const repo = getContent();
  return (await getDb().cards.toArray()).filter((c) => repo.hasSense(c.senseId));
}

/**
 * Cards due by the end of today, read through the due index (1.3): a day's review no longer reads the
 * whole pool. Two days ahead is a safe superset for any time zone and day-start hour; `isDue` decides.
 */
async function dueCards(at: Date, today: string, timeZone: string | null) {
  const repo = getContent();
  const bound = at.getTime() + 2 * 86_400_000;
  return (await getDb().cards.where('due').below(bound).toArray()).filter((c) => repo.hasSense(c.senseId) && isDue(c, today, timeZone));
}

/** Sense pairs confused in the last two weeks (1.0): they are kept apart in the day's order. Reads only those days. */
async function recentConfusions(today: string): Promise<Set<string>> {
  const events = await getDb().reviewEvents.where('date').aboveOrEqual(addDays(today, -14)).toArray();
  const out = new Set<string>();
  for (const e of events) if (e.confusedWithSenseId) out.add(pairKey(e.senseId, e.confusedWithSenseId));
  return out;
}

async function planReview(at: Date, today: string, limit: number, exclude?: Set<string>, floor: number = engineConfig.dailyFloor) {
  const settings = await getSettings();
  const sch = getScheduler();
  const due = await dueCards(at, today, settings.timeZone);
  const eligibleDue = due.filter((c) => c.createdDate < today && !exclude?.has(c.id)).length;
  // The whole pool is read only when the floor has to be filled with not-yet-due cards.
  const cards = eligibleDue >= Math.min(floor, limit) ? due : await liveCards();
  return selectReviewCards({
    cards,
    floor,
    now: at,
    today,
    timeZone: settings.timeZone,
    limit,
    retrievability: (c) => sch.retrievability({ sched: c.sched, due: c.due }, at),
    confusedPairs: await recentConfusions(today),
    topicOf: (senseId) => getContent().getLex(senseId)?.sense.tags?.[0],
    excludeCardIds: exclude,
    seed: hashString(today),
  });
}

/** Get (creating if needed) today's session. Also settles the streak for missed days. */
export async function ensureDailySession(at: Date = clockNow()): Promise<DailySessionRecord> {
  const db = getDb();
  const today = await todayStudyDate(at);
  await loadStreak(today);
  const existing = await db.dailySessions.get(today);
  if (existing && !existing.noReviewMaterial) return existing;
  const settings = await getSettings();
  // 1.18.8: a day that began without words to review gets its review as soon as words fall due the same day
  // (the developer clock moved, a simulated history, a backup restored). Before, the card said "Inga ord än"
  // all day while the words waited under "förfallna ord".
  if (existing) {
    const again = await planReview(at, today, settings.dailyReviewCount);
    if (again.cardIds.length === 0) return existing;
    return db.transaction('rw', db.dailySessions, async () => {
      const cur = await db.dailySessions.get(today);
      if (!cur || !cur.noReviewMaterial) return cur ?? existing;
      const { reviewCompletedAt: _done, ...rest } = cur;
      const up: DailySessionRecord = { ...rest, reviewTarget: again.cardIds.length, reviewPlan: again.cardIds, reviewIndex: 0, noReviewMaterial: false, retryPlan: [], retryIndex: 0 };
      await db.dailySessions.put(up);
      return up;
    });
  }
  // 1.18 (Q3): the first day back after a vacation spreads the words that fell due over a week.
  await spreadAfterVacation(today, at.getTime());
  const sel = await planReview(at, today, settings.dailyReviewCount);
  const rec: DailySessionRecord = {
    date: today,
    reviewTarget: sel.cardIds.length,
    reviewPlan: sel.cardIds,
    reviewIndex: 0,
    noReviewMaterial: sel.cardIds.length === 0,
    ...(sel.cardIds.length === 0 ? { reviewCompletedAt: at.getTime() } : {}),
    modulesCompleted: [],
    extraReviewsDone: 0,
    retryPlan: [],
    retryIndex: 0,
  };
  // put-if-absent inside a transaction protects against double creation (two tabs / rapid re-render)
  return db.transaction('rw', db.dailySessions, async () => {
    const again = await db.dailySessions.get(today);
    if (again) return again;
    await db.dailySessions.add(rec);
    return rec;
  });
}

/**
 * 1.5 (Q3, produktägarens beslut 12 december): the day counts when the review OR a module is done. The other
 * part is optional for the rest of the day. A day without words to review needs the module.
 */
export function dayIsDone(rec: Pick<DailySessionRecord, 'reviewCompletedAt' | 'noReviewMaterial' | 'modulesCompleted' | 'learnPartsDone' | 'testsDone'>): boolean {
  return rec.modulesCompleted.length > 0 || (rec.learnPartsDone?.length ?? 0) > 0 || (rec.testsDone?.length ?? 0) > 0 || (!!rec.reviewCompletedAt && !rec.noReviewMaterial);
}

async function maybeCompleteDay(rec: DailySessionRecord, at: Date): Promise<DailySessionRecord> {
  if (rec.completedAt || !dayIsDone(rec)) return rec;
  const done = { ...rec, completedAt: at.getTime() };
  await getDb().dailySessions.put(done);
  await markDayCompleted(rec.date);
  emit({ type: 'daily_session_completed', date: rec.date });
  return done;
}

/** Record one answered task of today's mandatory review. */
export async function completeReviewItem(date: string, cardIdValue: string, result: ExerciseResult, at: Date = clockNow()): Promise<DailySessionRecord> {
  const db = getDb();
  const { timeZone } = await getSettings();
  const rec = await db.transaction('rw', db.dailySessions, db.cards, db.reviewEvents, async () => {
    const r = await db.dailySessions.get(date);
    if (!r) throw new Error(`No daily session for ${date}`);
    if (r.reviewPlan[r.reviewIndex] !== cardIdValue) return r; // stale/duplicate submit – ignore
    await applyReview(cardIdValue, result, 'review', at, date, timeZone);
    const next: DailySessionRecord = { ...r, reviewIndex: r.reviewIndex + 1, ...withRetry(r, cardIdValue, result) };
    if (next.reviewIndex >= next.reviewPlan.length && !next.reviewCompletedAt) next.reviewCompletedAt = at.getTime();
    await db.dailySessions.put(next);
    return next;
  });
  if (rec.reviewCompletedAt && rec.reviewIndex === rec.reviewPlan.length && !rec.completedAt) emit({ type: 'review_completed' });
  return maybeCompleteDay(rec, at);
}

/** A wrong answer (or "Öva igen") puts the card in today's retry queue (1.0). */
function withRetry(r: DailySessionRecord, cardIdValue: string, result: ExerciseResult): Partial<DailySessionRecord> {
  if (result.outcome !== 'failed' && !result.again) return {};
  return { retryPlan: [...(r.retryPlan ?? []), cardIdValue] };
}

/**
 * One retry after today's plan ("omprov", 1.0). It is logged but does not change the card's schedule:
 * only the first answer does. A retry answered wrong again comes back once more, until it is right;
 * the learner can always leave with the cross.
 */
export async function completeRetryItem(date: string, cardIdValue: string, result: ExerciseResult, at: Date = clockNow()): Promise<DailySessionRecord> {
  const db = getDb();
  return db.transaction('rw', db.dailySessions, db.reviewEvents, async () => {
    const r = await db.dailySessions.get(date);
    if (!r) throw new Error(`No daily session for ${date}`);
    const plan = r.retryPlan ?? [];
    const idx = r.retryIndex ?? 0;
    if (plan[idx] !== cardIdValue) return r; // stale/duplicate submit – ignore
    await logRetryEvent(cardIdValue, result, 'review', at, date);
    const next: DailySessionRecord = { ...r, retryIndex: idx + 1, ...withRetry({ ...r, retryPlan: plan }, cardIdValue, result) };
    await db.dailySessions.put(next);
    return next;
  });
}

export async function registerModuleCompletion(moduleId: string, at: Date = clockNow()): Promise<DailySessionRecord> {
  const rec = await ensureDailySession(at);
  const next = rec.modulesCompleted.includes(moduleId) ? rec : { ...rec, modulesCompleted: [...rec.modulesCompleted, moduleId] };
  await getDb().dailySessions.put(next);
  return maybeCompleteDay(next, at);
}

/** Kapitelprov per underämne (2026-12-19): a chapter test was taken; the day counts as if a module was done. */
export async function registerTestCompletion(chapterId: string, at: Date = clockNow()): Promise<DailySessionRecord> {
  const rec = await ensureDailySession(at);
  const tests = rec.testsDone ?? [];
  const next = tests.includes(chapterId) ? rec : { ...rec, testsDone: [...tests, chapterId] };
  await getDb().dailySessions.put(next);
  return maybeCompleteDay(next, at);
}

/**
 * 1.6 (etapp 2): a day's part of a module's step 1 (at most ten new words) is done. The module continues
 * tomorrow, and the day counts as if a module was done.
 */
export async function registerLearnPart(moduleId: string, at: Date = clockNow()): Promise<DailySessionRecord> {
  const rec = await ensureDailySession(at);
  const parts = rec.learnPartsDone ?? [];
  const next = parts.includes(moduleId) ? rec : { ...rec, learnPartsDone: [...parts, moduleId] };
  await getDb().dailySessions.put(next);
  return maybeCompleteDay(next, at);
}

/**
 * "Repetera 10 till" (1.3): the next due cards in the same order as the day's review; when nothing more
 * is due, the weakest not-yet-due cards (practice ahead).
 */
export async function planExtraReviews(count: number, at: Date = clockNow()): Promise<string[]> {
  const db = getDb();
  const rec = await ensureDailySession(at);
  const today = rec.date;
  const reviewedToday = new Set((await db.reviewEvents.where('date').equals(today).toArray()).map((e) => e.cardId).filter((x): x is string => !!x));
  const exclude = new Set([...rec.reviewPlan, ...reviewedToday]);
  return (await planReview(at, today, count, exclude, count)).cardIds;
}

export async function completeExtraReview(cardIdValue: string, result: ExerciseResult, at: Date = clockNow()): Promise<void> {
  const db = getDb();
  const today = await todayStudyDate(at);
  const { timeZone } = await getSettings();
  await db.transaction('rw', db.dailySessions, db.cards, db.reviewEvents, async () => {
    await applyReview(cardIdValue, result, 'extra', at, today, timeZone);
    const r = await db.dailySessions.get(today);
    if (r) await db.dailySessions.put({ ...r, extraReviewsDone: r.extraReviewsDone + 1 });
  });
}

export type ReviewLoad = { dueToday: number; coveredToday: number; debt: number; warn: boolean };

/**
 * Review debt: due cards that today's mandatory session does not cover. Pass today's session to read
 * without writing (1.3.2): inside a live query (useLiveQuery) no write is allowed, and creating the day's
 * session there crashed the screen.
 */
export async function reviewLoad(at: Date = clockNow(), day?: DailySessionRecord): Promise<ReviewLoad> {
  const db = getDb();
  const settings = await getSettings();
  const rec = day ?? (await ensureDailySession(at));
  const today = rec.date;
  const reviewedToday = new Set((await db.reviewEvents.where('date').equals(today).toArray()).map((e) => e.cardId));
  const remainingPlan = new Set(rec.reviewPlan.slice(rec.reviewIndex));
  const due = (await dueCards(at, today, settings.timeZone)).filter((c) => c.createdDate < today && !reviewedToday.has(c.id));
  const debt = due.filter((c) => !remainingPlan.has(c.id)).length;
  return { dueToday: due.length, coveredToday: rec.reviewPlan.length, debt, warn: debt >= sessionConfig.debtWarningThreshold };
}
