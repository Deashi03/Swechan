/**
 * Ljud, svit och firande under ett pass (1.0). Övningarna skickar bara händelser (events.ts);
 * här blir de ljud, vibration, svitetikett, toast var femte rätt och fyrverkeri var tionde.
 * Regel (beslut 2 december): bara rätt på första försöket ökar sviten. Rätt på andra försöket
 * får ett enkelt rätt-ljud, och ett fel nollställer sviten.
 */
import { useSyncExternalStore } from 'react';
import { subscribe, type LearningEvent } from './events';
import { milestoneLevel } from './combo';
import { audioSessionEnd, audioSessionStart, celebrate, fx, prepareHarp, streakFireworks } from './fx';

export type Tally = {
  /** Right answers in a row (first try only). */
  combo: number;
  best: number;
  /** Toast shown on every fifth answer in a row; `id` changes so the animation restarts. */
  toast: { id: number; n: number; level: number } | null;
};

let tally: Tally = { combo: 0, best: 0, toast: null };
const listeners = new Set<() => void>();
const set = (t: Tally) => { tally = t; listeners.forEach((l) => l()); };

/** The pure rule, exported for tests. */
export function nextTally(t: Tally, e: LearningEvent, toastId: number): Tally {
  if (e.type === 'answer_incorrect') return t.combo === 0 && !t.toast ? t : { ...t, combo: 0, toast: null };
  if (e.type !== 'answer_correct' || !e.firstTry) return t;
  const combo = t.combo + 1;
  return { combo, best: Math.max(t.best, combo), toast: combo % 5 === 0 ? { id: toastId, n: combo, level: milestoneLevel(combo) } : t.toast };
}

let toastId = 0;
function onEvent(e: LearningEvent) {
  if (e.type === 'answer_incorrect') { if (e.letters?.length && e.letters.some(Boolean)) fx.letters(e.letters); else fx.wrong(); set(nextTally(tally, e, toastId)); return; }
  if (e.type !== 'answer_correct') return;
  const next = nextTally(tally, e, ++toastId);
  fx.correct(e.firstTry ? next.combo : 1);
  if (e.firstTry && milestoneLevel(next.combo)) streakFireworks(next.combo);
  set(next);
}

let unsubscribe: (() => void) | null = null;

/** A session (learn, review or placement) starts: the sound engine is kept ready and the combo starts at zero. */
export function startSessionFx(): void {
  set({ combo: 0, best: 0, toast: null });
  unsubscribe?.();
  unsubscribe = subscribe(onEvent);
  audioSessionStart();
  prepareHarp();
}

/** The session ends (or is paused): stop listening and let the sound engine sleep after `afterMs`. */
export function endSessionFx(afterMs = 0): void {
  unsubscribe?.();
  unsubscribe = null;
  audioSessionEnd(afterMs);
}

/** The finish: music, fireworks and confetti. The sound engine sleeps when the music is over. */
export function finishSessionFx(): void {
  endSessionFx(4500);
  celebrate();
}

export function clearToast(): void { if (tally.toast) set({ ...tally, toast: null }); }

export function useTally(): Tally {
  return useSyncExternalStore((l) => { listeners.add(l); return () => listeners.delete(l); }, () => tally);
}

export const getTally = () => tally;

/** Ångra (1.1): the combo goes back to what it was before the undone answer. */
export function restoreTally(t: Tally): void { set(t); }
