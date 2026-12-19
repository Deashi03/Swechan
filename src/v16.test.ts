/**
 * Swechan 1.6 – two systems (docs/TRACKS_PLAN.md, etapp 1–3): the recommended path alternates between
 * Vardagssvenska and Universitetsord, at most ten new words a day in a module, and the daily text review.
 */
import { describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import { getContent } from './content/repository';
import { TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import { loadTrackPath } from './content/trackPathRuntime';
import { completeReviewItem, dayIsDone, ensureDailySession } from './daily/dailySession';
import { ensureTextReview, answerTextReview, pickQuestions, pickText, textWeight } from './daily/textReview';
import { advanceLearnSession, isLearnSessionDone, planLearnParts } from './learning/learnPlan';
import { completeStep, getModuleProgress, learnPartWaiting, recommendedModule, saveLearnState, startOrResumeLearn } from './modules/moduleService';
import { exportBackup, migrateBackup, BackupSchema } from './storage/backup';
import { DATA_VERSION, getDb } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { todayStudyDate } from './lib/clock';
import { textReviewConfig, sessionConfig } from './config/appConfig';
import { DEFAULT_SETTINGS } from './storage/settings';

const repo = getContent();
const path = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));

async function finishPart(moduleId: string) {
  let s = await startOrResumeLearn(moduleId);
  while (!isLearnSessionDone(s)) s = advanceLearnSession(s, s.plan[s.index]!.kind === 'intro' ? 'seen' : 'first');
  await saveLearnState(moduleId, s);
  return completeStep(moduleId, 'learn');
}

describe('etapp 1: two systems on alternate days', () => {
  it('every published module is on the path exactly once, in one of the two systems', () => {
    const ids = [...path.modulesOf('vardag'), ...path.modulesOf('universitet')];
    expect(new Set(ids).size).toBe(ids.length);
    expect(new Set(ids)).toEqual(new Set(repo.modules.map((m) => m.id)));
  });

  it('the path alternates between the systems, Vardagssvenska first', () => {
    const seq = path.sequence().slice(0, 40).map((id) => path.placeOf(id)!.systemId);
    expect(seq[0]).toBe('vardag');
    for (let i = 1; i < seq.length; i++) expect(seq[i]).not.toBe(seq[i - 1]);
  });

  it('the recommended module follows the path: a new learner starts in Vardagssvenska, then Universitetsord', async () => {
    const env = await setupTestEnv();
    const first = await recommendedModule();
    expect(first?.id).toBe(path.modulesOf('vardag')[0]);
    await getDb().moduleProgress.put({ moduleId: first!.id, contentVersion: first!.contentVersion, status: 'completed', startedAt: 1, completedAt: env.now().getTime(), steps: { learn: 'completed', read: 'completed', converse: 'not_started' } });
    expect((await recommendedModule())?.id).toBe(path.modulesOf('universitet')[0]);
  });

  it('a started module comes first; the optional conversation alone does not start a module', async () => {
    await setupTestEnv();
    const other = path.modulesOf('universitet')[5]!;
    await completeStep(other, 'converse');
    expect((await recommendedModule())?.id).toBe(path.modulesOf('vardag')[0]);
    await startOrResumeLearn(other);
    expect((await recommendedModule())?.id).toBe(other);
  });

  it('the runtime loader gives the same path', async () => {
    const tp = await loadTrackPath();
    // 1.19: a module is named after its own stig. Grundsvenska is never called Universitet, and counts within itself.
    const first = tp.placeOf(path.modulesOf('universitet')[0]!)!;
    expect(first.systemTitle).toBe('Grundsvenska');
    expect([first.stigPosition, first.stigOf]).toEqual([1, tp.modulesOfPath('studiesvenska').length]);
    const names = new Set(path.modulesOf('universitet').map((id) => tp.placeOf(id)!.systemTitle));
    expect([...names].sort()).toEqual(['Grundsvenska', 'Universitet · Humaniora', 'Universitet · STEM', 'Universitet · Samhälle']);
    expect(tp.placeOf(path.modulesOf('vardag')[0]!)?.systemTitle).toBe('Vardagssvenska');
  });
});

describe('etapp 2: at most ten new words a day', () => {
  const words = (n: number) => Array.from({ length: n }, (_, i) => ({ senseId: `s.w${i}.1`, active: false }));

  it('splits a long module into equal day parts in its own order', () => {
    expect(planLearnParts(words(10), () => false, 10)).toHaveLength(1);
    expect(planLearnParts(words(16), () => false, 10).map((p) => p.length)).toEqual([8, 8]);
    expect(planLearnParts(words(23), () => false, 10).map((p) => p.length)).toEqual([8, 8, 7]);
    expect(planLearnParts(words(16), () => false, 10).flat()).toEqual(words(16).map((w) => w.senseId));
  });

  it('words that already have a review card are not new', () => {
    const known = new Set(['s.w0.1', 's.w1.1', 's.w2.1', 's.w3.1', 's.w4.1', 's.w5.1']);
    expect(planLearnParts(words(16), (id) => known.has(id), 10)).toHaveLength(1);
  });

  it('a long module is learned over two days; each part enters the review the same day; the day counts', async () => {
    const env = await setupTestEnv();
    const m = repo.modules.find((x) => x.words.length >= 16)!;
    const p1 = await finishPart(m.id);
    expect(p1.steps.learn).toBe('in_progress');
    expect(p1.learnParts!.parts).toHaveLength(2);
    const part1 = new Set(p1.learnParts!.parts[0]);
    const cards = await getDb().cards.toArray();
    expect(cards.length).toBe(part1.size);
    expect(cards.every((c) => part1.has(c.senseId))).toBe(true);
    const today = await todayStudyDate();
    expect(learnPartWaiting(p1, today)).toBe(true);
    const day = await ensureDailySession();
    expect(day.learnPartsDone).toEqual([m.id]);
    expect(dayIsDone(day)).toBe(true);
    expect((await recommendedModule())?.id).toBe(m.id);
    env.advanceDays(1);
    expect(learnPartWaiting(await getModuleProgress(m.id), await todayStudyDate())).toBe(false);
    const s2 = await startOrResumeLearn(m.id);
    expect(s2.plan.filter((it) => it.kind === 'intro').every((it) => !part1.has(it.senseId))).toBe(true);
    const p2 = await finishPart(m.id);
    expect(p2.steps.learn).toBe('completed');
    expect(p2.status).toBe('in_progress');
    expect(await getDb().cards.count()).toBe(new Set(m.words.map((w) => w.senseId)).size);
    const done = await completeStep(m.id, 'read');
    expect(done.status).toBe('completed');
  });

  it('the review cap guards only against an unreasonable day: default and max 250', () => {
    expect(sessionConfig.maxDailyReviewCount).toBe(250);
    expect(DEFAULT_SETTINGS.dailyReviewCount).toBe(250);
  });
});

