/**
 * 1.17 (del 2, välkomsthälsningen, D4): Jonathan welcomes Urara as the first screen once a day, the first time
 * the app is opened after 03:00 (the start of the study day, sessionConfig.dayStartHour). Remembered on this
 * phone, like the home moments; not user data.
 */
const KEY = 'swechan.greeted';

export function greetingDue(today: string): boolean {
  try { return localStorage.getItem(KEY) !== today; } catch { return false; }
}

export function markGreeted(today: string): void {
  try { localStorage.setItem(KEY, today); } catch { /* private mode: no greeting then */ }
}
