/**
 * Backup export/import (versioned JSON).
 *
 * - Export contains all user tables (settings, streak, history, schedules,
 *   saved words, module progress). Content is not exported – it ships with the app.
 * - Import validates the whole file first. Invalid files never touch data.
 * - Before replacing data, a restore point (snapshot of current data) is
 *   stored so the import can be undone.
 * - Older backup versions are migrated forward in `migrateBackup`.
 */
import { z } from 'zod';
import { APP_VERSION } from '../config/appConfig';
import { DATA_VERSION, getDb, migrateFocusSettings, USER_TABLES } from './db';
import { mergeCards, migrateDailyV3 } from './migrateV3';
import { seedChapters } from '../rewards/chapters';
import { reloadPronunciations } from '../audio/pronunciation';
import { reloadAcceptedAnswers } from '../learning/acceptedAnswers';

export const BACKUP_FORMAT = 'swechan-backup';

const Evidence = z.object({ ok: z.number().optional(), miss: z.number().optional() });
const Rating = z.enum(['again', 'hard', 'good', 'easy']);
const Card = z.object({
  id: z.string(), senseId: z.string(), track: z.enum(['active', 'passive']),
  skills: z.object({ text: Evidence.optional(), listen: Evidence.optional(), write: Evidence.optional(), inflect: Evidence.optional() }),
  recent: z.array(Rating), reviews: z.number(), lastType: z.string().optional(), lastSkill: z.enum(['text', 'listen', 'write', 'inflect']).optional(),
  createdDate: z.string(), createdAt: z.number(), due: z.number(),
  sched: z.object({ algorithm: z.literal('fsrs'), stability: z.number(), difficulty: z.number(), state: z.number(), scheduledDays: z.number(), learningSteps: z.number(), reps: z.number(), lapses: z.number(), lastReview: z.number().optional() }),
  source: z.enum(['module', 'personal']),
});
const Event = z.object({
  id: z.number().optional(), cardId: z.string().optional(), senseId: z.string(), dimension: z.enum(['meaning', 'spelling', 'inflection']),
  exerciseType: z.string(), phase: z.enum(['learn', 'review', 'extra']), correct: z.boolean(), attempts: z.number(),
  rating: z.enum(['again', 'hard', 'good', 'easy']).optional(), at: z.number(), date: z.string(), nextDue: z.number().optional(), confusedWithSenseId: z.string().optional(),
  ms: z.number().optional(), hinted: z.boolean().optional(), retry: z.boolean().optional(), implied: z.boolean().optional(),
  skill: z.enum(['text', 'listen', 'write', 'inflect']).optional(), predicted: z.number().optional(), stabilityBefore: z.number().optional(),
  difficultyBefore: z.number().optional(), elapsedDays: z.number().optional(), probe: z.boolean().optional(),
});
const StepStatus = z.enum(['not_started', 'in_progress', 'completed']);
const Progress = z.object({
  moduleId: z.string(), contentVersion: z.number(), status: z.enum(['in_progress', 'completed']), startedAt: z.number(),
  completedAt: z.number().optional(), completedDate: z.string().optional(),
  steps: z.object({ learn: StepStatus, read: StepStatus, converse: StepStatus }),
  learn: z.any().optional(), read: z.any().optional(),
  learnParts: z.object({ parts: z.array(z.array(z.string())), index: z.number(), doneDates: z.array(z.string()) }).optional(),
  recommended: z.boolean().optional(),
});
const Daily = z.object({
  date: z.string(), reviewTarget: z.number(), reviewPlan: z.array(z.string()), reviewIndex: z.number(),
  reviewCompletedAt: z.number().optional(), noReviewMaterial: z.boolean(), modulesCompleted: z.array(z.string()),
  completedAt: z.number().optional(), extraReviewsDone: z.number(),
  retryPlan: z.array(z.string()), retryIndex: z.number(),
  learnPartsDone: z.array(z.string()).optional(),
  testsDone: z.array(z.string()).optional(),
});
const TextReview = z.object({
  date: z.string(), moduleId: z.string(), questionIds: z.array(z.string()), index: z.number(), answers: z.record(z.boolean()),
  hardEntryIds: z.array(z.string()), chosenAt: z.number(), completedAt: z.number().optional(),
});
const ReadText = z.object({ moduleId: z.string(), entryIds: z.array(z.string()), contentVersion: z.number() });
const Reward = z.object({
  id: z.string(), kind: z.enum(['chapter', 'course']), number: z.number(), courseId: z.string().optional(), systemId: z.enum(['vardag', 'universitet']).optional(),
  openedAt: z.number(), seeded: z.boolean().optional(), moduleIds: z.array(z.string()), words: z.number(), streak: z.number(), days: z.number(),
  moment: z.string().optional(), talkDoneAt: z.number().optional(),
});
const Saved = z.object({ senseId: z.string(), savedAt: z.number(), queuedForLearning: z.boolean(), learnedAt: z.number().optional() });
const WordList = z.object({ id: z.string(), name: z.string(), senseIds: z.array(z.string()), createdAt: z.number(), updatedAt: z.number(), lastPracticedAt: z.number().optional() });
const Meta = z.object({ key: z.string(), value: z.unknown() });

