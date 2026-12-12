/**
 * Background loading (1.2, docs/PERF_PLAN_1.2.md etapp 1).
 *
 * Until 1.1 the app loaded every lesson (2 021) and the whole dictionary right after start. That kept the
 * main thread busy for many seconds and used ~270 MB of memory. Now only what the learner is likely to
 * need is loaded, in small portions while the browser is idle and never during an exercise session:
 *   1. today's module and the modules in progress (lesson + dictionary entries of their words + pictures);
 *   2. the dictionary entries of cards due today and tomorrow (so that the review works offline).
 * Everything else is loaded on demand, or with "Ladda ner allt för offline" in the settings.
 */
import { getContent } from '../../content/repository';
import { markModuleOffline } from '../../content/offlineModules';
import { recommendedModule } from '../../modules/moduleService';
import { getDb } from '../../storage/db';
import { warmDictionaryIndex } from '../../dictionary/dictionaryService';
import { isFocusRoute, parseHash } from './router';
import { prefetchModuleVisuals } from './useModuleBody';

export type Task = () => Promise<unknown>;

type IdleWindow = Window & { requestIdleCallback?: (cb: (d: { timeRemaining(): number }) => void, o?: { timeout: number }) => number };

/** Time to wait while a session is shown before trying again. */
const FOCUS_RETRY_MS = 3000;

/**
 * Run tasks one at a time, each in its own idle period, skipping ahead while an exercise session is shown.
 * Returns a promise that resolves when all tasks have run (failures are ignored: they load again on demand).
 */
export function runIdle(tasks: Task[], opts: { onProgress?: (done: number, total: number) => void; ignoreFocus?: boolean } = {}): Promise<void> {
  const w = window as IdleWindow;
  let i = 0;
  return new Promise((resolve) => {
    const next = () => {
      if (i >= tasks.length) { resolve(); return; }
      if (!opts.ignoreFocus && isFocusRoute(parseHash(location.hash))) { setTimeout(schedule, FOCUS_RETRY_MS); return; }
      const task = tasks[i++]!;
      task().catch(() => undefined).finally(() => { opts.onProgress?.(i, tasks.length); schedule(); });
    };
    const schedule = () => {
      if (w.requestIdleCallback) w.requestIdleCallback(next, { timeout: 2000 });
      else setTimeout(next, 120); // Safari before 18
    };
    schedule();
  });
}

/** Load a lesson and the dictionary entries of its words, then its pictures. */
export function moduleTask(id: string): Task {
  return () => {
    const repo = getContent();
    const m = repo.getModule(id);
    if (!m) return Promise.resolve();
    return repo.loadModuleBody(id)
      .then(() => repo.ensureSenses(m.words.map((w) => w.senseId)))
      .then(() => { markModuleOffline(id); prefetchModuleVisuals(id); });
  };
}

/** What to load after start: the modules the learner works on and the words they will review soon. */
export async function priorityTasks(now = Date.now()): Promise<Task[]> {
  const repo = getContent();
  const db = getDb();
  const modules: string[] = [];
  const rec = await recommendedModule().catch(() => undefined);
  if (rec) modules.push(rec.id);
  const started = await db.moduleProgress.where('status').equals('in_progress').toArray().catch(() => []);
  for (const p of started) if (!modules.includes(p.moduleId) && repo.getModule(p.moduleId)) modules.push(p.moduleId);
  const due = await db.cards.where('due').belowOrEqual(now + 2 * 86_400_000).toArray().catch(() => []);
  const senses = [...new Set(due.map((c) => c.senseId))];
  const tasks: Task[] = modules.map(moduleTask);
  // Dictionary entries for the review, in portions of 25 senses (usually only a few files each).
  for (let k = 0; k < senses.length; k += 25) { const part = senses.slice(k, k + 25); tasks.push(() => repo.ensureSenses(part)); }
  return tasks;
}

let started = false;
/** Called once after start (App). */
export function prefetchAfterStart(): void {
  if (started) return;
  started = true;
  setTimeout(() => { void priorityTasks().then((t) => runIdle([() => import('../art/Art'), ...t])).then(() => warmDictionaryIndex()); }, 1500);
}

/** "Ladda ner allt för offline": every lesson and every dictionary file, in portions, with progress. */
export function downloadEverything(onProgress: (done: number, total: number) => void): Promise<void> {
  const repo = getContent();
  const tasks: Task[] = [
    ...repo.dictionaryFiles().map((f) => () => repo.ensureFile(f)),
    ...repo.modules.map((m) => () => repo.loadModuleBody(m.id).then(() => markModuleOffline(m.id))),
    () => import('../wordArt/render'),
    () => import('../art/Art'),
  ];
  return runIdle(tasks, { onProgress, ignoreFocus: true });
}
