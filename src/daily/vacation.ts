/**
 * 1.18 (del 5, Q3): vacation mode. "Jag är borta till och med den 4 januari": the days away keep the streak
 * without using freezes, and the words that fell due meanwhile are spread over the first week back instead of
 * all coming on the first day. Stored in meta `vacation` (follows the backup).
 */
import { addDays, diffDays, type StudyDate } from '../lib/date';
import { getDb, getMeta, setMeta } from '../storage/db';
import type { ReviewCardRecord } from '../storage/types';

export type Vacation = { from: StudyDate; until: StudyDate; setAt: number; spread?: boolean };
export const VACATION_MAX_DAYS = 60;
export const SPREAD_DAYS = 7;
const DAY_MS = 86_400_000;

export const getVacation = () => getMeta<Vacation>('vacation');

/** Away from `from` (normally tomorrow, or today if nothing is done today) up to and including `until`. */
export async function startVacation(from: StudyDate, until: StudyDate, now = Date.now()): Promise<Vacation> {
  const last = diffDays(from, until) > VACATION_MAX_DAYS ? addDays(from, VACATION_MAX_DAYS) : until;
  const v: Vacation = { from, until: diffDays(from, last) < 0 ? from : last, setAt: now };
  await setMeta('vacation', v);
  return v;
}

/** Back early: the vacation ends yesterday, so today counts as usual. */
export async function endVacation(today: StudyDate): Promise<void> {
  const v = await getVacation();
  if (!v) return;
  if (diffDays(v.from, today) <= 0) { await getDb().meta.delete('vacation'); return; }
  await setMeta('vacation', { ...v, until: addDays(today, -1) });
}

export function isAway(v: Vacation | undefined, date: StudyDate): boolean {
  return !!v && diffDays(v.from, date) >= 0 && diffDays(date, v.until) >= 0;
}

/** Ongoing or coming (shown in Settings and on the home screen). */
export function activeVacation(v: Vacation | undefined, today: StudyDate): Vacation | undefined {
  return v && diffDays(today, v.until) >= 0 ? v : undefined;
}

/**
 * The cards due at `now`, most overdue first, spread evenly over SPREAD_DAYS days: the first part stays due today,
 * the rest is moved one day at a time. Pure: returns the cards that change.
 */
export function spreadDue(cards: readonly ReviewCardRecord[], now: number): ReviewCardRecord[] {
  const due = cards.filter((c) => c.due <= now).sort((a, b) => a.due - b.due || a.id.localeCompare(b.id));
  const n = due.length;
  return due.flatMap((c, i) => {
    const day = Math.floor((i * SPREAD_DAYS) / n);
    return day > 0 ? [{ ...c, due: now + day * DAY_MS }] : [];
  });
}

/** Run once, on the first day back after the vacation. */
export async function spreadAfterVacation(today: StudyDate, now: number): Promise<number> {
  const v = await getVacation();
  if (!v || v.spread || diffDays(v.until, today) <= 0) return 0;
  const db = getDb();
  const moved = spreadDue(await db.cards.toArray(), now);
  await db.transaction('rw', db.cards, db.meta, async () => {
    if (moved.length) await db.cards.bulkPut(moved);
    await db.meta.put({ key: 'vacation', value: { ...v, spread: true } });
  });
  return moved.length;
}
