/**
 * Tester för uppdatering 1.0 (rapporten från japanska appen): svit, inlärningsplan, spridning,
 * betyg från svarstid, egna uttal, omprov, dygnsgräns 04.00, nya övningstyper och datamigrering.
 */
import Dexie from 'dexie';
import { applyPronunciations, compile, getPronunciation, reloadPronunciations, setPronunciation } from './audio/pronunciation';
import { getContent } from './content/repository';
import { completeRetryItem, completeReviewItem, ensureDailySession } from './daily/dailySession';
import { resetAllProgress } from './dev/devTools';
import { nextTally, type Tally } from './feedback/sessionFx';
import { generateExercise, type GenContext } from './learning/exercises/generate';
import type { ExerciseResult, MatchExercise } from './learning/exercises/types';
import { advanceLearnSession, buildLearnPlan, markWordKnown, newLearnSession, sessionProgress } from './learning/learnPlan';
import { toStudyDate } from './lib/date';
import { addWordsToReview, ratingFor } from './repetition/reviewService';
import { pairKey, similarCards, spreadItems } from './repetition/selection';
import { exportBackup, importBackup, migrateBackup } from './storage/backup';
import { DATA_VERSION, getDb, SwechanDB } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { describeReviewNext } from './ui/screens/ReviewSession';

const repo = getContent();
const words = repo.modules[0]!.words;
const res = (senseId: string, outcome: ExerciseResult['outcome'], extra: Partial<ExerciseResult> = {}): ExerciseResult =>
  ({ senseId, dimension: 'meaning', exerciseType: 'meaning_choice', outcome, attempts: outcome === 'first' ? 1 : 2, ...extra });

describe('svit (combo)', () => {
  const start: Tally = { combo: 0, best: 0, toast: null };
  const ok = (firstTry = true) => ({ type: 'answer_correct' as const, senseId: 's', firstTry });
  it('bara rätt på första försöket ökar sviten; fel nollställer; toast var femte', () => {
    let t = start;
    for (let i = 1; i <= 4; i++) t = nextTally(t, ok(), i);
    expect(t.combo).toBe(4);
    t = nextTally(t, ok(false), 5);
    expect(t.combo).toBe(4);
    t = nextTally(t, ok(), 6);
    expect(t).toMatchObject({ combo: 5, best: 5, toast: { id: 6, n: 5 } });
    t = nextTally(t, { type: 'answer_incorrect', senseId: 's' }, 7);
    expect(t).toEqual({ combo: 0, best: 5, toast: null });
  });
});

