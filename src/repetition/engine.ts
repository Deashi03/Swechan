/**
 * Repetition engine 1.3 (docs/REPETITION_PLAN_1.3.md, approved 10 December 2026) – the pure rules.
 *
 * One review card per sense with one FSRS schedule; the skills (understand in text, understand in
 * speech, write, inflect) take turns and are proven one by one. Around FSRS:
 *   S1  the card is created when step 1 is done (moduleService),
 *   S2  the first review is the next study day, the second at most four days after the first,
 *   S3  a forgotten word comes back the next study day,
 *   S4  a problem word is kept on an interval of at most three days until it has passed three times in a row.
 * Everything here is pure, so that the simulator (repetition/sim) runs exactly the app's rules.
 */
import { sessionConfig } from '../config/appConfig';
import { addDays, toStudyDate, type StudyDate } from '../lib/date';
import { hashString } from '../lib/random';
import type { ExerciseType } from '../learning/exercises/types';
import type { Dimension, Rating, ReviewCardRecord, Skill } from '../storage/types';

export const engineConfig = {
  /** Active words get a writing exercise at least every `writeEvery` reviews (5.2 rule 3). */
  writeEvery: 2,
  /** S2: the second review comes at most this many days after the first. */
  secondReviewMaxDays: 4,
  /** S4: a problem word's interval is at most this many days … */
  problemMaxDays: 3,
  /** … until it has passed this many times in a row. */
  problemClearStreak: 3,
  /** A word is a problem word with this many "again" among its last five reviews, or this many lapses. */
  problemAgainInFive: 2,
  problemLapses: 4,
  /** Inflection is tested once the word has this much stability (days). */
  inflectFromStability: 10,
  /** 5.5: the daily review is what is due, at most the cap, at least this floor. */
  dailyFloor: 10,
} as const;

const DAY = 86_400_000;

/** The skill an exercise type tests. */
export function skillOf(type: string): Skill {
  if (type === 'spelling' || type === 'dictation' || type === 'sentence_write') return 'write';
  if (type === 'inflection' || type === 'article_choice') return 'inflect';
  if (type === 'listen_choice' || type === 'listen_sentence') return 'listen';
  return 'text';
}

/** The pre-1.3 dimension of a skill (still written on events, for the statistics). */
export function dimensionOf(skill: Skill): Dimension {
  return skill === 'write' ? 'spelling' : skill === 'inflect' ? 'inflection' : 'meaning';
}

/** The skills a card has to be proven in. */
export function requiredSkills(card: Pick<ReviewCardRecord, 'track'>, inflects: boolean): Skill[] {
  return card.track === 'active' ? ['write', 'listen', ...(inflects ? (['inflect'] as Skill[]) : []), 'text'] : ['text', 'listen'];
}

const missedLast = (card: Pick<ReviewCardRecord, 'skills'>, s: Skill) => {
  const e = card.skills[s];
  return !!e?.miss && (!e.ok || e.miss > e.ok);
};

/**
 * The skill to test at the next review (5.2), in priority order:
 *  1. a skill missed last time is tested again;
 *  2. a skill never proven is tested (active: write, listen, inflect, text; passive: text, listen);
 *  3. active words are written at least every `writeEvery` reviews;
 *  4. otherwise the skill proven longest ago.
 * Inflection waits until the word has some stability (`inflectFromStability`).
 */
export function pickSkill(card: Pick<ReviewCardRecord, 'track' | 'skills' | 'lastSkill' | 'sched' | 'reviews'>, inflects: boolean, canListen = true): Skill {
  const canInflect = inflects && card.sched.stability >= engineConfig.inflectFromStability;
  // Without a voice (or with "Kan inte lyssna nu") listening is skipped instead of falling back every time.
  const req = requiredSkills(card, inflects).filter((s) => (s !== 'inflect' || canInflect) && (s !== 'listen' || canListen));
  const missed = req.filter((s) => missedLast(card, s));
  if (missed.length) return missed.sort((a, b) => (card.skills[b]!.miss ?? 0) - (card.skills[a]!.miss ?? 0))[0]!;
  const never = req.find((s) => !card.skills[s]?.ok);
  if (never) return never;
  if (card.track === 'active' && engineConfig.writeEvery > 1 && card.lastSkill !== 'write' && card.lastSkill !== 'inflect') {
    // Every third writing exercise is an inflection once the word is stable enough (5.8).
    if (canInflect && (card.skills.inflect?.ok ?? 0) < (card.skills.write?.ok ?? 0) && card.reviews % 3 === 2) return 'inflect';
    return 'write';
  }
  return [...req].sort((a, b) => (card.skills[a]?.ok ?? 0) - (card.skills[b]?.ok ?? 0))[0]!;
}

/**
 * Exercise types per skill. Understanding in text climbs the 1.1 ladder by stability. 1.5: writing climbs too –
 * from the Japanese word (spelling), to the heard word (dictation, P3) from a week's stability, to the missing
 * word of a sentence in the right form (P5, product owner: "Bara när ordet redan är moget") from three weeks.
 * Inflection alternates with en/ett for nouns (P6); for other words that type falls back to inflection.
 */
