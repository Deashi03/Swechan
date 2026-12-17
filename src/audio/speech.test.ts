import { afterEach, describe, expect, it, vi } from 'vitest';
import { pickSwedish } from './speech';

describe('pickSwedish', () => {
  it('prefers a local Swedish voice and accepts sv_SE spelling', () => {
    const voices = [
      { lang: 'en-US', localService: true },
      { lang: 'sv_SE', localService: false },
      { lang: 'sv-SE', localService: true },
    ];
    expect(pickSwedish(voices)).toBe(voices[2]);
  });
  it('returns null without a Swedish voice', () => {
    expect(pickSwedish([{ lang: 'ja-JP', localService: true }])).toBeNull();
  });
});

function stubSpeech(apple: boolean) {
  const state = { voices: [] as { lang: string; localService: boolean; name: string }[], spoken: [] as { text: string; lang: string }[] };
  const synth = {
    getVoices: () => state.voices,
    addEventListener: () => {},
    removeEventListener: () => {},
    speak: (u: { text: string; lang: string }) => state.spoken.push(u),
    cancel: () => {},
    resume: () => {},
    speaking: false,
    pending: false,
    paused: false,
  };
  vi.stubGlobal('speechSynthesis', synth);
  Object.defineProperty(window, 'speechSynthesis', { value: synth, configurable: true });
  vi.stubGlobal('SpeechSynthesisUtterance', class { lang = ''; rate = 1; voice: unknown = null; volume = 1; onend: unknown; onerror: unknown; constructor(public text: string) {} });
  vi.stubGlobal('navigator', apple
    ? { vendor: 'Apple Computer, Inc.', userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X)', platform: 'iPhone', maxTouchPoints: 5 }
    : { vendor: 'Google Inc.', userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X)', platform: 'iPhone', maxTouchPoints: 5 });
  return state;
}

describe('BrowserSpeech when the voices arrive late', () => {
  afterEach(() => { vi.unstubAllGlobals(); vi.useRealTimers(); vi.resetModules(); });

  it('does not keep a negative answer (Chromium with iPhone emulation)', async () => {
    vi.useFakeTimers();
    const st = stubSpeech(false);
    const { getSpeech } = await import('./speech');
    const sp = getSpeech();
    const first = sp.isAvailable();
    await vi.advanceTimersByTimeAsync(1600);
    expect(await first).toBe(false);
    sp.speak('hej', { raw: true });
    expect(st.spoken).toEqual([]);
    st.voices = [{ lang: 'sv-SE', localService: true, name: 'Alva' }];
    expect(await sp.isAvailable()).toBe(true);
    sp.speak('hej', { raw: true });
    expect(st.spoken.map((u) => u.text)).toEqual(['hej']);
  });

  it('speaks with lang sv-SE on a real iPhone whose voice list stays empty', async () => {
    vi.useFakeTimers();
    const st = stubSpeech(true);
    const { getSpeech } = await import('./speech');
    const sp = getSpeech();
    const ok = sp.isAvailable();
    await vi.advanceTimersByTimeAsync(1600);
    expect(await ok).toBe(true);
    sp.speak('hej', { raw: true });
    expect(st.spoken.map((u) => [u.text, u.lang])).toEqual([['hej', 'sv-SE']]);
  });
});

describe('1.18 (B5): a reading that is dropped is not lost', () => {
  afterEach(() => { vi.unstubAllGlobals(); vi.useRealTimers(); vi.resetModules(); });

  it('waits for a stop to settle, and tries once more when the reading never starts', async () => {
    vi.useFakeTimers();
    const st = stubSpeech(true);
    // A real utterance has onstart; this one never fires it (as when iPhone drops it).
    vi.stubGlobal('SpeechSynthesisUtterance', class { lang = ''; rate = 1; voice: unknown = null; volume = 1; onend: unknown; onerror: unknown; onstart: unknown = null; constructor(public text: string) {} });
    const synth = window.speechSynthesis as unknown as { speaking: boolean };
    const { getSpeech, START_WATCH_MS } = await import('./speech');
    const sp = getSpeech();
    const ok = sp.isAvailable();
    await vi.advanceTimersByTimeAsync(1600);
    expect(await ok).toBe(true);
    synth.speaking = true;
    sp.speak('kök', { raw: true });
    expect(st.spoken).toEqual([]);
    synth.speaking = false;
    await vi.advanceTimersByTimeAsync(80);
    expect(st.spoken.map((u) => u.text)).toEqual(['kök']);
    await vi.advanceTimersByTimeAsync(START_WATCH_MS + 200);
    expect(st.spoken.map((u) => u.text)).toEqual(['kök', 'kök']);
    await vi.advanceTimersByTimeAsync(START_WATCH_MS + 200);
    expect(st.spoken.length).toBe(2);
    expect(sp.state?.().lost).toBe(1);
  });
});