export const BackupSchema = z.object({
  format: z.literal(BACKUP_FORMAT),
  backupVersion: z.number().int().positive(),
  appVersion: z.string(),
  exportedAt: z.string(),
  data: z.object({
    meta: z.array(Meta),
    cards: z.array(Card),
    reviewEvents: z.array(Event),
    moduleProgress: z.array(Progress),
    dailySessions: z.array(Daily),
    savedWords: z.array(Saved),
    textReviews: z.array(TextReview),
    readTexts: z.array(ReadText),
    rewards: z.array(Reward),
    wordLists: z.array(WordList).optional(),
  }),
});
export type Backup = z.infer<typeof BackupSchema>;

async function snapshot(): Promise<Backup['data']> {
  const db = getDb();
  const [meta, cards, reviewEvents, moduleProgress, dailySessions, savedWords, textReviews, readTexts, rewards, wordLists] = await Promise.all([
    db.meta.toArray(), db.cards.toArray(), db.reviewEvents.toArray(), db.moduleProgress.toArray(), db.dailySessions.toArray(), db.savedWords.toArray(),
    db.textReviews.toArray(), db.readTexts.toArray(), db.rewards.toArray(), db.wordLists.toArray(),
  ]);
  // Never nest old restore points inside backups.
  return { meta: meta.filter((m) => m.key !== 'restorePoint'), cards, reviewEvents, moduleProgress, dailySessions, savedWords, textReviews, readTexts, rewards, wordLists } as Backup['data'];
}

export async function exportBackup(at = new Date()): Promise<Backup> {
  return { format: BACKUP_FORMAT, backupVersion: DATA_VERSION, appVersion: APP_VERSION, exportedAt: at.toISOString(), data: await snapshot() };
}

