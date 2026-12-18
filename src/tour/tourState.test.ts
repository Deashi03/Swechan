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
});
