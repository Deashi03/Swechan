/**
 * 1.6 (etapp 3, docs/TRACKS_PLAN.md "Textrepetition"): after the day's word review the learner reads an earlier
 * module's text again and answers three of its five questions.
 *
 * - Which texts: every module whose text and questions she has done (both systems), except modules done today.
 * - The draw: weight 1 + 2 per word of the text answered wrong in the review in the last 30 days (a word
 *   answered wrong today counts twice), at most four words, so no text is more than nine times as likely.
 * - Rest: a text shown in the last 14 days is not chosen. Before there are 15 texts, the one shown longest
 *   ago (or never) is chosen instead.
 * - The text is chosen when the day's word review is done (so today's wrong answers count) and stays fixed
 *   for the day. The answers are saved, but they never change the review schedule.
 * - All numbers are in `textReviewConfig`.
 */
import { textReviewConfig } from '../config/appConfig';
import { getContent } from '../content/repository';
import type { ReadingQuestion } from '../content/schema';
import { now as clockNow, todayStudyDate } from '../lib/clock';
import { addDays, type StudyDate } from '../lib/date';
import { createRng, hashString, shuffle } from '../lib/random';
import { getDb } from '../storage/db';
import type { TextReviewRecord } from '../storage/types';

export type TextCandidate = { moduleId: string; entryIds: readonly string[] };

/** The weight of a text: 1 + 2 × (hard words in it, today's counted twice, at most four). */
export function textWeight(entryIds: readonly string[], hard: ReadonlyMap<string, number>, cfg = textReviewConfig): number {
  let n = 0;
  for (const id of new Set(entryIds)) n += hard.get(id) ?? 0;
  return cfg.baseWeight + cfg.weightPerHardWord * Math.min(cfg.maxHardWords, n);
}

/**
 * Picks the day's text. Pure: `hard` maps entry id → 1 (wrong in the window) or 2 (wrong today); `lastShown`
 * maps module id → the date it was last shown. Returns undefined when there is no earlier text.
 */
export function pickText(candidates: readonly TextCandidate[], hard: ReadonlyMap<string, number>, lastShown: ReadonlyMap<string, StudyDate>, today: StudyDate, seed: number, cfg = textReviewConfig): string | undefined {
  if (!candidates.length) return undefined;
  const longestAgo = () => [...candidates].sort((a, b) => (lastShown.get(a.moduleId) ?? '').localeCompare(lastShown.get(b.moduleId) ?? ''))[0]!.moduleId;
  if (candidates.length < cfg.minPool) return longestAgo();
  const restFrom = addDays(today, -cfg.restDays);
  const open = candidates.filter((c) => { const d = lastShown.get(c.moduleId); return !d || d <= restFrom; });
  if (!open.length) return longestAgo();
  const weights = open.map((c) => textWeight(c.entryIds, hard, cfg));
  const total = weights.reduce((a, b) => a + b, 0);
  let r = createRng(seed)() * total;
  for (let i = 0; i < open.length; i++) { r -= weights[i]!; if (r < 0) return open[i]!.moduleId; }
  return open[open.length - 1]!.moduleId;
}

/** Three of the text's questions: first those answered wrong the previous time, then at random. Pure. */
export function pickQuestions(questionIds: readonly string[], previous: Readonly<Record<string, boolean>> | undefined, seed: number, count: number = textReviewConfig.questions): string[] {
  const rng = createRng(seed);
  const wrong = shuffle(questionIds.filter((id) => previous?.[id] === false), rng);
  const rest = shuffle(questionIds.filter((id) => previous?.[id] !== false), rng);
  return [...wrong, ...rest].slice(0, count);
}

/** Entry ids of the words answered wrong in the review: 2 when today, 1 within the window. */
export async function hardEntries(today: StudyDate, cfg = textReviewConfig): Promise<Map<string, number>> {
  const repo = getContent();
  const events = await getDb().reviewEvents.where('date').aboveOrEqual(addDays(today, -cfg.windowDays)).toArray();
  const out = new Map<string, number>();
  for (const e of events) {
    if (e.correct || e.retry || e.phase === 'learn' || e.implied) continue;
    const entryId = repo.getLex(e.senseId)?.entry.id;
    if (!entryId) continue;
    out.set(entryId, Math.max(out.get(entryId) ?? 0, e.date === today ? cfg.todayFactor : 1));
  }
  return out;
}