/** Migrate an older backup to the current DATA_VERSION. */
export function migrateBackup(raw: unknown): unknown {
  const b = raw as { backupVersion?: number };
  if (typeof b?.backupVersion === 'number' && b.backupVersion > DATA_VERSION)
    throw new Error('Säkerhetskopian kommer från en nyare version av Swechan. Uppdatera appen först.');
  // v1 → v2 (1.0): daily sessions get an empty retry queue.
  if (b?.backupVersion === 1) {
    const data = (raw as { data?: { dailySessions?: Record<string, unknown>[] } }).data;
    for (const d of data?.dailySessions ?? []) {
      d.retryPlan ??= [];
      d.retryIndex ??= 0;
    }
    b.backupVersion = 2;
  }
  // v2 → v3 (1.3): one review card per sense; daily plans use the new card ids.
  if (b?.backupVersion === 2) {
    const data = (raw as { data?: { cards?: never[]; reviewEvents?: never[]; dailySessions?: never[] } }).data;
    if (data) {
      data.cards = mergeCards(data.cards ?? [], data.reviewEvents ?? []) as never[];
      data.dailySessions = (data.dailySessions ?? []).map((d) => migrateDailyV3(d)) as never[];
    }
    b.backupVersion = 3;
  }
  // v3 → v4 (1.6): the text review tables start empty.
  if (b?.backupVersion === 3) {
    const data = (raw as { data?: { textReviews?: unknown[]; readTexts?: unknown[] } }).data;
    if (data) { data.textReviews ??= []; data.readTexts ??= []; }
    b.backupVersion = 4;
  }
  // v4 → v5 (1.11, etapp 8): chapters already finished are recorded as opened, so that a restored backup does not
  // bring a row of old chests.
  if (b?.backupVersion === 4) {
    const data = (raw as { data?: { rewards?: unknown[]; moduleProgress?: never[] } }).data;
    if (data) data.rewards ??= seedChapters(data.moduleProgress ?? [], Date.now());
    b.backupVersion = 5;
  }
  // v5 → v6 (etapp 11): the inriktning becomes a path of Universitetssvenska.
  if (b?.backupVersion === 5) {
    const meta = (raw as { data?: { meta?: { key: string; value: unknown }[] } }).data?.meta;
    for (const m of meta ?? []) if (m.key === 'settings' && m.value && typeof m.value === 'object') m.value = migrateFocusSettings(m.value as Record<string, unknown>);
    b.backupVersion = 6;
  }
  // v6 → v7 (1.17 del 3): the word lists start empty.
  if (b?.backupVersion === 6) {
    const data = (raw as { data?: { wordLists?: unknown[] } }).data;
    if (data) data.wordLists ??= [];
    b.backupVersion = 7;
  }
  return raw;
}

export type ImportResult = { ok: true; counts: Record<string, number> } | { ok: false; error: string };

async function replaceAll(data: Backup['data'], restorePoint?: Backup['data']) {
  const db = getDb();
  await db.transaction('rw', USER_TABLES.map((t) => db.table(t)), async () => {
    for (const t of USER_TABLES) await db.table(t).clear();
    await db.meta.bulkPut(data.meta as { key: never; value: unknown }[]);
    await db.cards.bulkPut(data.cards);
    await db.reviewEvents.bulkPut(data.reviewEvents);
    await db.moduleProgress.bulkPut(data.moduleProgress as never[]);
    await db.dailySessions.bulkPut(data.dailySessions);
    await db.savedWords.bulkPut(data.savedWords);
    await db.textReviews.bulkPut(data.textReviews ?? []);
    await db.readTexts.bulkPut(data.readTexts ?? []);
    await db.rewards.bulkPut(data.rewards ?? []);
    await db.wordLists.bulkPut(data.wordLists ?? []);
    if (restorePoint) await db.meta.put({ key: 'restorePoint', value: { createdAt: Date.now(), data: restorePoint } });
    // Restored/imported data has been migrated to this app version (migrateBackup). Mark it as
    // belonging to the running version, otherwise the development reset (applyVersionReset)
    // would wipe an undo or an imported backup again at the next start (0.4 audit finding).
    await db.meta.put({ key: 'appVersion', value: APP_VERSION });
  });
}

/** 1.18 (del 5, Ö10): what a backup holds, read without writing anything (the "provläge" before an import). */
export type BackupPreview = { exportedAt: string; appVersion?: string; cards: number; modulesDone: number; savedWords: number; lists: number; streak: number; studyDays: number };
export function previewBackup(text: string): { ok: true; preview: BackupPreview } | { ok: false; error: string } {
  let parsed: unknown;
  try { parsed = JSON.parse(text); } catch { return { ok: false, error: 'Filen är inte giltig JSON.' }; }
  let migrated: unknown;
  try { migrated = migrateBackup(structuredClone(parsed)); } catch (e) { return { ok: false, error: (e as Error).message }; }
  const res = BackupSchema.safeParse(migrated);
  if (!res.success) return { ok: false, error: 'Filen är inte en giltig Swechan-säkerhetskopia.' };
  const d = res.data.data;
  const streak = d.meta.find((m) => m.key === 'streak')?.value as { current?: number; totalCompletedDays?: number } | undefined;
  return { ok: true, preview: {
    exportedAt: res.data.exportedAt, appVersion: (res.data as { appVersion?: string }).appVersion,
    cards: d.cards.length, modulesDone: d.moduleProgress.filter((m) => (m as { status?: string }).status === 'completed').length,
    savedWords: d.savedWords.length, lists: d.wordLists?.length ?? 0, streak: streak?.current ?? 0, studyDays: streak?.totalCompletedDays ?? 0,
  } };
}

