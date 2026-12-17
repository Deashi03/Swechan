/**
 * 1.11 (etapp 8): opening chests and trophies (db v5, table `rewards`). A reward is recorded when it is shown,
 * so it is never opened twice. The optional chapter conversation is noted on the chapter's record and never
 * counts for anything.
 */
import { getContent } from '../content/repository';
import { loadTrackPath } from '../content/trackPathRuntime';
import type { TrackPath } from '../content/tracks';
import { getDb, getMeta } from '../storage/db';
import type { RewardRecord, StreakState } from '../storage/types';
import { completedInOrder, nextChestMoment, pendingRewards, staleChapters, type PendingReward } from './chapters';

async function opened(): Promise<Set<string>> {
  return new Set((await getDb().rewards.toArray()).map((r) => r.id));
}

/**
 * Rewards that are due and not opened yet. Read only: inside a live query, pass the path (loaded outside it) so
 * that only the database is read; without it the learner's path is loaded first.
 */
export async function getPendingRewards(path?: TrackPath | null): Promise<PendingReward[]> {
  const p = path === undefined ? await loadTrackPath().catch(() => null) : path;
  const [progress, done] = await Promise.all([getDb().moduleProgress.toArray(), opened()]);
  return pendingRewards(progress, done, p);
}

const wordsIn = (moduleIds: readonly string[]) => moduleIds.reduce((n, id) => n + (getContent().getModule(id)?.words.length ?? 0), 0);

/** The moments the learner's chests have unlocked, oldest first. */
export async function unlockedMoments(): Promise<string[]> {
  return (await getDb().rewards.where('kind').equals('chapter').sortBy('number')).flatMap((r) => (r.moment ? [r.moment] : []));
}

/** Records a pending reward as opened, with its figures as they are now. Opening twice returns the first record. */
export async function openReward(p: PendingReward, at = Date.now()): Promise<RewardRecord> {
  const db = getDb();
  // Outside the transaction: loading the path is not a database operation.
  const courseIds = p.kind === 'course' ? (await loadTrackPath()).modulesOfCourse(p.course) : [];
  return db.transaction('rw', db.rewards, db.moduleProgress, db.meta, async () => {
    const existing = await db.rewards.get(p.id);
    if (existing) return existing;
    const streak = (await getMeta<StreakState>('streak'))?.current ?? 0;
    let rec: RewardRecord;
    if (p.kind === 'chapter') {
      const progress = await db.moduleProgress.toArray();
      const before = await opened();
      await db.rewards.bulkPut(staleChapters(progress, before, at));
      const moment = nextChestMoment(await unlockedMoments());
      rec = { id: p.id, kind: 'chapter', number: p.number, openedAt: at, moduleIds: p.moduleIds, words: wordsIn(p.moduleIds), streak, days: p.days, ...(moment ? { moment: moment.name } : {}) };
    } else {
      const ids = courseIds;
      const progress = completedInOrder(await db.moduleProgress.toArray()).filter((m) => ids.includes(m.moduleId));
      rec = { id: p.id, kind: 'course', number: p.course.number, courseId: p.course.id, systemId: p.course.systemId, openedAt: at, moduleIds: [], words: wordsIn(ids), streak, days: new Set(progress.map((m) => m.completedDate)).size };
    }
    await db.rewards.put(rec);
    return rec;
  });
}

/** The chapter conversation was done (or undone). */
export async function markChapterTalk(chapter: number, done = true, at = Date.now()): Promise<void> {
  await getDb().rewards.update(`chapter:${chapter}`, { talkDoneAt: done ? at : undefined });
}
