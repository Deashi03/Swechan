/**
 * 1.9 (etapp 6): the Grundkurs in Universitetsord – ten-word modules, old module IDs that became
 * references (moduleAliases.json), and the catalog places of the new modules.
 */
import { describe, expect, it } from 'vitest';
import aliasFile from './content/data/moduleAliases.json';
import mapping from './content/data/catalog/publishedMapping.json';
import { isModuleAlias, resolveModuleAlias } from './content/moduleAliases';
import { getContent } from './content/repository';
import { getModuleQueue, openModuleQueue, removeFromModuleQueue } from './modules/moduleQueue';
import { setMeta } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { parseHash } from './ui/app/router';

describe('old module IDs (etapp 6)', () => {
  const aliases = aliasFile.aliases as Record<string, string>;

  it('point to a published module and are never published themselves', () => {
    const repo = getContent();
    expect(Object.keys(aliases).length).toBeGreaterThan(0);
    for (const [from, to] of Object.entries(aliases)) {
      expect(repo.getModule(from), from).toBeUndefined();
      expect(repo.getModule(to), to).toBeDefined();
      expect(isModuleAlias(to)).toBe(false);
      expect(resolveModuleAlias(from)).toBe(to);
    }
    expect(resolveModuleAlias('m.tolka-grafer')).toBe('m.tolka-grafer');
  });

  it('no module lists an old ID as prerequisite', () => {
    for (const m of getContent().modules) for (const p of m.prerequisites) expect(isModuleAlias(p), `${m.id} → ${p}`).toBe(false);
  });

  it('open the new module from an old link', () => {
    expect(parseHash('#/module/m.proportionalitet')).toEqual({ name: 'module', id: 'm.funktionsvarden' });
    expect(parseHash('#/module/m.datamangder/learn')).toEqual({ name: 'learn', id: 'm.fel-och-undantag' });
    expect(parseHash('#/module/m.tolka-grafer')).toEqual({ name: 'module', id: 'm.tolka-grafer' });
  });

  it('are read as the new module in the learner\'s queue, without duplicates and without rewriting the store', async () => {
    await setupTestEnv();
    await setMeta('moduleQueue', ['m.proportionalitet', 'm.funktionsvarden', 'm.tolka-grafer']);
    expect(await getModuleQueue()).toEqual(['m.funktionsvarden', 'm.tolka-grafer']);
    const repo = getContent();
    expect(await openModuleQueue((id) => !!repo.getModule(id))).toEqual(['m.funktionsvarden', 'm.tolka-grafer']);
    await removeFromModuleQueue('m.funktionsvarden');
    expect(await getModuleQueue()).toEqual(['m.tolka-grafer']);
  });
});

describe('the Grundkurs ten-word modules (etapp 6)', () => {
  it('every published module has exactly one place under Kurser', () => {
    const repo = getContent();
    const places = [...mapping.links.map((l) => l.moduleId), ...mapping.compatibilityPlacements.map((p) => p.moduleId)];
    expect(new Set(places).size).toBe(places.length);
    for (const m of repo.modules) expect(places, m.id).toContain(m.id);
  });

  it('has 246 ten-word modules in Universitetsord; Grundsvenska (earlier 28 ten-word modules) has 56 five-word modules since etapp 11c', () => {
    // Vardag 1 (etapp 7) adds 209 ten-word modules and 65 in Kompissvenska and Småord & sambandsord to Vardagssvenska;
    // etapp 10 (1.13) adds Fortsättning 274 and Fördjupning 541 to Universitetsord, Vardag 2 274, Vardag 3 274 and Vardag 4 213
    const ten = getContent().modules.filter((m) => m.words.length === 10);
    expect(ten.length).toBe(246 + 209 + 65 + 274 + 541 + 274 + 274 + 213);
    expect(getContent().modules.filter((m) => m.words.length === 5).length).toBe(56);
  });
});
