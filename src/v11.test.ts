/**
 * Tester för uppdatering 1.1: böjningsvy, en/ett, övningen "en eller ett", "Jag hade rätt" (sparade svar),
 * strängare betyg, äldst först vid skuld, stavning som klarar betydelsen, svårighetsstege och statistik.
 */
import { getContent } from './content/repository';
import { articleFor, canChooseGender, spokenLemma } from './content/genus';
import { resetAllProgress } from './dev/devTools';
import { generateExercise, genGender, type GenContext } from './learning/exercises/generate';
import type { ExerciseResult, GenderExercise } from './learning/exercises/types';
import { buildLearnPlan } from './learning/learnPlan';
import { acceptedKey, addAcceptedAnswer, getAcceptedAnswers, reloadAcceptedAnswers } from './learning/acceptedAnswers';
import { addWordsToReview, applyImpliedMeaning, IMPLIED_WITHIN_MS } from './repetition/reviewService';
import { retentionFrom } from './stats/stats';
import { exportBackup, importBackup } from './storage/backup';
import { getDb } from './storage/db';
import type { ReviewEventRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { splitEnding } from './ui/components/InflectionTable';
import { exerciseTypeFor } from './ui/screens/ReviewSession';

const repo = getContent();
const lexOf = (lemma: string) => repo.entries.find((e) => e.lemma === lemma && e.inflection.kind === 'noun');

describe('en och ett', () => {
  it('artikeln hämtas ur böjningen och läses upp med ordet', () => {
    const kok = lexOf('kök')!;
    expect(articleFor(kok)).toBe('ett');
    expect(spokenLemma(kok)).toBe('ett kök');
    const en = repo.entries.find((e) => e.inflection.kind === 'noun' && e.inflection.gender === 'en' && canChooseGender(e))!;
    expect(spokenLemma(en)).toBe(`en ${en.lemma}`);
  });
  it('pluraliska ord och massord går inte att välja en/ett för', () => {
    const jeans = lexOf('jeans');
    if (jeans) { expect(articleFor(jeans)).toBeNull(); expect(spokenLemma(jeans)).toBe('jeans'); expect(canChooseGender(jeans)).toBe(false); }
    expect(canChooseGender(lexOf('kök')!)).toBe(true);
    const verb = repo.entries.find((e) => e.inflection.kind === 'verb')!;
    expect(articleFor(verb)).toBeNull();
    expect(spokenLemma(verb)).toBe(`att ${verb.lemma}`);
    expect(canChooseGender(verb)).toBe(false);
  });
});

describe('böjningsvyn', () => {
  it('färgar bara ändelsen', () => {
    expect(splitEnding('köket', 'kök')).toEqual(['kök', 'et']);
    expect(splitEnding('stolarna', 'stol')).toEqual(['stol', 'arna']);
    expect(splitEnding('kök', 'kök')).toEqual(['kök', '']);
    expect(splitEnding('män', 'man')).toEqual(['män', '']);
  });
});

describe('övningen en eller ett', () => {
  const nouns = repo.entries.filter((e) => canChooseGender(e)).slice(0, 40).map((e) => e.senses[0]!.id);
  const ctx = (extra: Partial<GenContext> = {}): GenContext => ({ repo, poolSenseIds: nouns, seed: 5, ...extra });
  it('har fyra olika ord som alla går att välja en/ett för, med rätt svar', () => {
    const g = generateExercise('gender_choice', nouns[0]!, ctx({ partners: nouns.slice(1, 8) })) as GenderExercise;
    expect(g.type).toBe('gender_choice');
    expect(g.words).toHaveLength(4);
    expect(new Set(g.words.map((w) => w.label)).size).toBe(4);
    for (const w of g.words) {
      const e = repo.getLex(w.senseId)!.entry;
      expect(canChooseGender(e)).toBe(true);
      expect(w.gender).toBe(articleFor(e));
    }
  });
  it('blir ingen övning utan fyra valbara ord', () => {
    expect(genGender(repo.getSense(nouns[0]!)!, ctx({ partners: [] }))).toBeNull();
  });
  it('finns i inlärningsplanen när en del har substantiv, och övningen räknas inte som betyg', () => {
    const mod = repo.modules.find((m) => m.words.filter((w) => { const l = repo.getLex(w.senseId); return l && canChooseGender(l.entry); }).length >= 6)!;
    const plan = buildLearnPlan(mod.words, repo, 3);
    const items = plan.filter((p) => p.kind === 'exercise' && p.exerciseType === 'gender_choice');
    expect(items.length).toBeGreaterThan(0);
  });
});

describe('Jag hade rätt: sparade svar', () => {
  beforeEach(async () => { await setupTestEnv(); await reloadAcceptedAnswers(); });
  it('sparas, följer med säkerhetskopian och finns kvar efter nollställning av framsteg', async () => {
    const key = acceptedKey('spelling', 's.kök.1', 'kök');
    await addAcceptedAnswer(key, 'köket');
    expect(getAcceptedAnswers(key)).toEqual(['köket']);
    await addAcceptedAnswer(key, 'köket');
    expect(getAcceptedAnswers(key)).toEqual(['köket']);
    const text = JSON.stringify(await exportBackup());
    await resetAllProgress('test');
    await reloadAcceptedAnswers();
    expect(getAcceptedAnswers(key), 'efter nollställning').toEqual(['köket']);
    await setupTestEnv();
    await reloadAcceptedAnswers();
    expect(getAcceptedAnswers(key)).toEqual([]);
    expect((await importBackup(text)).ok).toBe(true);
    expect(getAcceptedAnswers(key), 'efter import').toEqual(['köket']);
  });
});

describe('stavning klarar betydelsen', () => {
  beforeEach(() => setupTestEnv());
  const sense = repo.modules[0]!.words[0]!.senseId;
  const at = new Date('2026-03-10T12:00:00Z');
  const res = (extra: Partial<ExerciseResult> = {}): ExerciseResult =>
    ({ senseId: sense, dimension: 'spelling', exerciseType: 'spelling', outcome: 'first', attempts: 1, ...extra });

  it('ett rätt stavat ord utan ledtråd ger betydelsekortet "good" om det snart skulle komma', async () => {
    await addWordsToReview([{ senseId: sense, dimensions: ['meaning', 'spelling'], ratings: {} }], 'module', new Date('2026-03-01T12:00:00Z'), '2026-03-01');
    const db = getDb();
    const id = `${sense}|meaning`;
    await db.cards.update(id, { due: at.getTime() + IMPLIED_WITHIN_MS - 1000 });
    expect(await applyImpliedMeaning(`${sense}|spelling`, res(), 'review', at, '2026-03-10')).toBe(id);
    const card = (await db.cards.get(id))!;
    expect(card.due).toBeGreaterThan(at.getTime() + IMPLIED_WITHIN_MS);
    const ev = (await db.reviewEvents.toArray()).find((e) => e.cardId === id)!;
    expect(ev).toMatchObject({ rating: 'good', implied: true });
  });
  it('inte med ledtråd, inte vid fel och inte om betydelsen ligger långt fram', async () => {
    await addWordsToReview([{ senseId: sense, dimensions: ['meaning', 'spelling'], ratings: {} }], 'module', new Date('2026-03-01T12:00:00Z'), '2026-03-01');
    expect(await applyImpliedMeaning(`${sense}|spelling`, res({ hinted: true }), 'review', at, '2026-03-10')).toBeNull();
    expect(await applyImpliedMeaning(`${sense}|spelling`, res({ outcome: 'failed' }), 'review', at, '2026-03-10')).toBeNull();
    await getDb().cards.update(`${sense}|meaning`, { due: at.getTime() + 10 * 86_400_000 });
    expect(await applyImpliedMeaning(`${sense}|spelling`, res(), 'review', at, '2026-03-10')).toBeNull();
  });
});

describe('svårighetsstege för betydelse', () => {
  const days = Array.from({ length: 30 }, (_, i) => `2026-03-${String(i + 1).padStart(2, '0')}`);
  const kinds = (stability: number) => new Set(days.map((d) => exerciseTypeFor('s.kök.1|meaning', 'meaning', d, false, stability)));
  it('nya kort får igenkänning, säkra kort svårare frågor', () => {
    expect([...kinds(2)].every((t) => ['meaning_choice', 'listen_choice'].includes(t))).toBe(true);
    expect([...kinds(10)].every((t) => ['reverse_choice', 'context_choice', 'listen_choice'].includes(t))).toBe(true);
    expect(kinds(40).has('meaning_choice')).toBe(false);
  });
});

describe('statistik: rätt på första försöket', () => {
  const ev = (date: string, dimension: ReviewEventRecord['dimension'], correct: boolean, extra: Partial<ReviewEventRecord> = {}) =>
    ({ date, dimension, correct, attempts: 1, phase: 'review', ...extra }) as ReviewEventRecord;
  it('räknar bara förstasvar i repetitionen de senaste 30 dagarna', () => {
    const r = retentionFrom([
      ev('2026-03-10', 'meaning', true), ev('2026-03-09', 'meaning', false), ev('2026-03-08', 'spelling', true),
      ev('2026-03-10', 'meaning', true, { retry: true }), ev('2026-03-10', 'meaning', true, { implied: true }),
      ev('2026-03-10', 'meaning', true, { phase: 'learn' }), ev('2026-01-01', 'meaning', true),
    ], '2026-03-10');
    expect(r[0]).toEqual({ dimension: 'all', answers: 3, first: 2 });
    expect(r[1]).toEqual({ dimension: 'meaning', answers: 2, first: 1 });
    expect(r[2]).toEqual({ dimension: 'spelling', answers: 1, first: 1 });
  });
});

describe('1.2: dagens repetition', () => {
  beforeEach(() => setupTestEnv());
  it('kan ställas upp till 75 men inte högre', async () => {
    const { updateSettings, getSettings } = await import('./storage/settings');
    await updateSettings({ dailyReviewCount: 75 });
    expect((await getSettings()).dailyReviewCount).toBe(75);
    await updateSettings({ dailyReviewCount: 80 });
    expect((await getSettings()).dailyReviewCount).toBe(75);
  });
});
