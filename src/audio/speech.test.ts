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
