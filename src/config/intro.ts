/**
 * 1.20 (planen "Plan för introduktion och tutorial i Swechan", produktägaren 19 december): while the introduction
 * was developed it was shown at EVERY start of the app, any day, so that the product owner could see it and
 * improve it. 1.20.15 (23 December): he said the app is ready to be given, so `released` is true: the introduction
 * is shown once, at the first start (the parcel on Christmas Eve, config/gift.ts), and never again by itself.
 *
 * Shown every start = the parcel, then the tour. Progress, onboarding and the placement are left alone on a phone
 * that has been started before.
 */
export const introConfig = {
  /** false: under development, shown at every start. true: ready to be given, shown once. */
  released: true as boolean,
};

let testOverride: boolean | null = null;
/** Test hook: null = follow the configuration (tests default to "released", the behaviour of the finished app). */
export const setIntroEveryStartForTests = (v: boolean | null) => { testOverride = v; };

/**
 * Whether the introduction is shown at every start. The scripts that drive the built app (e2e, measurements) turn
 * it off with localStorage `swechan.intro = "off"`, which has no effect once the introduction is released.
 */
export function introEveryStart(): boolean {
  if (testOverride !== null) return testOverride;
  if (import.meta.env.MODE === 'test') return false;
  if (introConfig.released) return false;
  try { return localStorage.getItem('swechan.intro') !== 'off'; } catch { return true; }
}

/**
 * 1.20.3: the introduction cannot be skipped in the app. The scripts that drive the built app for other things
 * (e2e, measurements) open the parcel without it with localStorage `swechan.tour = "off"`.
 */
export function tourOffForScripts(): boolean {
  if (import.meta.env.MODE === 'test') return false;
  try { return localStorage.getItem('swechan.tour') === 'off'; } catch { return false; }
}
