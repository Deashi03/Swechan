/**
 * Tester för uppdatering 1.3: den nya repetitionsmotorn (docs/REPETITION_PLAN_1.3.md, E0–E3).
 * Ett kort per betydelse, färdigheter som turas om, schemaregler S1–S4, dagens urval med golv,
 * datamigrering till version 3, ord som redan finns testas först, dagen räknas efter ord + läsning,
 * och simulatorn.
 */
import Dexie from 'dexie';
import { getContent } from './content/repository';
import { completeReviewItem, ensureDailySession, reviewLoad } from './daily/dailySession';
import type { ExerciseResult } from './learning/exercises/types';
import { advanceLearnSession, buildLearnPlan, markWordKnown, newLearnSession, wordsFromLearn } from './learning/learnPlan';
import { completeStep, saveLearnState, startOrResumeLearn } from './modules/moduleService';
import { engineConfig, isProblem, pickExercise, pickSkill, retryExercise, ruledDue } from './repetition/engine';
import { addWordsToReview, applyProbe } from './repetition/reviewService';
import { meanOf, simulate } from './repetition/sim/simulate';
import { exportBackup, importBackup, migrateBackup } from './storage/backup';
import { getDb, SwechanDB } from './storage/db';
import { mergeCards, migrateDailyV3 } from './storage/migrateV3';
import type { LearnSessionState, Rating, ReviewCardRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { isLearnSessionDone } from './learning/learnPlan';
import { toStudyDate } from './lib/date';

const repo = getContent();
const DAY = 86_400_000;
const sched = (stability = 3, lapses = 0): ReviewCardRecord['sched'] => ({ algorithm: 'fsrs', stability, difficulty: 5, state: 2, scheduledDays: 3, learningSteps: 0, reps: 2, lapses });
const card = (extra: Partial<ReviewCardRecord> = {}): ReviewCardRecord => ({
  id: 's.kök.1', senseId: 's.kök.1', track: 'active', createdDate: '2026-03-01', createdAt: 0, due: 0, sched: sched(), source: 'module',
  skills: {}, recent: [], reviews: 0, ...extra,
});
const res = (senseId: string, exerciseType: ExerciseResult['exerciseType'], outcome: ExerciseResult['outcome'] = 'first'): ExerciseResult =>
  ({ senseId, dimension: exerciseType === 'spelling' ? 'spelling' : 'meaning', exerciseType, outcome, attempts: outcome === 'first' ? 1 : 2 });

describe('1.3 övningsval: färdigheterna turas om', () => {
  it('ett nytt aktivt ord skrivs först, ett passivt förstås i text först', () => {
    expect(pickSkill(card(), false)).toBe('write');
    expect(pickSkill(card({ track: 'passive' }), false)).toBe('text');
  });
  it('aldrig bevisade färdigheter kommer i ordning: skriva, lyssna, text', () => {
    expect(pickSkill(card({ skills: { write: { ok: 1 } } }), false)).toBe('listen');
    expect(pickSkill(card({ skills: { write: { ok: 1 }, listen: { ok: 2 } } }), false)).toBe('text');
    expect(pickSkill(card({ track: 'passive', skills: { text: { ok: 1 } } }), false)).toBe('listen');
  });
  it('en färdighet som missades senast testas igen', () => {
    expect(pickSkill(card({ skills: { write: { ok: 5 }, listen: { ok: 2, miss: 6 }, text: { ok: 3 } }, lastSkill: 'listen' }), false)).toBe('listen');
  });
  it('aktiva ord skrivs minst varannan repetition', () => {
    const proven = { write: { ok: 5 }, listen: { ok: 2 }, text: { ok: 3 } };
    expect(pickSkill(card({ skills: proven, lastSkill: 'text' }), false)).toBe('write');
    expect(pickSkill(card({ skills: proven, lastSkill: 'write' }), false)).toBe('listen'); // proven longest ago
  });
  it('böjning testas först när ordet har lite stabilitet', () => {
    const proven = { write: { ok: 5 }, listen: { ok: 2 }, text: { ok: 3 } };
    expect(pickSkill(card({ skills: proven, lastSkill: 'write', sched: sched(3) }), true)).not.toBe('inflect');
    expect(pickSkill(card({ skills: proven, lastSkill: 'write', sched: sched(engineConfig.inflectFromStability) }), true)).toBe('inflect');
  });
  it('utan röst hoppas lyssning över i stället för att falla tillbaka varje gång', () => {
    expect(pickSkill(card({ skills: { write: { ok: 1 } } }), false, false)).toBe('text');
  });
  it('aldrig samma övningstyp två gånger i rad när färdigheten har fler', () => {
    const days = Array.from({ length: 20 }, (_, i) => `2026-03-${String(i + 1).padStart(2, '0')}`);
    const c = card({ track: 'passive', skills: { text: { ok: 1 }, listen: { ok: 2 } }, sched: sched(10), lastType: 'reverse_choice' });
    for (const d of days) expect(pickExercise(c, d, { inflects: false, hasPicture: false })).not.toBe('reverse_choice');
  });
  it('omprovet testar samma färdighet: ett felstavat ord skrivs igen', () => {
    expect(retryExercise(card({ lastSkill: 'write', lastType: 'spelling' }), false)).toBe('spelling');
    expect(retryExercise(card({ lastSkill: 'listen', lastType: 'listen_choice' }), false)).toBe('listen_choice');
    expect(retryExercise(card({ lastSkill: 'text', lastType: 'context_choice' }), false)).toBe('context_choice');
  });
});

describe('1.3 schemaregler S2–S4', () => {
  const at = new Date('2026-03-10T12:00:00Z');
  const today = '2026-03-10';
  const far = at.getTime() + 30 * DAY;
  it('S3: ett glömt ord kommer nästa studiedag', () => {
    expect(ruledDue(far, 'again', card({ reviews: 3 }), 1, at, today, 'UTC')).toBe(at.getTime() + DAY);
  });
  it('S2: andra repetitionen kommer senast fyra dagar efter den första', () => {
    expect(ruledDue(far, 'good', card({ reviews: 0 }), 0, at, today, 'UTC')).toBe(at.getTime() + 4 * DAY);
    expect(ruledDue(far, 'good', card({ reviews: 1 }), 0, at, today, 'UTC')).toBe(far);
  });
  it('S4: ett svårt ord hålls inom tre dagar tills det klarats tre gånger i rad', () => {
    const hard = card({ reviews: 5, recent: ['good', 'again', 'good', 'again'] });
    expect(isProblem(hard)).toBe(true);
    expect(ruledDue(far, 'good', hard, 0, at, today, 'UTC')).toBe(at.getTime() + 3 * DAY);
    expect(isProblem({ recent: ['again', 'again', 'good', 'good', 'good'], sched: sched() })).toBe(false);
    expect(isProblem({ recent: [], sched: sched(3, 4) })).toBe(true);
  });
});

describe('1.3 första betyget och S1', () => {
  it('svagaste resultatet i steg 1 blir första betyget; "Jag kan redan" ger easy', () => {
    const words = repo.modules[0]!.words.slice(0, 3);
    let s: LearnSessionState = { seed: 1, plan: [], index: 0, results: {} };
    s = { ...s, results: { [`${words[0]!.senseId}|meaning`]: 'first', [`${words[0]!.senseId}|spelling`]: 'failed', [`${words[1]!.senseId}|meaning`]: 'first', [`${words[1]!.senseId}|spelling`]: 'first', [`${words[1]!.senseId}|inflection`]: 'first' } };
    s = markWordKnown(s, words[2]!.senseId, ['meaning']);
    const out = wordsFromLearn(words, s, repo);
    expect(out.find((w) => w.senseId === words[0]!.senseId)!.rating).toBe('again');
    expect(out.find((w) => w.senseId === words[2]!.senseId)!.rating).toBe('easy');
    expect(out.every((w) => w.track === (words.find((x) => x.senseId === w.senseId)!.active ? 'active' : 'passive'))).toBe(true);
  });

  it('S1: orden kommer in i repetitionen när steg 1 är klart, och dagen räknas efter steg 1 + 2 utan samtal', async () => {
    await setupTestEnv();
    const mod = repo.modules[0]!;
    let s = await startOrResumeLearn(mod.id);
    while (!isLearnSessionDone(s)) s = advanceLearnSession(s, s.plan[s.index]!.kind === 'intro' ? 'seen' : 'first');
    await saveLearnState(mod.id, s);
    await completeStep(mod.id, 'learn');
    expect(await getDb().cards.count()).toBe(new Set(mod.words.map((w) => w.senseId)).size);
    const p = await completeStep(mod.id, 'read');
    expect(p.status).toBe('completed');
    const day = await getDb().dailySessions.toArray();
    expect(day[0]!.completedAt).toBeDefined();
    expect(p.steps.converse).toBe('not_started');
  });
});

describe('1.3 dagens urval', () => {
  const add = async (env: Awaited<ReturnType<typeof setupTestEnv>>, n: number, rating: Rating, from = 0) => {
    const ids = repo.entries.flatMap((e) => e.senses.map((x) => x.id)).slice(from, from + n);
    await addWordsToReview(ids.map((senseId) => ({ senseId, track: 'passive' as const, rating })), 'module', env.now(), toStudyDate(env.now(), 'Europe/Stockholm'), 'Europe/Stockholm');
    return ids;
  };
  it('bara förfallna kort upp till taket; golvet 10 fylls med de svagaste', async () => {
    const env = await setupTestEnv();
    await add(env, 3, 'good');
    env.advanceDays(1);
    const d1 = await ensureDailySession();
    expect(d1.reviewPlan.length).toBe(3); // fewer cards than the floor exist
    for (const id of d1.reviewPlan) await completeReviewItem(d1.date, id, res(id, 'meaning_choice'));
    await add(env, 20, 'good', 10);
    // nothing is due tomorrow: the 20 new words are moved a week ahead, the three reviewed are at least two days away
    await getDb().cards.toCollection().modify((c) => { if (c.reviews === 0) c.due = env.now().getTime() + 7 * DAY; });
    env.advanceDays(1);
    const d2 = await ensureDailySession();
    expect(d2.reviewPlan.length).toBe(engineConfig.dailyFloor);
  });
  it('fler förfallna än taket: taket nås och resten är skuld', async () => {
    const env = await setupTestEnv();
    await add(env, 40, 'again');
    env.advanceDays(1);
    const day = await ensureDailySession();
    expect(day.reviewPlan.length).toBe(25);
    expect((await reviewLoad()).debt).toBe(15);
  });
});

describe('1.3 datamigrering till version 3', () => {
  const old = (dim: string, due: number, stability: number, createdAt = 10) => ({
    id: `s.kök.1|${dim}`, senseId: 's.kök.1', dimension: dim, createdDate: '2026-03-01', createdAt, due, sched: sched(stability), source: 'module' as const,
  });
  const ev = (exerciseType: string, rating: Rating, at: number, extra = {}) => ({ cardId: `s.kök.1|x`, senseId: 's.kök.1', exerciseType, phase: 'review', correct: rating !== 'again', attempts: 1, rating, at, ...extra });

  it('slår ihop korten per betydelse: stavningskortets schema, tidigaste förfallotid, bevis ur historiken', () => {
    const merged = mergeCards([old('meaning', 500, 9, 5), old('spelling', 300, 2), old('inflection', 900, 4)], [
      ev('meaning_choice', 'good', 100), ev('spelling', 'again', 200), ev('spelling', 'good', 250, { retry: true }), { ...ev('spelling', 'good', 50), phase: 'learn' },
    ]);
    expect(merged).toHaveLength(1);
    expect(merged[0]).toMatchObject({ id: 's.kök.1', track: 'active', due: 300, createdAt: 5, reviews: 2, recent: ['good', 'again'], lastType: 'spelling', lastSkill: 'write' });
    expect(merged[0]!.sched.stability).toBe(2);
    expect(merged[0]!.skills).toEqual({ text: { ok: 100 }, write: { miss: 200 } });
  });
  it('ett passivt ord blir ett passivt kort; redan migrerade kort lämnas', () => {
    const m = mergeCards([old('meaning', 1, 1)], []);
    expect(m[0]).toMatchObject({ id: 's.kök.1', track: 'passive', skills: {}, reviews: 0 });
    expect(mergeCards(m as never, [])).toBe(m);
  });
  it('dagens plan får de nya id:na, utan dubbletter, och positionen följer med', () => {
    const d = migrateDailyV3({ reviewPlan: ['a|meaning', 'a|spelling', 'b|meaning', 'c|meaning'], reviewIndex: 2, reviewTarget: 4, retryPlan: ['a|spelling'], retryIndex: 0 });
    expect(d).toMatchObject({ reviewPlan: ['a', 'b', 'c'], reviewIndex: 1, reviewTarget: 3, retryPlan: ['a'], retryIndex: 0 });
  });
  it('uppgraderar en version 2-databas utan att förlora något', async () => {
    const name = 'swechan-upgrade-v3-test';
    const db2 = new Dexie(name);
    db2.version(1).stores({ meta: 'key', cards: 'id, senseId, due, dimension, createdDate', reviewEvents: '++id, senseId, cardId, date, at', moduleProgress: 'moduleId, status, completedDate', dailySessions: 'date', savedWords: 'senseId, savedAt' });
    db2.version(2).stores({});
    await db2.open();
    await db2.table('cards').bulkPut([old('meaning', 500, 9), old('spelling', 300, 2)]);
    await db2.table('reviewEvents').add({ ...ev('spelling', 'good', 100), date: '2026-03-05', dimension: 'spelling' });
    await db2.table('dailySessions').put({ date: '2026-03-05', reviewTarget: 2, reviewPlan: ['s.kök.1|meaning', 's.kök.1|spelling'], reviewIndex: 1, retryPlan: [], retryIndex: 0 });
    db2.close();
    const db = new SwechanDB(name);
    const cards = await db.cards.toArray();
    expect(cards).toHaveLength(1);
    expect(cards[0]).toMatchObject({ id: 's.kök.1', track: 'active', due: 300, reviews: 1, skills: { write: { ok: 100 } } });
    expect(await db.reviewEvents.count()).toBe(1);
    expect(await db.dailySessions.get('2026-03-05')).toMatchObject({ reviewPlan: ['s.kök.1'], reviewIndex: 1 });
    expect(await db.cards.where('due').below(400).count()).toBe(1);
    db.close();
    await Dexie.delete(name);
  });
  it('en säkerhetskopia från version 2 migreras och kan importeras', async () => {
    await setupTestEnv();
    const backup = await exportBackup();
    const v2 = { ...backup, backupVersion: 2, data: { ...backup.data, cards: [old('meaning', 500, 9), old('spelling', 300, 2)], dailySessions: [] } };
    expect((migrateBackup(JSON.parse(JSON.stringify(v2))) as { backupVersion: number }).backupVersion).toBe(3);
    const r = await importBackup(JSON.stringify(v2));
    expect(r.ok).toBe(true);
    expect((await getDb().cards.toArray()).map((c) => c.id)).toEqual(['s.kök.1']);
    const again = await importBackup(JSON.stringify(await exportBackup()));
    expect(again.ok).toBe(true);
  });
});

describe('1.3 ord som redan finns testas först (E3)', () => {
  const mod = repo.modules[0]!;
  const active = mod.words.find((w) => w.active)!;
  const passive = mod.words.find((w) => w.senseId !== active.senseId)!;
  const known = new Map<string, 'active' | 'passive'>([[active.senseId, 'active'], [passive.senseId, 'passive']]);

  it('ord med kort kommer först, utan ordkort: aktiva skrivs, passiva förstås', () => {
    const plan = buildLearnPlan(mod.words, repo, 1, known);
    expect(plan.slice(0, 2).map((p) => [p.senseId, p.kind === 'exercise' && p.probe, p.kind === 'exercise' ? p.exerciseType : 'intro'])).toEqual([
      [active.senseId, true, 'spelling'],
      [passive.senseId, true, expect.stringMatching(/meaning_choice|image_choice/)],
    ]);
    expect(plan.some((p) => p.kind === 'intro' && known.has(p.senseId))).toBe(false);
  });
  it('rätt: en kontextfråga och resten hoppas över; fel: ordet presenteras som nytt', () => {
    let s = newLearnSession(mod.words, repo, 1, known);
    s = advanceLearnSession(s, 'first');
    expect(s.plan[1]).toMatchObject({ senseId: active.senseId, exerciseType: 'context_choice' });
    expect(s.plan.filter((p) => p.senseId === active.senseId)).toHaveLength(2);
    let w = newLearnSession(mod.words, repo, 1, known);
    w = advanceLearnSession(w, 'failed');
    expect(w.plan[1]).toMatchObject({ kind: 'intro', senseId: active.senseId });
    expect(w.plan.filter((p) => p.senseId === active.senseId).length).toBeGreaterThan(3);
  });
  it('svaret räknas som en riktig repetition, men inte samma dag som kortet skapades', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([{ senseId: active.senseId, track: 'active', rating: 'good' }], 'module', env.now(), '2026-03-02', 'Europe/Stockholm');
    await applyProbe(res(active.senseId, 'spelling'), env.now(), '2026-03-02', 'Europe/Stockholm');
    expect((await getDb().cards.get(active.senseId))!.reviews).toBe(0);
    env.advanceDays(3);
    await applyProbe(res(active.senseId, 'spelling'), env.now(), '2026-03-05', 'Europe/Stockholm');
    const c = (await getDb().cards.get(active.senseId))!;
    expect(c).toMatchObject({ reviews: 1, lastSkill: 'write' });
    const events = await getDb().reviewEvents.toArray();
    expect(events.map((e) => [e.phase, e.probe])).toEqual([['learn', true], ['review', true]]);
  });
  it('startOrResumeLearn hittar orden som redan har kort', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([{ senseId: active.senseId, track: 'active', rating: 'good' }], 'module', env.now(), '2026-03-02', 'Europe/Stockholm');
    const s = await startOrResumeLearn(mod.id);
    expect(s.plan[0]).toMatchObject({ senseId: active.senseId, probe: true });
  });
});

describe('1.3 simulatorn', () => {
  it('en modul varannan dag med tak 75 ger ingen växande skuld på 180 dagar', () => {
    const r = simulate({ days: 180, moduleEvery: 2, cap: 75 });
    expect(meanOf(r.days, 'debt', 150, 180)).toBeLessThan(20);
    expect(r.days.every((d) => d.done <= 75)).toBe(true);
    expect(r.writtenShare).toBeGreaterThan(0.2);
  }, 60_000);
  it('utan nya ord krymper skulden', () => {
    const r = simulate({ days: 150, moduleEvery: 1, cap: 25, stopNewAfter: 60 });
    expect(meanOf(r.days, 'debt', 140, 150)).toBeLessThan(meanOf(r.days, 'debt', 60, 70));
  }, 60_000);
});
