/**
 * 1.5 (Q6): the learner's own module queue ("Min kö"). Modules put there are recommended before the
 * automatic choice, in the learner's order; a completed module leaves the queue by itself (it is skipped
 * and dropped from the list when the next one is added). A module that is already started is always continued first. Stored in meta (follows the backup).
 */
import { resolveModuleAlias } from '../content/moduleAliases';
import { getDb, getMeta, setMeta } from '../storage/db';

export const QUEUE_MAX = 20;

/** The stored queue, with old module IDs (1.9, etapp 6) read as the module they point to. */
export async function getModuleQueue(): Promise<string[]> {
  return [...new Set(((await getMeta<string[]>('moduleQueue')) ?? []).map(resolveModuleAlias))];
}

export async function addToModuleQueue(moduleId: string): Promise<void> {
  const q = await getModuleQueue();
  if (q.includes(moduleId)) return;
  const done = new Set((await getDb().moduleProgress.where('status').equals('completed').primaryKeys()) as string[]);
  await setMeta('moduleQueue', [...q.filter((id) => !done.has(id)), moduleId].slice(-QUEUE_MAX));
}

export async function removeFromModuleQueue(moduleId: string): Promise<void> {
  await setMeta('moduleQueue', (await getModuleQueue()).filter((id) => id !== moduleId));
}

/** Moves a module one step up (-1) or down (+1) in the queue. */
export async function moveInModuleQueue(moduleId: string, dir: -1 | 1): Promise<void> {
  const q = await getModuleQueue();
  const i = q.indexOf(moduleId);
  const j = i + dir;
  if (i < 0 || j < 0 || j >= q.length) return;
  [q[i], q[j]] = [q[j]!, q[i]!];
  await setMeta('moduleQueue', q);
}

/**
 * The queue without completed modules and ids that no longer exist. An old module ID (1.9, etapp 6) counts
 * as the module it points to now. Read-only, so it is safe in live queries.
 */
export async function openModuleQueue(exists: (id: string) => boolean): Promise<string[]> {
  const q = await getModuleQueue();
  if (!q.length) return q;
  const done = new Set((await getDb().moduleProgress.where('status').equals('completed').primaryKeys()) as string[]);
  return q.filter((id) => exists(id) && !done.has(id));
}
