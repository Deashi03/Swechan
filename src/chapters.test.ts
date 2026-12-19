/** Kapitel per underämne (2026-12-19): the chapters of the subjects and the test stops on the stig. */
import { describe, expect, it } from 'vitest';
import chaptersJson from './content/data/tracks/chapters.json';
import orderJson from './content/data/tracks/order.json';
import configJson from './content/data/tracks/systems.json';
import { buildChapters, chapterLabelSv, ChapterFile, ChapterIndex, chapterSizes, frozenSequence } from './content/chapters';
import { TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import { withChapterTest } from './ui/home/StigView';

const order = TrackOrderFile.parse(orderJson);
const file = ChapterFile.parse(chaptersJson);

describe('chapterSizes', () => {
  it('divides a subject into round(n / 10) equal chapters', () => {
    expect(chapterSizes(43)).toEqual([11, 11, 11, 10]);
    expect(chapterSizes(47)).toEqual([10, 10, 9, 9, 9]);
    expect(chapterSizes(18)).toEqual([9, 9]);
    expect(chapterSizes(4)).toEqual([4]);
    expect(chapterSizes(0)).toEqual([]);
  });
});

describe('buildChapters', () => {
  it('follows the frozen order with the systems taking turns', () => {
    const o = TrackOrderFile.parse({ configVersion: 1, systems: { vardag: [['m.a1', 'x'], ['m.a2', 'x']], universitet: [['m.b1', 'y'], ['m.a3', 'y']] } });
    expect(frozenSequence(o)).toEqual(['m.a1', 'm.b1', 'm.a2', 'm.a3']);
    const f = buildChapters(o, (id) => (id.startsWith('m.a') ? 'R01-A01' : 'R06-A03'), (a) => a);
    expect(f.chapters.map((c) => [c.id, c.modules])).toEqual([['R01-A01.1', ['m.a1', 'm.a2', 'm.a3']], ['R06-A03.1', ['m.b1']]]);
  });
});

describe('chapters.json', () => {
  it('has every module of the order in exactly one chapter, in the frozen order', () => {
    const seq = frozenSequence(order);
    const seen = new Map<string, string>();
    for (const c of file.chapters) for (const m of c.modules) { expect(seen.has(m)).toBe(false); seen.set(m, c.id); }
    expect(seen.size).toBe(seq.length);
    const rank = new Map(seq.map((id, i) => [id, i]));
    for (const c of file.chapters) {
      const r = c.modules.map((m) => rank.get(m)!);
      expect([...r].sort((a, b) => a - b)).toEqual(r);
    }
  });

  it('numbers the chapters of a subject from 1 and keeps them near ten modules', () => {
    const ids = new Set(file.chapters.map((c) => c.id));
    expect(ids.size).toBe(file.chapters.length);
    for (const [area, a] of Object.entries(file.areas)) {
      const own = file.chapters.filter((c) => c.area === area);
      expect(own.map((c) => c.number)).toEqual(own.map((_, i) => i + 1));
      expect(own.length).toBe(a.chapters);
    }
    expect(file.chapters.every((c) => c.modules.length >= 8 && c.modules.length <= 12)).toBe(true);
  });

  it('labels a module with its subject, chapter and place', () => {
    const index = new ChapterIndex(file);
    const fysik = file.chapters.find((c) => c.id === 'R06-A03.1')!;
    expect(file.areas['R06-A03']!.titleSv).toBe('Fysik');
    expect(chapterLabelSv(index.placeOf(fysik.modules[2]!)!)).toBe(`Fysik · kap. 1 · modul 3 av ${fysik.modules.length}`);
    expect(index.endingWith(fysik.modules.at(-1)!)?.id).toBe('R06-A03.1');
    expect(index.endingWith(fysik.modules[0]!)).toBeUndefined();
  });
});

describe('the test stop on the stig', () => {
  const path = new TrackPath(TrackConfig.parse(configJson), order);
  path.chapters = new ChapterIndex(file);
  const c = file.chapters[0]!;
  const last = c.modules.at(-1)!;
  it('comes right after the last module of a chapter, locked until the chapter is done', () => {
    const steps = withChapterTest({ moduleId: last, state: 'upcoming', systemId: 'vardag' }, path, new Set());
    expect(steps).toHaveLength(2);
    expect(steps[1]).toMatchObject({ moduleId: `prov:${c.id}`, test: { chapterId: c.id, open: false } });
    const open = withChapterTest({ moduleId: last, state: 'done', systemId: 'vardag' }, path, new Set(c.modules));
    expect(open[1]!.test!.open).toBe(true);
  });
  it('is not added after other modules', () => {
    expect(withChapterTest({ moduleId: c.modules[0]!, state: 'done', systemId: 'vardag' }, path, new Set())).toHaveLength(1);
  });
});
