/**
 * Audio service (text-to-speech).
 * Uses the browser's Web Speech API and only if a Swedish voice exists.
 * Callers use `getSpeech()`; a future implementation can play recorded audio
 * files or call an external TTS provider behind the same interface.
 *
 * 1.0 (after the Japanese app 0.3–0.14):
 *  - the learner's own pronunciation corrections are applied to every text (pronunciation.ts),
 *  - `speakAll` reads several texts with a pause in between; a new call cancels the rest,
 *  - the app goes on even if the voice never reports that it has finished (a guard timer),
 *  - "Kan inte lyssna nu" (listening.ts) turns off listening exercises, not the speaker buttons.
 */
import { applyPronunciations, loadPronunciations } from './pronunciation';
import { audioLog } from '../feedback/fx';

export type SpeakOptions = { rate?: number; onEnd?: () => void; /** Read exactly as written (preview of a correction). */ raw?: boolean };

export interface SpeechService {
  /** Resolves true if Swedish speech is available on this device. */
  isAvailable(): Promise<boolean>;
  speak(text: string, opts?: SpeakOptions): void;
  /** Read `texts` one after another with `gapMs` between them. */
  /** 1.18 (P9): `onItem(i)` when text i starts to be heard (read-along). */
  speakAll(texts: string[], opts?: SpeakOptions & { gapMs?: number; onItem?: (i: number) => void }): void;
  stop(): void;
  readonly voiceName: string | null;
  /** 1.5.1: for Ljuddiagnos in the developer tools. */
  state?(): SpeechState;
}

export type SpeechState = { supported: boolean; voice: string; voices: number; speaking: boolean; pending: boolean; paused: boolean; asked: number; started: number; retried?: number; lost?: number };

/** Roughly how long a Swedish text takes to read, plus a margin: the guard for voices that never fire `onend`. */
export const guardMs = (text: string, rate = 0.9) => Math.round(1500 + (text.length * 85) / rate);

/** iPhone and iPad (iPadOS reports itself as a Mac with a touch screen). The vendor check keeps
 *  Chromium's iPhone emulation (e2e) out: it has the iPhone user agent but not Apple's speech. */
export const isAppleMobile = () =>
  typeof navigator !== 'undefined' &&
  navigator.vendor.startsWith('Apple') &&
  (/iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1));

/** 1.18 (B5): how long an utterance may take to start before it is tried again. */
export const START_WATCH_MS = 1200;
/** 1.18.8: a second tap on the same text within this time does not restart the reading. */
export const REPEAT_TAP_MS = 400;
/** 1.18.8: the longest wait for a stop to settle before the next reading starts. */
const SETTLE_MAX_MS = 300;
/** 1.19.2: how soon after a stop the voice is first asked if it is quiet, and how often after that (were 40 and
 *  25 ms). The reading that replaces another one starts as soon as the voice has fallen silent. */
export const SETTLE_FIRST_MS = 12;
export const SETTLE_POLL_MS = 10;
/** 1.19.2: how long after its start a reading may go on past its expected length before the app moves on
 *  without the voice's own "finished" (which iPhone sometimes never sends). */
