/**
 * Etapp 11c: Grundsvenska (Studiesvenska, R08-A07) in five-word modules – two practice rounds, one module a day on
 * the lead days (day 1 and every third university day), each module after the one it was split from.
 */
import { describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import { getContent } from './content/repository';
import { TrackConfig, TrackOrderFile, moduleWordsByArea } from './content/tracks';
import { buildLearnPlan } from './learning/learnPlan';

const config = TrackConfig.parse(configJson);
const order = TrackOrderFile.parse(orderJson);

describe('five-word modules (etapp 11c)', () => {
  const repo = getContent();
  const sv = repo.modules.filter((m) => m.categoryId.startsWith('R08-A07-'));

  it('Grundsvenska is the only path with five-word modules', () => {
    expect([...moduleWordsByArea(config)]).toEqual([['R08-A07', 5]]);
    expect(config.systems.find((s) => s.id === 'universitet')!.paths!.find((p) => p.lead)!.titleSv).toBe('Grundsvenska');
    expect(sv.length).toBe(56);
    expect(sv.every((m) => m.words.length === 5 && m.practiceRounds === 2)).toBe(true);
  });

  it('with two rounds every word comes at least four times after the first round, in four different exercises', () => {
    const m = sv[0]!;
    const one = buildLearnPlan(m.words, repo, 7);
    const two = buildLearnPlan(m.words, repo, 7, new Map(), 2);
    const after = (plan: typeof one) => plan.filter((p) => p.kind === 'exercise' && !['meaning_choice', 'image_choice', 'match', 'gender_choice'].includes(p.exerciseType));
    expect(after(two).length).toBeGreaterThan(after(one).length);
    for (const w of m.words) {
      const kinds = after(two).filter((p) => p.senseId === w.senseId).map((p) => (p.kind === 'exercise' ? p.exerciseType : ''));
      expect(kinds.length, w.senseId).toBeGreaterThanOrEqual(4);
      expect(new Set(kinds).size, w.senseId).toBeGreaterThanOrEqual(4);
    }
    // the default is unchanged for every other module
    const other = repo.modules.find((x) => !x.practiceRounds)!;
    expect(buildLearnPlan(other.words, repo, 3)).toEqual(buildLearnPlan(other.words, repo, 3, new Map(), 1));
  });

  it('one module a day on university days 1, 4, 7 …, each after its prerequisite', () => {
    const rows = order.systems.universitet.map((r) => r[0]);
    const ids = new Set(sv.map((m) => m.id));
    const days = rows.flatMap((id, i) => (ids.has(id) ? [i + 1] : []));
    expect(days).toEqual(Array.from({ length: 56 }, (_, k) => 1 + 3 * k));
    const svOrder = rows.filter((id) => ids.has(id));
    svOrder.forEach((id, i) => expect(repo.getModule(id)!.prerequisites, id).toEqual(i ? [svOrder[i - 1]] : []));
  });
});