describe('etapp 3: the daily text review', () => {
  const cands = (n: number) => Array.from({ length: n }, (_, i) => ({ moduleId: `m.t${i}`, entryIds: [`e${i}`, 'common'] }));

  it('weight 1 + 2 per hard word, today twice, at most four words', () => {
    expect(textWeight(['a', 'b'], new Map())).toBe(1);
    expect(textWeight(['a', 'b'], new Map([['a', 1]]))).toBe(3);
    expect(textWeight(['a', 'b'], new Map([['a', 2], ['b', 1]]))).toBe(7);
    expect(textWeight(['a', 'b', 'c', 'd', 'e'], new Map(['a', 'b', 'c', 'd', 'e'].map((x) => [x, 2])))).toBe(9);
  });

  it('before fifteen texts, the one shown longest ago (or never) comes', () => {
    const shown = new Map([['m.t0', '2026-03-01'], ['m.t2', '2026-02-01']]);
    expect(pickText(cands(3), new Map(), shown, '2026-03-02', 1)).toBe('m.t1');
    expect(pickText(cands(3), new Map(), new Map([...shown, ['m.t1', '2026-02-20']]), '2026-03-02', 1)).toBe('m.t2');
  });

  it('a text shown in the last fourteen days is not chosen, and hard words pull', () => {
    const shown = new Map(cands(20).slice(0, 19).map((c) => [c.moduleId, '2026-02-25']));
    expect(pickText(cands(20), new Map(), shown, '2026-03-02', 7)).toBe('m.t19');
    const hard = new Map([['e3', 2], ['e3b', 2]]);
    const counts = new Map<string, number>();
    for (let seed = 0; seed < 2000; seed++) { const id = pickText(cands(20), hard, new Map(), '2026-03-02', seed)!; counts.set(id, (counts.get(id) ?? 0) + 1); }
    expect(counts.get('m.t3')! / 2000).toBeGreaterThan(0.1); // weight 5 of 24 ≈ 21 %
    expect(counts.size).toBeGreaterThan(15);
  });

  it('three questions, those answered wrong the previous time first', () => {
    const q = pickQuestions(['q1', 'q2', 'q3', 'q4', 'q5'], { q1: true, q2: false, q3: true, q4: false, q5: true }, 3);
    expect(q).toHaveLength(textReviewConfig.questions);
    expect(new Set(q.slice(0, 2))).toEqual(new Set(['q2', 'q4']));
  });

  it('is chosen after the word review, among earlier texts, and stays fixed for the day', async () => {
    const env = await setupTestEnv();
    const m = repo.modules.find((x) => x.words.length <= 10) ?? repo.modules[0]!;
    while ((await getModuleProgress(m.id))?.steps.learn !== 'completed') { await finishPart(m.id); env.advanceDays(1); }
    await completeStep(m.id, 'read');
    // The module was done today: no earlier text yet.
    expect(await ensureTextReview()).toBeUndefined();
    env.advanceDays(1);
    const day = await ensureDailySession();
    expect(day.reviewPlan.length).toBeGreaterThan(0);
    expect(await ensureTextReview()).toBeUndefined(); // the word review is not done yet
    for (const id of day.reviewPlan) await completeReviewItem(day.date, id, { senseId: id, dimension: 'meaning', exerciseType: 'meaning_choice', outcome: 'first', attempts: 1 });
    const rec = (await ensureTextReview())!;
    expect(rec.moduleId).toBe(m.id);
    expect(rec.questionIds).toHaveLength(3);
    const again = await ensureTextReview();
    expect(again).toEqual(rec);
    let r = rec;
    for (const q of rec.questionIds) r = (await answerTextReview(rec.date, q, true))!;
    expect(r.completedAt).toBeDefined();
    // The answers never touch the review schedule.
    expect((await getDb().cards.toArray()).every((c) => c.reviews >= 1)).toBe(true);
  });

  it('backups carry the text review; a 1.5 backup (v3) is migrated', async () => {
    await setupTestEnv();
    const b = await exportBackup();
    expect(b.backupVersion).toBe(DATA_VERSION);
    expect(BackupSchema.safeParse(b).success).toBe(true);
    const old = JSON.parse(JSON.stringify(b));
    old.backupVersion = 3;
    delete old.data.textReviews;
    delete old.data.readTexts;
    expect(BackupSchema.safeParse(migrateBackup(old)).success).toBe(true);
  });
});
