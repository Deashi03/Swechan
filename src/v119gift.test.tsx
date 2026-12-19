import { act, fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { isChristmasEve, previewGift } from './config/gift';
import { getMeta } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { getTour, resetTourForTests } from './tour/tourState';

describe('1.19: the Christmas present at the first start', () => {
  it('is the first screen on Christmas Eve only, in Swedish time', () => {
    expect(isChristmasEve(new Date('2026-12-24T09:00:00+01:00'))).toBe(true);
    expect(isChristmasEve(new Date('2026-12-23T23:30:00Z'))).toBe(true); // 00:30 in Stockholm
    expect(isChristmasEve(new Date('2026-12-24T23:30:00Z'))).toBe(false); // 00:30 on the 25th
    expect(isChristmasEve(new Date('2026-12-23T22:00:00+01:00'))).toBe(false);
    expect(isChristmasEve(new Date('2026-12-18T10:00:00+01:00'))).toBe(false);
  });

  it('is shown any day as a preview, without touching the onboarding', async () => {
    await setupTestEnv();
    resetTourForTests();
    vi.useFakeTimers({ toFake: ['Date', 'setTimeout'], now: new Date('2026-12-18T11:00:00+01:00') });
    const { WelcomeScreen } = await import('./ui/screens/Placement');
    const plain = render(<WelcomeScreen />);
    expect(plain.container.textContent).not.toContain('En julklapp till dig');
    plain.unmount();
    previewGift(true);
    render(<WelcomeScreen />);
    fireEvent.click(screen.getByRole('button', { name: 'Öppna paketet' }));
    act(() => { vi.advanceTimersByTime(1200); });
    vi.useRealTimers();
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: /Öppna din julklapp/ })); });
    await vi.waitFor(() => expect(getTour().active).toBe(true));
    expect(await getMeta('onboarded')).toBeUndefined();
    expect(await getMeta('placement')).toBeUndefined();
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
    expect(screen.getByText('God jul, Urara!')).toBeTruthy(); // 1.20.2: only the wish; the letter is in the tutorial module
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: /Öppna din julklapp/ })); });
    await vi.waitFor(async () => expect(await getMeta('onboarded')).toBe(true));
    expect(await getMeta('placement')).toMatchObject({ skipped: true });
    expect(getTour()).toMatchObject({ active: true, step: 0 });
  });
});
