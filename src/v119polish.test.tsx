/** 1.19 (slipningen): the hidden developer switch, the tour's last words, the confirmation sheet, reset and simulator. */
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it } from 'vitest';
import { devToolsOn, DEV_SWITCH_TAPS, setDevToolsOn } from './dev/devSwitch';
import { resetAllProgress, simulateStudyHistory, updateDevState } from './dev/devTools';
import { getDb, getMeta, setMeta } from './storage/db';
import type { StreakState } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { TOUR_STEPS, tourText } from './tour/steps';
import { endTour, getTour, resetTourForTests, startTour } from './tour/tourState';
import { askConfirm, ConfirmHost } from './ui/components/Confirm';
import { isUnlockAll } from './dev/devTools';

describe('1.19: the developer tools are hidden', () => {
  afterEach(() => setDevToolsOn(false));

  it('off on a new phone, and a saved developer state does nothing while they are off', async () => {
    await setupTestEnv();
    expect(devToolsOn()).toBe(false);
    await updateDevState({ unlockAllSteps: true });
    expect(isUnlockAll()).toBe(false);
    setDevToolsOn(true);
    expect(isUnlockAll()).toBe(true);
    await updateDevState({ unlockAllSteps: false });
  });

  it('seven taps on the version row show them, seven more hide them', async () => {
    await setupTestEnv();
    const { SettingsScreen } = await import('./ui/screens/Settings');
    render(<SettingsScreen />);
    expect(screen.queryByText('Utvecklarverktyg')).toBeNull();
    expect(screen.getByText('Mätrapport')).toBeTruthy();
    expect(screen.getByRole('button', { name: 'Visa rundturen igen' })).toBeTruthy();
    const row = screen.getByTestId('version-row');
    for (let i = 0; i < DEV_SWITCH_TAPS - 1; i++) fireEvent.click(row);
    expect(devToolsOn()).toBe(false);
    await act(async () => { fireEvent.click(row); });
    expect(devToolsOn()).toBe(true);
    await waitFor(() => expect(screen.getByText('Utvecklarverktyg')).toBeTruthy());
    for (let i = 0; i < DEV_SWITCH_TAPS; i++) await act(async () => { fireEvent.click(row); });
    expect(devToolsOn()).toBe(false);
    await waitFor(() => expect(screen.queryByText('Utvecklarverktyg')).toBeNull());
  });

  it('the settings no longer speak of version 0.1', async () => {
    await setupTestEnv();
    const { SettingsScreen } = await import('./ui/screens/Settings');
    const { container } = render(<SettingsScreen />);
    expect(container.textContent).not.toContain('version 0.1');
    expect(container.textContent).toContain('skicka den till Jonathan');
  });
});

describe('1.19: the last step of the tour', () => {
  const start = TOUR_STEPS.find((s) => s.id === 'start')!;
  it('says "God jul" on Christmas Eve only', () => {
    expect(tourText(start, { again: false, christmas: true }).sv).toBe('Nu börjar vi! Tryck här för din första modul. God jul!');
    expect(tourText(start, { again: false, christmas: true }).ja).toContain('メリークリスマス');
    expect(tourText(start, { again: false, christmas: false }).sv).toBe('Nu börjar vi! Tryck här för din första modul.');
    expect(tourText(start, { again: false, christmas: false }).ja).not.toContain('メリークリスマス');
  });
  it('says "dagens modul" when the tour is shown again', async () => {
    await setupTestEnv();
    resetTourForTests();
    await startTour();
    expect(getTour().again).toBe(false);
    await endTour(false);
    await startTour();
    expect(getTour().again).toBe(true);
    expect(tourText(start, { again: true, christmas: false }).sv).toBe('Nu börjar vi! Tryck här för dagens modul.');
    await endTour(true);
  });
  it('the other steps are the same every time, and the streak step speaks of dots, not a flame', () => {
    const streak = TOUR_STEPS.find((s) => s.id === 'streak')!;
    expect(tourText(streak, { again: true, christmas: true })).toEqual({ sv: streak.sv, ja: streak.ja });
    expect(streak.sv).toContain('prick');
    expect(streak.sv).not.toContain('flamman');
  });
});

describe('1.19: the confirmation sheet', () => {
  it('answers true on the confirming button and false on Avbryt', async () => {
    render(<ConfirmHost />);
    let answer: Promise<boolean>;
    act(() => { answer = askConfirm('Ta bort listan?', { confirmLabel: 'Ta bort listan', danger: true }); });
    expect(screen.getByRole('alertdialog').textContent).toContain('Ta bort listan?');
    act(() => { fireEvent.click(screen.getByRole('button', { name: 'Ta bort listan' })); });
    expect(await answer!).toBe(true);
    expect(screen.queryByRole('alertdialog')).toBeNull();
    act(() => { answer = askConfirm('En gång till?'); });
    act(() => { fireEvent.click(screen.getByRole('button', { name: 'Avbryt' })); });
    expect(await answer!).toBe(false);
  });
});

describe('1.19: reset and simulator', () => {
  it('"Nollställ all progression" keeps her own lists and notes', async () => {
    await setupTestEnv();
    await getDb().wordLists.put({ id: 'l1', name: 'Mina ord', senseIds: ['s.hej.1'], createdAt: 1, updatedAt: 1 });
    await setMeta('wordNotes', { 's.hej.1': { text: 'hälsning', at: 1 } });
    await getDb().savedWords.put({ senseId: 's.hej.1', savedAt: 1, queuedForLearning: false });
    await resetAllProgress('test');
    expect(await getDb().wordLists.count()).toBe(1);
    expect(await getMeta('wordNotes')).toBeTruthy();
    expect(await getDb().savedWords.count()).toBe(0);
  });

  it('"Simulera studier" follows the recommended modules and fills the streak', async () => {
    await setupTestEnv();
    const r = await simulateStudyHistory({ days: 14, seed: 3 });
    expect(r.modules).toBe(7);
    const streak = await getMeta<StreakState>('streak');
    expect(streak!.totalCompletedDays).toBeGreaterThanOrEqual(13);
    expect(streak!.current).toBe(streak!.totalCompletedDays);
    const done = (await getDb().moduleProgress.toArray()).map((p) => p.moduleId);
    const { loadTrackPath } = await import('./content/trackPathRuntime');
    const path = await loadTrackPath();
    const systems = new Set(done.map((id) => path.placeOf(id)?.systemId));
    expect(systems.has('vardag') && systems.has('universitet')).toBe(true);
  });
});
