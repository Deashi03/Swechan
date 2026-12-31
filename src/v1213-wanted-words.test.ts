/** 1.21.3: ord som användaren har önskat får bild, meningar och inlärning som alla andra ord. */
import { afterEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { bankFor, bankLoaded, ensureBank, resetBankForTests, reviewExamples } from './content/sentenceBank';
import { wantedSenseIds } from './content/tools/wantedWords';
import { generateExercise } from './learning/exercises/generate';
import type { ChoiceExercise } from './learning/exercises/types';
import { createRng } from './lib/random';
import { practiseNow } from './modules/wordPractice';
import { setupTestEnv } from './test/helpers';

const repo = getContent();
const ID = 's.skagenröra.1';
afterEach(() => resetBankForTests());

describe('wanted words are learned like any other word', () => {
  it('their sentence bank loads although no module teaches them', async () => {
    expect(repo.modulesForSense(ID)).toEqual([]);
    expect(bankLoaded(repo, [ID])).toBe(false);
    await ensureBank(repo, wantedSenseIds());
    expect(bankLoaded(repo, [ID])).toBe(true);
    for (const id of wantedSenseIds()) if (!repo.modulesForSense(id).length) expect(bankFor(id).length, id).toBeGreaterThanOrEqual(12);
    expect(reviewExamples(ID, 30, createRng(1))!.length).toBe(bankFor(ID).length);
  });
  it('"Lär dig ordet nu" starts a round with an introduction and exercises', async () => {
    await setupTestEnv();
    const wp = (await practiseNow([ID]))!;
    expect(wp.learnIds).toEqual([ID]);
    expect(wp.learn!.plan.some((p) => p.kind === 'intro')).toBe(true);
    expect(wp.learn!.plan.filter((p) => p.kind === 'exercise').length).toBeGreaterThan(2);
  });
  it('the gap question uses the reviewed options, and the picture is used in picture exercises', async () => {
    await ensureBank(repo, [ID]);
    const gap = generateExercise('context_choice', ID, { repo, poolSenseIds: [], seed: 2 }) as ChoiceExercise;
    expect(gap.options.map((o) => o.label).sort()).toEqual(['asfalt', 'bensin', 'betong', 'skagenröra']);
    const pic = generateExercise('image_choice', ID, { repo, poolSenseIds: [], seed: 2 }) as ChoiceExercise;
    expect(pic.type).toBe('image_choice');
    expect(pic.options.map((o) => o.label)).not.toContain('räka');
  });
});
