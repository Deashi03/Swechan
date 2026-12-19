/**
 * User data model (stored locally in IndexedDB).
 * Content (words, modules) is NEVER copied into user data – records refer to
 * content by stable ids (senseId, moduleId). This keeps user progress intact
 * when content is corrected or reorganised.
 */
import type { Level } from '../content/schema';
import type { StudyDate } from '../lib/date';

/** Knowledge dimensions that are scheduled separately. */
export type Dimension = 'meaning' | 'spelling' | 'inflection';
export const DIMENSIONS: readonly Dimension[] = ['meaning', 'spelling', 'inflection'];

export type Rating = 'again' | 'hard' | 'good' | 'easy';

/** Algorithm-specific memory state, opaque to everything except the scheduler. */
export type SchedulerState = {
  algorithm: 'fsrs';
  stability: number;
  difficulty: number;
  state: number;
  scheduledDays: number;
  learningSteps: number;
  reps: number;
  lapses: number;
  /** ms epoch */
  lastReview?: number;
};

/**
 * 1.3 (docs/REPETITION_PLAN_1.3.md): the skills a word is proven in. They share one schedule per sense;
 * the skills take turns in the review (`pickSkill` in repetition/engine.ts).
 *   text    – understands the word in writing (word → meaning, meaning → word, picture, sentence, nuance)
 *   listen  – understands it when it is read aloud
 *   write   – writes it from the Japanese meaning (active words)
 *   inflect – writes the right form in a sentence (active words that inflect)
 */
export type Skill = 'text' | 'listen' | 'write' | 'inflect';
export const SKILLS: readonly Skill[] = ['text', 'listen', 'write', 'inflect'];

/** When a skill was last proven (`ok`) and last missed (`miss`) in a real review (ms epoch). */
export type SkillEvidence = { ok?: number; miss?: number };

export type ReviewCardRecord = {
  /** 1.3 (db v3): one card per sense, so the id is the senseId. (v1–v2: `${senseId}|${dimension}`.) */
  id: string;
  senseId: string;
  /** 1.3: active words are to be understood, written and (if they inflect) inflected; passive words understood. */
  track: 'active' | 'passive';
  /** Study date when the card entered the review pool (step 1 done / personal word learned). */
  createdDate: StudyDate;
  createdAt: number;
  /** ms epoch of next due time (indexed). */
  due: number;
  sched: SchedulerState;
  source: 'module' | 'personal';
  /** 1.3: proof per skill from real reviews. */
  skills: Partial<Record<Skill, SkillEvidence>>;
  /** 1.3: the ratings of the last five real reviews, oldest first (problem words, 5.7). */
  recent: Rating[];
  /** 1.3: number of real reviews (the first two have their own scheduling rules, 5.4). */
  reviews: number;
  /** 1.3: exercise type and skill of the last real review (no type twice in a row; the retry tests the same skill). */
  lastType?: string;
  lastSkill?: Skill;
};

export type ExercisePhase = 'learn' | 'review' | 'extra';

export type ReviewEventRecord = {
  id?: number;
  cardId?: string;
  senseId: string;
  dimension: Dimension;
  exerciseType: string;
  phase: ExercisePhase;
  correct: boolean;
  attempts: number;
  rating?: Rating;
  at: number;
  date: StudyDate;
  /** Next due time the scheduler assigned (review phases). */
  nextDue?: number;
  /** For choice exercises: the sense the learner wrongly picked. */
  confusedWithSenseId?: string;
  /** 1.0: response time in ms (choice and listening exercises; never for typing). */
  ms?: number;
  /** 1.0: the hint was opened before the right answer. */
  hinted?: boolean;
  /** 1.0: a retry ("omprov") in the same session – logged, but it does not change the schedule. */
  retry?: boolean;
  /** 1.1: the meaning card was passed because the word was spelled right on the first try (not answered itself). */
  implied?: boolean;
  /** 1.3 measuring points (docs/REPETITION_PLAN_1.3.md 5.10): the skill tested, the model's recall chance just
   * before the answer, stability and difficulty before it, and whole days since the previous review. */
  skill?: Skill;
  predicted?: number;
  stabilityBefore?: number;
  difficultyBefore?: number;
  elapsedDays?: number;
  /** 1.3: a word met again in a new module was tested before it was presented (5.6); counts as a review. */
  probe?: boolean;
};

