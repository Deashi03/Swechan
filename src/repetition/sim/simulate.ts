/**
 * Repetition simulator (1.3, E0 in docs/REPETITION_PLAN_1.3.md). Pure, never imported by the app.
 *
 * Runs the app's own rules – the FSRS scheduler, S2–S4 (`ruledDue`), the skill bookkeeping
 * (`recordReview`), the exercise choice (`pickExercise`) and the daily selection (`selectReviewCards`) –
 * against a simulated learner over many days. The learner's memory is FSRS with default parameters
 * per word (the best case: the scheduler's model is right), and writing a word is a little harder than
 * recognising it. The result is what a learner would meet: reviews per day, debt, and how many words sit.
 */
import { addDays } from '../../lib/date';
import { createRng } from '../../lib/random';
import type { Rating, ReviewCardRecord } from '../../storage/types';
import { engineConfig, firstDue, pickExercise, recordReview, ruledDue, skillOf, isProblem } from '../engine';
import { getScheduler } from '../fsrsScheduler';
import { selectReviewCards } from '../selection';

export type SimOptions = {
  days: number;
  /** A module is learned every `moduleEvery` study days (1 = every day). */
  moduleEvery: number;
  wordsPerModule?: number;
  /** Share of the words that are active (written). */
  activeShare?: number;
  cap: number;
  floor?: number;
  /** Days of the week (0–6, counted from day 0) the learner does not study at all. */
  restDays?: number[];
  /** How much harder writing is than recognising (recall probability is multiplied by this). */
  writeFactor?: number;
  seed?: number;
  /** Stop learning new modules after this day (the debt should then shrink). */
  stopNewAfter?: number;
};

export type SimDay = { day: number; due: number; done: number; debt: number; cards: number; remembered: number; problems: number };
export type SimResult = { days: SimDay[]; totalReviews: number; writtenShare: number; againShare: number };

const T0 = Date.UTC(2027, 0, 4, 12); // a Monday, noon UTC
const DAY = 86_400_000;

type SimCard = { card: ReviewCardRecord; truth: { sched: ReviewCardRecord['sched']; due: number } };

export function simulate(o: SimOptions): SimResult {
  const sch = getScheduler();
  const rnd = createRng(o.seed ?? 1);
  const words = o.wordsPerModule ?? 17;
  const activeShare = o.activeShare ?? 0.6;
  const writeFactor = o.writeFactor ?? 0.9;
  const cards: SimCard[] = [];
  const out: SimDay[] = [];
  let total = 0;
  let written = 0;
  let again = 0;
  let studyDay = 0;
  for (let d = 0; d < o.days; d++) {
    const at = new Date(T0 + d * DAY);
    const today = addDays('2027-01-04', d);
    const rest = (o.restDays ?? []).includes(d % 7);
    const byId = new Map(cards.map((c) => [c.card.id, c]));
    const sel = selectReviewCards({
      cards: cards.map((c) => c.card), now: at, today, timeZone: 'UTC', limit: o.cap, floor: o.floor ?? engineConfig.dailyFloor,
      retrievability: (c) => sch.retrievability({ sched: c.sched, due: c.due }, at), seed: d + 1,
    });
    let done = 0;
    if (!rest) {
      for (const id of sel.cardIds) {
        const sc = byId.get(id)!;
        const type = pickExercise(sc.card, today, { inflects: false, hasPicture: false });
        const r = sch.retrievability(sc.truth, at) * (skillOf(type) === 'write' ? writeFactor : 1);
        const recalled = rnd() < r;
        const rating: Rating = recalled ? (rnd() < 0.1 ? 'hard' : 'good') : 'again';
        sc.truth = sch.review(sc.truth, recalled ? 'good' : 'again', at);
        const next = sch.review({ sched: sc.card.sched, due: sc.card.due }, rating, at);
        const due = ruledDue(next.due, rating, sc.card, next.sched.lapses, at, today, 'UTC');
        sc.card = recordReview({ ...sc.card, sched: next.sched, due }, type, rating, at);
        total++; done++;
        if (type === 'spelling') written++;
        if (rating === 'again') again++;
      }
      if (studyDay % o.moduleEvery === 0 && (o.stopNewAfter === undefined || d < o.stopNewAfter)) {
        for (let i = 0; i < words; i++) {
          const u = rnd();
          const first: Rating = u < 0.75 ? 'good' : u < 0.9 ? 'hard' : 'again';
          const st = sch.review(sch.initial(at), first, at);
          const id = `w${cards.length}`;
          cards.push({
            card: { id, senseId: id, track: rnd() < activeShare ? 'active' : 'passive', createdDate: today, createdAt: at.getTime(), due: Math.min(st.due, firstDue(at, today, 'UTC')), sched: st.sched, source: 'module', skills: {}, recent: [], reviews: 0 },
            truth: st,
          });
        }
      }
      studyDay++;
    }
    let remembered = 0;
    let problems = 0;
    for (const c of cards) { remembered += sch.retrievability(c.truth, at); if (isProblem(c.card)) problems++; }
    out.push({ day: d + 1, due: sel.dueCount, done, debt: rest ? sel.dueCount : Math.max(0, sel.dueCount - done), cards: cards.length, remembered: Math.round(remembered), problems });
  }
  return { days: out, totalReviews: total, writtenShare: total ? written / total : 0, againShare: total ? again / total : 0 };
}

/** Mean of a field over days [from, to). */
export function meanOf(days: SimDay[], field: keyof SimDay, from: number, to: number): number {
  const xs = days.slice(from, to);
  return xs.length ? xs.reduce((a, x) => a + (x[field] as number), 0) / xs.length : 0;
}
