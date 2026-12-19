/**
 * Kapitelprov per underämne (planen "Kapitelprov per underämne", beslut 19 december).
 *
 * - The test of a subject chapter opens when every module of the chapter is done. It is not optional: until it is
 *   passed, the subject's later modules are skipped by the day's recommendation and the stig (B6). Free study
 *   ("Utanför ordningen") still opens them.
 * - 20 word questions from the chapter's words (B3); from 24 December also a longer text with 8 reading questions.
 *   Every question weighs the same (B4). Only the first answer counts.
 * - Grade: A from 90 %, B from 85 %, C from 80 %, D from 70 %, E from 60 %, F below 60 %. F = not passed: the test
 *   is taken again, at once if the learner wants, after a short practice on the missed words (B5).
 * - The best result is kept; old tests can always be taken again to improve it.
 * - A word answered wrong falls due in the review the next day; a right answer does not move the schedule (B9).
 *
 * Pure apart from `getSubjectTests`, `saveSubjectTest` and `scheduleMissed` (meta key `subjectTests`, cards).
 */
import type { ChapterIndex, SubjectChapter } from '../content/chapters';
import { getDb, getMeta, setMeta } from '../storage/db';

export const PASS_GRADE_MIN = 60;

export type Grade = 'A' | 'B' | 'C' | 'D' | 'E' | 'F';
export function gradeOf(pct: number): Grade {
  return pct >= 90 ? 'A' : pct >= 85 ? 'B' : pct >= 80 ? 'C' : pct >= 70 ? 'D' : pct >= 60 ? 'E' : 'F';
}
export const passed = (g: Grade | undefined) => !!g && g !== 'F';

export type PartScore = { right: number; total: number };
export type SubjectTestResult = { at: number; right: number; total: number; pct: number; grade: Grade; words: PartScore; text?: PartScore; missed: string[] };
export type SubjectTestRecord = { best: SubjectTestResult; last: SubjectTestResult; attempts: number };
export type SubjectTests = Record<string, SubjectTestRecord>;

/** Scores a finished test. `wordAnswers[i]`: the first answer to word question i was right. */
export function scoreSubjectTest(words: readonly { senseId: string }[], wordAnswers: readonly boolean[], textAnswers: readonly boolean[] = [], at = Date.now()): SubjectTestResult {
  const wr = wordAnswers.filter(Boolean).length;
  const tr = textAnswers.filter(Boolean).length;
  const total = words.length + textAnswers.length;
  const right = wr + tr;
  const pct = total ? Math.round((right / total) * 1000) / 10 : 0;
  const missed = words.filter((_, i) => !wordAnswers[i]).map((w) => w.senseId);
  return { at, right, total, pct, grade: gradeOf(pct), words: { right: wr, total: words.length }, ...(textAnswers.length ? { text: { right: tr, total: textAnswers.length } } : {}), missed };
}

/** Keeps the best result (a later equal result is the new best) and the last one. */
export function withResult(tests: SubjectTests, chapterId: string, r: SubjectTestResult): SubjectTests {
  const prev = tests[chapterId];
  const best = !prev || r.pct >= prev.best.pct ? r : prev.best;
  return { ...tests, [chapterId]: { best, last: r, attempts: (prev?.attempts ?? 0) + 1 } };
}

export type ChapterTestState = 'locked' | 'open' | 'failed' | 'passed';
export function testState(index: ChapterIndex, c: SubjectChapter, done: ReadonlySet<string>, tests: SubjectTests): ChapterTestState {
  const t = tests[c.id];
  if (passed(t?.best.grade)) return 'passed';
  if (!index.isOpen(c, done)) return 'locked';
  return t ? 'failed' : 'open';
}

/**
 * The modules the recommendation and the stig skip (B6): every not-done module of a subject whose test is open or
 * failed, after that chapter. The chapter's own modules are done, so in practice the rest of the subject waits.
 */
export function blockedModules(index: ChapterIndex, done: ReadonlySet<string>, tests: SubjectTests): Set<string> {
  const out = new Set<string>();
  const blockedFrom = new Map<string, number>();
  for (const c of index.file.chapters) {
    const s = testState(index, c, done, tests);
    if ((s === 'open' || s === 'failed') && !blockedFrom.has(c.area)) blockedFrom.set(c.area, c.number);
  }
  for (const c of index.file.chapters) {
    const from = blockedFrom.get(c.area);
    if (from !== undefined && c.number > from) for (const m of c.modules) if (!done.has(m)) out.add(m);
  }
  return out;
}

/** Tests that are open and never taken (the day's step), and tests with F (soft reminders), in the frozen order. */
export function dueTests(index: ChapterIndex, done: ReadonlySet<string>, tests: SubjectTests): { open: SubjectChapter[]; failed: SubjectChapter[] } {
  const open: SubjectChapter[] = [];
  const failed: SubjectChapter[] = [];
  for (const c of index.file.chapters) {
    const s = testState(index, c, done, tests);
    if (s === 'open') open.push(c);
    else if (s === 'failed') failed.push(c);
  }
  return { open, failed };
}

export async function getSubjectTests(): Promise<SubjectTests> {
  return (await getMeta<SubjectTests>('subjectTests')) ?? {};
}

/** Saves a result; returns the record and whether it is the best so far. */
export async function saveSubjectTest(chapterId: string, r: SubjectTestResult): Promise<{ record: SubjectTestRecord; best: boolean }> {
  const all = withResult(await getSubjectTests(), chapterId, r);
  await setMeta('subjectTests', all);
  const record = all[chapterId]!;
  return { record, best: record.best === r };
}

/** B9: the missed words fall due in the review the next day (a card that is due sooner keeps its time). */
export async function scheduleMissed(senseIds: readonly string[], at = Date.now()): Promise<number> {
  const db = getDb();
  const tomorrow = at + 86_400_000;
  let n = 0;
  await db.transaction('rw', db.cards, async () => {
    const cards = await db.cards.where('senseId').anyOf([...senseIds]).toArray();
    for (const c of cards) if (c.due > tomorrow) { await db.cards.update(c.id, { due: tomorrow }); n++; }
  });
  return n;
}