export type StepId = 'learn' | 'read' | 'converse';
export const STEP_IDS: readonly StepId[] = ['learn', 'read', 'converse'];
export type StepStatus = 'not_started' | 'in_progress' | 'completed';

export type LearnPlanItem =
  | { kind: 'intro'; senseId: string; batch?: number }
  | { kind: 'exercise'; senseId: string; exerciseType: string; dimension: Dimension; retry?: boolean; batch?: number; /** 1.0: the other words of a drag-to-meaning exercise. */ partners?: string[];
      /** 1.3: a word that already has a review card is tested first, without its word card (5.6). */ probe?: boolean;
      /** 1.3: what follows a probe – one context question when it was right, the word as new when it was wrong. */ onRight?: LearnPlanItem[]; onWrong?: LearnPlanItem[] };

/** Outcome of a sense/dimension during an introduction session. */
export type LearnOutcome = 'first' | 'retry' | 'failed';

export type LearnSessionState = {
  seed: number;
  plan: LearnPlanItem[];
  index: number;
  /** key `${senseId}|${dimension}` */
  results: Record<string, LearnOutcome>;
  /** 1.3: words marked "Jag kan redan det här ordet" (first rating Easy). */
  known?: string[];
};

export type ModuleProgressRecord = {
  moduleId: string;
  contentVersion: number;
  status: 'in_progress' | 'completed';
  startedAt: number;
  completedAt?: number;
  completedDate?: StudyDate;
  steps: Record<StepId, StepStatus>;
  learn?: LearnSessionState;
  read?: { answers: Record<string, boolean>; questionIndex: number; textRead: boolean };
  /**
   * 1.6 (etapp 2, docs/TRACKS_PLAN.md): a module with more than ten new words is learned over several days,
   * at most ten new words a day. `parts` holds the senseIds of each day's part (fixed when step 1 starts),
   * `index` the part in progress and `doneDates` the study date each finished part was done. The words of a
   * part enter the review pool when the part is done. Missing = one part (all modules before 1.6).
   */
  learnParts?: { parts: string[][]; index: number; doneDates: StudyDate[] };
  /**
   * Etapp 11: the module was completed as the day's recommended module. false = free study (or the learner's own
   * queue), which moves neither the turn between the systems nor the focus pattern. Missing = recommended
   * (all modules before etapp 11).
   */
  recommended?: boolean;
};

export type DailySessionRecord = {
  date: StudyDate;
  reviewTarget: number;
  /** Card ids planned for today's mandatory review, fixed when the day starts. */
  reviewPlan: string[];
  reviewIndex: number;
  reviewCompletedAt?: number;
  /** True if there were no earlier-learned words to review today. */
  noReviewMaterial: boolean;
  /** Modules completed on this date. */
  modulesCompleted: string[];
  completedAt?: number;
  extraReviewsDone: number;
  /**
   * 1.0 (db v2): retries after today's plan. A card answered wrong comes back until it is answered
   * right; only the first answer changed its schedule. "Öva igen" also adds a card here.
   */
  retryPlan: string[];
  retryIndex: number;
  /** 1.6 (etapp 2): modules of which a day's part of step 1 (at most ten new words) was done on this date. Counts for the day like a module. */
  learnPartsDone?: string[];
  /** Kapitelprov per underämne (2026-12-19): chapter tests taken today (chapter ids). A test counts as the day's module. */
  testsDone?: string[];
};

/**
 * 1.6 (etapp 3, db v4): the day's text review – an earlier module's text with three of its questions, chosen
 * when the day's word review is done and fixed for the rest of the day. One record per study date.
 */
export type TextReviewRecord = {
  date: StudyDate;
  moduleId: string;
  /** The ids of the questions asked, in order (three of the text's five). */
  questionIds: string[];
  index: number;
  /** question id → answered right */
  answers: Record<string, boolean>;
  /** Words of the text the learner had trouble with when it was chosen (entry ids; marked in the text). */
  hardEntryIds: string[];
  chosenAt: number;
  completedAt?: number;
};

/** 1.6 (etapp 3, db v4): the dictionary entries a module's reading text uses, saved when the text is read. */
export type ReadTextRecord = {
  moduleId: string;
  entryIds: string[];
  contentVersion: number;
};

/**
 * 1.11 (etapp 8, db v5): an opened reward, so that it is never opened twice. A chest ends every chapter of ten
 * completed modules (`chapter:<n>`); a trophy ends every course (`course:<courseId>`). The figures are saved
 * as they were when the reward was opened. `seeded`: recorded without being shown (chapters finished before
 * 1.11, or older chapters when several finished at once).
 */
