import { getSettings } from '../storage/settings';
import { toStudyDate, type StudyDate } from './date';

/** Injectable clock so tests (and future "time travel" debugging) can control "now". */
let offsetMs = 0;
const realNow = () => new Date(Date.now() + offsetMs);
let nowFn: () => Date = realNow;
export const now = () => nowFn();
export function setClockForTests(fn: (() => Date) | null) { nowFn = fn ?? realNow; }
/** Developer time travel: shift the app clock by whole days. */
const clockListeners = new Set<() => void>();
/** 1.18.8: screens that show "today" hear at once when the developer clock moves (not after a minute). */
export function onClockChange(fn: () => void): () => void { clockListeners.add(fn); return () => { clockListeners.delete(fn); }; }
export function setClockOffsetDays(days: number) {
  const next = days * 86_400_000;
  if (next === offsetMs) return;
  offsetMs = next;
  for (const fn of clockListeners) fn();
}
export function clockOffsetDays(): number { return Math.round(offsetMs / 86_400_000); }

export async function todayStudyDate(at: Date = now()): Promise<StudyDate> {
  const s = await getSettings();
  return toStudyDate(at, s.timeZone);
}
