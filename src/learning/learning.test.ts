import { getContent } from '../content/repository';
import { stripFurigana } from '../content/furigana';
import { checkTypedAnswer } from './answerCheck';
import { generateExercise, genContextChoice, genInflection, genSpelling, inflectionFramesFor, type GenContext } from './exercises/generate';
import { isChoice, type ExerciseType } from './exercises/types';
import { knowledgeLevel, difficultItems, confusedPairs } from './knowledge';
import { scorePlacement, isWellBelowLevel } from './placement';
import type { ReviewCardRecord, ReviewEventRecord } from '../storage/types';

const repo = getContent();
const ctx = (senseIds: string[] = repo.modules[0]!.words.map((w) => w.senseId)): GenContext => ({ repo, poolSenseIds: senseIds, seed: 42 });

const yieldToEventLoop = () => new Promise<void>((resolve) => setTimeout(resolve, 0));

describe('answer checking', () => {
  it('accepts irrelevant variation (spaces, case)', () => {
    expect(checkTypedAnswer('  Fönster ', ['fönster']).correct).toBe(true);
    expect(checkTypedAnswer('plocka   undan', ['plocka undan']).correct).toBe(true);
  });
  it('does NOT treat å/ä/ö as a/o, but reports it as a diacritics near miss', () => {
    const r = checkTypedAnswer('fonster', ['fönster']);
    expect(r.correct).toBe(false);
    expect(r.nearMiss).toBe('diacritics');
    expect(checkTypedAnswer('smutsig', ['smutsig']).correct).toBe(true);
  });
  it('detects another form of the right word and typos', () => {
    expect(checkTypedAnswer('köket', ['kök'], ['köket', 'köken']).nearMiss).toBe('other-form');
    expect(checkTypedAnswer('molekul', ['molekyl']).nearMiss).toBe('typo');
  });
});

