/** 1.18 del 4: the chapter test, the quick round, the bonus question and the new pages. */
import { beforeEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { buildChapterTest, getChapterTests, saveChapterTest, scoreTest, TEST_SIZE } from './rewards/chapterTest';
import { bonusDay, bonusDue, markBonusDone, isBonusDue } from './rewards/bonus';
import { weekOf } from './lib/date';
import { setupTestEnv } from './test/helpers';
import { saveQuickBest } from './ui/screens/ChapterTest';
import { href, parseHash } from './ui/app/router';

describe('1.18 del 4', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('P10: the chapter test has 15 questions on the chapter\'s words, mixed skills', async () => {
    const repo = getContent();
    const ids = repo.modules.slice(0, 10).flatMap((m) => m.words.map((w) => w.senseId));
    await repo.ensureSenses(ids);
    const items = buildChapterTest(ids, repo, { seed: 3, canListen: true });
    expect(items).toHaveLength(TEST_SIZE);
    expect(new Set(items.map((i) => i.exercise.senseId)).size).toBe(TEST_SIZE);
    expect(items.every((i) => ids.includes(i.exercise.senseId))).toBe(true);
    const skills = new Set(items.map((i) => i.skill));
    for (const s of ['understand', 'listen', 'spell', 'inflect'] as const) expect(skills.has(s)).toBe(true);
    expect(items.filter((i) => i.skill === 'listen').every((i) => i.exercise.type === 'listen_choice')).toBe(true);
    const noVoice = buildChapterTest(ids, repo, { seed: 3, canListen: false });
    expect(noVoice.some((i) => i.skill === 'listen')).toBe(false);
  });

  it('P10: the score is per skill, and the best result is kept', async () => {
    const repo = getContent();
    const ids = repo.modules.slice(0, 10).flatMap((m) => m.words.map((w) => w.senseId));
    await repo.ensureSenses(ids);
    const items = buildChapterTest(ids, repo, { seed: 5, canListen: false });
    const good = scoreTest(items, items.map(() => true), 1);
    expect(good.right).toBe(TEST_SIZE);
    expect(Object.values(good.skills).reduce((n, s) => n + s!.total, 0)).toBe(TEST_SIZE);
    expect(await saveChapterTest(2, good)).toBe(true);
    expect(await saveChapterTest(2, scoreTest(items, items.map((_, i) => i < 3), 2))).toBe(false);
    expect((await getChapterTests())[2]!.right).toBe(TEST_SIZE);
  });

  it('R4: the quick round keeps the record', async () => {
    expect(await saveQuickBest(7)).toEqual({ best: 7, record: false });
    expect(await saveQuickBest(5)).toEqual({ best: 7, record: false });
    expect(await saveQuickBest(9)).toEqual({ best: 9, record: true });
  });

  it('R10: the bonus question shows up once a week, Monday to Saturday', async () => {
    const days = ['2026-12-14', '2026-12-21', '2026-12-28', '2027-01-04'].map(bonusDay);
    for (const d of days) expect(weekOf(d).indexOf(d)).toBeLessThan(6);
    const week = weekOf('2026-12-14');
    const day = bonusDay('2026-12-14');
    for (const d of week) expect(bonusDue(d, undefined)).toBe(d >= day);
    expect(bonusDue(week[6]!, week[0])).toBe(false);
    await markBonusDone(week[6]!);
    expect(await isBonusDue(week[6]!)).toBe(false);
  });

  it('the new pages have addresses', () => {
    for (const r of [{ name: 'chapterTest', chapter: 3 }, { name: 'quickRound' }, { name: 'bonus' }] as const) expect(parseHash(href(r))).toEqual(r);
  });
});
