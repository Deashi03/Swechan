/** 1.20.14: Jonathan applauds a good practice result, and only a good one; the chests stay Urara's. */
import { act, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { getContent } from './content/repository';
import { CHEST_MOMENTS } from './rewards/chapters';
import { updateSettings } from './storage/settings';
import { isFocusRoute } from './ui/app/router';
import { goodResult } from './ui/avatar/moments';
import { MissedDrillScreen } from './ui/screens/MissedDrill';

vi.mock('./ui/exercises/ExerciseView', () => ({
  ExerciseView: ({ onDone }: { onDone: (r: { outcome: string }) => void }) => (
    <><button onClick={() => onDone({ outcome: 'first' })}>rätt</button><button onClick={() => onDone({ outcome: 'failed' })}>fel</button></>
  ),
}));

/** Two ordinary words that both give a choice question. */
const words = getContent().modules[0]!.words.slice(0, 2).map((w) => w.senseId);

async function drill(answers: ('rätt' | 'fel')[]) {
  sessionStorage.setItem('swechan.missed', JSON.stringify(words));
  render(<MissedDrillScreen />);
  for (const a of answers) {
    const b = await screen.findByRole('button', { name: a });
    await act(async () => { fireEvent.click(b); });
  }
}
const applause = () => screen.queryByRole('img', { name: 'Jonathan applåderar' });

describe('the applause', () => {
  beforeEach(() => updateSettings({ avatarJonathan: true }));
  afterEach(async () => { sessionStorage.clear(); await updateSettings({ avatarJonathan: true }); });

  it('80 percent is a good result, an empty test is not', () => {
    expect(goodResult(12, 15)).toBe(true);
    expect(goodResult(11, 15)).toBe(false);
    expect(goodResult(0, 0)).toBe(false);
  });
  it('comes when every missed word is right', async () => {
    await drill(['rätt', 'rätt']);
    expect(screen.getByText('2 av 2 rätt')).toBeTruthy();
    await waitFor(() => expect(applause()).toBeTruthy());
  });
  it('does not come when a word is wrong again', async () => {
    await drill(['rätt', 'fel']);
    expect(screen.getByText('1 av 2 rätt')).toBeTruthy();
    await act(async () => { await new Promise((r) => setTimeout(r, 50)); });
    expect(applause()).toBeNull();
  });
  it('does not come when Jonathan is switched off', async () => {
    await updateSettings({ avatarJonathan: false });
    await drill(['rätt', 'rätt']);
    await act(async () => { await new Promise((r) => setTimeout(r, 50)); });
    expect(applause()).toBeNull();
  });
  it('the chapter test hides the tab bar, which covered Fortsätt', () => {
    expect(isFocusRoute({ name: 'subjectTest', id: 'R06-A03.1' })).toBe(true);
  });
  it('the chests hold only Urara', () => {
    expect(CHEST_MOMENTS).toHaveLength(6);
    for (const m of CHEST_MOMENTS) expect(m.name.startsWith('urara-')).toBe(true);
  });
});
