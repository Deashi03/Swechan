/**
 * Module progression (two steps: learn → read; 1.6: the conversation is an optional link, not a step).
 * Progress is saved after every answered item so a module can be paused and
 * resumed at any point. 1.3: the words enter the review pool when step 1 is
 * done (S1); the module counts as completed (and counts for the day) when
 * steps 1 and 2 are done. The conversation is optional (product owner, 10 December).
 */
import { blockedModules, getSubjectTests } from '../rewards/subjectTestState';
import { openModuleQueue } from './moduleQueue';
import { excludedSet } from '../learning/excluded';
import { getContent } from '../content/repository';
import type { ModuleMeta as Module } from '../content/schema';
import { registerLearnPart, registerModuleCompletion } from '../daily/dailySession';
import { emit } from '../feedback/events';
import { newLearnSession, planLearnParts, wordsFromLearn } from '../learning/learnPlan';
import { learnConfig } from '../config/appConfig';
import { loadTrackPath } from '../content/trackPathRuntime';
import { levelIndex } from '../learning/placement';
import { now as clockNow, todayStudyDate } from '../lib/clock';
import { hashString } from '../lib/random';
import { addWordsToReview } from '../repetition/reviewService';
import { getDb, getMeta } from '../storage/db';
import { getSettings } from '../storage/settings';
import { isUnlockAll } from '../dev/devTools';
import type { LearnSessionState, ModuleProgressRecord, PlacementResult, StepId } from '../storage/types';
import type { StudyDate } from '../lib/date';

export async function getModuleProgress(moduleId: string): Promise<ModuleProgressRecord | undefined> {
  return getDb().moduleProgress.get(moduleId);
}

function freshProgress(m: Module, at: Date): ModuleProgressRecord {
  return {
    moduleId: m.id,
    contentVersion: m.contentVersion,
    status: 'in_progress',
    startedAt: at.getTime(),
    steps: { learn: 'not_started', read: 'not_started', converse: 'not_started' },
  };
}

/**
 * Start or resume step 1. Returns the persisted learn session. 1.6 (etapp 2): a module with more than ten new
 * words is learned in day parts (`learnParts`); the session holds the current part's words only.
 */
export async function startOrResumeLearn(moduleId: string, at: Date = clockNow()): Promise<LearnSessionState> {
  const repo = getContent();
  const m = repo.getModule(moduleId);
  if (!m) throw new Error(`Unknown module ${moduleId}`);
  const db = getDb();
  // 1.3 (5.6): words that already have a review card are tested first.
  const existing = await db.cards.bulkGet(m.words.map((w) => w.senseId));
  const cards = new Map(existing.filter((c) => !!c).map((c) => [c!.senseId, c!.track] as const));
  // 1.5 (Q8): words the learner chose not to study are left out (unless that would leave nothing).
  const excluded = await excludedSet();
  return db.transaction('rw', db.moduleProgress, async () => {
    const p = (await db.moduleProgress.get(moduleId)) ?? freshProgress(m, at);
    if (p.learn) return p.learn;
    const kept = m.words.filter((w) => !excluded.has(w.senseId));
    const words = kept.length ? kept : m.words;
    let learnParts = p.learnParts;
    if (!learnParts && p.steps.learn !== 'completed') {
      const parts = planLearnParts(words, (id) => cards.has(id), learnConfig.maxNewWordsPerDay);
      if (parts.length > 1) learnParts = { parts, index: 0, doneDates: [] };
    }
    const part = learnParts ? new Set(learnParts.parts[learnParts.index] ?? []) : null;
    const sessionWords = part ? words.filter((w) => part.has(w.senseId)) : words;
    const learn = newLearnSession(sessionWords, repo, hashString(`${moduleId}:${at.getTime()}`), cards, m.practiceRounds);
    await db.moduleProgress.put({ ...p, learn, ...(learnParts ? { learnParts } : {}), steps: { ...p.steps, learn: 'in_progress' } });
    return learn;
  });
}

/**
 * 1.6 (etapp 2): the next day part of step 1 waits until tomorrow when a part was already done today, so
 * that no day brings more than ten new words from the module. Developer "unlock all" skips the wait.
 */
export function learnPartWaiting(p: ModuleProgressRecord | undefined, today: StudyDate): boolean {
  if (!p?.learnParts || p.steps.learn === 'completed' || isUnlockAll()) return false;
  const last = p.learnParts.doneDates[p.learnParts.doneDates.length - 1];
  return !p.learn && last === today;
}