describe('inlärningsplan 1.0', () => {
  const plan = buildLearnPlan(words, repo, 7);
  it('frågar om varje ord direkt efter introduktionen och har en dra-till-betydelse-övning per del', () => {
    plan.forEach((it, i) => {
      if (it.kind !== 'intro') return;
      const next = plan[i + 1]!;
      expect(next.kind).toBe('exercise');
      expect(next.senseId).toBe(it.senseId);
      expect(['meaning_choice', 'image_choice']).toContain(next.kind === 'exercise' ? next.exerciseType : '');
    });
    const matches = plan.filter((it) => it.kind === 'exercise' && it.exerciseType === 'match');
    expect(matches.length).toBeGreaterThanOrEqual(1);
    expect(matches[0]!.kind === 'exercise' && matches[0]!.partners!.length).toBeGreaterThanOrEqual(2);
  });

  it('en fel övning kommer tillbaka tills den är rätt; bara första svaret räknas', () => {
    let s = newLearnSession(words, repo, 7);
    while (s.plan[s.index]!.kind === 'intro') s = advanceLearnSession(s, 'seen');
    const item = s.plan[s.index]!;
    const len = s.plan.length;
    s = advanceLearnSession(s, 'failed');
    expect(s.plan.length).toBe(len + 1);
    const at = s.plan.findIndex((p, i) => i >= s.index && p.kind === 'exercise' && p.retry && p.senseId === item.senseId);
    expect(at).toBeGreaterThan(s.index);
    while (s.index < at) s = advanceLearnSession(s, s.plan[s.index]!.kind === 'intro' ? 'seen' : 'first');
    s = advanceLearnSession(s, 'failed'); // fel igen → kommer igen
    expect(s.plan.filter((p) => p.kind === 'exercise' && p.retry && p.senseId === item.senseId).length).toBe(2);
    expect(s.results[`${item.senseId}|meaning`]).toBe('failed');
  });

  it('"Öva igen" lägger tillbaka en rätt övning en gång utan att ändra betyget', () => {
    let s = newLearnSession(words, repo, 7);
    s = advanceLearnSession(s, 'seen');
    const item = s.plan[s.index]!;
    const len = s.plan.length;
    s = advanceLearnSession(s, 'first', { again: true });
    expect(s.plan.length).toBe(len + 1);
    expect(s.results[`${item.senseId}|meaning`]).toBe('first');
  });

  it('dra-till-betydelse påverkar inte ordets betyg', () => {
    let s = newLearnSession(words, repo, 7);
    const m = s.plan.findIndex((p) => p.kind === 'exercise' && p.exerciseType === 'match');
    s = { ...s, index: m };
    s = advanceLearnSession(s, 'failed');
    expect(Object.keys(s.results)).toHaveLength(0);
  });

  it('"Jag kan redan det här ordet" hoppar över ordets övningar och räknar dem som rätt', () => {
    const s0 = newLearnSession(words, repo, 7);
    const id = s0.plan[0]!.senseId;
    const s = markWordKnown(s0, id, ['meaning', 'spelling']);
    expect(s.plan.some((p) => p.senseId === id && !(p.kind === 'exercise' && (p.exerciseType === 'match' || p.exerciseType === 'gender_choice')))).toBe(false);
    expect(s.results).toMatchObject({ [`${id}|meaning`]: 'first', [`${id}|spelling`]: 'first' });
  });

  it('förloppet går från 0 till 1 och har skåror mellan delarna', () => {
    let s = newLearnSession(words, repo, 7);
    expect(sessionProgress(s).value).toBe(0);
    expect(sessionProgress(s).notches.length).toBe(Math.ceil(words.length / 5) - 1);
    while (s.index < s.plan.length) s = advanceLearnSession(s, s.plan[s.index]!.kind === 'intro' ? 'seen' : 'first');
    expect(sessionProgress(s).value).toBe(1);
  });
});

describe('spridning av frågor', () => {
  it('samma ord kommer inte tätare än minGap när det går, och förväxlade ord hålls isär', () => {
    const items = ['a', 'a', 'a', 'b', 'b', 'c', 'c', 'd', 'e', 'f'].map((senseId, i) => ({ senseId, i }));
    const out = spreadItems(items, { minGap: 3 });
    expect(out).toHaveLength(items.length);
    out.forEach((x, i) => { for (let j = Math.max(0, i - 2); j < i; j++) if (out[j]!.senseId === x.senseId) throw new Error(`för tätt vid ${i}`); });
    const similar = similarCards(new Set([pairKey('b', 'c')]));
    const out2 = spreadItems(items, { minGap: 2, similar });
    out2.forEach((x, i) => { if (i && similar(x, out2[i - 1]!)) throw new Error('förväxlade ord i rad'); });
  });

  it('klarar 4 000 frågor snabbt', () => {
    const items = Array.from({ length: 4000 }, (_, i) => ({ senseId: `s${i % 900}` }));
    const t0 = performance.now();
    expect(spreadItems(items, { minGap: 3 })).toHaveLength(4000);
    expect(performance.now() - t0).toBeLessThan(1500);
  });
});

