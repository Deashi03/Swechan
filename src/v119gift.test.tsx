import { act, fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { isGiftSeason } from './config/gift';
import { getMeta } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { getTour, resetTourForTests } from './tour/tourState';

describe('1.19: the Christmas present at the first start', () => {
  it('is the first screen from 1 December to Trettondedag jul', () => {
    expect(isGiftSeason(new Date('2026-12-24T09:00:00'))).toBe(true);
    expect(isGiftSeason(new Date('2026-12-01T00:30:00'))).toBe(true);
    expect(isGiftSeason(new Date('2027-01-06T22:00:00'))).toBe(true);
    expect(isGiftSeason(new Date('2027-01-07T08:00:00'))).toBe(false);
    expect(isGiftSeason(new Date('2026-11-30T23:00:00'))).toBe(false);
  });

  it('opens, shows the greeting, skips the placement test and starts the tour', async () => {
    await setupTestEnv();
    resetTourForTests();
    vi.useFakeTimers({ toFake: ['Date', 'setTimeout'], now: new Date('2026-12-24T15:00:00') });
    const { WelcomeScreen } = await import('./ui/screens/Placement');
    render(<WelcomeScreen />);
    expect(screen.getByText('En julklapp till dig, Urara')).toBeTruthy();
    expect(screen.queryByText('Gör ett kort nivåtest')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Öppna paketet' }));
    act(() => { vi.advanceTimersByTime(1200); });
    vi.useRealTimers();
    expect(screen.getByText('God jul!')).toBeTruthy();
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: /Öppna din julklapp/ })); });
    await vi.waitFor(async () => expect(await getMeta('onboarded')).toBe(true));
    expect(await getMeta('placement')).toMatchObject({ skipped: true });
    expect(getTour()).toMatchObject({ active: true, step: 0 });
  });
});
