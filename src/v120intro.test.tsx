import { act, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { giftDue, previewGift } from './config/gift';
import { introConfig, introEveryStart, setIntroEveryStartForTests } from './config/intro';
import { getMeta } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { TOUR_STEPS } from './tour/steps';
import { getTour, resetTourForTests, startTour } from './tour/tourState';

describe('1.20: the introduction is shown at every start until it is released', () => {
  afterEach(() => { setIntroEveryStartForTests(null); previewGift(false); vi.useRealTimers(); });

  it('is under development: not released yet', () => {
    // The product owner says when the app is ready to be given. Until then this stays false.
    expect(introConfig.released).toBe(false);
    expect(introEveryStart()).toBe(false); // tests follow the finished app unless they ask
  });

  it('makes the parcel the first screen any day, and only on Christmas Eve once released', () => {
    const ordinary = new Date('2026-12-20T10:00:00+01:00');
    expect(giftDue(ordinary)).toBe(false);
    setIntroEveryStartForTests(true);
    expect(giftDue(ordinary)).toBe(true);
    setIntroEveryStartForTests(false);
    expect(giftDue(new Date('2026-12-24T10:00:00+01:00'))).toBe(true);
  });

  it('shows the parcel on an ordinary day while it is developed, and starts the tour from the first step', async () => {
    await setupTestEnv();
    resetTourForTests();
    setIntroEveryStartForTests(true);
    vi.useFakeTimers({ toFake: ['Date', 'setTimeout'], now: new Date('2026-12-20T11:00:00+01:00') });
    const { WelcomeScreen } = await import('./ui/screens/Placement');
    render(<WelcomeScreen />);
    fireEvent.click(screen.getByRole('button', { name: 'Öppna paketet' }));
    act(() => { vi.advanceTimersByTime(1200); });
    vi.useRealTimers();
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: /Öppna din julklapp/ })); });
    await vi.waitFor(() => expect(getTour()).toMatchObject({ active: true, step: 0 }));
    expect(await getMeta('onboarded')).toBe(true);
  });

  it('speaks Japanese in the bubble, with the Swedish line only while it is developed', async () => {
    await setupTestEnv();
    resetTourForTests();
    await startTour();
    const { TourOverlay } = await import('./ui/tour/TourOverlay');
    const first = TOUR_STEPS[0]!;
    const released = render(<TourOverlay route={{ name: 'home' }} />);
    expect(document.body.querySelector('.tour-main')?.getAttribute('lang')).toBe('ja');
    expect(document.body.textContent).not.toContain(first.sv);
    // 1.20.3: nothing skips the introduction; every bubble has one button, Fortsätt.
    expect(screen.queryByRole('button', { name: 'Hoppa över' })).toBeNull();
    expect(document.body.querySelectorAll('.tour-bubble button').length).toBe(1);
    expect(screen.getByRole('button', { name: 'Fortsätt' })).toBeTruthy();
    released.unmount();
    setIntroEveryStartForTests(true);
    render(<TourOverlay route={{ name: 'home' }} />);
    // 1.20.3: the Swedish line is behind the developer's SV switch, so the bubble looks as it will for Urara.
    expect(document.body.querySelector('.tour-dev-sv')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Visa svenska (utvecklare)' }));
    expect(document.body.querySelector('.tour-dev-sv')?.textContent).toBe(first.sv);
    localStorage.removeItem('swechan.intro.sv');
  });

  it('1.20.11: has a temporary Skippa tutorial button, which ends the introduction', async () => {
    const { introSkipAllowed, setIntroSkipForTests } = await import('./config/intro');
    await setupTestEnv();
    resetTourForTests();
    await startTour();
    const { TourOverlay } = await import('./ui/tour/TourOverlay');
    const { getTour } = await import('./tour/tourState');
    const off = render(<TourOverlay route={{ name: 'home' }} />);
    expect(introSkipAllowed()).toBe(false);
    expect(screen.queryByRole('button', { name: 'Skippa tutorial' })).toBeNull();
    off.unmount();
    setIntroSkipForTests(true);
    render(<TourOverlay route={{ name: 'home' }} />);
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Skippa tutorial' })); });
    expect(getTour()).toMatchObject({ active: false, skipped: true });
    setIntroSkipForTests(null);
  });
});
