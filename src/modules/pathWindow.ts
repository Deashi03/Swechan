/**
 * 1.7 (etapp 4): the part of the two-sided path that the home screen shows. Completed modules lie below,
 * the recommended module in the middle and the coming modules above, in the order they will be recommended
 * (the learner's own queue first, then the two systems taking turns). Pure, so it is tested without the UI.
 */
import { NO_COUNTERS, type CompletedModule, type PathCounters, type SystemId, type TrackPath } from '../content/tracks';

export type PathStepState = 'done' | 'current' | 'upcoming';

export type PathStep = {
  moduleId: string;
  state: PathStepState;
  /** The system the module belongs to; null for a module outside both systems. */
  systemId: SystemId | null;
  /** Upcoming modules: in how many days the module is reached if every recommendation is followed. */
  inDays?: number;
};

export type PathWindowInput = {
  /** Completed modules with the time they were completed. */
  completed: CompletedModule[];
  /** Etapp 11: when the focus was chosen (the focus pattern counts from here). */
  focusSince?: number | null;
  /** The recommended module (in progress, queued or next on the path). */
  current: string | undefined;
  /** Days the current module still needs (1 when it fits in a day; more for modules learned in day parts). */
  currentDays: number;
  /** The learner's open queue ("Min kö"), in order. */
  queue: string[];
  exists: (moduleId: string) => boolean;
  /** Days a module takes: one per ten new words. */
  daysOf: (moduleId: string) => number;
  before?: number;
  after?: number;
};

/** The completed modules (oldest first), the current module and the coming modules, at most `before` + 1 + `after`. */
export function pathWindow(path: TrackPath, input: PathWindowInput): PathStep[] {
  const { before = 4, after = 15 } = input;
  const sys = (id: string) => path.placeOf(id)?.systemId ?? null;
  const done = [...input.completed].sort((a, b) => (a.completedAt ?? 0) - (b.completedAt ?? 0));
  const steps: PathStep[] = done.slice(-before).map((c) => ({ moduleId: c.moduleId, state: 'done', systemId: sys(c.moduleId) }));
  if (!input.current) return steps;
  steps.push({ moduleId: input.current, state: 'current', systemId: sys(input.current) });
  const seen = new Set(done.map((c) => c.moduleId));
  // Etapp 11: the turn and the focus pattern follow the modules completed as recommended, as in recommendedModule().
  // The current module moves them only when it is the path's own module for the day (not the queue, not free study).
  let last: string | undefined = path.lastRecommended(done);
  let counters: PathCounters = path.countersFrom(done, input.focusSince) ?? NO_COUNTERS;
  if (path.step(seen, last, input.exists, counters)?.pick === input.current) {
    counters = path.advance(counters, input.current);
    last = input.current;
  }
  seen.add(input.current);
  let inDays = Math.max(1, input.currentDays);
  const push = (id: string, recommended: boolean) => {
    steps.push({ moduleId: id, state: 'upcoming', systemId: sys(id), inDays });
    inDays += Math.max(1, input.daysOf(id));
    seen.add(id);
    if (recommended && path.placeOf(id)) { last = id; counters = path.advance(counters, id); }
  };
  for (const id of input.queue) {
    if (steps.length - 1 - Math.min(before, done.length) >= after) break;
    // 1.12 (etapp 9): a locked blandmodul in the queue waits, as in recommendedModule().
    if (!seen.has(id) && input.exists(id) && !path.isLocked(id, seen)) push(id, false);
  }
  while (steps.length - 1 - Math.min(before, done.length) < after) {
    const next = path.step(seen, last, input.exists, counters);
    if (!next) break;
    push(next.pick, true);
  }
  return steps;
}
