/**
 * When the avatars appear (1.4, rapporten "Var avatarerna ska placeras i Swechan").
 * Pure rules plus a little device-local memory (localStorage), so that a moment is shown once
 * and not every time a screen is opened. Nothing here is user data: it is not in the backup.
 */
import { subscribe } from '../../feedback/events';
import manifest from './manifest.json';

export type AvatarName = keyof typeof manifest;
export type AvatarInfo = { w: number; h: number; frames: number; seq: number[][]; text?: { x: number; y: number; from: number } };
export const AVATARS = manifest as Record<AvatarName, AvatarInfo>;

export const TOGETHER = ['tillsammans-klapp', 'tillsammans-high-five', 'tillsammans-hjarta'] as const satisfies readonly AvatarName[];
export type TogetherName = (typeof TOGETHER)[number];

const read = (k: string): string | null => { try { return localStorage.getItem(`swechan.avatar.${k}`); } catch { return null; } };
const write = (k: string, v: string) => { try { localStorage.setItem(`swechan.avatar.${k}`, v); } catch { /* private mode: the moment is simply shown again */ } };

/** The pure rule: any of the three, never the one shown last time. `rnd` is 0–1. */
export function pickTogether(last: string | null, rnd: number): TogetherName {
  const pool = TOGETHER.filter((n) => n !== last);
  return pool[Math.min(pool.length - 1, Math.floor(rnd * pool.length))]!;
}

/** The animation for a finished pass. Remembers the choice, so the next one is different. */
export function nextTogether(rnd: number = Math.random()): TogetherName {
  const pick = pickTogether(read('together'), rnd);
  write('together', pick);
  return pick;
}

/** `shown` (1.11): the chest moments already shown once, comma-separated. */
export type HomeMemory = { waved: string | null; night: string | null; freeze: string | null; freezeShown: string | null; shown?: string | null };
export type HomeMoment = { name: AvatarName; play: boolean; mark?: keyof HomeMemory };

/** Stable 0–n pick for a date, so the greeting is the same all day. */
const dayPick = (date: string, n: number) => [...date].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7) % n;

/**
 * The pure rule for the home header. In order: a freeze saved the streak (once per freeze),
 * good night (the day is done and it is 21 or later, once per evening), the greeting (the first
 * opening of the day), otherwise the figure stands still.
 * 1.4.1 (produktägarens besked 11 december): Urara sits in the header instead of Jonathan:
 * she greets with a peace sign, pep-talks with "ganbaru" fists and rests calmly at night.
 */
export function homeMoment(today: string, hour: number, allDone: boolean, m: HomeMemory, unlocked: readonly string[] = []): HomeMoment {
  if (m.freeze && m.freeze !== m.freezeShown) return { name: 'urara-ganbaru', play: true, mark: 'freezeShown' };
  if (allDone && hour >= 21 && m.night !== today) return { name: 'urara-vilar', play: true, mark: 'night' };
  // 1.11 (etapp 8): a moment from a chest is shown the first time the home screen opens after it.
  const shown = (m.shown ?? '').split(',');
  const fresh = unlocked.find((n) => n in AVATARS && !shown.includes(n));
  if (fresh) return { name: fresh as AvatarName, play: true, mark: 'shown' };
  // The greeting: the peace sign, or one of the unlocked moments, the same all day.
  if (m.waved !== today) {
    const pool = ['urara-peace', ...unlocked.filter((n) => n in AVATARS)] as AvatarName[];
    return { name: pool[dayPick(today, pool.length)]!, play: true, mark: 'waved' };
  }
  return { name: 'urara', play: false };
}

export function readHomeMemory(): HomeMemory {
  return { waved: read('waved'), night: read('night'), freeze: read('freeze'), freezeShown: read('freezeShown'), shown: read('shown') };
}

/** Called when the moment has been put on screen. */
export function markHomeMoment(moment: HomeMoment, today: string): void {
  if (!moment.mark) return;
  if (moment.mark === 'freezeShown') {
    write('freezeShown', read('freeze') ?? today);
    write('waved', today); // the pep talk is the day's greeting
  } else if (moment.mark === 'shown') {
    write('shown', [...(read('shown') ?? '').split(',').filter(Boolean), moment.name].join(','));
    write('waved', today); // the new moment is the day's greeting
  } else write(moment.mark, today);
}

// The streak is settled when the app starts, often before the home screen exists: remember the freeze.
subscribe((e) => { if (e.type === 'streak_freeze_used') write('freeze', e.date); });

// ---------------------------------------------------------------- 1.4.3: turning a figure off

export type Figure = 'jonathan' | 'urara';
export type FigureSettings = { avatarJonathan: boolean; avatarUrara: boolean };

/** Which figures an animation shows ("tillsammans" shows both). */
export function figuresOf(name: AvatarName): Figure[] {
  if (name.startsWith('tillsammans')) return ['jonathan', 'urara'];
  return name.startsWith('urara') ? ['urara'] : ['jonathan'];
}

const on = (f: Figure, s: FigureSettings) => (f === 'jonathan' ? s.avatarJonathan : s.avatarUrara) !== false;

/** May this animation be shown? Only when every figure in it is switched on. */
export function avatarAllowed(name: AvatarName, s: FigureSettings): boolean {
  return figuresOf(name).every((f) => on(f, s));
}

/** The end-of-pass celebration: both together, or the one who is left alone, or nothing. */
export function celebrationFor(s: FigureSettings, together: () => TogetherName): AvatarName | null {
  const j = on('jonathan', s);
  const u = on('urara', s);
  if (j && u) return together();
  if (j) return 'jonathan-applad';
  if (u) return 'urara-jubel';
  return null;
}

/** 1.20.14: Jonathan applauds a good practice test: at least 80 percent right (grade C in the chapter tests). */
export const goodResult = (right: number, total: number): boolean => total > 0 && right / total >= 0.8;

/**
 * 5, 15, 25 … in a row (10, 20 … is Jonathan's sign). 1.17 (punkt 13): Urara and Jonathan take turns:
 * 5 Urara cheers, 15 Jonathan applauds, 25 Urara "rätt svar", 35 Jonathan proud, then again from the start.
 * A figure switched off in Settings leaves the moment to the other one; both off gives the toast (null).
 */
const FIFTHS: readonly AvatarName[] = ['urara-jubel', 'jonathan-applad', 'urara-ratt-svar', 'jonathan-stolt'];
export function fifthMoment(n: number, s: FigureSettings = { avatarJonathan: true, avatarUrara: true }): AvatarName | null {
  if (n < 5 || n % 10 !== 5) return null;
  const i = Math.floor(n / 10) % FIFTHS.length;
  const name = FIFTHS[i]!;
  if (avatarAllowed(name, s)) return name;
  // The other figure's nearest moment.
  const other = FIFTHS[(i + 1) % FIFTHS.length]!;
  return avatarAllowed(other, s) ? other : null;
}