describe('exercise generation', () => {
  it('never offers a homograph of the answer (or two homographs) as options (0.15)', () => {
    const byLemma = new Map<string, string[]>();
    for (const m of repo.modules) for (const w of m.words) {
      const l = repo.getSense(w.senseId)!.entry.lemma;
      byLemma.set(l, [...new Set([...(byLemma.get(l) ?? []), w.senseId])]);
    }
    const homographs = [...byLemma.values()].filter((ids) => new Set(ids.map((id) => repo.getSense(id)!.entry.id)).size > 1);
    expect(homographs.length).toBeGreaterThan(0);
    for (const ids of homographs.slice(0, 20)) {
      for (const t of ['reverse_choice', 'context_choice'] as ExerciseType[]) {
        const ex = generateExercise(t, ids[0]!, ctx(ids));
        if (ex && isChoice(ex)) expect(new Set(ex.options.map((o) => o.label.toLowerCase())).size).toBe(ex.options.length);
      }
    }
  });
  const types: ExerciseType[] = ['meaning_choice', 'reverse_choice', 'context_choice', 'synonym_choice', 'spelling', 'inflection'];
  // The content-wide loops yield after each module so the Vitest worker can answer its RPC heartbeat
  // ("Timeout calling onTaskUpdate" otherwise appears once the content grows).
  it('produces a valid exercise for every module word and type (with fallback)', async () => {
    for (const m of repo.modules) {
      await yieldToEventLoop();
      for (const w of m.words) {
        for (const t of types) {
          const ex = generateExercise(t, w.senseId, ctx(m.words.map((x) => x.senseId)));
          expect(ex).not.toBeNull();
          if (ex && isChoice(ex)) {
            expect(ex.options.length).toBeGreaterThanOrEqual(ex.type === 'synonym_choice' ? 2 : 3);
            expect(ex.options[ex.correctIndex]!.senseId).toBe(w.senseId);
            expect(new Set(ex.options.map((o) => o.label)).size).toBe(ex.options.length);
          }
        }
      }
    }
  }, 240_000); // walks all module words (~60 s at 1 811 modules on CI)
  it('never offers an ambiguous distractor (shared Japanese gloss or synonym)', () => {
    for (let seed = 0; seed < 20; seed++) {
      const ex = generateExercise('reverse_choice', 's.borg.1', { ...ctx(repo.modules[2]!.words.map((w) => w.senseId)), seed });
      expect(ex && isChoice(ex) && ex.options.map((o) => o.label)).not.toContain('ett slott');
    }
  });
  it('disambiguates multi-sense words with a context sentence', () => {
    const ex = generateExercise('meaning_choice', 's.laga.1', ctx());
    expect(ex && isChoice(ex) && ex.subPrompt).toBe('Vi lagar middag tillsammans.');
    expect(ex && isChoice(ex) && ex.options.some((o) => o.senseId === 's.laga.2')).toBe(false);
  });
  it('context exercise blanks the word and offers distractors in the same form', () => {
    const ex = genContextChoice(repo.getSense('s.städa.1')!, ctx())!;
    expect(ex.prompt).toBe('Vi ＿＿＿ lägenheten varje lördag.');
    expect(ex.options[ex.correctIndex]!.label).toBe('städar');
    expect(ex.options.every((o) => /(r|s)$/.test(o.label.split(' ')[0]!))).toBe(true); // all present tense (particle verbs: "ger upp"; deponent verbs: "svettas")
    expect(ex.subPrompt).toBeUndefined(); // translation would give the answer away – only as hint/result
    expect(ex.hint?.lang).toBe('ja');
  });
  it('context exercise distractors never come from the same topic (only one option fits)', async () => {
    for (const m of repo.modules) {
      await yieldToEventLoop();
      for (const w of m.words) {
        for (let seed = 0; seed < 5; seed++) {
          const ref = repo.getSense(w.senseId)!;
          const ex = genContextChoice(ref, { repo, poolSenseIds: m.words.map((x) => x.senseId), seed });
          if (!ex) continue;
          const tags = new Set(ref.sense.tags ?? []);
          for (const o of ex.options) {
            if (o.senseId === w.senseId) continue;
            const other = repo.getSense(o.senseId!)!;
            expect((other.sense.tags ?? []).some((t) => tags.has(t)), `${w.senseId} vs ${o.senseId}`).toBe(false);
            if (ref.entry.inflection.kind === 'noun' && other.entry.inflection.kind === 'noun') expect(other.entry.inflection.gender).toBe(ref.entry.inflection.gender);
          }
        }
      }
    }
  }, 240_000); // walks all module words (~60 s at 1 811 modules on CI)
  it('form exercises use natural one-answer frames without grammar terms', () => {
    const GRAMMAR = /o?bestämd form|plural|singular|preteritum|supinum|presens|komparativ|infinitiv|imperativ/i; // "bestämde" (verb) is fine
    for (const m of repo.modules) {
      for (const w of m.words.filter((x) => x.active)) {
        const ref = repo.getSense(w.senseId)!;
        for (const f of inflectionFramesFor(ref)) {
          if (!/\balla\b/.test(ref.entry.lemma)) expect(f.sentence).not.toMatch(/\balla\b/); // "alla ___" accepts both sängar and sängarna (not "svara alla", 1.13)
          if (!GRAMMAR.test(ref.entry.lemma)) expect(f.sentence).not.toMatch(GRAMMAR); // 1.13: "kategoriska imperativet" is the word itself
        }
        for (let seed = 0; seed < 4; seed++) {
          const ex = genInflection(ref, { ...ctx(), seed });
          if (ex) expect(ex.instructionSv).not.toMatch(GRAMMAR);
        }
        expect(genSpelling(ref, ctx()).instructionSv).not.toMatch(/grundform|substantiv|verb|adjektiv/);
      }
    }
    const säng = inflectionFramesFor(repo.getSense('s.säng.1')!).map((f) => f.sentence);
    expect(säng).toEqual(['Jag tänker på den sängen.', 'Jag tänker på två sängar.', 'Jag tänker på de sängarna.']);
    expect(inflectionFramesFor(repo.getSense('s.smälta.1')!).map((f) => f.sentence)).toEqual(['Isen smälter nu.', 'Isen smälte i går.', 'Isen har smält.']);
  });
  it('spelling accepts the noun with or without article; inflection uses stored forms incl. variants', () => {
    const sp = genSpelling(repo.getSense('s.fönster.1')!, ctx());
    expect(sp.accepted).toEqual(['fönster', 'ett fönster']);
    for (let seed = 0; seed < 30; seed++) {
      const inf = genInflection(repo.getSense('s.dammsuga.1')!, { ...ctx(), seed })!;
      if (inf.frame?.[1].includes('i går')) { expect(inf.accepted).toEqual(['dammsög', 'dammsugde']); return; }
    }
  });
  it('Japanese prompts carry furigana markup, not parentheses', () => {
    const ex = genSpelling(repo.getSense('s.molekyl.1')!, ctx());
    expect(ex.prompt).toBe('{分子|ぶんし}');
    expect(stripFurigana(ex.prompt)).toBe('分子');
  });
});

