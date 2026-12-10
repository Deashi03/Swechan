/**
 * Study-date utilities.
 *
 * A "study date" is a calendar date string `YYYY-MM-DD` in the user's study
 * time zone (device local time by default, or a fixed IANA zone from
 * settings). 1.0: the study day starts at `sessionConfig.dayStartHour` (04:00)
 * local time, so 01:30 on 3 March belongs to the study date 2 March. All day arithmetic is done on these strings via UTC-noon
 * anchors, so daylight-saving transitions can never make a day 23 or 25 hours
 * long or skip/duplicate a date.
 */
import { sessionConfig } from '../config/appConfig';

export type StudyDate = string; // YYYY-MM-DD

const DATE_RE = /^\d{4}-\d{2}-\d{2}$/;

export function isStudyDate(value: string): value is StudyDate {
  return DATE_RE.test(value);
}

const formats = new Map<string, Intl.DateTimeFormat>();
function formatFor(timeZone?: string | null): Intl.DateTimeFormat {
  const key = timeZone ?? '';
  let f = formats.get(key);
  if (!f) {
    f = new Intl.DateTimeFormat('en-CA', { timeZone: timeZone ?? undefined, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', hourCycle: 'h23' });
    formats.set(key, f);
  }
  return f;
}

/**
 * The study date of `instant` in `timeZone` (undefined/null = device local zone). Before
 * `dayStartHour` local time the instant still belongs to the previous date. The local hour is read
 * from the calendar, so the boundary stays at 04:00 also on the nights the clocks change.
 */
export function toStudyDate(instant: Date, timeZone?: string | null, dayStartHour: number = sessionConfig.dayStartHour): StudyDate {
  const parts = formatFor(timeZone).formatToParts(instant);
  const get = (t: string) => parts.find((p) => p.type === t)?.value ?? '';
  const date = `${get('year')}-${get('month')}-${get('day')}`;
  return Number(get('hour')) < dayStartHour ? addDays(date, -1) : date;
}

function anchor(date: StudyDate): number {
  const [y, m, d] = date.split('-').map(Number) as [number, number, number];
  return Date.UTC(y, m - 1, d, 12, 0, 0);
}

export function addDays(date: StudyDate, days: number): StudyDate {
  const t = new Date(anchor(date) + days * 86_400_000);
  return t.toISOString().slice(0, 10);
}

/** Whole days from `a` to `b` (b - a). */
export function diffDays(a: StudyDate, b: StudyDate): number {
  return Math.round((anchor(b) - anchor(a)) / 86_400_000);
}

/** Inclusive list of dates from `from` to `to`. Empty if from > to. */
export function dateRange(from: StudyDate, to: StudyDate): StudyDate[] {
  const out: StudyDate[] = [];
  for (let d = from; diffDays(d, to) >= 0; d = addDays(d, 1)) out.push(d);
  return out;
}

/** Monday-based week (ISO) containing `date`. */
export function weekOf(date: StudyDate): StudyDate[] {
  const dow = new Date(anchor(date)).getUTCDay(); // 0 = Sunday
  const mondayOffset = (dow + 6) % 7;
  const monday = addDays(date, -mondayOffset);
  return Array.from({ length: 7 }, (_, i) => addDays(monday, i));
}

export function weekdayShortSv(date: StudyDate): string {
  return ['sö', 'må', 'ti', 'on', 'to', 'fr', 'lö'][new Date(anchor(date)).getUTCDay()]!;
}
