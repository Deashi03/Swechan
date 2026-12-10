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

export type SpeakOptions = { rate?: number; onEnd?: () => void; /** Read exactly as written (preview of a correction). */ raw?: boolean };

export interface SpeechService {
  /** Resolves true if Swedish speech is available on this device. */
  isAvailable(): Promise<boolean>;
  speak(text: string, opts?: SpeakOptions): void;
  /** Read `texts` one after another with `gapMs` between them. */
  speakAll(texts: string[], opts?: SpeakOptions & { gapMs?: number }): void;
  stop(): void;
  readonly voiceName: string | null;
}

/** Roughly how long a Swedish text takes to read, plus a margin: the guard for voices that never fire `onend`. */
export const guardMs = (text: string, rate = 0.9) => Math.round(1500 + (text.length * 85) / rate);

class BrowserSpeech implements SpeechService {
  private voice: SpeechSynthesisVoice | null = null;
  private ready: Promise<boolean> | null = null;
  private run = 0;
  get voiceName() { return this.voice?.name ?? null; }

  isAvailable(): Promise<boolean> {
    if (this.ready) return this.ready;
    void loadPronunciations();
    this.ready = new Promise((resolve) => {
      if (typeof window === 'undefined' || !('speechSynthesis' in window)) return resolve(false);
      const pick = () => {
        const voices = window.speechSynthesis.getVoices();
        const sv = voices.filter((v) => v.lang.toLowerCase().replace('_', '-').startsWith('sv'));
        this.voice = sv.find((v) => v.localService) ?? sv[0] ?? null;
        return voices.length > 0;
      };
      if (pick()) return resolve(!!this.voice);
      const onChange = () => { pick(); resolve(!!this.voice); };
      window.speechSynthesis.addEventListener?.('voiceschanged', onChange, { once: true });
      setTimeout(() => { pick(); resolve(!!this.voice); }, 1500);
    });
    return this.ready;
  }

  speak(text: string, opts: SpeakOptions = {}) {
    this.speakAll([text], { ...opts, gapMs: 0 });
  }

  speakAll(texts: string[], opts: SpeakOptions & { gapMs?: number } = {}) {
    const queue = texts.filter((t) => t && t.trim());
    const run = ++this.run;
    if (!this.voice || !queue.length) { opts.onEnd?.(); return; }
    window.speechSynthesis.cancel();
    const rate = opts.rate ?? 0.9;
    const next = (i: number) => {
      if (run !== this.run) return;
      if (i >= queue.length) { opts.onEnd?.(); return; }
      const text = opts.raw ? queue[i]! : applyPronunciations(queue[i]!);
      const u = new SpeechSynthesisUtterance(text);
      u.voice = this.voice;
      u.lang = this.voice!.lang;
      u.rate = rate;
      let done = false;
      const after = () => {
        if (done) return;
        done = true;
        clearTimeout(guard);
        if (i + 1 < queue.length) setTimeout(() => next(i + 1), opts.gapMs ?? 1500);
        else next(i + 1);
      };
      u.onend = after;
      u.onerror = after;
      const guard = setTimeout(after, guardMs(text, rate));
      window.speechSynthesis.speak(u);
    };
    next(0);
  }

  stop() {
    this.run++;
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) window.speechSynthesis.cancel();
  }
}

let service: SpeechService | null = null;
export function getSpeech(): SpeechService {
  if (!service) service = new BrowserSpeech();
  return service;
}
