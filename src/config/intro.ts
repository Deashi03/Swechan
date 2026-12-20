/**
 * 1.20 (planen "Plan för introduktion och tutorial i Swechan", produktägaren 19 december): while the introduction
 * is being developed it is shown at EVERY start of the app, any day, so that the product owner can see it and
 * improve it. When he says the app is ready to be given, `released` is set to true: from then on the introduction
 * is shown once, at the first start (the parcel on Christmas Eve, config/gift.ts), and never again by itself.
 *
 * Shown every start = the parcel, then the tour. Progress, onboarding and the placement are left alone on a phone
 * that has been started before.
 */
export const introConfig = {
  /** false: under development, shown at every start. true: ready to be given, shown once. */
  released: false,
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

/**
 * 1.20.11 (produktägaren 20 december): a temporary "Skippa tutorial" button in every bubble, for the days before
 * the app is given. TO REMOVE IT (the update of 24 December with the example sentences and the chapter tests'
 * content does this): set `TEMPORARY_SKIP_BUTTON` to false. Nothing else is needed; the button, its test
 * (src/v120intro.test.tsx, "1.20.11") and this block can then be deleted at leisure.
 */
export const TEMPORARY_SKIP_BUTTON = true;
let skipOverride: boolean | null = null;
/** Test hook: null = follow the configuration (tests default to "no button", the behaviour of the finished app). */
export const setIntroSkipForTests = (v: boolean | null) => { skipOverride = v; };
export function introSkipAllowed(): boolean {
  if (skipOverride !== null) return skipOverride;
  if (import.meta.env.MODE === 'test') return false;
  return TEMPORARY_SKIP_BUTTON;
}
