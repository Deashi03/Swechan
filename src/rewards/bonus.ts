/** 1.18 (del 4, R10): the week's bonus question – on one day of each week (a different day every week), once. */
import { hashString } from '../lib/random';
import { weekOf } from '../lib/date';
import { getMeta, setMeta } from '../storage/db';

/** The day of the week the bonus question shows up, from Monday to Saturday so a whole day remains for it. */
export function bonusDay(today: string): string {
  const week = weekOf(today);
  return week[hashString(`bonus:${week[0]}`) % 6]!;
}

export function bonusDue(today: string, doneWeek: string | undefined): boolean {
  return today >= bonusDay(today) && doneWeek !== weekOf(today)[0];
}

export async function isBonusDue(today: string): Promise<boolean> {
  return bonusDue(today, await getMeta<string>('bonusWeek'));
}

export async function markBonusDone(today: string): Promise<void> {
  await setMeta('bonusWeek', weekOf(today)[0]!);
}
