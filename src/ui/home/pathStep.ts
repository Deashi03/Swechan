/**
 * A step of a drawn stig (StigView builds them, PathView draws them).
 */
import type { SystemId } from '../../content/tracks';

export type PathStepState = 'done' | 'current' | 'upcoming';

export type PathStep = {
  moduleId: string;
  state: PathStepState;
  /** The system the module belongs to; null for a module outside both systems. */
  systemId: SystemId | null;
  /** Upcoming modules: in how many days the module is reached if every recommendation is followed. */
  inDays?: number;
  /** The first module of the stig that is not done, when today's recommended module is on another stig (Urara waits there). */
  next?: true;
  /**
   * Kapitel per underämne (2026-12-19): a chapter test stop instead of a module. `moduleId` is then
   * `prov:<chapter id>` and names no module; `open` when every module of the chapter is done.
   */
  test?: { chapterId: string; titleSv: string; open: boolean; state: 'locked' | 'open' | 'failed' | 'passed'; grade?: string };
};
