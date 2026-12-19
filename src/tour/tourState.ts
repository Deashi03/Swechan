/**
 * 1.19 (julklappen): where the guided tour is. Kept in meta ('tour'), so a tour that is interrupted (the app is
 * closed) goes on from the same step next time. No new database version: meta is a key–value table.
 */
import { getMeta, setMeta } from '../storage/db';
import { TOUR_STEPS } from './steps';

/** tips (B7): the first-time tips in the exercises already shown. */
/** again (1.19): the tour has been shown before ("Visa rundturen igen"). */
/** paused (1.20.1): she chose to see the rest later, after the tutorial module; it goes on at the next start. */
export type TourState = { step: number; active: boolean; doneAt?: number; skipped?: boolean; tips?: string[]; again?: boolean; paused?: boolean;
  /** 1.20.2: a part shown again from the help page ends before this step. */ until?: number };

let state: TourState = { step: 0, active: false };
const listeners = new Set<() => void>();
const emit = () => { for (const l of listeners) l(); };

export const getTour = (): TourState => state;
export function subscribeTour(cb: () => void): () => void { listeners.add(cb); return () => listeners.delete(cb); }

async function save(next: TourState): Promise<void> {
  state = next;
  emit();
  try { await setMeta('tour', next); } catch { /* the tour still works in memory */ }
}

/** Called once at start: picks up a tour that was going on. */
export async function loadTour(): Promise<TourState> {
  const saved = await getMeta<TourState>('tour');
  if (saved) { state = { ...saved, paused: false, step: Math.min(Math.max(0, saved.step), TOUR_STEPS.length - 1) }; emit(); }
  return state;
}

export const startTour = () => save({ step: 0, active: true, tips: [], again: !!state.doneAt || !!state.again });
export const nextTourStep = () =>
  state.step + 1 >= (state.until ?? TOUR_STEPS.length) ? endTour(false) : save({ ...state, step: state.step + 1 });
/** 1.20.2 (the help page): one part of the tour again – the overview or a station. */
export const startTourPart = (range: { from: number; until: number }) =>
  save({ step: range.from, until: range.until, active: true, tips: state.tips, again: true, ...(state.doneAt ? { doneAt: state.doneAt } : {}) });
/** 1.20.1: after the tutorial module – "Senare": the rest of the tour (act 3) waits for the next start of the app. */
export const pauseTourForLater = () => {
  const at = TOUR_STEPS.findIndex((s) => s.act === 3);
  return save({ ...state, step: at < 0 ? state.step : at, paused: true });
};
/** 1.20.1: after the tutorial module – "Visa resten nu": on to the first step of act 3. */
export const resumeTourAfterTutorial = () => {
  const at = TOUR_STEPS.findIndex((s) => s.act === 3);
  return state.active && at >= 0 ? save({ ...state, step: at, paused: false }) : Promise.resolve();
};
export const endTour = (skipped: boolean) => save({ ...state, step: 0, until: undefined, active: false, doneAt: Date.now(), skipped });

/** B7: tips are shown to someone who has had the tour (the first start at Christmas, or "Visa rundturen igen"). */
export const tipDue = (key: string): boolean => !!state.tips && !state.tips.includes(key);
export const markTipSeen = (key: string) => save({ ...state, tips: [...(state.tips ?? []), key] });

/** 1.20.1: the tutorial module has explained the exercises, so the first real module needs no tips. */
export const markAllTipsSeen = (keys: string[]) => (state.tips ? save({ ...state, tips: [...new Set([...state.tips, ...keys])] }) : Promise.resolve());

/** Test hook. */
export function resetTourForTests(): void { state = { step: 0, active: false }; listeners.clear(); }