describe('betyg från svarstid och ledtråd', () => {
  it('1.3: fel eller andra försöket → again, ledtråd/långsamt → hard, annars good; inget easy i repetitionen', () => {
    expect(ratingFor(res('s', 'failed'))).toBe('again');
    expect(ratingFor(res('s', 'retry'))).toBe('again');
    expect(ratingFor(res('s', 'first', { hinted: true, ms: 500 }))).toBe('hard');
    expect(ratingFor(res('s', 'first', { ms: 60_000 }))).toBe('good'); // 1.5 (P1): time no longer counts
    expect(ratingFor(res('s', 'first', { ms: 500 }), { recent: ['good', 'again'] })).toBe('hard'); // first right after forgetting
    expect(ratingFor(res('s', 'first', { ms: 500 }), { recent: ['again', 'good'] })).toBe('good');
    expect(ratingFor(res('s', 'first', { ms: 500 }))).toBe('good');
    expect(ratingFor(res('s', 'first', { ms: 500, exerciseType: 'spelling' }))).toBe('good');
    expect(ratingFor(res('s', 'first', { ms: 120_000, exerciseType: 'spelling' }))).toBe('good');
  });
});

describe('egna uttal', () => {
  it('byter bara hela ord, längsta först, utan hänsyn till versaler', () => {
    const list = compile({ 'tvättmedel': 'tvätt-medel', 'tvätt': 'tvett' });
    expect(applyPronunciations('Tvätt och tvättmedel, inte tvättar.', list)).toBe('tvett och tvätt-medel, inte tvättar.');
  });

  it('sparas, följer med säkerhetskopian och finns kvar efter nollställning av framsteg', async () => {
    await setupTestEnv();
    await reloadPronunciations();
    await setPronunciation('Kök', 'schök');
    expect(getPronunciation('kök')).toBe('schök');
    const text = JSON.stringify(await exportBackup());
    await setupTestEnv();
    await reloadPronunciations();
    expect(getPronunciation('kök')).toBeUndefined();
    expect((await importBackup(text)).ok).toBe(true);
    expect(getPronunciation('kök')).toBe('schök');
    await resetAllProgress('test');
    expect((await getDb().meta.get('pronunciations'))?.value).toEqual({ 'kök': 'schök' });
  });
});

describe('omprov i repetitionen', () => {
  it('ett fel läggs i omprovskön; omprov ändrar inte schemat och kommer igen tills det är rätt', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([{ senseId: 's.kök.1', track: 'passive', rating: 'good' }], 'module', env.now(), '2026-03-02');
    env.advanceDays(1);
    const day = await ensureDailySession();
    const id = day.reviewPlan[0]!;
    const d1 = await completeReviewItem(day.date, id, res('s.kök.1', 'failed'));
    expect(d1.retryPlan).toEqual([id]);
    const card = await getDb().cards.get(id);
    const d2 = await completeRetryItem(day.date, id, res('s.kök.1', 'failed'));
    expect(d2.retryPlan).toEqual([id, id]);
    const d3 = await completeRetryItem(day.date, id, res('s.kök.1', 'first'));
    expect(d3.retryIndex).toBe(2);
    expect(d3.retryPlan).toHaveLength(2);
    expect(await getDb().cards.get(id)).toEqual(card);
    const events = await getDb().reviewEvents.toArray();
    expect(events.map((e) => !!e.retry)).toEqual([false, true, true]);
  });

  it('"Kommer igen i morgon" även när man svarar kl. 01 på natten', () => {
    const at = new Date('2026-03-03T01:00:00+01:00');
    const today = toStudyDate(at, 'Europe/Stockholm');
    expect(today).toBe('2026-03-02');
    const card = { id: 's', senseId: 's', track: 'passive', skills: {}, recent: [], reviews: 1, createdAt: 0, createdDate: '2026-03-01', source: 'module', due: at.getTime(), sched: { algorithm: 'fsrs', state: 1, lapses: 0, stability: 1, difficulty: 5, scheduledDays: 0, reps: 1, lastReview: at.getTime(), learningSteps: 0 } } as Parameters<typeof describeReviewNext>[0];
    const info = describeReviewNext({ ...card, due: new Date('2026-03-03T10:00:00+01:00').getTime() }, res('s', 'failed'), at, today, 'Europe/Stockholm', true);
    expect(info?.text).toBe('Kommer igen i morgon');
  });
});

