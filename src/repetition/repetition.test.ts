import { getContent } from '../content/repository';
import { completeExtraReview, completeReviewItem, ensureDailySession, planExtraReviews, reviewLoad } from '../daily/dailySession';
import type { ExerciseResult } from '../learning/exercises/types';
import { getDb } from '../storage/db';
import type { Rating, ReviewCardRecord } from '../storage/types';
import { setupTestEnv } from '../test/helpers';
import { addWordsToReview, cardId } from './reviewService';
import { selectReviewCards, spreadBySense } from './selection';

const res = (senseId: string, dimension: ExerciseResult['dimension'], outcome: ExerciseResult['outcome']): ExerciseResult =>
  ({ senseId, dimension, exerciseType: dimension === 'meaning' ? 'meaning_choice' : dimension, outcome, attempts: outcome === 'first' ? 1 : 2 });

const senses = () => getContent().modules[0]!.words.map((w) => w.senseId);

const word = (senseId: string, rating: Rating = 'good', track: 'active' | 'passive' = 'passive') => ({ senseId, track, rating });

describe('repetition engine', () => {
  it('1.3: one card per sense, with its schedule from the first rating; the first review is the next study day', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([word('s.kök.1', 'good', 'active'), word('s.kök.1', 'again', 'active')], 'module', env.now(), '2026-03-02');
    await addWordsToReview([word('s.bord.1', 'again')], 'module', env.now(), '2026-03-02');
    const cards = await getDb().cards.toArray();
    expect(cards.map((c) => c.id).sort()).toEqual(['s.bord.1', 's.kök.1']);
    const k = cards.find((c) => c.id === 's.kök.1')!;
    const b = cards.find((c) => c.id === 's.bord.1')!;
    expect(k).toMatchObject({ track: 'active', reviews: 0, skills: {}, recent: [] });
    expect(k.sched.stability).toBeGreaterThan(b.sched.stability);
    // S2: both come back the next study day, whatever FSRS proposed
    expect(k.due - env.now().getTime()).toBeLessThanOrEqual(86_400_000);
  });

  it('never resets history when the same word is added again (e.g. from another module); a passive card can become active', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([word('s.kök.1')], 'module', env.now(), '2026-03-02');
    const before = await getDb().cards.get(cardId('s.kök.1'));
    env.advanceDays(5);
    const created = await addWordsToReview([word('s.kök.1', 'again')], 'module', env.now(), '2026-03-07');
    expect(created).toBe(0);
    expect(await getDb().cards.get(cardId('s.kök.1'))).toEqual(before);
    await addWordsToReview([word('s.kök.1', 'again', 'active')], 'module', env.now(), '2026-03-07');
    expect(await getDb().cards.get(cardId('s.kök.1'))).toEqual({ ...before, track: 'active' });
  });

  it('with no earlier words, today\'s review is complete immediately', async () => {
    await setupTestEnv();
    const day = await ensureDailySession();
    expect(day.noReviewMaterial).toBe(true);
    expect(day.reviewCompletedAt).toBeDefined();
  });

  it('1.18.8: a day that began without words gets its review when words fall due the same day', async () => {
    const env = await setupTestEnv();
    const first = await ensureDailySession();
    expect(first.noReviewMaterial).toBe(true);
    // Words from an earlier day appear (a simulated history, a restored backup, the developer clock).
    await addWordsToReview(senses().slice(0, 4).map((s) => word(s)), 'module', new Date(env.now().getTime() - 86_400_000), '2026-03-01');
    const again = await ensureDailySession();
    expect(again.noReviewMaterial).toBe(false);
    expect(again.reviewCompletedAt).toBeUndefined();
    expect(again.reviewPlan.length).toBe(4);
    expect((await getDb().dailySessions.get(again.date))?.reviewTarget).toBe(4);
  });

  it('words learned today are not reviewed today, but are available tomorrow', async () => {
    const env = await setupTestEnv();
    await addWordsToReview(senses().slice(0, 10).map((s) => word(s)), 'module', env.now(), '2026-03-02');
    expect((await ensureDailySession()).reviewPlan).toEqual([]);
    env.advanceDays(1);
    const d2 = await ensureDailySession();
    // 10 earlier words, all due the next study day (S2)
    expect(d2.reviewPlan.length).toBe(10);
    expect(d2.reviewTarget).toBe(10);
  });

  it('caps the session at the daily limit when more cards are due, and reports review debt', async () => {
    const env = await setupTestEnv();
    const all = getContent().entries.flatMap((e) => e.senses.map((s) => s.id)).slice(0, 40);
    await addWordsToReview(all.map((s) => word(s, 'again')), 'module', env.now(), '2026-03-02');
    env.advanceDays(3); // all due
    const day = await ensureDailySession();
    expect(day.reviewPlan.length).toBe(25);
    expect(new Set(day.reviewPlan).size).toBe(25); // distinct words
    const load = await reviewLoad();
    expect(load.dueToday).toBe(40);
    expect(load.debt).toBe(15);
    const extra = await planExtraReviews(10);
    expect(extra.length).toBe(10);
    expect(extra.some((id) => day.reviewPlan.includes(id))).toBe(false);
  });

  it('a correct answer pushes the card later, a wrong one brings it back soon; history is kept', async () => {
    const env = await setupTestEnv();
    const ids = senses().slice(0, 2);
    await addWordsToReview(ids.map((s) => word(s)), 'module', env.now(), '2026-03-02');
    env.advanceDays(1);
    const day = await ensureDailySession();
    const [a, b] = day.reviewPlan as [string, string];
    await completeReviewItem(day.date, a, res(a, 'meaning', 'first'));
    await completeReviewItem(day.date, b, res(b, 'meaning', 'failed'));
    const ca = (await getDb().cards.get(a))!;
    const cb = (await getDb().cards.get(b))!;
    expect(ca.due - env.now().getTime()).toBeGreaterThan(2 * 86_400_000);
    expect(ca.due - env.now().getTime()).toBeLessThanOrEqual(4 * 86_400_000 + 3_600_000); // S2: second review within four days
    expect(cb.due - env.now().getTime()).toBeLessThanOrEqual(86_400_000); // S3: tomorrow
    expect(ca).toMatchObject({ reviews: 1, recent: ['good'], lastSkill: 'text' });
    expect(cb.skills.text?.miss).toBe(env.now().getTime());
    expect(cb.sched.lapses).toBe(1);
    const events = await getDb().reviewEvents.toArray();
    expect(events.map((e) => e.correct)).toEqual([true, false]);
    expect(events[1]).toMatchObject({ dimension: 'meaning', skill: 'text', phase: 'review', rating: 'again', attempts: 2, elapsedDays: 1 });
    expect(events[1]!.predicted).toBeGreaterThan(0);
    expect(events[1]!.stabilityBefore).toBeGreaterThan(0);
    const after = await getDb().dailySessions.get(day.date);
    expect(after!.reviewIndex).toBe(2);
    expect(after!.reviewCompletedAt).toBeDefined();
  });

  it('a written answer and a meaning answer update the same card', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([word('s.kök.1', 'good', 'active')], 'module', env.now(), '2026-03-02');
    env.advanceDays(1);
    await ensureDailySession();
    await completeExtraReview('s.kök.1', { ...res('s.kök.1', 'spelling', 'first'), exerciseType: 'spelling' });
    await completeExtraReview('s.kök.1', res('s.kök.1', 'meaning', 'first'));
    const c = (await getDb().cards.get('s.kök.1'))!;
    expect(c.reviews).toBe(2);
    expect(c.skills.write?.ok).toBeDefined();
    expect(c.skills.text?.ok).toBeDefined();
  });

  it('ignores duplicate submits of the same review item', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([word('s.kök.1')], 'module', env.now(), '2026-03-02');
    env.advanceDays(1);
    const day = await ensureDailySession();
    await completeReviewItem(day.date, day.reviewPlan[0]!, res('s.kök.1', 'meaning', 'first'));
    await completeReviewItem(day.date, day.reviewPlan[0]!, res('s.kök.1', 'meaning', 'first'));
    expect(await getDb().reviewEvents.count()).toBe(1);
  });
});