export async function importBackup(text: string): Promise<ImportResult> {
  let parsed: unknown;
  try { parsed = JSON.parse(text); } catch { return { ok: false, error: 'Filen är inte giltig JSON.' }; }
  let migrated: unknown;
  try { migrated = migrateBackup(parsed); } catch (e) { return { ok: false, error: (e as Error).message }; }
  const res = BackupSchema.safeParse(migrated);
  if (!res.success) return { ok: false, error: 'Filen är inte en giltig Swechan-säkerhetskopia.' };
  const current = await snapshot();
  try {
    await replaceAll(res.data.data, current);
    await reloadPronunciations();
    await reloadAcceptedAnswers();
  } catch (e) {
    return { ok: false, error: `Importen misslyckades och inget ändrades: ${(e as Error).message}` };
  }
  const d = res.data.data;
  return { ok: true, counts: { cards: d.cards.length, reviewEvents: d.reviewEvents.length, modules: d.moduleProgress.length, savedWords: d.savedWords.length } };
}

export async function hasRestorePoint(): Promise<number | null> {
  const rp = (await getDb().meta.get('restorePoint'))?.value as { createdAt: number } | undefined;
  return rp?.createdAt ?? null;
}

export async function undoLastImport(): Promise<boolean> {
  const rp = (await getDb().meta.get('restorePoint'))?.value as { data: Backup['data'] } | undefined;
  if (!rp) return false;
  await replaceAll(rp.data);
  await reloadPronunciations();
  await reloadAcceptedAnswers();
  return true;
}

export function downloadJson(filename: string, obj: unknown) {
  const blob = new Blob([JSON.stringify(obj, null, 1)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/** 1.5 (Q5): how often the home screen reminds about a backup (produktägaren: "varannan månad"). */
export const BACKUP_REMINDER_DAYS = 60;

/**
 * 1.5 (Q5): export a backup and hand it to the phone. On iPhone the share sheet opens with the file, so it can
 * be saved in Filer (iCloud Drive) with one tap; elsewhere the file is downloaded. The file is the same
 * versioned backup that "Återställ från fil" in Inställningar reads. Returns false if the learner closed the
 * share sheet without saving.
 */
export async function saveBackupFile(at = new Date()): Promise<boolean> {
  const b = await exportBackup(at);
  const name = `swechan-backup-${b.exportedAt.slice(0, 10)}.json`;
  const text = JSON.stringify(b, null, 1);
  const nav = navigator as Navigator & { canShare?: (d: { files: File[] }) => boolean };
  let saved = true;
  if (typeof File !== 'undefined' && nav.share && nav.canShare) {
    const file = new File([text], name, { type: 'application/json' });
    if (nav.canShare({ files: [file] })) {
      try {
        await nav.share({ files: [file], title: 'Swechan – säkerhetskopia' });
      } catch (e) {
        // Closed without saving: no reminder reset. Any other failure: fall back to a download.
        if ((e as Error)?.name === 'AbortError') saved = false;
        else downloadJson(name, b);
      }
    } else downloadJson(name, b);
  } else downloadJson(name, b);
  if (saved) await getDb().meta.put({ key: 'lastBackupAt', value: at.getTime() });
  return saved;
}

/** True when the last backup (or the first day, if there is none) is at least `BACKUP_REMINDER_DAYS` old. */
export function backupDue(lastBackupAt: number | undefined, installedAt: number | undefined, now: number): boolean {
  const since = lastBackupAt ?? installedAt;
  if (since === undefined) return false;
  return now - since >= BACKUP_REMINDER_DAYS * 86_400_000;
}
