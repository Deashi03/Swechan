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

describe('1.18.8: quick taps on the speaker do not confuse the reading', () => {
  afterEach(() => { vi.unstubAllGlobals(); vi.useRealTimers(); vi.resetModules(); });

  async function setup() {
    vi.useFakeTimers();
    const st = stubSpeech(true);
    let cancels = 0;
    vi.stubGlobal('SpeechSynthesisUtterance', class { lang = ''; rate = 1; voice: unknown = null; volume = 1; onend: unknown; onerror: unknown; onstart: (() => void) | null = null; constructor(public text: string) {} });
    const synth = window.speechSynthesis as unknown as { speaking: boolean; pending: boolean; cancel: () => void; speak: (u: { text: string; lang: string; onstart: (() => void) | null }) => void };
    synth.cancel = () => { cancels++; };
    synth.speak = (u) => { st.spoken.push(u); synth.speaking = true; u.onstart?.(); };
    const { getSpeech, REPEAT_TAP_MS, START_WATCH_MS } = await import('./speech');
    const sp = getSpeech();
    const ok = sp.isAvailable();
    await vi.advanceTimersByTimeAsync(1600);
    expect(await ok).toBe(true);
    return { st, synth, sp, cancels: () => cancels, REPEAT_TAP_MS, START_WATCH_MS };
  }

  it('a second tap on the same word right after the first lets the reading go on', async () => {
    const { st, sp, cancels, REPEAT_TAP_MS } = await setup();
    sp.speak('kök', { raw: true });
    sp.speak('kök', { raw: true });
    await vi.advanceTimersByTimeAsync(REPEAT_TAP_MS - 100);
    sp.speak('kök', { raw: true });
    expect(st.spoken.map((u) => u.text)).toEqual(['kök']);
    expect(cancels()).toBe(0);
  });

  it('taps while a stop settles cancel once, and only the last one is read', async () => {
    const { st, synth, sp, cancels } = await setup();
    sp.speak('ett', { raw: true });
    await vi.advanceTimersByTimeAsync(500);
    sp.speak('två', { raw: true });
    sp.speak('tre', { raw: true });
    sp.speak('fyra', { raw: true });
    expect(cancels()).toBe(1);
    synth.speaking = false;
    await vi.advanceTimersByTimeAsync(120);
    expect(st.spoken.map((u) => u.text)).toEqual(['ett', 'fyra']);
  });

  it('a reading that is heard without onstart is not cut and said again', async () => {
    const { st, synth, sp, START_WATCH_MS } = await setup();
    synth.speak = (u) => { st.spoken.push(u); synth.speaking = true; };
    sp.speak('hej', { raw: true });
    await vi.advanceTimersByTimeAsync(START_WATCH_MS + 300);
    expect(st.spoken.map((u) => u.text)).toEqual(['hej']);
  });

  // 1.20.4 (produktägaren: ljuden ska komma direkt).
  it('a reading that replaces another starts as soon as the voice is quiet', async () => {
    const { st, synth, sp } = await setup();
    const { SETTLE_FIRST_MS } = await import('./speech');
    sp.speak('ett', { raw: true });
    await vi.advanceTimersByTimeAsync(500);
    sp.speak('två', { raw: true });
    synth.speaking = false;
    // On iPhone (as stubbed here) there is a 30 ms breath after the voice has fallen silent.
    await vi.advanceTimersByTimeAsync(SETTLE_FIRST_MS + 30 + 1);
    expect(st.spoken.map((u) => u.text)).toEqual(['ett', 'två']);
    expect(SETTLE_FIRST_MS).toBeLessThanOrEqual(15);
  });

  it('a reading whose end is never reported lets the app go on soon after its expected length', async () => {
    const { sp } = await setup();
    const { spokenMs, END_MARGIN_MS } = await import('./speech');
    const onEnd = vi.fn();
    sp.speak('en tvättmaskin', { raw: true, rate: 1, onEnd }); // the stub starts it and never ends it
    await vi.advanceTimersByTimeAsync(spokenMs('en tvättmaskin', 1) + END_MARGIN_MS - 20);
    expect(onEnd).not.toHaveBeenCalled();
    await vi.advanceTimersByTimeAsync(40);
    expect(onEnd).toHaveBeenCalledTimes(1);
  });
});