export type RewardRecord = {
  id: string;
  kind: 'chapter' | 'course';
  /** Chapter number, or the course's number within its system. */
  number: number;
  courseId?: string;
  systemId?: 'vardag' | 'universitet';
  openedAt: number;
  seeded?: boolean;
  /** The modules of the chapter (empty for a course). */
  moduleIds: string[];
  /** New words in the chapter or course. */
  words: number;
  /** Days in a row when it was opened. */
  streak: number;
  /** Study days the chapter took. */
  days: number;
  /** The Urara moment the chest unlocked on the home screen. */
  moment?: string;
  /** The optional conversation about the chapter's words was done (it never counts for anything). */
  talkDoneAt?: number;
};

export type SavedWordRecord = {
  senseId: string;
  savedAt: number;
  /** User asked to learn this word outside a module. */
  queuedForLearning: boolean;
  /** Set when the word has been introduced and added to the review pool. */
  learnedAt?: number;
};

/** 1.17 (del 3, punkt 12): a word list the learner saved from the dictionary ("Mina listor"). */
export type WordListRecord = {
  id: string;
  name: string;
  /** Senses in the order they were chosen. */
  senseIds: string[];
  createdAt: number;
  updatedAt: number;
  lastPracticedAt?: number;
};

export type DayMark = 'completed' | 'frozen';

export type StreakState = {
  current: number;
  longest: number;
  freezes: number;
  /** Last date whose outcome has been settled (completed, frozen or missed). */
  lastSettledDate: StudyDate;
  /** Completed days counted towards the next earned freeze. */
  completedTowardFreeze: number;
  totalCompletedDays: number;
  history: Record<StudyDate, DayMark>;
};

export type Settings = {
  dailyReviewCount: number;
  furigana: boolean;
  reducedMotion: 'system' | 'reduce' | 'full';
  /** null = device local time zone. */
  timeZone: string | null;
  ttsRate: number;
  /** 1.0: sound effects (Web Audio, no files). */
  sound: boolean;
  /** 1.0: vibration with the sounds, on phones that support it. */
  haptics: boolean;
  /** 1.0: extra delay (ms) for animations so that they land with the sound; added to the device's own latency. */
  audioLag: number;
  /** 1.0: show the Japanese instruction line under the Swedish one in exercises. */
  jaInstruction: boolean;
  /** 1.4.3: show Jonathan's animations. Off: he is not shown at all. */
  avatarJonathan: boolean;
  /** 1.4.3: show Urara's animations. Off: only her still picture in the home header remains. */
  avatarUrara: boolean;
  /** 1.5 (U7): colour theme. 'system' follows the device. */
  theme: 'system' | 'light' | 'dark';
  /**
   * Etapp 11: the path of Universitetssvenska in focus (`stem`, `humaniora`, `samhalle`), which gets two of three
   * university days. null = none: the path is exactly the order without focus. Replaces `focusTrack` (etapp 8).
   */
  focusPath: string | null;
  /** Etapp 11: when the focus was chosen (ms). The focus pattern counts from here, so a new focus starts it over. */
  focusPathSince: number | null;
  /** 1.18 (Q9): text size of the Swedish (the whole app), the Japanese and the furigana, 0.9–1.3. */
  textSv: number;
  textJa: number;
  textRuby: number;
};

export type PlacementResult = {
  takenAt: number;
  skipped: boolean;
  /** Estimated vocabulary band. NOT an official CEFR assessment. */
  estimatedLevel: Level | null;
  perLevel: Partial<Record<Level, { correct: number; total: number }>>;
};

export type MetaKey = 'settings' | 'streak' | 'placement' | 'installDate' | 'restorePoint' | 'personalLearn' | 'onboarded' | 'appVersion' | 'dev' | 'resetNotice' | 'pronunciations' | 'acceptedAnswers'
  /** 1.5 */ | 'lastBackupAt' | 'moduleQueue' | 'excludedWords' | 'errorReports' | 'recentLookups'
  /** 1.17 (del 3) */ | 'wordPractice'
  /** 1.18 */ | 'records' | 'wordNotes' | 'vacation' | 'reportsRemindedAt' | 'chapterTests' | 'quickBest' | 'bonusWeek'
  /** 1.19 (julklappen) */ | 'tour'
  /** Kapitelprov per underämne (2026-12-19) */ | 'subjectTests' | 'testReminders';
