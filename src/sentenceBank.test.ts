/** Meningsbanken och luckfrågornas granskade felalternativ (24 december). */
import { afterEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { bankFor, ensureBank, levelWeights, resetBankForTests, reviewExamples, reviewedWrong, type BankSentence } from './content/sentenceBank';
import { findFormInSentence, formFor, generateExercise } from './learning/exercises/generate';
import type { ChoiceExercise } from './learning/exercises/types';
import { createRng } from './lib/random';

const repo = getContent();
afterEach(() => resetBankForTests());

describe('levels by stability', () => {
  it('mostly level 1 before 5 days, level 2 before 21 days, level 3 after', () => {
    expect(levelWeights(1)[0]).toBeGreaterThan(0.5);
    expect(levelWeights(10)[1]).toBeGreaterThan(0.5);
    expect(levelWeights(30)[2]).toBeGreaterThan(0.5);
    for (const s of [0, 4, 5, 20, 21, 400]) expect(levelWeights(s).reduce((a, b) => a + b, 0)).toBeCloseTo(1);
  });
  it('picks the sentence at the level the stability calls for', () => {
    const bank: BankSentence[] = [
      { level: 1, sv: 'Ett.', ja: 'いち' }, { level: 2, sv: 'Två.', ja: 'に' }, { level: 3, sv: 'Tre.', ja: 'さん' },
    ];
    resetBankForTests({ 's.x.1': bank });
    const firsts = (stab: number) => Array.from({ length: 200 }, (_, i) => reviewExamples('s.x.1', stab, createRng(i))![0]!.sv);
    const share = (l: string[], v: string) => l.filter((x) => x === v).length / l.length;
    expect(share(firsts(1), 'Ett.')).toBeGreaterThan(0.6);
    expect(share(firsts(10), 'Två.')).toBeGreaterThan(0.45);
    expect(share(firsts(60), 'Tre.')).toBeGreaterThan(0.55);
    expect(reviewExamples('s.x.1', 1, createRng(1))).toHaveLength(3);
    expect(reviewExamples('s.none.1', 1, createRng(1))).toBeNull();
  });
});

describe('the bank files', () => {
  it('load per module and carry the reviewed wrong options', async () => {
    await ensureBank(repo, ['s.kök.1']);
    expect(bankFor('s.kök.1').length).toBe(11);
    expect(reviewedWrong('s.kök.1', 'Vi äter frukost i köket.')).toEqual(['s.flygplan.1', 's.päron.1', 's.suddgummi.1']);
  });
});

describe('the gap question uses the reviewed wrong options', () => {
  it('shows exactly the reviewed options in the sentence form', () => {
    resetBankForTests({ 's.lärosäte.1': [{ level: 0, sv: 'Sverige har många lärosäten i olika delar av landet.', ja: 'スウェーデンには{各地|かくち}に{多|おお}くの{大学|だいがく}があります。', wrong: ['s.päron.1', 's.lösenord.1', 's.suddgummi.1'] }] });
    for (let seed = 1; seed < 8; seed++) {
      const ex = generateExercise('context_choice', 's.lärosäte.1', { repo, poolSenseIds: ['s.innanhav.1'], seed }) as ChoiceExercise;
      expect(ex.type).toBe('context_choice');
      expect(ex.prompt).toContain('Sverige har många ＿＿＿');
      expect(ex.options.map((o) => o.label).sort()).toEqual(['lärosäten', 'lösenord', 'päron', 'suddgummin'].sort());
    }
  });
  it('the repetition can hand over its own sentences for the word', () => {
    const own = [{ sv: 'Köket är stort.', ja: '{台所|だいどころ}は{広|ひろ}いです。' }];
    const ex = generateExercise('context_choice', 's.kök.1', { repo, poolSenseIds: [], seed: 3, examples: { 's.kök.1': own } }) as ChoiceExercise;
    expect(ex.prompt).toBe('＿＿＿ är stort.');
  });
});

describe('a sentence reviewed as unfit for a gap question', () => {
  it('is never used for one', () => {
    const ref = repo.getSense('s.kök.1')!;
    resetBankForTests({ 's.kök.1': ref.sense.examples.map((e) => ({ level: 0 as const, sv: e.sv, ja: e.ja, gap: false as const })) });
    const ex = generateExercise('context_choice', 's.kök.1', { repo, poolSenseIds: [], seed: 5 });
    expect(ex?.type).not.toBe('context_choice');
  });
});

describe('ambiguous forms in the gap', () => {
  const entryOf = (id: string) => repo.getEntry(repo.getLex(id)!.entry.id)!;
  it('reads the form from the word before it', async () => {
    await repo.ensureSenses(['s.gångjärn.1', 's.umgås.1', 's.halsont.1', 's.snöa.1']);
    expect(findFormInSentence('Dörren hänger på tre gångjärn.', entryOf('s.gångjärn.1'))!.formKeys).toEqual(['indefPl']);
    expect(findFormInSentence('Ett gångjärn gick sönder.', entryOf('s.gångjärn.1'))!.formKeys).toEqual(['indefSg']);
  });
  it('an option must share every reading that is left', async () => {
    await repo.ensureSenses(['s.umgås.1', 's.snöa.1', 's.halsont.1']);
    const hit = findFormInSentence('Vi umgås ofta med grannarna.', entryOf('s.umgås.1'))!;
    expect(hit.formKeys.length).toBeGreaterThan(1);
    expect(formFor(entryOf('s.snöa.1').inflection, hit.formKeys, 'snöa')).toBeNull();
    expect(formFor(entryOf('s.halsont.1').inflection, ['indefPl'], 'halsont')).toBeNull();
  });
});
