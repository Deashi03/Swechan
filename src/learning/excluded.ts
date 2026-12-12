/**
 * 1.5 (Q8, produktägarens beslut 12 december): words the learner does not want to study. A word can be
 * marked in the word card ("Studera inte det här ordet") or taken out of the review from the dictionary
 * ("Ta bort ur repetitionen", after a warning that it may be forgotten). Excluded words are left out of new
 * module sessions and never get a review card; a removed card is kept in the list, so that "Ångra" in
 * Inställningar gives it back with its schedule and history. Stored in meta, so it follows the backup.
 */
import { getDb, getMeta, setMeta } from '../storage/db';
import type { ReviewCardRecord } from '../storage/types';
import { now as clockNow } from '../lib/clock';

export type ExcludedWord = { senseId: string; at: number; card?: ReviewCardRecord };

export async function getExcluded(): Promise<ExcludedWord[]> {
  return (await getMeta<ExcludedWord[]>('excludedWords')) ?? [];
}

export async function excludedSet(): Promise<Set<string>> {
  return new Set((await getExcluded()).map((w) => w.senseId));
}

/** Take a word out of study: its review card (if any) is removed and kept for undo, and it leaves today's plan. */
export async function excludeWord(senseId: string, at: Date = clockNow()): Promise<void> {
  const db = getDb();
  await db.transaction('rw', db.cards, db.meta, db.dailySessions, async () => {
    const list = await getExcluded();
    if (list.some((w) => w.senseId === senseId)) return;
    const card = await db.cards.get(senseId);
    if (card) await db.cards.delete(senseId);
    // The word leaves the part of today's review that is still ahead (and the retries), so the session never
    // waits for a card that is gone.
    for (const day of await db.dailySessions.toArray()) {
      if (day.completedAt && day.reviewIndex >= day.reviewPlan.length) continue;
      const ahead = day.reviewPlan.slice(day.reviewIndex);
      const retryAhead = (day.retryPlan ?? []).slice(day.retryIndex ?? 0);
      if (!ahead.includes(senseId) && !retryAhead.includes(senseId)) continue;
      const reviewPlan = [...day.reviewPlan.slice(0, day.reviewIndex), ...ahead.filter((id) => id !== senseId)];
      const retryPlan = [...(day.retryPlan ?? []).slice(0, day.retryIndex ?? 0), ...retryAhead.filter((id) => id !== senseId)];
      const done = day.reviewIndex >= reviewPlan.length && !day.reviewCompletedAt && reviewPlan.length > 0;
      await db.dailySessions.put({ ...day, reviewPlan, retryPlan, reviewTarget: Math.min(day.reviewTarget, reviewPlan.length), ...(done ? { reviewCompletedAt: at.getTime() } : {}) });
    }
    await setMeta('excludedWords', [...list, { senseId, at: at.getTime(), ...(card ? { card } : {}) }]);
  });
}

/** Undo: the word can be studied again, and a removed card comes back as it was. */
export async function includeWord(senseId: string): Promise<void> {
  const db = getDb();
  await db.transaction('rw', db.cards, db.meta, async () => {
    const list = await getExcluded();
    const hit = list.find((w) => w.senseId === senseId);
    if (!hit) return;
    if (hit.card && !(await db.cards.get(senseId))) await db.cards.put(hit.card);
    await setMeta('excludedWords', list.filter((w) => w.senseId !== senseId));
  });
}
