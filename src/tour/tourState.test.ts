import { beforeEach, describe, expect, it } from 'vitest';
import { getMeta } from '../storage/db';
import { TOUR_STEPS } from './steps';
import { endTour, getTour, loadTour, nextTourStep, resetTourForTests, startTour } from './tourState';

describe('the guided tour (1.19)', () => {
  beforeEach(() => resetTourForTests());

  it('goes through every step and ends after the last one', async () => {
    await startTour();
    expect(getTour()).toMatchObject({ active: true, step: 0 });
    for (let i = 1; i < TOUR_STEPS.length; i++) { await nextTourStep(); expect(getTour().step).toBe(i); }
    await nextTourStep();
    expect(getTour().active).toBe(false);
    expect(getTour().skipped).toBe(false);
  });

  it('is saved, so an interrupted tour goes on from the same step', async () => {
    await startTour();
    await nextTourStep();
    await nextTourStep();
    resetTourForTests();
    expect((await loadTour()).step).toBe(2);
    expect(getTour().active).toBe(true);
    await endTour(true);
    expect(await getMeta('tour')).toMatchObject({ active: false, skipped: true });
  });

  it('has unique steps with Swedish and Japanese text', () => {
    expect(new Set(TOUR_STEPS.map((s) => s.id)).size).toBe(TOUR_STEPS.length);
    for (const s of TOUR_STEPS) {
      expect(s.sv.length).toBeGreaterThan(5);
      expect(s.ja.length).toBeGreaterThan(5);
      if (s.advance !== 'next') expect(s.target?.length).toBeGreaterThan(0);
    }
  });

  it('1.20: has a short overview (act 1) before the rest of the systems (act 3), with furigana on every kanji', async () => {
    const { actSteps } = await import('./steps');
    expect(actSteps(1).map((s) => s.id)).toEqual(['hello', 'day', 'tabs', 'face']);
    expect(actSteps(2).map((s) => s.id)).toEqual(['tutorial']);
    expect(TOUR_STEPS.findIndex((s) => s.act === 3)).toBe(actSteps(1).length + 1);
    expect(actSteps(1).length + 1 + actSteps(3).length).toBe(TOUR_STEPS.length);
    const kanji = /[\u4e00-\u9fff]/;
    for (const s of TOUR_STEPS) {
      const bare = s.ja.replace(/\{[^|}]+\|[^}]+\}/g, '');
      expect(kanji.test(bare), `${s.id}: kanji without furigana in "${bare}"`).toBe(false);
    }
  });
});

describe('first-time tips (1.19, B7)', () => {
  beforeEach(() => resetTourForTests());
  it('come once each, and only after the tour has been started', async () => {
    const { tipFor } = await import('./tips');
    const { markTipSeen, tipDue } = await import('./tourState');
    expect(tipDue('choice')).toBe(false);
    await startTour();
    expect(tipFor({ kind: 'intro' })?.key).toBe('wordcard');
    expect(tipFor({ kind: 'exercise', exerciseType: 'spelling' })?.key).toBe('typed');
    expect(tipFor({ kind: 'exercise', exerciseType: 'listen_choice' })?.key).toBe('listen');
    expect(tipFor({ kind: 'exercise', exerciseType: 'meaning_choice' })?.key).toBe('choice');
    expect(tipDue('choice')).toBe(true);
    await markTipSeen('choice');
    await endTour(false);
    expect(tipDue('choice')).toBe(false);
    expect(tipDue('typed')).toBe(true);
  });
  it('1.20.12: stay seen when the introduction starts again, and do not come after it was skipped', async () => {
    const { markTipSeen, tipDue } = await import('./tourState');
    await startTour();
    await markTipSeen('typed');
    await startTour();
    expect(tipDue('typed')).toBe(false);
    expect(tipDue('choice')).toBe(true);
    await endTour(true);
    expect(tipDue('choice')).toBe(false);
  });
});
