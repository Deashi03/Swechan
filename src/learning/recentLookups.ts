/** 1.5 (Q10): the ten words looked up most recently in the dictionary, newest first. Stored in meta (follows the backup). */
import { getMeta, setMeta } from '../storage/db';

export const RECENT_MAX = 10;

export async function getRecentLookups(): Promise<string[]> {
  return (await getMeta<string[]>('recentLookups')) ?? [];
}

export function withLookup(list: readonly string[], entryId: string): string[] {
  return [entryId, ...list.filter((id) => id !== entryId)].slice(0, RECENT_MAX);
}

export async function addRecentLookup(entryId: string): Promise<void> {
  const list = await getRecentLookups();
  if (list[0] === entryId) return;
  await setMeta('recentLookups', withLookup(list, entryId));
}

export async function clearRecentLookups(): Promise<void> {
  await setMeta('recentLookups', []);
}
