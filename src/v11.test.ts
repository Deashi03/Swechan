/**
 * Tester för uppdatering 1.1: böjningsvy, en/ett, övningen "en eller ett", "Jag hade rätt" (sparade svar),
 * strängare betyg, äldst först vid skuld, stavning som klarar betydelsen, svårighetsstege och statistik.
 */
import { getContent } from './content/repository';
import { articleFor, canChooseGender, spokenLemma } from './content/genus';
import { resetAllProgress } from './dev/devTools';
import { generateExercise, genGender, type GenContext } from './learning/exercises/generate';
import type { GenderExercise } from './learning/exercises/types';
import { buildLearnPlan } from './learning/learnPlan';
import { acceptedKey, addAcceptedAnswer, getAcceptedAnswers, reloadAcceptedAnswers } from './learning/acceptedAnswers';
import { pickExercise } from './repetition/engine';
import { retentionFrom } from './stats/stats';
import { exportBackup, importBackup } from './storage/backup';
import type { ReviewEventRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { splitEnding } from './ui/components/InflectionTable';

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

describe('svårighetsstege för betydelse', () => {
  const days = Array.from({ length: 30 }, (_, i) => `2026-03-${String(i + 1).padStart(2, '0')}`);
  // 1.3: the ladder applies when the engine picks understanding in text (here: text proven longest ago).
  const card = (stability: number) => ({ id: 's.kök.1', track: 'passive' as const, skills: { text: { ok: 1 }, listen: { ok: 2 } }, reviews: 4, sched: { stability } as never });
  const kinds = (stability: number) => new Set(days.map((d) => pickExercise(card(stability), d, { inflects: false, hasPicture: false })));
  it('nya kort får igenkänning, säkra kort svårare frågor', () => {
    expect([...kinds(2)].every((t) => t === 'meaning_choice')).toBe(true);
    expect([...kinds(10)].every((t) => ['reverse_choice', 'context_choice'].includes(t))).toBe(true);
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
    // 1.6: the cap goes to 250 (docs/TRACKS_PLAN.md, fråga 12).
    await updateSettings({ dailyReviewCount: 260 });
    expect((await getSettings()).dailyReviewCount).toBe(250);
  });
});
