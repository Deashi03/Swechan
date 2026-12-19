/** Kapitelprov (2026-12-19): grades, retakes, the block after F, and the Swedish → Japanese writing exercise. */
import { describe, expect, it } from 'vitest';
import { ChapterIndex } from './content/chapters';
import { blockedModules, dueTests, gradeOf, scoreSubjectTest, testState, withResult, type SubjectTests } from './rewards/subjectTestState';
import { glossAlternatives, japaneseAnswers } from './learning/exercises/generate';
import { checkJapaneseAnswer, normalizeJa } from './learning/answerCheck';
import { withChapterTest } from './ui/home/StigView';
import { TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import chaptersJson from './content/data/tracks/chapters.json';
import { ChapterFile } from './content/chapters';

describe('gradeOf', () => {
  it('follows A=90+, B=85–90, C=80–85, D=70–80, E=60–70, F<60', () => {
    expect([100, 90, 89.9, 85, 84, 80, 79, 70, 69, 60, 59.9, 0].map(gradeOf)).toEqual(['A', 'A', 'B', 'B', 'C', 'C', 'D', 'D', 'E', 'E', 'F', 'F']);
  });
});

describe('scoreSubjectTest and withResult', () => {
  const words = Array.from({ length: 20 }, (_, i) => ({ senseId: `s.w${i}.1` }));
  it('weighs every question equally and lists the missed words', () => {
    const r = scoreSubjectTest(words, words.map((_, i) => i >= 4), [true, false, true, true], 1);
    expect(r).toMatchObject({ right: 19, total: 24, words: { right: 16, total: 20 }, text: { right: 3, total: 4 }, grade: 'D' });
    expect(r.pct).toBeCloseTo(79.17, 1);
    expect(r.missed).toEqual(['s.w0.1', 's.w1.1', 's.w2.1', 's.w3.1']);
  });
  it('keeps the best result but always the last attempt', () => {
    const good = scoreSubjectTest(words, words.map(() => true), [], 1);
    const bad = scoreSubjectTest(words, words.map(() => false), [], 2);
    let t: SubjectTests = withResult({}, 'R06-A03.1', good);
    t = withResult(t, 'R06-A03.1', bad);
    expect(t['R06-A03.1']).toMatchObject({ attempts: 2, best: { grade: 'A' }, last: { grade: 'F' } });
  });
});

describe('the block after F', () => {
  const file = ChapterFile.parse({ version: 1, areas: { 'R06-A03': { titleSv: 'Fysik', chapters: 2 }, 'R01-A01': { titleSv: 'Hem', chapters: 1 } }, chapters: [
    { id: 'R06-A03.1', area: 'R06-A03', number: 1, modules: ['m.f1', 'm.f2'] },
    { id: 'R01-A01.1', area: 'R01-A01', number: 1, modules: ['m.h1'] },
    { id: 'R06-A03.2', area: 'R06-A03', number: 2, modules: ['m.f3', 'm.f4'] },
  ] });
  const index = new ChapterIndex(file);
  const c1 = file.chapters[0]!;
  const f = scoreSubjectTest([{ senseId: 'a' }], [false], [], 1);
  const a = scoreSubjectTest([{ senseId: 'a' }], [true], [], 2);
  it('locks the test until the chapter is done', () => {
    expect(testState(index, c1, new Set(['m.f1']), {})).toBe('locked');
    expect(testState(index, c1, new Set(['m.f1', 'm.f2']), {})).toBe('open');
  });
  it('skips the rest of the subject, and only that subject, until the test is passed', () => {
    const done = new Set(['m.f1', 'm.f2']);
    expect([...blockedModules(index, done, {})]).toEqual(['m.f3', 'm.f4']);
    const failed = withResult({}, c1.id, f);
    expect(testState(index, c1, done, failed)).toBe('failed');
    expect([...blockedModules(index, done, failed)]).toEqual(['m.f3', 'm.f4']);
    expect(dueTests(index, done, failed)).toEqual({ open: [], failed: [c1] });
    const passedT = withResult(failed, c1.id, a);
    expect(blockedModules(index, done, passedT).size).toBe(0);
    expect(dueTests(index, done, passedT)).toEqual({ open: [], failed: [] });
  });
});

describe('the test stop states on the stig', () => {
  const file = ChapterFile.parse(chaptersJson);
  const path = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
  path.chapters = new ChapterIndex(file);
  const c = file.chapters[0]!;
  const step = { moduleId: c.modules.at(-1)!, state: 'done' as const, systemId: 'vardag' as const };
  it('shows failed and passed tests with their grade', () => {
    const done = new Set(c.modules);
    const f = withResult({}, c.id, scoreSubjectTest([{ senseId: 'a' }], [false], [], 1));
    expect(withChapterTest(step, path, done, f)[1]!.test).toMatchObject({ state: 'failed', grade: 'F' });
    const a = withResult(f, c.id, scoreSubjectTest([{ senseId: 'a' }], [true], [], 2));
    expect(withChapterTest(step, path, done, a)[1]).toMatchObject({ state: 'done', test: { state: 'passed', grade: 'A' } });
  });
});

describe('Swedish → Japanese writing (B11)', () => {
  it('accepts every alternative of the gloss, in kanji and in kana', () => {
    expect(glossAlternatives('{険|けわ}しい、{急|きゅう}な（{坂|さか}）')).toEqual([{ kanji: '険しい', kana: 'けわしい' }, { kanji: '急な', kana: 'きゅうな' }]);
    expect(japaneseAnswers('{走|はし}る／ジョギングする')).toEqual(['走る', 'はしる', 'ジョギングする']);
  });
  it('is lenient on katakana, spaces, punctuation and a trailing する/だ/な', () => {
    expect(normalizeJa('ジョギング する。')).toBe(normalizeJa('じょぎんぐ'));
    expect(checkJapaneseAnswer('きゅう', japaneseAnswers('{急|きゅう}な')).correct).toBe(true);
    expect(checkJapaneseAnswer('はしる', japaneseAnswers('{走|はし}る')).correct).toBe(true);
    expect(checkJapaneseAnswer('あるく', japaneseAnswers('{走|はし}る')).correct).toBe(false);
  });
});
