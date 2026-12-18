/** 1.18 del 2 (P6): the preposition question is built from the word's own examples. */
import { describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { genPrepositionChoice, prepositionFrame } from './learning/exercises/generate';

describe('1.18 del 2: prepositionsfrågan', () => {
  it('finds prepositions in examples and blanks them, with three different options', () => {
    const repo = getContent();
    let n = 0;
    for (const e of repo.entries.slice(0, 3000)) for (const s of e.senses) {
      const ref = repo.getSense(s.id)!;
      const f = prepositionFrame(ref);
      if (!f) continue;
      const ex = genPrepositionChoice(ref, { repo, seed: 1 } as never)!;
      expect(ex.prompt).toContain('＿＿＿');
      expect(ex.options[ex.correctIndex]!.label).toBe(f.prep);
      expect(new Set(ex.options.map((o) => o.label)).size).toBe(3);
      expect(ex.prompt.replace('＿＿＿', f.prep)).toBe(f.ex.sv);
      n++;
    }
    expect(n).toBeGreaterThan(50);
  });
});

import { beforeEach } from 'vitest';
import { setupTestEnv } from './test/helpers';
import { checkRecords } from './rewards/records';
import { parseHash, href } from './ui/app/router';

describe('1.18 del 2: rekord och öva det du missade', () => {
  beforeEach(async () => { await setupTestEnv(); });
  it('the first pass sets the records quietly, a better one is announced', async () => {
    expect(await checkRecords({ bestRun: 6, answered: 12, first: 9 })).toEqual([]);
    expect(await checkRecords({ bestRun: 4, answered: 12, first: 8 })).toEqual([]);
    expect(await checkRecords({ bestRun: 9, answered: 12, first: 11 })).toEqual(['Längsta rad rätt hittills: 9 i rad', 'Mest rätt direkt hittills: 92 %']);
    expect(await checkRecords({ bestRun: 3, answered: 10, first: 10 })).toContain('Första passet helt utan fel!');
  });
  it('the practice of missed words has its own page', () => {
    expect(parseHash(href({ name: 'missedDrill' }))).toEqual({ name: 'missedDrill' });
  });
});