describe('selection (pure)', () => {
  const mk = (senseId: string, dueDays: number, created = '2026-03-01'): ReviewCardRecord => ({
    id: senseId, senseId, track: 'passive', skills: {}, recent: [], reviews: 1, createdDate: created, createdAt: 0,
    due: new Date('2026-03-10T12:00:00Z').getTime() + dueDays * 86_400_000,
    sched: { algorithm: 'fsrs', stability: 3, difficulty: 5, state: 2, scheduledDays: 3, learningSteps: 0, reps: 1, lapses: 0 }, source: 'module',
  });
  const base = { now: new Date('2026-03-10T12:00:00Z'), today: '2026-03-10', timeZone: 'UTC', retrievability: () => 0.5 };

  it('1.3: only due cards, up to the cap', () => {
    const cards = [mk('a', -1), mk('b', -2), mk('c', 5), mk('d', 0)];
    const r = selectReviewCards({ ...base, cards, limit: 2 });
    expect(new Set(r.cardIds)).toEqual(new Set(['a', 'b'])); // oldest due first
    expect(r.dueCount).toBe(3);
    expect(r.debt).toBe(1);
    expect(selectReviewCards({ ...base, cards, limit: 25 }).cardIds.sort()).toEqual(['a', 'b', 'd']); // no fill-up without a floor
  });
  it('1.3: a floor is filled with the weakest not-yet-due cards', () => {
    const cards = [mk('a', -1), mk('b', 4), mk('c', 9), mk('d', 2)];
    const r = selectReviewCards({ ...base, cards, limit: 25, floor: 3, retrievability: (c) => (c.id === 'c' ? 0.2 : 0.9) });
    expect(r.cardIds).toContain('a');
    expect(r.cardIds).toContain('c');
    expect(r.cardIds.length).toBe(3);
  });
  it('1.3: cards due on the same day are shuffled with the day seed, the order is stable for a seed', () => {
    const cards = Array.from({ length: 30 }, (_, i) => mk(`w${i}`, -1));
    const a = selectReviewCards({ ...base, cards, limit: 10, seed: 1 }).cardIds;
    const b = selectReviewCards({ ...base, cards, limit: 10, seed: 2 }).cardIds;
    expect(selectReviewCards({ ...base, cards, limit: 10, seed: 1 }).cardIds).toEqual(a);
    expect(new Set(a)).not.toEqual(new Set(b));
  });
  it('excludes cards created today', () => {
    expect(selectReviewCards({ ...base, cards: [mk('a', -1, '2026-03-10')], limit: 5 }).cardIds).toEqual([]);
  });
  it('spreads items so the same word is not repeated back-to-back', () => {
    const out = spreadBySense([{ senseId: 'a' }, { senseId: 'a' }, { senseId: 'b' }, { senseId: 'b' }]);
    for (let i = 1; i < out.length; i++) expect(out[i]!.senseId).not.toBe(out[i - 1]!.senseId);
  });
});
