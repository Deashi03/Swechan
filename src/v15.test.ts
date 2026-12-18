/**
 * Swechan 1.5 – the product owner's choices of 12 December (report + bug report). Pure rules and the
 * stored state behind them: the day, the forecast, the backup reminder, excluded words, the module queue,
 * recent lookups, compound words, the new review exercises and the tab order.
 */
import { describe, expect, it } from 'vitest';
import { compoundParts } from './content/compounds';
import type { LexEntry } from './content/repository';
import { getContent } from './content/repository';
import { dayIsDone } from './daily/dailySession';
import { excludeWord, getExcluded, includeWord } from './learning/excluded';
import { addReport, getReports, removeReport, reportsAsText } from './learning/errorReports';
import { genArticleChoice, genDictation, genPairDrill, genSentenceWrite, generateExercise } from './learning/exercises/generate';
import { withLookup, RECENT_MAX } from './learning/recentLookups';
import { addToModuleQueue, getModuleQueue, moveInModuleQueue, openModuleQueue, removeFromModuleQueue } from './modules/moduleQueue';
import { recommendedModule, completeStep } from './modules/moduleService';
import { pendingPersonalWords, queueForLearning } from './modules/savedWords';
import { pickExercise, retryExercise, skillOf } from './repetition/engine';
import { addWordsToReview } from './repetition/reviewService';
import { forecastFrom } from './stats/forecast';
import { backupDue, BACKUP_REMINDER_DAYS } from './storage/backup';
import { getDb } from './storage/db';
import type { ReviewCardRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { tabIndexOf, TABS } from './ui/app/tabSlide';
import { sentencePairs } from './ui/exercises/WordIntro';

const repo = getContent();

describe('Q3: the day counts with review OR a module', () => {
  it('either part completes the day; an empty review alone does not', () => {
    expect(dayIsDone({ modulesCompleted: ['m.x'], reviewCompletedAt: undefined, noReviewMaterial: true })).toBe(true);
    expect(dayIsDone({ modulesCompleted: [], reviewCompletedAt: 1, noReviewMaterial: false })).toBe(true);
    expect(dayIsDone({ modulesCompleted: [], reviewCompletedAt: 1, noReviewMaterial: true })).toBe(false);
    expect(dayIsDone({ modulesCompleted: [], reviewCompletedAt: undefined, noReviewMaterial: false })).toBe(false);
  });
});

describe('Q2: forecast', () => {
  it('counts tomorrow’s words without today’s remaining plan, capped, with minutes', () => {
    const f = forecastFrom({
      today: '2026-03-02',
      dueDates: [
        { id: 'a', date: '2026-03-01' }, { id: 'b', date: '2026-03-02' }, { id: 'c', date: '2026-03-03' },
        { id: 'd', date: '2026-03-03' }, { id: 'e', date: '2026-03-05' }, { id: 'f', date: '2026-03-20' },
      ],
      remainingToday: new Set(['a', 'b']),
      cap: 1,
      secondsPerTask: 30,
    });
    expect(f.days).toHaveLength(7);
    expect(f.days.map((d) => d.count)).toEqual([2, 2, 0, 1, 0, 0, 0]);
    expect(f.tomorrow).toEqual({ words: 1, waiting: 1, minutes: 1 });
  });
});

describe('Q5: backup reminder every second month', () => {
  it('is due 60 days after the last backup (or the install), never without a date', () => {
    const day = 86_400_000;
    expect(BACKUP_REMINDER_DAYS).toBe(60);
    expect(backupDue(undefined, undefined, 100 * day)).toBe(false);
    expect(backupDue(undefined, 0, 59 * day)).toBe(false);
    expect(backupDue(undefined, 0, 60 * day)).toBe(true);
    expect(backupDue(30 * day, 0, 80 * day)).toBe(false);
  });
});

describe('1.4.4 point 1: Swedish and Japanese on the same card', () => {
  it('a short text stays one pair; a long one splits into two pairs at sentence boundaries', () => {
    expect(sentencePairs('Kort. Text.', '短い。文。')).toEqual([{ sv: 'Kort. Text.', ja: '短い。文。' }]);
    const sv = Array.from({ length: 6 }, (_, i) => `Mening nummer ${i} är ganska lång och förklarar ordet noga.`).join(' ');
    const ja = Array.from({ length: 6 }, (_, i) => `これは${i}番目のかなり長い説明の文です。`).join('');
    const pairs = sentencePairs(sv, ja);
    expect(pairs).toHaveLength(2);
    expect(pairs.map((p) => p.sv).join(' ')).toBe(sv);
    expect(pairs.map((p) => p.ja).join('')).toBe(ja);
  });
  it('never splits a single Japanese sentence; different counts are cut at the same share', () => {
    const sv = Array.from({ length: 6 }, () => 'En lång svensk mening som förklarar ordet ganska utförligt.').join(' ');
    expect(sentencePairs(sv, 'ひとつの文。')).toHaveLength(1);
    const ja = Array.from({ length: 4 }, (_, i) => `これは${i}番目のかなり長い説明の文です。`).join('');
    const pairs = sentencePairs(sv, ja);
    expect(pairs).toHaveLength(2);
    expect(pairs.map((p) => p.ja).join('')).toBe(ja);
    expect(pairs.every((p) => p.sv && p.ja)).toBe(true);
  });
});

describe('Q8: Studera inte', () => {
  it('removes the card, keeps it for undo, skips the word later and gives it back with its schedule', async () => {
    const env = await setupTestEnv();
    await addWordsToReview([{ senseId: 's.kök.1', track: 'passive', rating: 'good' }], 'module', env.now(), '2026-03-02');
    const before = await getDb().cards.get('s.kök.1');
    await excludeWord('s.kök.1');
    expect(await getDb().cards.get('s.kök.1')).toBeUndefined();
    expect((await getExcluded()).map((w) => w.senseId)).toEqual(['s.kök.1']);
    expect(await addWordsToReview([{ senseId: 's.kök.1', track: 'active', rating: 'good' }], 'module', env.now(), '2026-03-02')).toBe(0);
    await queueForLearning('s.kök.1');
    expect(await pendingPersonalWords()).not.toContain('s.kök.1');
    await includeWord('s.kök.1');
    expect(await getDb().cards.get('s.kök.1')).toEqual(before);
    expect(await getExcluded()).toEqual([]);
  });
});

describe('P10: Rapportera fel', () => {
  it('stores, lists as text and removes reports', async () => {
    const env = await setupTestEnv();
    await addReport({ senseId: 's.kök.1', kind: 'ja', note: '  fel  ' }, env.now());
    const list = await getReports();
    expect(list).toHaveLength(1);
    expect(list[0]!.note).toBe('fel');
    expect(reportsAsText(list, () => 'kök')).toMatch(/s\.kök\.1 \(kök\)\s+Fel japansk översättning – fel/);
    await removeReport(list[0]!.at);
    expect(await getReports()).toEqual([]);
  });
});

describe('Q6: Min kö', () => {
  it('queued modules are recommended first, in the learner’s order; completed ones drop out', async () => {
    await setupTestEnv();
    const [m1, m2] = repo.modules.slice(-2).map((m) => m.id);
    await addToModuleQueue(m1!);
    await addToModuleQueue(m2!);
    await addToModuleQueue(m1!); // no duplicates
    expect(await getModuleQueue()).toEqual([m1, m2]);
    expect((await recommendedModule())!.id).toBe(m1);
    await moveInModuleQueue(m2!, -1);
    expect((await recommendedModule())!.id).toBe(m2);
    await getDb().moduleProgress.put({ moduleId: m2!, status: 'completed', startedAt: 1, completedAt: 2, completedDate: '2026-03-02', steps: { learn: 'completed', read: 'completed', converse: 'completed' } } as never);
    expect(await openModuleQueue((id) => !!repo.getModule(id))).toEqual([m1]);
    await removeFromModuleQueue(m1!);
    expect(await openModuleQueue((id) => !!repo.getModule(id))).toEqual([]);
    void completeStep;
  });
});

describe('Q10: recent lookups', () => {
  it('keeps the newest first, without duplicates, at most ten', () => {
    let list: string[] = [];
    for (let i = 0; i < 12; i++) list = withLookup(list, `e${i}`);
    expect(list).toHaveLength(RECENT_MAX);
    expect(list[0]).toBe('e11');
    expect(withLookup(list, 'e5')[0]).toBe('e5');
    expect(withLookup(list, 'e5').filter((x) => x === 'e5')).toHaveLength(1);
  });
});

describe('P8: compound words', () => {
  const lex = (lemma: string, pos = 'noun'): LexEntry => ({ id: `e.${lemma}`, lemma, pos, level: 'A1', inflection: { kind: 'other' }, senses: [] } as unknown as LexEntry);
  const lexicon = ['kök', 'soffa', 'skola', 'väska', 'bil', 'dörr', 'svar', 'kontroll'].map((l) => lex(l)).concat(lex('för', 'preposition'));
  it('splits into dictionary words, with a linking s or a restored -a', () => {
    expect(compoundParts(lex('kökssoffa'), lexicon)!.map((p) => [p.text, p.lemma])).toEqual([['köks', 'kök'], ['soffa', 'soffa']]);
    expect(compoundParts(lex('skolväska'), lexicon)!.map((p) => p.lemma)).toEqual(['skola', 'väska']);
    expect(compoundParts(lex('bildörr'), lexicon)!.map((p) => p.lemma)).toEqual(['bil', 'dörr']);
  });
  it('leaves prefixes, short words, non-nouns and unknown parts alone', () => {
    expect(compoundParts(lex('försvar'), lexicon)).toBeNull();
    expect(compoundParts(lex('kökar', 'verb'), lexicon)).toBeNull();
    expect(compoundParts(lex('bilxyz'), lexicon)).toBeNull();
  });
  it('restores a dropped -a only to a noun', () => {
    expect(compoundParts(lex('soffkontroll'), lexicon.concat(lex('soffa')))).not.toBeNull();
    const verbOnly = [lex('lufta', 'verb'), lex('madrass')];
    expect(compoundParts(lex('luftmadrass'), verbOnly)).toBeNull();
  });
  it('finds parts for real dictionary nouns', () => {
    const e = repo.lexicon.find((x) => x.lemma === 'bensinstation')!;
    expect(compoundParts(e, repo.lexicon)!.map((p) => p.lemma)).toEqual(['bensin', 'station']);
  });
});

describe('P1, P3, P5, P6: the review exercises', () => {
  const card = (stability: number, extra: Partial<ReviewCardRecord> = {}): ReviewCardRecord => ({
    id: 's.kök.1', senseId: 's.kök.1', track: 'active', source: 'module', createdAt: 0, due: 0,
    skills: { text: { ok: 3 }, listen: { ok: 3 }, write: { ok: 3 }, inflect: { ok: 3 } }, recent: [], reviews: 5, lastSkill: 'text', lastType: 'meaning_choice',
    sched: { algorithm: 'fsrs', stability, difficulty: 5, state: 2, scheduledDays: 1, learningSteps: 0, reps: 5, lapses: 0 },
    ...extra,
  } as ReviewCardRecord);
  const typesOver = (c: ReviewCardRecord, canListen = true) => new Set(Array.from({ length: 60 }, (_, i) => pickExercise(c, `2026-04-${String((i % 28) + 1).padStart(2, '0')}${i}`, { inflects: true, hasPicture: false, canListen })).filter((t) => skillOf(t) === 'write'));
  it('writing climbs: spelling, then dictation (a week), then the sentence (three weeks)', () => {
    expect([...typesOver(card(3))]).toEqual(['spelling']);
    expect(typesOver(card(10))).toEqual(new Set(['spelling', 'dictation']));
    expect(typesOver(card(30))).toEqual(new Set(['spelling', 'dictation', 'sentence_write']));
    expect(typesOver(card(30), false)).toEqual(new Set(['spelling', 'sentence_write']));
  });
  it('a failed dictation or sentence is retried as itself', () => {
    expect(retryExercise(card(30, { lastSkill: 'write', lastType: 'dictation' }), false)).toBe('dictation');
    expect(retryExercise(card(30, { lastSkill: 'write', lastType: 'sentence_write' }), false)).toBe('sentence_write');
    expect(retryExercise(card(30, { lastSkill: 'inflect', lastType: 'article_choice' }), false)).toBe('article_choice');
  });
  it('dictation reads the word, needs a voice, and falls back to spelling without one', () => {
    const ref = repo.getSense('s.kök.1')!;
    const d = genDictation(ref, { repo, poolSenseIds: [], seed: 1, canListen: true })!;
    expect(d.type).toBe('dictation');
    expect(d.listen).toMatch(/kök/);
    expect(d.prompt).toBe('');
    expect(d.accepted).toContain('kök');
    expect(generateExercise('dictation', 's.kök.1', { repo, poolSenseIds: [], seed: 1, canListen: false })!.type).toBe('spelling');
  });
  it('the sentence exercise hides the word in its sentence form and shows the Japanese translation', () => {
    const ids = repo.modules.slice(0, 3).flatMap((m) => m.words.map((w) => w.senseId));
    let n = 0;
    for (const id of ids) {
      const ex = genSentenceWrite(repo.getSense(id)!, { repo, poolSenseIds: [], seed: 1 });
      if (!ex) continue;
      n++;
      const sentence = `${ex.frame![0]}${ex.accepted[0]}${ex.frame![1]}`;
      expect(repo.getSense(id)!.sense.examples.map((e) => e.sv)).toContain(sentence);
      expect(ex.promptLang).toBe('ja');
      expect(ex.otherForms.map((f) => f.toLowerCase())).not.toContain(ex.accepted[0]!.toLowerCase());
    }
    expect(n).toBeGreaterThan(20);
  });
  it('en/ett offers the two articles in a fixed order, only for nouns with a choice', () => {
    const ex = genArticleChoice(repo.getSense('s.kök.1')!, { repo, poolSenseIds: [], seed: 7 })!;
    expect(ex.options.map((o) => o.label)).toEqual(['en kök', 'ett kök']);
    expect(ex.options[ex.correctIndex]!.label).toBe('ett kök');
    const verb = repo.lexicon.find((e) => e.pos === 'verb')!;
    expect(genArticleChoice(repo.getSense(verb.senses[0]!.id)!, { repo, poolSenseIds: [], seed: 7 })).toBeNull();
  });
});

describe('P7: Träna paret', () => {
  it('gives up to three sentences with exactly the two words as options', () => {
    const words = repo.modules[0]!.words.map((w) => w.senseId);
    const nouns = words.filter((id) => repo.getLex(id)?.entry.pos === 'noun');
    const items = genPairDrill(nouns[0]!, nouns[1]!, repo);
    expect(items.length).toBeGreaterThan(0);
    expect(items.length).toBeLessThanOrEqual(3);
    for (const ex of items) {
      expect(ex.options).toHaveLength(2);
      expect(new Set(ex.options.map((o) => o.senseId))).toEqual(new Set([nouns[0], nouns[1]]));
      expect(ex.prompt).toContain('＿＿＿');
    }
  });
});

describe('U5 / 1.4.4 point 4: tabs', () => {
  it('has four tabs in the glide order (1.17: Statistik is in Urara\'s menu), and sub-pages belong to their tab', () => {
    expect(TABS.map((t) => t.label)).toEqual(['Hem', 'Kurser', 'Repetition', 'Ordbok']);
    expect(tabIndexOf({ name: 'module', id: 'm.x' })).toBe(1);
    expect(tabIndexOf({ name: 'stats' })).toBe(-1); // 1.18 (U4): no tab is marked on Statistik
    expect(tabIndexOf({ name: 'settings' })).toBe(0);
    expect(tabIndexOf({ name: 'reviewSession', mode: 'daily' })).toBe(-1);
  });
});
