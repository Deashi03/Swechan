/**
 * Central, non-UI configuration. Pedagogical and gamification rules live
 * here (or in user settings) — never hard-coded inside components.
 */
export const APP_VERSION = '1.20.17';

/**
 * Development-phase switches (decided with the product owner in 0.3.1).
 * resetProgressOnUpdate: every new APP_VERSION starts all users from zero
 *   (a restore point is saved first). Off from 1.5 (product owner's decision 12 December, Q1):
 *   progress is kept between versions; "Nollställ all progression" in the developer tools remains.
 * toolsEnabled: shows the developer tools (time travel, unlock, shortcuts).
 */
export const devConfig = {
  resetProgressOnUpdate: false,
  toolsEnabled: true,
} as const;

export const streakConfig = {
  /** Freezes a brand-new user starts with. */
  initialFreezes: 1,
  /** Maximum freezes that can be stored. */
  maxFreezes: 2,
  /** A new freeze is earned after this many completed study days. */
  earnFreezeEveryCompletedDays: 7,
} as const;
export type StreakConfig = { initialFreezes: number; maxFreezes: number; earnFreezeEveryCompletedDays: number };

export const sessionConfig = {
  /**
   * Default number of review tasks in the daily session (user-adjustable). 1.6 (docs/TRACKS_PLAN.md, fråga 12):
   * with ten new words a day the review grows to ~116 words a day after a year and ~218 after three, so the
   * default is 250 – the cap only guards against a single unreasonable day. A value the learner set stays.
   */
  defaultDailyReviewCount: 250,
  minDailyReviewCount: 10,
  maxDailyReviewCount: 250,
  /** Review debt (due cards not covered by today's session) above which we suggest adjusting pace. */
  debtWarningThreshold: 40,
  /**
   * 1.0: a study day starts at `dayStartHour` local time (04:00 in 1.0, 03:00 since 1.18), not at midnight (as in the Japanese app). Practising
   * at 01:00 still counts for the evening before, for the streak, the daily session and "i morgon".
   * 1.17 (del 2, D4): 03:00, the same hour as the daily greeting – one rule for everything.
   */
  dayStartHour: 3,
} as const;

export const learnConfig = {
  /** Words introduced per mini-batch in step 1. */
  batchSize: 5,
  /** Attempts before the correct answer is shown. */
  maxAttempts: 2,
  /** Number of options in multiple choice exercises. */
  choiceCount: 4,
  /**
   * 1.6 (etapp 2): at most this many new words a day in one module. A longer module is learned over several
   * days in equal parts (16 words → 8 + 8). Words that already have a review card are not new.
   */
  maxNewWordsPerDay: 10,
} as const;

/**
 * 1.6 (etapp 3, docs/TRACKS_PLAN.md "Textrepetition"): after the day's word review the learner reads an earlier
 * module's text again and answers three of its questions. The text is drawn at random, weighted towards texts
 * that contain words she has answered wrong in the review lately.
 */
export const textReviewConfig = {
  /** Every earlier text has this weight, so that any of them can come. */
  baseWeight: 1,
  /** Added per word of the text answered wrong in the review within `windowDays`. */
  weightPerHardWord: 2,
  /** A word answered wrong today counts this many times. */
  todayFactor: 2,
  /** At most this many words count, so that no text is more than 1 + 2 × 4 = 9 times as likely as another. */
  maxHardWords: 4,
  windowDays: 30,
  /** A text shown within this many days is not chosen again. */
  restDays: 14,
  /** Below this many texts to choose from, the one shown longest ago (or never) is chosen instead. */
  minPool: 15,
  /** Questions asked from the text's five; first those answered wrong the previous time. */
  questions: 3,
} as const;

export const repetitionConfig = {
  requestRetention: 0.9,
  maximumIntervalDays: 3650,
  /** Card stability (days) required for "långsiktigt befäst". */
  consolidatedStabilityDays: 21,
  /**
   * Meningsbanken (24 december): the repetition picks the word's sentences from the bank by stability. Off until the
   * update with the example sentences is released after the code freeze (produktägaren: julafton kl. 15). The
   * reviewed wrong options of the gap question work regardless (they are released at once, 24 december).
   */
  useSentenceBank: false,
} as const;

export const externalLinks = {
  chatgpt: 'https://chatgpt.com/',
} as const;

/**
 * Fixed "Dagens svenska ord" on given days of the year (`MM-DD` → senseId).
 * Every other day the word is picked deterministically from the dictionary.
 */
export const wordOfTheDayConfig: { fixed: Record<string, string> } = {
  fixed: {
    /** Julafton. */
    '12-24': 's.god-jul.1',
  },
};
