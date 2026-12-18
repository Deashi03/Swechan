/**
 * 1.18 (del 4, P10): the chapter test – 15 mixed questions on the chapter's words, without retries (only the first
 * answer counts), with the result per skill next to the chest. Practice only: nothing is scheduled or logged.
 */
import type { ContentRepository } from '../content/repository';
import { generateExercise } from '../learning/exercises/generate';
import type { ExerciseInstance, ExerciseType } from '../learning/exercises/types';
import { createRng, shuffle } from '../lib/random';
import { getMeta, setMeta } from '../storage/db';

export type Skill = 'understand' | 'listen' | 'spell' | 'inflect';
export const SKILL_SV: Record<Skill, string> = { understand: 'Förstå', listen: 'Höra', spell: 'Stava', inflect: 'Böja' };
export const TEST_SIZE = 15;
const TYPES: Record<Skill, ExerciseType[]> = {
  understand: ['meaning_choice', 'reverse_choice', 'context_choice'],
  listen: ['listen_choice'],
  spell: ['spelling'],
  inflect: ['inflection', 'article_choice'],
};

export type TestItem = { skill: Skill; exercise: ExerciseInstance };
export type SkillScore = { right: number; total: number };
export type ChapterTestResult = { at: number; right: number; total: number; skills: Partial<Record<Skill, SkillScore>> };

export function buildChapterTest(senseIds: readonly string[], repo: ContentRepository, opts: { seed: number; canListen: boolean }): TestItem[] {
  const rng = createRng(opts.seed);
  const words = shuffle([...new Set(senseIds)], rng);
  const plan: Skill[] = opts.canListen
    ? ['understand', 'understand', 'understand', 'understand', 'listen', 'listen', 'listen', 'listen', 'spell', 'spell', 'spell', 'spell', 'inflect', 'inflect', 'inflect']
    : ['understand', 'understand', 'understand', 'understand', 'understand', 'understand', 'spell', 'spell', 'spell', 'spell', 'spell', 'inflect', 'inflect', 'inflect', 'inflect'];
  const items: TestItem[] = [];
  const used = new Set<string>();
  for (const [k, skill] of plan.entries()) {
    let made: TestItem | null = null;
    for (const id of words) {
      if (used.has(id)) continue;
      for (const type of TYPES[skill]) {
        const ex = generateExercise(type, id, { repo, poolSenseIds: senseIds as string[], seed: opts.seed + k * 7919, canListen: opts.canListen });
        // generateExercise falls back to a plain form; only an exercise of the asked kind counts for the skill.
        if (ex && TYPES[skill].includes(ex.type)) { made = { skill, exercise: ex }; break; }
      }
      if (made) { used.add(id); break; }
    }
    if (!made) {
      const id = words.find((w) => !used.has(w));
      const ex = id ? generateExercise('meaning_choice', id, { repo, poolSenseIds: senseIds as string[], seed: opts.seed + k, canListen: false }) : null;
      if (ex && id) { used.add(id); made = { skill: 'understand', exercise: ex }; }
    }
    if (made) items.push(made);
    if (items.length >= TEST_SIZE) break;
  }
  return shuffle(items, rng);
}

export function scoreTest(items: readonly TestItem[], firstTry: readonly boolean[], at = Date.now()): ChapterTestResult {
  const skills: Partial<Record<Skill, SkillScore>> = {};
  items.forEach((it, i) => {
    const s = (skills[it.skill] ??= { right: 0, total: 0 });
    s.total++;
    if (firstTry[i]) s.right++;
  });
  const right = firstTry.filter(Boolean).length;
  return { at, right, total: items.length, skills };
}

export async function getChapterTests(): Promise<Record<number, ChapterTestResult>> {
  return (await getMeta<Record<number, ChapterTestResult>>('chapterTests')) ?? {};
}

/** The best result of each chapter is kept. */
export async function saveChapterTest(chapter: number, r: ChapterTestResult): Promise<boolean> {
  const all = { ...(await getChapterTests()) };
  const prev = all[chapter];
  const best = !prev || r.right / r.total >= prev.right / prev.total;
  if (best) all[chapter] = r;
  await setMeta('chapterTests', all);
  return best;
}