export const DICTATION_FROM_STABILITY = 7;
export const SENTENCE_WRITE_FROM_STABILITY = 21;
function typesFor(skill: Skill, stability: number, hasPicture: boolean, canListen = true): ExerciseType[] {
  if (skill === 'write') {
    return [
      'spelling',
      ...(canListen && stability >= DICTATION_FROM_STABILITY ? (['dictation'] as ExerciseType[]) : []),
      ...(stability >= SENTENCE_WRITE_FROM_STABILITY ? (['sentence_write'] as ExerciseType[]) : []),
    ];
  }
  if (skill === 'inflect') return ['inflection', 'article_choice'];
  if (skill === 'listen') return stability < 21 ? ['listen_choice'] : ['listen_sentence', 'listen_choice'];
  if (stability < 7) return ['meaning_choice', ...(hasPicture ? (['image_choice'] as ExerciseType[]) : [])];
  if (stability < 21) return ['reverse_choice', 'context_choice', ...(hasPicture ? (['image_pick'] as ExerciseType[]) : [])];
  // Plan 19 december (B11): from three weeks the Japanese translation is also written.
  return ['context_choice', 'synonym_choice', 'reverse_choice', 'meaning_write'];
}

/**
 * The exercise for a card's review on `date` (5.2). Deterministic per card and day, so a restart shows
 * the same exercise; never the same type as last time when the skill has another type.
 */
export function pickExercise(card: Pick<ReviewCardRecord, 'id' | 'track' | 'skills' | 'lastSkill' | 'lastType' | 'sched' | 'reviews'>, date: StudyDate, opts: { inflects: boolean; hasPicture: boolean; canListen?: boolean }): ExerciseType {
  const skill = pickSkill(card, opts.inflects, opts.canListen ?? true);
  const types = typesFor(skill, card.sched.stability, opts.hasPicture, opts.canListen ?? true);
  const fresh = types.filter((t) => t !== card.lastType);
  const pool = fresh.length ? fresh : types;
  return pool[hashString(card.id + date) % pool.length]!;
}

/**
 * The retry ("omprov") tests the same skill as the answer that failed (5.2): a word that was written wrong
 * is written again, until it is right.
 */
export function retryExercise(card: Pick<ReviewCardRecord, 'lastSkill' | 'lastType' | 'sched'>, hasPicture: boolean): ExerciseType {
  const skill = card.lastSkill ?? 'text';
  // 1.5: a failed dictation or sentence is retried as itself (the same way of writing the word).
  if ((skill === 'write' || skill === 'inflect') && card.lastType && skillOf(card.lastType) === skill) return card.lastType as ExerciseType;
  if (skill === 'write' || skill === 'inflect' || skill === 'listen') return typesFor(skill, card.sched.stability, hasPicture)[0]!;
  return (card.lastType as ExerciseType | undefined) ?? 'meaning_choice';
}

/** A problem word (5.7): often forgotten lately or many lapses, and not yet passed three times in a row. */
export function isProblem(card: Pick<ReviewCardRecord, 'recent' | 'sched'>): boolean {
  const recent = card.recent ?? [];
  const flagged = recent.filter((r) => r === 'again').length >= engineConfig.problemAgainInFive || card.sched.lapses >= engineConfig.problemLapses;
  const streak = recent.slice(-engineConfig.problemClearStreak);
  const cleared = streak.length === engineConfig.problemClearStreak && streak.every((r) => r !== 'again');
  return flagged && !cleared;
}

/** The first moment of `days` study days after `today` at the same time as `at`, adjusted so that it falls on that study date. */
export function dueOnStudyDay(at: Date, today: StudyDate, days: number, timeZone: string | null): number {
  const target = addDays(today, days);
  let t = at.getTime() + days * DAY;
  for (let i = 0; i < 48 && toStudyDate(new Date(t), timeZone) > target; i++) t -= 3_600_000;
  for (let i = 0; i < 48 && toStudyDate(new Date(t), timeZone) < target; i++) t += 3_600_000;
  return t;
}

/**
 * The due time after a real review (S2–S4): FSRS's proposal, made earlier where a rule says so. Never later.
 * `card` is the card before the review (its `reviews` count and recent ratings).
 */
export function ruledDue(fsrsDue: number, rating: Rating, card: Pick<ReviewCardRecord, 'reviews' | 'recent' | 'sched'>, nextLapses: number, at: Date, today: StudyDate, timeZone: string | null): number {
  let due = fsrsDue;
  const cap = (days: number) => { due = Math.min(due, dueOnStudyDay(at, today, days, timeZone)); };
  if (rating === 'again') cap(1); // S3
  if (card.reviews === 0) cap(engineConfig.secondReviewMaxDays); // S2: this was the first review
  const after = { recent: [...(card.recent ?? []), rating].slice(-5), sched: { ...card.sched, lapses: nextLapses } };
  if (isProblem(after)) cap(engineConfig.problemMaxDays); // S4
  return due;
}

/** The card's bookkeeping after a real review: proof per skill, recent ratings, count, last type. */
export function recordReview<C extends ReviewCardRecord>(card: C, type: string, rating: Rating, at: Date): C {
  const skill = skillOf(type);
  const ev = { ...card.skills[skill] };
  if (rating === 'again') ev.miss = at.getTime(); else ev.ok = at.getTime();
  return {
    ...card,
    skills: { ...card.skills, [skill]: ev },
    recent: [...(card.recent ?? []), rating].slice(-5),
    reviews: (card.reviews ?? 0) + 1,
    lastType: type,
    lastSkill: skill,
  };
}

/** S2: the due time of a new card – the next study day. */
export function firstDue(at: Date, today: StudyDate, timeZone: string | null): number {
  return dueOnStudyDay(at, today, 1, timeZone);
}

/** Days are counted from the study day start; exported for tests of the 04:00 rule. */
export const DAY_START_HOUR = sessionConfig.dayStartHour;
