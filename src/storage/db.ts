/**
 * Local-first persistence (IndexedDB via Dexie).
 *
 * Schema versioning: each change to stores or record shapes adds a new
 * `db.version(n)` with an `upgrade()` that migrates existing data in place.
 * Never delete or rewrite user progress without an explicit migration.
 * The current version is also written into backups (see backup.ts).
 */
import { mergeCards, migrateDailyV3 } from './migrateV3';
import { seedChapters } from '../rewards/chapters';
import Dexie, { type Table } from 'dexie';
import type {
  DailySessionRecord, MetaKey, ModuleProgressRecord, ReadTextRecord, ReviewCardRecord, ReviewEventRecord, RewardRecord, SavedWordRecord, TextReviewRecord, WordListRecord,
} from './types';

export const DB_NAME = 'swechan';
export const DATA_VERSION = 7;

export class SwechanDB extends Dexie {
  meta!: Table<{ key: MetaKey; value: unknown }, MetaKey>;
  cards!: Table<ReviewCardRecord, string>;
  reviewEvents!: Table<ReviewEventRecord, number>;
  moduleProgress!: Table<ModuleProgressRecord, string>;
  dailySessions!: Table<DailySessionRecord, string>;
  savedWords!: Table<SavedWordRecord, string>;
  textReviews!: Table<TextReviewRecord, string>;
  readTexts!: Table<ReadTextRecord, string>;
  rewards!: Table<RewardRecord, string>;
  wordLists!: Table<WordListRecord, string>;

  constructor(name = DB_NAME) {
    super(name);
    this.version(1).stores({
      meta: 'key',
      cards: 'id, senseId, due, dimension, createdDate',
      reviewEvents: '++id, senseId, cardId, date, at',
      moduleProgress: 'moduleId, status, completedDate',
      dailySessions: 'date',
      savedWords: 'senseId, savedAt',
    });
    // 1.0: daily sessions get a retry queue (retryPlan, retryIndex); review events may carry
    // ms, hinted and retry. Indexes are unchanged; existing records are filled in.
    this.version(2).stores({}).upgrade(async (tx) => {
      await tx.table('dailySessions').toCollection().modify((d: { retryPlan?: string[]; retryIndex?: number }) => {
        d.retryPlan ??= [];
        d.retryIndex ??= 0;
      });
    });
    // 1.3: one review card per sense (migrateV3.ts). The dimension index goes; the plans of daily
    // sessions are mapped to the new card ids.
    this.version(3).stores({ cards: 'id, senseId, due, createdDate' }).upgrade(async (tx) => {
      const cards = await tx.table('cards').toArray();
      const events = await tx.table('reviewEvents').toArray();
      const merged = mergeCards(cards, events);
      await tx.table('cards').clear();
      await tx.table('cards').bulkAdd(merged);
      const daily = await tx.table('dailySessions').toArray();
      await tx.table('dailySessions').bulkPut(daily.map((d) => migrateDailyV3(d)));
    });
    // 1.6 (etapp 3): the daily text review (one record per study date) and the words of each read text.
    // New tables only; nothing existing changes. Modules learned over several days (etapp 2) keep their
    // parts in moduleProgress.learnParts, an optional field that older records simply lack.
    this.version(4).stores({ textReviews: 'date, moduleId', readTexts: 'moduleId' }).upgrade(async () => {});
    // 1.11 (etapp 8): opened chests and trophies. Chapters already finished are recorded as opened without being
    // shown, so that nobody who updates gets a row of old chests.
    this.version(5).stores({ rewards: 'id, kind' }).upgrade(async (tx) => {
      const progress = await tx.table('moduleProgress').toArray();
      await tx.table('rewards').bulkPut(seedChapters(progress, Date.now()));
    });
    // Etapp 11: the inriktning (one of six tracks) becomes a path of Universitetssvenska. Completed modules keep
    // no flag: a missing `recommended` counts as recommended. Indexes are unchanged.
    this.version(6).stores({}).upgrade(async (tx) => {
      const row = await tx.table('meta').get('settings');
      if (row?.value && typeof row.value === 'object') await tx.table('meta').put({ key: 'settings', value: migrateFocusSettings(row.value as Record<string, unknown>) });
    });
    // 1.17 (del 3, punkt 12): the learner's own word lists ("Mina listor"). A new table only; nothing existing changes.
    this.version(7).stores({ wordLists: 'id, updatedAt' }).upgrade(async () => {});
  }
}

/** Etapp 11: the track of the old inriktning (etapp 8) → the path it belongs to. */
export const FOCUS_TRACK_TO_PATH: Record<string, string> = {
  natur: 'stem', matematik: 'stem', teknik: 'stem', historia: 'humaniora', samhallsvetenskap: 'samhalle', studier: 'samhalle',
};

/** Etapp 11: settings with `focusTrack` get `focusPath` instead (db v6 and backups before v6). */
export function migrateFocusSettings(v: Record<string, unknown>): Record<string, unknown> {
  if (!('focusTrack' in v)) return v;
  const { focusTrack, ...rest } = v;
  const pathId = typeof focusTrack === 'string' ? FOCUS_TRACK_TO_PATH[focusTrack] ?? null : null;
  return { ...rest, focusPath: rest.focusPath ?? pathId, focusPathSince: rest.focusPathSince ?? (pathId ? Date.now() : null) };
}

let db: SwechanDB | null = null;

export function getDb(): SwechanDB {
  if (!db) db = new SwechanDB();
  return db;
}

/** Tests: give each test a fresh database. */
export async function resetDbForTests(): Promise<SwechanDB> {
  if (db) { db.close(); await Dexie.delete(db.name); }
  db = new SwechanDB(`swechan-test-${Math.random().toString(36).slice(2)}`);
  return db;
}

export const USER_TABLES = ['meta', 'cards', 'reviewEvents', 'moduleProgress', 'dailySessions', 'savedWords', 'textReviews', 'readTexts', 'rewards', 'wordLists'] as const;
export type UserTable = (typeof USER_TABLES)[number];

export async function getMeta<T>(key: MetaKey): Promise<T | undefined> {
  return (await getDb().meta.get(key))?.value as T | undefined;
}
export async function setMeta<T>(key: MetaKey, value: T): Promise<void> {
  await getDb().meta.put({ key, value });
}

/** Ask the browser to keep our storage (reduces risk of eviction on iOS). */
export async function requestPersistentStorage(): Promise<boolean> {
  try {
    return (await navigator.storage?.persist?.()) ?? false;
  } catch {
    return false;
  }
}
