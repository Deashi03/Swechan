/**
 * Swechan 1.13 – etapp 10 (docs/TRACKS_PLAN.md): the rest of the courses. Fortsättning and Fördjupning in
 * Universitetsord, Vardag 2–4 in Vardagssvenska, all cut into ten-word modules. Retired modules are references
 * (moduleAliases.json) to the ten-word module that now teaches their words.
 */
import { describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import aliasesJson from './content/data/moduleAliases.json';
import mapping from './content/data/catalog/publishedMapping.json';
import { getContent } from './content/repository';
import { TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';

const repo = getContent();
const path = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const aliases = (aliasesJson as { aliases: Record<string, string> }).aliases;

describe('etapp 10: the rest of the courses', () => {
  it('every course of both systems is cut into ten-word modules; only the last course ends with older modules', () => {
    const want: Record<'universitet' | 'vardag', [string, number][]> = {
      universitet: [['grundkurs', 302], ['fortsattning', 274], ['fordjupning', 548]], // etapp 11c: +28 femordsmoduler i Grundsvenska
      vardag: [['vardag1', 274], ['vardag2', 274], ['vardag3', 274], ['vardag4', 227]],
    };
    for (const [system, courses] of Object.entries(want) as [keyof typeof want, [string, number][]][]) {
      const ids = path.modulesOf(system);
      const got = path.coursesOf(system);
      expect(got.map((c) => [c.id, c.to - c.from])).toEqual(courses);
      for (const c of got.slice(0, -1)) {
        for (const id of ids.slice(c.from, c.to)) { const m = repo.getModule(id)!; expect(m.words.length, `${c.id}: ${id}`).toBe(m.categoryId.startsWith('R08-A07-') ? 5 : 10); }
      }
      const last = got.at(-1)!;
      const older = ids.slice(last.from, last.to).filter((id) => repo.getModule(id)!.words.length !== 10);
      expect(older.length).toBeLessThanOrEqual(14); // 7 in Universitetsord, 14 in Vardagssvenska
    }
    expect(path.modulesOf('universitet').length + path.modulesOf('vardag').length).toBe(repo.modules.length);
  });

  it('a ten-word module teaches each of its words for the first time on the path', () => {
    const seen = new Set<string>();
    for (const id of path.sequence()) {
      const m = repo.getModule(id)!;
      if (m.words.length !== 10) continue;
      for (const w of m.words) {
        expect(seen.has(w.senseId), `${id}: ${w.senseId}`).toBe(false);
        seen.add(w.senseId);
      }
    }
  });

  it('every retired module is a reference to a published module, never to another reference', () => {
    for (const [from, to] of Object.entries(aliases)) {
      expect(repo.getModule(from), from).toBeUndefined();
      expect(repo.getModule(to), `${from} → ${to}`).toBeDefined();
      expect(aliases[to], to).toBeUndefined();
    }
  });

  it('new ten-word modules have a place under Kurser, and prerequisites point to published modules', () => {
    const placed = new Set([...mapping.links.map((l) => l.moduleId), ...mapping.compatibilityPlacements.map((p) => p.moduleId)]);
    for (const m of repo.modules) {
      expect(placed.has(m.id), m.id).toBe(true);
      for (const p of m.prerequisites ?? []) expect(repo.getModule(p), `${m.id} → ${p}`).toBeDefined();
    }
  });
});