export const END_MARGIN_MS = 700;
/** How long a Swedish text takes to read aloud, roughly (ms). */
export const spokenMs = (text: string, rate = 0.9) => Math.round((text.length * 85) / rate);
/** Browsers that fire `onstart` (all real ones). The test stubs without it are left alone. */
const canWatch = (u: object) => 'onstart' in u;
/** The screen, for the log. */
const where = () => (typeof location !== 'undefined' ? location.hash.replace(/^#\/?/, '').split('/').slice(0, 3).join('/') || 'hem' : '');

/** Picks the Swedish voice from a voice list. Exported for tests. */
export function pickSwedish(voices: Pick<SpeechSynthesisVoice, 'lang' | 'localService'>[]) {
  const sv = voices.filter((v) => v.lang.toLowerCase().replace('_', '-').startsWith('sv'));
  return sv.find((v) => v.localService) ?? sv[0] ?? null;
}

/**
 * 1.4.2 (iPhone): Safari on iOS
 *  - only starts speech that a tap started, until the first utterance has played: the first tap
 *    therefore speaks an empty utterance, after which the app may speak on its own,
 *  - often returns no voices at first (and in home-screen apps sometimes never): the voice is
 *    looked up again at every call, and on iPhone the text is spoken with lang sv-SE and the
 *    system's Swedish voice when the list is empty,
 *  - can drop an utterance that is spoken right after cancel(), and can be left paused after an
 *    interruption: cancel only when something is playing, and resume() before speaking,
 *  - lets an utterance be garbage-collected before it ends: the current one is kept in a field.
 */
class BrowserSpeech implements SpeechService {
  private voice: SpeechSynthesisVoice | null = null;
  /** No voice list, but the system can speak Swedish anyway (iPhone). */
  private langOnly = false;
  private ready: Promise<boolean> | null = null;
  private run = 0;
  /** Read by nobody: the reference only keeps the utterance alive until it has ended. */
  current: SpeechSynthesisUtterance | null = null;
  /** 1.5.1: utterances that actually started (for Ljuddiagnos). */
  started = 0;
  spoken = 0;
  /** 1.18: utterances tried again, and utterances lost (for Ljuddiagnos and the measurement report). */
  retried = 0;
  lost = 0;
  /** Everything Ljuddiagnos shows about the speech right now. */
  state(): SpeechState {
    const ok = typeof window !== 'undefined' && 'speechSynthesis' in window;
    const synth = ok ? window.speechSynthesis : null;
    return {
      supported: ok,
      voice: this.voiceName ?? 'ingen',
      voices: synth ? synth.getVoices().length : 0,
      speaking: !!synth?.speaking, pending: !!synth?.pending, paused: !!synth?.paused,
      asked: this.spoken, started: this.started, retried: this.retried, lost: this.lost,
    };
  }
  get voiceName() { return this.voice?.name ?? (this.langOnly ? 'Systemets svenska röst' : null); }

  private pick(): boolean {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) return false;
    const voices = window.speechSynthesis.getVoices();
    this.voice = pickSwedish(voices) as SpeechSynthesisVoice | null;
    this.langOnly = !this.voice && voices.length === 0 && isAppleMobile();
    return !!this.voice || this.langOnly;
  }

  isAvailable(): Promise<boolean> {
    if (this.ready) return this.ready;
    void loadPronunciations();
    const ready: Promise<boolean> = new Promise((resolve) => {
      if (typeof window === 'undefined' || !('speechSynthesis' in window)) return resolve(false);
      if (this.pick() && this.voice) return resolve(true);
      const onChange = () => { if (this.pick() && this.voice) resolve(true); };
      window.speechSynthesis.addEventListener?.('voiceschanged', onChange);
      setTimeout(() => {
        window.speechSynthesis.removeEventListener?.('voiceschanged', onChange);
        resolve(this.pick());
      }, 1500);
    });
    // A negative answer is not kept: the voices may arrive later (iPhone), so the next caller asks again.
    this.ready = ready.then((ok) => { if (!ok) this.ready = null; return ok; });
    return this.ready;
  }

  speak(text: string, opts: SpeakOptions = {}) {
    this.speakAll([text], { ...opts, gapMs: 0 });
  }

  /** 1.18.8: every timer of the current reading, cleared when a new reading takes over (no stale callbacks). */
  private timers = new Set<ReturnType<typeof setTimeout>>();
  /** 1.18.8: a stop has been asked for and has not settled yet: later taps wait in the same slot. */
  private settling = false;
  /** 1.18.8: the last request, to recognise a second tap on the same button right after the first. */
  private last: { key: string; at: number } | null = null;

  private later(fn: () => void, ms: number) {
    const t = setTimeout(() => { this.timers.delete(t); fn(); }, ms);
    this.timers.add(t);
    return t;
  }
  private clearTimers() { for (const t of this.timers) clearTimeout(t); this.timers.clear(); }

  speakAll(texts: string[], opts: SpeakOptions & { gapMs?: number; onItem?: (i: number) => void } = {}) {
    const queue = texts.filter((t) => t && t.trim());
    const rate = opts.rate ?? 0.9;
    // 1.18.8 (resilience): a second tap on the same text within REPEAT_TAP_MS is the same wish – the reading that
    // has just begun goes on instead of being cut and restarted (which on iPhone could drop or garble it).
    const key = `${rate}|${opts.raw ? 1 : 0}|${queue.join('\n')}`;
    const t0 = Date.now();
    if (this.last && this.last.key === key && t0 - this.last.at < REPEAT_TAP_MS && (this.current || this.settling)) return;
    this.last = { key, at: t0 };
    const run = ++this.run;
    this.clearTimers();
    if (!this.voice) this.pick();
    if ((!this.voice && !this.langOnly) || !queue.length) { this.settling = false; opts.onEnd?.(); return; }
    const synth = window.speechSynthesis;
    // 1.18 (del 1, B5): Safari on iPhone can drop an utterance that is spoken right after cancel(). When something
    // was playing (the learner tapped on before the reading ended), wait until the stop has settled.
    // 1.18.8: one cancel per settle – taps during the wait only replace what is read once it has settled.
    const busy = this.settling || synth.speaking || synth.pending;
    if (busy && !this.settling) { this.current = null; synth.cancel(); }
    const next = (i: number) => {
      if (run !== this.run) return;
      if (i >= queue.length) { this.current = null; opts.onEnd?.(); return; }
      const text = opts.raw ? queue[i]! : applyPronunciations(queue[i]!);
      let done = false;
      let started = false;
      let guard: ReturnType<typeof setTimeout> | undefined;
      let watch: ReturnType<typeof setTimeout> | undefined;
      const after = () => {
        if (done || run !== this.run) return;
        done = true;
        clearTimeout(guard);
        clearTimeout(watch);
        if (i + 1 < queue.length) this.later(() => next(i + 1), opts.gapMs ?? 1500);
        else next(i + 1);
      };
      const say = (attempt: number) => {
        const u = new SpeechSynthesisUtterance(text);
        const watchable = canWatch(u);
        if (this.voice) u.voice = this.voice;
        u.lang = this.voice?.lang ?? 'sv-SE';
        u.rate = rate;
        u.onend = () => { if (this.current === u) after(); };
        u.onerror = (e) => {
          // 1.5.1: the reason is shown in Ljuddiagnos. "interrupted"/"canceled" also come when the app itself stops.
          const why = (e as SpeechSynthesisErrorEvent).error ?? 'okänt';
          if (run === this.run || (why !== 'interrupted' && why !== 'canceled')) audioLog.add(`uppläsning fel: ${why} (${where()})`);
          if (this.current === u) after();
        };
        u.onstart = () => {
          if (this.current !== u) return;
          started = true; this.started++; opts.onItem?.(i);
          // 1.19.2: once the voice has started, the guard only has to cover the reading itself. Until now it also
          // kept the 1.5 s and the start watch, so a reading whose end was never reported held up what came
          // after it (the options of a listening question, the next sentence) for about 2.5 s more.
          clearTimeout(guard);
          guard = this.later(after, spokenMs(text, rate) + END_MARGIN_MS);
        };
        this.current = u;
        this.spoken++;
        if (synth.paused) synth.resume();
        synth.speak(u);
        if (!watchable) opts.onItem?.(i);
        // 1.18 (B5): an utterance that never starts is tried once more, and every one that is lost is logged.
        clearTimeout(watch);
        if (watchable) watch = this.later(() => {
          if (started || done || run !== this.run) return;
          // 1.18.8: the voice is talking although onstart never came: it is heard, so it is not cut and said again
          // (that gave the doubled, confused reading after quick taps).
          if (synth.speaking && !synth.pending) { started = true; return; }
          if (attempt === 0) {
            audioLog.add(`uppläsningen startade inte, försöker igen (${where()})`);
            this.retried++;
            if (synth.speaking || synth.pending) synth.cancel();
            this.later(() => { if (run === this.run && !done) say(1); }, 120);
          } else { audioLog.add(`uppläsningen uteblev (${where()})`); this.lost++; }
        }, START_WATCH_MS);
      };
      guard = this.later(after, guardMs(text, rate) + START_WATCH_MS);
      say(0);
    };
    if (!busy) { next(0); return; }
    this.settling = true;
    const settle = Date.now();
    const wait = () => {
      if (run !== this.run) return;
      const quiet = !synth.speaking && !synth.pending;
      if (quiet || Date.now() - settle >= SETTLE_MAX_MS) {
        // A short breath after the stop on iPhone, where speak() right after the queue empties can be swallowed.
        const go = () => { if (run !== this.run) return; this.settling = false; next(0); };
        if (quiet && isAppleMobile()) this.later(go, 30); else go();
      } else this.later(wait, SETTLE_POLL_MS);
    };
    this.later(wait, SETTLE_FIRST_MS);
  }

  stop() {
    this.run++;
    this.clearTimers();
    this.settling = false;
    this.last = null;
    this.current = null;
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) window.speechSynthesis.cancel();
  }
}