describe('dygnet börjar 03.00 (1.17, D4; 04.00 i 1.0)', () => {
  it('ett pass kl. 02 räknas till föregående dag', async () => {
    const env = await setupTestEnv('2026-03-03T02:00:00+01:00');
    const day = await ensureDailySession(env.now());
    expect(day.date).toBe('2026-03-02');
    env.set('2026-03-03T03:30:00+01:00');
    expect((await ensureDailySession(env.now())).date).toBe('2026-03-03');
  });
});

describe('nya övningstyper', () => {
  const ids = words.map((w) => w.senseId);
  const ctx = (extra: Partial<GenContext> = {}): GenContext => ({ repo, poolSenseIds: ids, seed: 3, ...extra });
  it('hörövningar blir läsövningar utan röst', () => {
    expect(generateExercise('listen_choice', ids[0]!, ctx())!.type).toBe('meaning_choice');
    const l = generateExercise('listen_choice', ids[0]!, ctx({ canListen: true }))!;
    expect(l.type).toBe('listen_choice');
    expect(l.type === 'listen_choice' && l.listen).toBeTruthy();
  });
  it('hörförståelse av en mening ger en mening att läsa upp och japanska alternativ', () => {
    const found = ids.map((id) => generateExercise('listen_sentence', id, ctx({ canListen: true }))).find((x) => x?.type === 'listen_sentence');
    expect(found).toBeDefined();
    if (found?.type !== 'listen_sentence') return;
    expect(found.listen!.split(' ').length).toBeGreaterThan(1);
    expect(found.options.length).toBeGreaterThanOrEqual(3);
    expect(found.options[found.correctIndex]!.label).toBe(found.example!.ja);
  });
  it('dra till betydelsen parar varje ord med en egen betydelse', () => {
    const m = generateExercise('match', ids[0]!, ctx({ partners: ids.slice(1, 5) })) as MatchExercise;
    expect(m.type).toBe('match');
    expect(m.words).toHaveLength(4);
    expect(new Set(m.meanings.map((x) => x.label)).size).toBe(4);
    expect(new Set(m.meanings.map((x) => x.senseId))).toEqual(new Set(m.words.map((x) => x.senseId)));
  });
});

describe('datamodell v2', () => {
  it('migrerar en säkerhetskopia från v1', () => {
    const b = migrateBackup({ backupVersion: 1, data: { dailySessions: [{ date: '2026-03-02' }] } }) as { backupVersion: number; data: { dailySessions: object[] } };
    expect(b.backupVersion).toBe(DATA_VERSION);
    expect(b.data.dailySessions[0]).toEqual({ date: '2026-03-02', retryPlan: [], retryIndex: 0 });
  });

  it('uppgraderar en befintlig v1-databas utan att förlora något', async () => {
    const name = 'swechan-upgrade-test';
    const old = new Dexie(name);
    old.version(1).stores({ meta: 'key', cards: 'id, senseId, due, dimension, createdDate', reviewEvents: '++id, senseId, cardId, date, at', moduleProgress: 'moduleId, status, completedDate', dailySessions: 'date', savedWords: 'senseId, savedAt' });
    await old.table('dailySessions').put({ date: '2026-03-02', reviewTarget: 25, reviewPlan: ['x|meaning'], reviewIndex: 1 });
    old.close();
    const db = new SwechanDB(name);
    expect(await db.dailySessions.get('2026-03-02')).toMatchObject({ reviewPlan: ['x'], reviewIndex: 1, retryPlan: [], retryIndex: 0 }); // 1.3: one card per sense
    db.close();
    await Dexie.delete(name);
  });
});