describe('knowledge levels', () => {
  const DAY = 86_400_000;
  const card = (skills: ReviewCardRecord['skills'], stability = 3, extra: Partial<ReviewCardRecord> = {}): ReviewCardRecord => ({
    id: 's.x.1', senseId: 's.x.1', track: 'active', skills, recent: [], reviews: 3, createdDate: '2026-01-01', createdAt: 0, due: 0,
    sched: { algorithm: 'fsrs', stability, difficulty: 5, state: 2, scheduledDays: 1, learningSteps: 0, reps: 2, lapses: 0 }, source: 'module', ...extra,
  });
  const ev = (dim: string, correct: boolean, attempts = 1, at = 0, phase: ReviewEventRecord['phase'] = 'learn'): ReviewEventRecord =>
    ({ senseId: 's.x.1', dimension: dim as never, exerciseType: 'x', phase, correct, attempts, at, date: '2026-01-01' });

  it('1.3: follows the documented criteria, read from the card', () => {
    expect(knowledgeLevel([], [])).toBeNull();
    expect(knowledgeLevel([], [ev('meaning', false)])).toBe('introduced');
    expect(knowledgeLevel([card({})])).toBe('introduced');
    expect(knowledgeLevel([card({ text: { ok: DAY } })])).toBe('understood');
    expect(knowledgeLevel([card({ listen: { ok: DAY } })])).toBe('understood');
    expect(knowledgeLevel([card({ text: { ok: DAY }, write: { ok: 2 * DAY } })])).toBe('active');
    expect(knowledgeLevel([card({ text: { ok: DAY }, write: { ok: 2 * DAY, miss: 3 * DAY } })])).toBe('understood');
    expect(knowledgeLevel([card({ text: { ok: DAY }, write: { ok: 2 * DAY }, inflect: { miss: 3 * DAY } })])).toBe('understood');
    expect(knowledgeLevel([card({ text: { ok: 22 * DAY }, write: { ok: 2 * DAY } }, 30)])).toBe('consolidated');
    expect(knowledgeLevel([card({ text: { ok: 22 * DAY }, write: { ok: 2 * DAY } }, 5)])).toBe('active');
  });
  it('1.3: difficult words are problem words or words forgotten twice, with the skill missed last; confused pairs', () => {
    const hard = card({ write: { miss: 5 * DAY }, text: { ok: 6 * DAY, miss: 2 * DAY } }, 3, { recent: ['again', 'good', 'again'] });
    const easy = { ...card({ text: { ok: DAY } }), id: 's.y.1', senseId: 's.y.1' };
    expect(difficultItems([hard, easy]).map((d) => [d.senseId, d.skill])).toEqual([['s.x.1', 'write']]);
    const conf = [1, 2].map(() => ({ ...ev('meaning', false), confusedWithSenseId: 's.y.1' }));
    expect(confusedPairs(conf)).toEqual([{ a: 's.x.1', b: 's.y.1', count: 2 }]);
  });
});

describe('placement', () => {
  it('estimates the highest unbroken level with ≥ 2/3 correct', () => {
    const items = repo.placementItems;
    const correct = new Set(items.filter((i) => ['A1', 'A2'].includes(i.level)).map((i) => i.id));
    expect(scorePlacement(items, correct, 0).estimatedLevel).toBe('A2');
    expect(scorePlacement(items, new Set(), 0).estimatedLevel).toBeNull();
    expect(isWellBelowLevel('A1', 'B1')).toBe(true);
    expect(isWellBelowLevel('A2', 'B1')).toBe(false);
  });
});

import { newLearnSession, batchProgress, advanceLearnSession } from './learnPlan';
describe('learner-facing progress', () => {
  it('shows the current part (batch) instead of the long total', () => {
    const m = repo.modules[0]!;
    let s = newLearnSession(m.words, repo, 1);
    let bp = batchProgress(s);
    expect(bp).toMatchObject({ part: 1, parts: Math.ceil(m.words.length / 5), doneInPart: 0 });
    expect(bp.sizeOfPart).toBeLessThan(40);
    while (batchProgress(s).part === 1) s = advanceLearnSession(s, 'first');
    bp = batchProgress(s);
    expect(bp.part).toBe(2);
    expect(bp.doneInPart).toBe(0);
  });
});

describe('the answer is never shown in a recall prompt (feedback 0.4)', () => {
  it('reverse choice and spelling hide every form of the answer in prompt, sub-prompt and hint', async () => {
    const { genReverseChoice, genSpelling, maskAnswer } = await import('./exercises/generate');
    const { entryOccursIn } = await import('../content/morphology');
    const { stripFurigana } = await import('../content/furigana');
    expect(maskAnswer('bestå av: vara gjord av något.', repo.getSense('s.bestå.1')!.entry)).toBe('＿＿＿ av: vara gjord av något.');
    // case-insensitive, whole words only, multi-word forms across any whitespace (no per-entry regex since 0.63)
    const fake = { lemma: 'ta hand om', inflection: { kind: 'other' } } as unknown as Parameters<typeof maskAnswer>[1];
    expect(maskAnswer('Ta  hand om barnen. Tahand om. ta handom', fake)).toBe('＿＿＿ barnen. Tahand om. ta handom');
    const bok = { lemma: 'bok', inflection: { kind: 'other' } } as unknown as Parameters<typeof maskAnswer>[1];
    expect(maskAnswer('Bok, bok-bok – men inte bokhylla eller kokbok.', bok)).toBe('＿＿＿, ＿＿＿-＿＿＿ – men inte bokhylla eller kokbok.');
    for (const m of repo.modules) for (const w of m.words) {
      if (w === m.words[0]) await yieldToEventLoop();
      const ref = repo.getSense(w.senseId)!;
      const pool = { repo, poolSenseIds: m.words.map((x) => x.senseId), seed: 1 };
      const texts = [genReverseChoice(ref, pool), genSpelling(ref, pool)].flatMap((x) => (x ? [x.prompt, x.subPrompt ?? '', typeof x.hint === 'string' ? '' : x.hint?.text ?? ''] : []));
      for (const t of texts) expect(entryOccursIn(stripFurigana(t), ref.entry), `${w.senseId}: ${t}`).toBe(false);
    }
  });
});