/** "Del 2 av 3" for a module learned in day parts, or null. */
export function learnPartLabel(p: ModuleProgressRecord | undefined): { part: number; parts: number } | null {
  if (!p?.learnParts) return null;
  return { part: Math.min(p.learnParts.index + 1, p.learnParts.parts.length), parts: p.learnParts.parts.length };
}

export async function saveLearnState(moduleId: string, learn: LearnSessionState): Promise<void> {
  const db = getDb();
  await db.transaction('rw', db.moduleProgress, async () => {
    const p = await db.moduleProgress.get(moduleId);
    if (p) await db.moduleProgress.put({ ...p, learn });
  });
}

export async function saveReadState(moduleId: string, read: NonNullable<ModuleProgressRecord['read']>, at: Date = clockNow()): Promise<void> {
  const m = getContent().getModule(moduleId);
  if (!m) return;
  const db = getDb();
  await db.transaction('rw', db.moduleProgress, async () => {
    const p = (await db.moduleProgress.get(moduleId)) ?? freshProgress(m, at);
    await db.moduleProgress.put({ ...p, read, steps: { ...p.steps, read: p.steps.read === 'completed' ? 'completed' : 'in_progress' } });
  });
}

/**
 * Is the step available? Steps unlock in order (pedagogical sequence), all are always visible. 1.6: the
 * conversation is an optional link that is always open.
 */
export function isStepUnlocked(p: ModuleProgressRecord | undefined, step: StepId): boolean {
  if (step === 'learn' || step === 'converse' || isUnlockAll()) return true;
  return p?.steps.learn === 'completed';
}

export async function completeStep(moduleId: string, step: StepId, at: Date = clockNow()): Promise<ModuleProgressRecord> {
  const repo = getContent();
  const m = repo.getModule(moduleId);
  if (!m) throw new Error(`Unknown module ${moduleId}`);
  const db = getDb();
  const today = await todayStudyDate(at);
  const before = (await db.moduleProgress.get(moduleId)) ?? freshProgress(m, at);
  // 1.6 (etapp 2): a day part of step 1. Its words enter the review pool now; the step is done after the last part.
  const lp = step === 'learn' ? before.learnParts : undefined;
  const partWords = lp ? new Set(lp.parts[lp.index] ?? []) : null;
  const lastPart = !lp || lp.index >= lp.parts.length - 1;
  const updated: ModuleProgressRecord = lp && !lastPart
    ? { ...before, learn: undefined, learnParts: { ...lp, index: lp.index + 1, doneDates: [...lp.doneDates, today] }, steps: { ...before.steps, learn: 'in_progress' } }
    : { ...before, ...(lp ? { learnParts: { ...lp, doneDates: [...lp.doneDates, today] } } : {}), steps: { ...before.steps, [step]: 'completed' } };
  await db.moduleProgress.put(updated);
  if (lp && !lastPart) {
    if (before.learn) await addWordsToReview(wordsFromLearn(m.words.filter((w) => partWords!.has(w.senseId)), before.learn, repo), 'module', at, today, (await getSettings()).timeZone);
    emit({ type: 'module_step_completed', moduleId, step });
    await registerLearnPart(moduleId, at);
    return updated;
  }
  emit({ type: 'module_step_completed', moduleId, step });
  // S1: the words enter the review pool as soon as step 1 is done, with the ratings from step 1.
  if (step === 'learn' && updated.learn) {
    const words = partWords ? m.words.filter((w) => partWords.has(w.senseId)) : m.words;
    await addWordsToReview(wordsFromLearn(words, updated.learn, repo), 'module', at, today, (await getSettings()).timeZone);
  }
  const done = updated.steps.learn === 'completed' && updated.steps.read === 'completed';
  if (!done || updated.status === 'completed') return updated;
  // Etapp 11: was it the day's recommended module? Free study (and the learner's own queue) moves neither the
  // turn between the systems nor the focus pattern.
  const recommended = (await pathState(moduleId)).pick === moduleId;
  const completed: ModuleProgressRecord = { ...updated, status: 'completed', completedAt: at.getTime(), completedDate: today, recommended };
  await db.moduleProgress.put(completed);
  emit({ type: 'module_completed', moduleId });
  await registerModuleCompletion(moduleId, at);
  return completed;
}

/**
 * "Dagens modul": a module in progress if there is one (most recently started), then the learner's own
 * queue, then (1.6, etapp 1) the next module on the recommended path: Vardagssvenska and Universitetsord
 * take turns, the other system than the module completed most recently (docs/TRACKS_PLAN.md). Any module
 * can still be opened. Modules outside the path (none today) fall back to the catalogue order.
 */