/** The words of a module's text: saved when the text was read; the module's own words for texts read before 1.6. */
async function textEntries(moduleId: string): Promise<string[]> {
  const saved = await getDb().readTexts.get(moduleId);
  if (saved) return saved.entryIds;
  const repo = getContent();
  return (repo.getModule(moduleId)?.words ?? []).map((w) => repo.getLex(w.senseId)?.entry.id).filter((x): x is string => !!x);
}

/** Saves the dictionary entries a module's text uses (when the text is read), for the text review's weights. */
export async function saveTextEntries(moduleId: string, entryIds: string[]): Promise<void> {
  const m = getContent().getModule(moduleId);
  if (!m) return;
  await getDb().readTexts.put({ moduleId, entryIds: [...new Set(entryIds)], contentVersion: m.contentVersion });
}

/** Today's text review without creating it (safe inside live queries). */
export async function getTextReview(date: StudyDate): Promise<TextReviewRecord | undefined> {
  return getDb().textReviews.get(date);
}

/**
 * Gets (choosing if needed) today's text review. Nothing is chosen before the day's word review is done (or
 * when there is nothing to review); undefined also when there is no earlier text.
 */
export async function ensureTextReview(at: Date = clockNow()): Promise<TextReviewRecord | undefined> {
  const db = getDb();
  const today = await todayStudyDate(at);
  const existing = await db.textReviews.get(today);
  if (existing) return existing;
  const day = await db.dailySessions.get(today);
  if (!day || !(day.reviewCompletedAt || day.noReviewMaterial)) return undefined;
  const repo = getContent();
  const progress = await db.moduleProgress.toArray();
  const doneToday = new Set(day.modulesCompleted);
  const read = progress
    .filter((p) => p.steps.read === 'completed' && !doneToday.has(p.moduleId) && repo.getModule(p.moduleId))
    .sort((a, b) => (a.completedAt ?? a.startedAt) - (b.completedAt ?? b.startedAt));
  if (!read.length) return undefined;
  const candidates = await Promise.all(read.map(async (p) => ({ moduleId: p.moduleId, entryIds: await textEntries(p.moduleId) })));
  const lastShown = new Map<string, StudyDate>();
  for (const r of await db.textReviews.toArray()) if ((lastShown.get(r.moduleId) ?? '') < r.date) lastShown.set(r.moduleId, r.date);
  const hard = await hardEntries(today);
  const moduleId = pickText(candidates, hard, lastShown, today, hashString(`text:${today}`));
  if (!moduleId) return undefined;
  // Offline and the lesson not saved on the device: no text yet; it is chosen again on the next visit.
  const body = await repo.loadModuleBody(moduleId).catch(() => null);
  if (!body) return undefined;
  const previous = (await db.textReviews.where('moduleId').equals(moduleId).toArray()).sort((a, b) => b.date.localeCompare(a.date))[0];
  const firstAnswers = progress.find((p) => p.moduleId === moduleId)?.read?.answers;
  const questionIds = pickQuestions(body.reading.questions.map((q: ReadingQuestion) => q.id), previous?.answers ?? firstAnswers, hashString(`questions:${today}:${moduleId}`));
  const entries = new Set(candidates.find((c) => c.moduleId === moduleId)?.entryIds ?? []);
  const rec: TextReviewRecord = {
    date: today, moduleId, questionIds, index: 0, answers: {},
    hardEntryIds: [...hard.keys()].filter((id) => entries.has(id)),
    chosenAt: at.getTime(),
  };
  return db.transaction('rw', db.textReviews, async () => {
    const again = await db.textReviews.get(today);
    if (again) return again;
    await db.textReviews.add(rec);
    return rec;
  });
}

/** Records one answer of the day's text review. The review schedule is never touched. */
export async function answerTextReview(date: StudyDate, questionId: string, correct: boolean, at: Date = clockNow()): Promise<TextReviewRecord | undefined> {
  const db = getDb();
  return db.transaction('rw', db.textReviews, async () => {
    const r = await db.textReviews.get(date);
    if (!r || r.questionIds[r.index] !== questionId) return r;
    const next: TextReviewRecord = { ...r, answers: { ...r.answers, [questionId]: correct }, index: r.index + 1 };
    if (next.index >= next.questionIds.length && !next.completedAt) next.completedAt = at.getTime();
    await db.textReviews.put(next);
    return next;
  });
}
