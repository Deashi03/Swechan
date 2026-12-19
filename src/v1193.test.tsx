/**
 * 1.19.3 (produktägaren 19 december: allt i modulerna ska ske utan hack eller avbrott). Mätningen görs i en
 * emulerad telefon med `npm run perf:module` (scripts/perf-module.mjs); här hålls reglerna som mätningen ledde till.
 */
import { act, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { getContent } from './content/repository';
import { allWordImages } from './content/images';
import { newLearnSession } from './learning/learnPlan';
import { whenIdle } from './lib/idle';
import { getDb } from './storage/db';
import { updateSettings } from './storage/settings';
import type { LearnSessionState } from './storage/types';
import { useSettings } from './ui/app/hooks';
import { loadedRenderer, preloadVisualsIdle, resetPreloadForTests } from './ui/components/preloadVisual';
import { SpeakButton } from './ui/components/SpeakButton';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { LearnSession } from './ui/screens/LearnSession';
import { resetSpeechFound, speechFound } from './ui/session/useSpeechReady';
import * as speech from './audio/speech';

describe('the settings are read once for the whole app', () => {
  function Rate({ id }: { id: string }) {
    const s = useSettings();
    return <span data-testid={id}>{s.ttsRate}</span>;
  }
  it('twelve components share one read of the database, and all follow a change', async () => {
    const meta = getDb().meta;
    const get = vi.spyOn(meta, 'get');
    render(<>{Array.from({ length: 12 }, (_, i) => <Rate key={i} id={`r${i}`} />)}</>);
    await act(async () => { await new Promise((r) => setTimeout(r, 50)); });
    const reads = get.mock.calls.filter((c) => (c[0] as unknown) === 'settings').length;
    expect(reads).toBeLessThanOrEqual(2);
    await act(async () => { await updateSettings({ ttsRate: 0.7 }); await new Promise((r) => setTimeout(r, 50)); });
    for (let i = 0; i < 12; i++) expect(screen.getByTestId(`r${i}`).textContent).toBe('0.7');
    await act(async () => { await updateSettings({ ttsRate: 0.9 }); await new Promise((r) => setTimeout(r, 50)); });
    expect(screen.getByTestId('r0').textContent).toBe('0.9');
    get.mockRestore();
  });
});

describe('the speaker buttons are there in the first drawing', () => {
  afterEach(() => { vi.restoreAllMocks(); resetSpeechFound(); });
  it('a voice that has been found is remembered, a missing one is asked for again', async () => {
    const isAvailable = vi.fn().mockResolvedValue(false);
    vi.spyOn(speech, 'getSpeech').mockReturnValue({ isAvailable, speak: vi.fn(), speakAll: vi.fn(), stop: vi.fn(), voiceName: 'Alva' });
    const first = render(<SpeakButton text="hej" />);
    await act(async () => { await Promise.resolve(); });
    expect(first.container.querySelector('button')).toBeNull();
    expect(speechFound()).toBe(false);
    first.unmount();

    isAvailable.mockResolvedValue(true);
    const second = render(<SpeakButton text="hej" />);
    await act(async () => { await Promise.resolve(); });
    expect(second.container.querySelector('button')).not.toBeNull();
    expect(speechFound()).toBe(true);
    second.unmount();

    // The next button does not ask and is drawn at once.
    const asked = isAvailable.mock.calls.length;
    const third = render(<SpeakButton text="hej" />);
    expect(third.container.querySelector('button')).not.toBeNull();
    expect(isAvailable.mock.calls.length).toBe(asked);
  });
});

describe('work that must not land on a tap', () => {
  it('whenIdle runs later, once, and can be cancelled', async () => {
    const a = vi.fn();
    const b = vi.fn();
    whenIdle(a, 20);
    const cancel = whenIdle(b, 20);
    cancel();
    expect(a).not.toHaveBeenCalled();
    await new Promise((r) => setTimeout(r, 120));
    expect(a).toHaveBeenCalledTimes(1);
    expect(b).not.toHaveBeenCalled();
  });

  it('the visuals of a session are loaded one at a time, and all of them arrive', async () => {
    resetPreloadForTests();
    const imgs = allWordImages().filter((i) => i.kind === 'illustration' && i.motif.includes('.')).slice(0, 3);
    preloadVisualsIdle(imgs.map((i) => i.senseId));
    preloadVisualsIdle(imgs.map((i) => i.senseId)); // asking twice changes nothing
    await vi.waitFor(() => {
      for (const i of imgs) if (i.kind === 'illustration') expect(loadedRenderer()?.renderWordArt(i.motif)).toBeTruthy();
    }, { timeout: 15000 });
  });
});

describe('the session is left alone when the page around it is drawn again', () => {
  const repo = getContent();
  const m = repo.modules.find((x) => x.words.length === 10)!;
  let state: LearnSessionState;
  beforeEach(async () => {
    await repo.ensureSenses(m.words.map((w) => w.senseId));
    state = newLearnSession(m.words, repo, 7, new Map(), m.practiceRounds);
  });

  it('keeps the card and uses the newest callbacks', async () => {
    const save1 = vi.fn().mockResolvedValue(undefined);
    const save2 = vi.fn().mockResolvedValue(undefined);
    const exit = vi.fn();
    const ui = (onSave: (s: LearnSessionState) => Promise<void>) => (
      <DictionarySheetProvider>
        <LearnSession state={state} poolSenseIds={m.words.map((w) => w.senseId)} onSave={onSave} onExit={exit} onFinished={() => undefined} finishedLabel="Vidare" />
      </DictionarySheetProvider>
    );
    const view = render(ui(save1));
    const card = await screen.findByText('Nytt ord', { exact: false });
    const word = document.querySelector('.prompt-word')!;
    // The page is drawn again with a new list and new callbacks (what a saved answer leads to).
    view.rerender(ui(save2));
    expect(document.querySelector('.prompt-word')).toBe(word);
    expect(card.isConnected).toBe(true);
    // Step through the word card; the save that follows goes to the newest callback.
    for (let i = 0; i < 12 && !save2.mock.calls.length; i++) {
      const next = screen.queryByRole('button', { name: /^(Nästa|Öva på ordet)$/ });
      if (!next) break;
      fireEvent.click(next);
      await act(async () => { await new Promise((r) => setTimeout(r, 10)); });
    }
    expect(save2).toHaveBeenCalled();
    expect(save1).not.toHaveBeenCalled();
  });
});