export async function recommendedModule(): Promise<Module | undefined> {
  const repo = getContent();
  const progress = await getDb().moduleProgress.toArray();
  // 1.6: only the two steps make a module "in progress" – the optional conversation alone does not.
  const inProgress = progress.filter((p) => p.status === 'in_progress' && (p.steps.learn !== 'not_started' || p.steps.read !== 'not_started')).sort((a, b) => b.startedAt - a.startedAt);
  for (const p of inProgress) { const m = repo.getModule(p.moduleId); if (m) return m; }
  // 1.5 (Q6): the learner's own queue comes before the automatic choice.
  const completed = progress.filter((p) => p.status === 'completed');
  const done = new Set(completed.map((p) => p.moduleId));
  const path = await loadTrackPath();
  // 1.12 (etapp 9): a blandmodul in the queue waits until it is open.
  const queued = (await openModuleQueue((id) => !!repo.getModule(id))).filter((id) => isUnlockAll() || !path.isLocked(id, done));
  if (queued.length) return repo.getModule(queued[0]!);
  const next = (await pathState()).pick;
  if (next) return repo.getModule(next);
  const open = repo.modules.filter((m) => !done.has(m.id));
  const placement = await getMeta<PlacementResult>('placement');
  const lvl = levelIndex(placement?.estimatedLevel);
  if (lvl < 0) return open[0];
  return [...open].sort((a, b) => Math.abs(levelIndex(a.level) - lvl) - Math.abs(levelIndex(b.level) - lvl) || a.recommendedOrder - b.recommendedOrder)[0];
}

/**
 * Etapp 11: where the learner stands on the recommended path – the completed modules, the module completed most
 * recently as recommended (it decides the turn), the counters of the focus pattern and the path's module for the
 * day (`pick`, the queue left out). `without`: as if that module were not completed (used when it is completed).
 */
export async function pathState(without?: string): Promise<{ path: import('../content/tracks').TrackPath; done: Set<string>; last: string | undefined; counters: import('../content/tracks').PathCounters; pick: string | undefined }> {
  const repo = getContent();
  const path = await loadTrackPath();
  const settings = await getSettings();
  const completed = (await getDb().moduleProgress.where('status').equals('completed').toArray()).filter((p) => p.moduleId !== without);
  const done = new Set(completed.map((p) => p.moduleId));
  const last = path.lastRecommended(completed);
  const counters = path.countersFrom(completed, settings.focusPathSince);
  // Kapitelprov per underämne (B6): a subject whose chapter test is open or failed waits in the recommendation.
  const blocked = path.chapters ? blockedModules(path.chapters, done, await getSubjectTests()) : new Set<string>();
  const pick = path.recommend(done, last, (id) => !!repo.getModule(id) && !blocked.has(id), 0, counters);
  return { path, done, last, counters, pick };
}

/**
 * Etapp 11: is the module outside the order – not the module the path recommends today? A module in progress or
 * done is never outside (it is shown as it is).
 */
export async function outsideOrder(moduleId: string): Promise<boolean> {
  const p = await getDb().moduleProgress.get(moduleId);
  if (p?.status === 'completed') return false;
  const state = await pathState();
  if (!state.path.placeOf(moduleId)) return false;
  return state.pick !== moduleId;
}

/**
 * 1.12 (etapp 9): is the module a blandmodul that is still locked? A module that is already started or done is
 * never locked (it was opened before, or before 1.12). Developer "unlock all" opens everything.
 */
export async function moduleLock(moduleId: string): Promise<{ locked: boolean; unmet: import('../content/tracks').UnmetRequirement[] }> {
  const path = await loadTrackPath();
  if (!path.isMixed(moduleId) || isUnlockAll()) return { locked: false, unmet: [] };
  const db = getDb();
  const p = await db.moduleProgress.get(moduleId);
  if (p && (p.status === 'completed' || p.steps.learn !== 'not_started' || p.steps.read !== 'not_started')) return { locked: false, unmet: [] };
  const done = new Set((await db.moduleProgress.where('status').equals('completed').primaryKeys()) as string[]);
  const unmet = path.unmetRequirements(moduleId, done);
  return { locked: unmet.length > 0, unmet };
}

/** Recommended prerequisites of a module that are not yet completed. */
export function missingPrerequisites(m: Module, completed: Set<string>): Module[] {
  const repo = getContent();
  return m.prerequisites.filter((id) => !completed.has(id)).map((id) => repo.getModule(id)).filter((x): x is Module => !!x);
}
