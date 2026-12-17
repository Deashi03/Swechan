/**
 * 1.11 (etapp 8): chapters, chests and trophies (docs/TRACKS_PLAN.md, "Tiomodulen och belöningarna").
 *
 * Ten completed modules make a chapter – a hundred words in ten days – and the chapter ends with a chest. A
 * finished course (Grundkurs, Vardag 1 …) gives a trophy. Chapters count the learner's completed modules in
 * the order they were completed, whatever system they belong to. Pure: no storage, no UI.
 */
import type { CourseSpan, TrackPath } from '../content/tracks';
import type { ModuleProgressRecord, RewardRecord } from '../storage/types';

export const CHAPTER_SIZE = 10;

type Done = Pick<ModuleProgressRecord, 'moduleId' | 'status' | 'completedAt' | 'completedDate'>;

/** The completed modules, oldest first. */
export function completedInOrder(progress: readonly Done[]): Done[] {
  return progress.filter((p) => p.status === 'completed').sort((a, b) => (a.completedAt ?? 0) - (b.completedAt ?? 0) || a.moduleId.localeCompare(b.moduleId));
}

export type ChapterState = {
  /** The chapter the learner is in now (1-based). */
  chapter: number;
  /** Modules completed in it so far (0–9). */
  done: number;
  /** Chapters finished. */
  finished: number;
};

export function chapterState(completedCount: number): ChapterState {
  const finished = Math.floor(completedCount / CHAPTER_SIZE);
  return { chapter: finished + 1, done: completedCount % CHAPTER_SIZE, finished };
}

/** The modules of chapter `n` (1-based). */
export function chapterModules(completed: readonly Done[], n: number): Done[] {
  return completed.slice((n - 1) * CHAPTER_SIZE, n * CHAPTER_SIZE);
}

export const chapterId = (n: number) => `chapter:${n}`;
export const courseRewardId = (courseId: string) => `course:${courseId}`;

/** Records for chapters that were finished before rewards existed: opened, not shown (db v5, backups v4 → v5). */
export function seedChapters(progress: readonly Done[], at: number): RewardRecord[] {
  const done = completedInOrder(progress);
  const out: RewardRecord[] = [];
  for (let n = 1; n <= Math.floor(done.length / CHAPTER_SIZE); n++) {
    const mods = chapterModules(done, n);
    out.push({ id: chapterId(n), kind: 'chapter', number: n, openedAt: mods.at(-1)?.completedAt ?? at, seeded: true, moduleIds: mods.map((m) => m.moduleId), words: 0, streak: 0, days: new Set(mods.map((m) => m.completedDate)).size });
  }
  return out;
}

export type PendingReward =
  | { kind: 'chapter'; id: string; number: number; moduleIds: string[]; days: number }
  | { kind: 'course'; id: string; course: CourseSpan };

/**
 * The rewards that are due and not yet opened, in the order they are shown: the newest chapter (older chapters
 * that are also due are only recorded, see `staleChapters`), then finished courses.
 */
export function pendingRewards(progress: readonly Done[], opened: ReadonlySet<string>, path: TrackPath | null): PendingReward[] {
  const done = completedInOrder(progress);
  const out: PendingReward[] = [];
  const { finished } = chapterState(done.length);
  if (finished > 0 && !opened.has(chapterId(finished))) {
    const mods = chapterModules(done, finished);
    out.push({ kind: 'chapter', id: chapterId(finished), number: finished, moduleIds: mods.map((m) => m.moduleId), days: new Set(mods.map((m) => m.completedDate)).size });
  }
  if (path) {
    const doneIds = new Set(done.map((d) => d.moduleId));
    // Etapp 11: Universitetssvenska's courses count per path (Grundkurs i STEM …). Trophies already won stay.
    const courses = path.systems.flatMap((sys) => sys.id === 'universitet' && path.studyPaths.length ? path.studyPaths.flatMap((p) => path.pathCourses(p.id)) : path.coursesOf(sys.id));
    for (const c of courses) {
      const id = courseRewardId(c.id);
      if (!opened.has(id) && path.modulesOfCourse(c).every((m) => doneIds.has(m))) out.push({ kind: 'course', id, course: c });
    }
  }
  return out;
}

/** Chapters finished before the newest one that were never opened: recorded silently when the newest is opened. */
export function staleChapters(progress: readonly Done[], opened: ReadonlySet<string>, at: number): RewardRecord[] {
  const done = completedInOrder(progress);
  const { finished } = chapterState(done.length);
  return seedChapters(progress, at).filter((r) => r.number < finished && !opened.has(r.id));
}

/** The Urara moments a chest can hold, in the order they are given. Each comes once. */
export const CHEST_MOMENTS = [
  { name: 'urara-beslutsam', sv: 'Urara knyter näven' },
  { name: 'urara-forvanad', sv: 'Urara blir förvånad' },
  { name: 'urara-rodnar', sv: 'Urara rodnar' },
  { name: 'urara-tanker', sv: 'Urara får en idé' },
  { name: 'urara-ratt-svar', sv: 'Urara blir glad' },
  { name: 'urara-jubel', sv: 'Urara jublar' },
] as const;

/** The next moment a chest gives, or undefined when all have been given. */
export function nextChestMoment(unlocked: readonly string[]): (typeof CHEST_MOMENTS)[number] | undefined {
  return CHEST_MOMENTS.find((m) => !unlocked.includes(m.name));
}
