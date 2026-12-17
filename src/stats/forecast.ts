/**
 * 1.5 (Q2, "som i japanska appen"): how many words the review will hold in the coming days, and roughly how
 * long tomorrow's review takes. Read through the due index, so it never reads the whole card table.
 */
import { getContent } from '../content/repository';
import { addDays, diffDays, toStudyDate, type StudyDate } from '../lib/date';
import { now as clockNow } from '../lib/clock';
import { getDb } from '../storage/db';
import { getSettings } from '../storage/settings';
import type { DailySessionRecord, ReviewEventRecord } from '../storage/types';

export type Forecast = {
  /** Words due per study day, from today (index 0) and six days ahead. Overdue words count for today. */
  days: { date: StudyDate; count: number }[];
  /** Tomorrow's review: the words that will be planned (at most the daily cap) and those that must wait. */
  tomorrow: { words: number; waiting: number; minutes: number };
  /** 1.17: the measured seconds per task (computeForecast only), for "ungefär 6 min" on the home screen. */
  secondsPerTask?: number;
};

/** Seconds a review task takes when there is no history to measure from. */
export const DEFAULT_SECONDS_PER_TASK = 15;

/**
 * The learner's own pace: the median time between two answers in the same review session (gaps over two
 * minutes are breaks, not answers), from the last two weeks.
 */
export function secondsPerTask(events: Pick<ReviewEventRecord, 'at' | 'phase'>[]): number {
  const times = events.filter((e) => e.phase !== 'learn').map((e) => e.at).sort((a, b) => a - b);
  const gaps: number[] = [];
  for (let i = 1; i < times.length; i++) {
    const g = (times[i]! - times[i - 1]!) / 1000;
    if (g > 1 && g < 120) gaps.push(g);
  }
  if (gaps.length < 10) return DEFAULT_SECONDS_PER_TASK;
  gaps.sort((a, b) => a - b);
  return gaps[Math.floor(gaps.length / 2)]!;
}

/** Pure part: due dates per card → words per day, and tomorrow's plan under the daily cap. */
export function forecastFrom(input: {
  dueDates: { id: string; date: StudyDate }[];
  today: StudyDate;
  /** Cards still to be answered in today's plan: they are done today, so they do not roll over. */
  remainingToday: Set<string>;
  cap: number;
  secondsPerTask: number;
}): Forecast {
  const days = Array.from({ length: 7 }, (_, i) => ({ date: addDays(input.today, i), count: 0 }));
  let tomorrow = 0;
  for (const c of input.dueDates) {
    const idx = Math.max(0, diffDays(input.today, c.date));
    if (idx < 7) days[idx]!.count++;
    // Tomorrow's review: everything due by tomorrow that today's plan does not take care of.
    if (idx <= 1 && !input.remainingToday.has(c.id)) tomorrow++;
  }
  const words = Math.min(input.cap, tomorrow);
  return { days, tomorrow: { words, waiting: tomorrow - words, minutes: Math.max(words ? 1 : 0, Math.round((words * input.secondsPerTask) / 60)) } };
}

export async function computeForecast(day: DailySessionRecord, at: Date = clockNow()): Promise<Forecast> {
  const db = getDb();
  const settings = await getSettings();
  const repo = getContent();
  const today = day.date;
  // Eight days ahead covers the week in any time zone; overdue cards have smaller due times and are included.
  const bound = at.getTime() + 8 * 86_400_000;
  const cards = await db.cards.where('due').below(bound).toArray();
  const dueDates = cards.filter((c) => repo.hasSense(c.senseId)).map((c) => ({ id: c.id, date: toStudyDate(new Date(c.due), settings.timeZone) }));
  const events = await db.reviewEvents.where('date').aboveOrEqual(addDays(today, -14)).toArray();
  const sec = secondsPerTask(events);
  return {
    ...forecastFrom({ dueDates, today, remainingToday: new Set(day.reviewPlan.slice(day.reviewIndex)), cap: settings.dailyReviewCount, secondsPerTask: sec }),
    secondsPerTask: sec,
  };
}
