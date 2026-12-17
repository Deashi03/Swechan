/**
 * Validation of ONE module (published or about to be published) – used by
 * `npm run module:validate`. Combines the schema, the shared content checks,
 * the controlled-vocabulary check and the catalog placement.
 */
import type { CatalogIndex } from '../catalog/catalogIndex';
import { validateCatalog } from '../catalog/validateCatalog';
import type { ContentRepository } from '../repository';
import { validateContent } from '../validateContent';
import { recommendedPathKnowledge } from './recommendedPath';
import { checkVocabulary, type CoreVocabulary } from '../vocabularyCheck';

export type ModuleCheck = { moduleId: string; errors: string[] };

export function checkModule(moduleId: string, repo: ContentRepository, core: CoreVocabulary, catalog: CatalogIndex): ModuleCheck {
  return checkModules([moduleId], repo, core, catalog)[0]!;
}

/** Validates several modules; the repository-wide checks run only once. */
export function checkModules(moduleIds: string[], repo: ContentRepository, core: CoreVocabulary, catalog: CatalogIndex): ModuleCheck[] {
  const content = validateContent(repo);
  const vocab = checkVocabulary(repo, core, recommendedPathKnowledge(repo));
  const cat = validateCatalog(catalog, repo.modules.map((m) => m.id));
  return moduleIds.map((moduleId) => {
    const errors: string[] = [];
    const meta = repo.getModule(moduleId);
    if (!meta) return { moduleId, errors: [`Modulen ${moduleId} finns inte bland publicerade moduler`] };
    const senseIds = [...new Set(meta.words.map((w) => w.senseId))];
    const entryIds = [...new Set(senseIds.map((s) => repo.getSense(s)?.entry.id).filter((e): e is string => !!e))];
    const isOrStarts = (where: string, id: string) => where === id || (where.startsWith(id) && /^[\s:›.]/.test(where.slice(id.length)));
    const mine = (where: string) => where.startsWith(moduleId) || senseIds.some((s) => where.startsWith(s)) || entryIds.some((e) => isOrStarts(where, e));
    for (const i of content) if (mine(i.where)) errors.push(`${i.where}: ${i.message}`);
    for (const i of vocab) if (i.where.startsWith(moduleId)) errors.push(`${i.where}: okända ord [${i.unknown.join(', ')}]`);
    for (const i of cat) if (i.where === moduleId) errors.push(`katalog: ${i.message}`);
    const n = meta.words.length;
    if (n !== 10 && (n < 15 || n > 20)) errors.push(`${n} målord (ska vara 15–20, eller exakt 10 i en tiomodul)`);
    return { moduleId, errors };
  });
}