/** The first tap in the app speaks an empty, silent utterance: after that, iPhone lets the app
 *  speak without a tap of its own (the word card reads the word when it appears). */
let primed = false;
export function primeSpeech() {
  if (primed || typeof window === 'undefined' || !('speechSynthesis' in window)) return;
  primed = true;
  try {
    const synth = window.speechSynthesis;
    if (synth.speaking || synth.pending) return;
    const u = new SpeechSynthesisUtterance(' ');
    u.volume = 0;
    u.lang = 'sv-SE';
    synth.speak(u);
  } catch {
    /* speech is not required */
  }
}
if (typeof window !== 'undefined') {
  for (const ev of ['touchend', 'click', 'keydown'] as const) window.addEventListener(ev, primeSpeech, { capture: true, passive: true, once: true });
  // 1.5.1: after the app has been in the background, iPhone can leave the speech queue stuck ("speaking" with
  // nothing heard, and every later utterance waits behind it). It is emptied when the app is shown again.
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState !== 'visible' || !('speechSynthesis' in window)) return;
    const synth = window.speechSynthesis;
    if (synth.speaking || synth.pending || synth.paused) { audioLog.add('uppläsningskön tömd när appen visades'); synth.cancel(); }
  });
}

let service: SpeechService | null = null;
export function getSpeech(): SpeechService {
  if (!service) service = new BrowserSpeech();
  return service;
}
