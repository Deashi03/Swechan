import catalogFile from '../../../planning/catalog/swechan-catalog.v1.json';
import coreJson from '../data/core/coreVocabulary.json';
import mapping from '../data/catalog/publishedMapping.json';
import { CatalogIndex } from '../catalog/catalogIndex';
import { ContentRepository, loadBundledContent } from '../repository';
import { loadAllModuleBodiesEager, toolingRepository } from '../tooling';
import { validateContent } from '../validateContent';
import { CoreVocabularyFile } from '../vocabularyCheck';
import { createDraft, slugify, validateDraft } from './drafts';
import { checkModule, checkModules } from './moduleCheck';
import { buildContentReport } from './report';

const repo = toolingRepository();
const catalog = new CatalogIndex(catalogFile, mapping, repo.modules.map((m) => m.id));
const core = CoreVocabularyFile.parse(coreJson);

/**
 * A planned catalog entry. From 0.66 every real entry is published, so these tests add one synthetic planned entry
 * to a copy of the real catalog (isolated to this file; the real file is never changed).
 */
const PLANNED = { catalogId: 'SWC-TST-99-99-01', catalogCategoryId: 'R08-A06-T06', titleSv: 'Syntetisk testpost för utkast', titleJa: null, status: 'planned' as const, targetWordCount: 18 };
const draftCatalog = new CatalogIndex({ ...catalogFile, modules: [...catalogFile.modules, PLANNED] }, mapping, repo.modules.map((m) => m.id));

describe('module:new / drafts', () => {
  it('creates a draft from a real planned catalog entry (catalog title, 18 target words)', () => {
    const d = createDraft(draftCatalog, PLANNED.catalogId, repo);
    expect(d).toMatchObject({ draft: true, catalogId: PLANNED.catalogId, titleSv: PLANNED.titleSv, targetWordCount: 18, plannedWords: [] });
    expect(d.moduleId).toBe(`m.${slugify(PLANNED.titleSv)}`);
    expect(() => createDraft(draftCatalog, 'SWC-FINNS-INTE', repo)).toThrow();
    expect(() => createDraft(draftCatalog, 'SWC-VAR-02-03-01', repo)).toThrow(/redan publicerad/); // linked to m.skara-och-hacka
    expect(slugify('Kött, fisk & vegetariskt')).toBe('kott-fisk-vegetariskt');
  });
  it('reports what is missing and catches errors', () => {
    const d = createDraft(draftCatalog, PLANNED.catalogId, repo);
    expect(validateDraft(d, draftCatalog, repo)).toEqual([{ level: 'todo', message: '0 planerade målord – behöver 15–20' }]);
    const words = Array.from({ length: 16 }, (_, i) => ({ lemma: `ord${i}` }));
    expect(validateDraft({ ...d, plannedWords: words }, draftCatalog, repo)).toEqual([]);
    const bad = validateDraft({ ...d, titleSv: 'Påhittad titel', moduleId: 'm.hemmet-vardag', plannedWords: [{ lemma: 'kök' }, { lemma: 'kök' }] }, draftCatalog, repo).map((i) => i.message);
    expect(bad.some((m) => m.includes('katalogens'))).toBe(true);
    expect(bad.some((m) => m.includes('finns redan'))).toBe(true);
    expect(bad.some((m) => m.includes('Dubblett'))).toBe(true);
    expect(bad.some((m) => m.includes('återanvänd'))).toBe(true); // "kök" exists → suggest reuse
  });
});

describe('module:validate', () => {
  it('every published module passes all checks', () => {
    for (const r of checkModules(repo.modules.map((m) => m.id), repo, core, catalog)) expect(r.errors, r.moduleId).toEqual([]);
  }, 240_000); // grows with the content (~60 s at 1 517 modules on CI)
  it('rejects planned and unknown IDs', () => {
    expect(checkModule(PLANNED.catalogId, repo, core, draftCatalog).errors[0]).toMatch(/finns inte/);
  }, 240_000); // the check builds indexes over all content (~67 s at 1 685 modules on CI)
});

describe('content:report', () => {
  it('summarises published/planned modules, review status and translations', () => {
    const r = buildContentReport(repo, core, catalog);
    expect(r.publishedModules).toBe(repo.modules.length);
    expect(r.plannedModules).toBe(2016 - catalog.mapping.links.length);
    expect(r.sensesReviewed).toBe(0); // nothing is human-reviewed yet – and AI must not claim it
    expect(r.catalogTitlesJa.modules).toBe(0);
    expect(r.brokenReferences).toEqual([]);
    expect(r.unintroducedWords).toEqual([]);
    expect(r.catalogIssues).toEqual([]);
    expect(r.markdown).toContain('## Publicerade moduler');
  }, 240_000); // the report walks all content (~68 s at 1 811 modules under load)
});

describe('review status is a human statement', () => {
  it('"reviewed" without reviewer and date is rejected', () => {
    const base = loadBundledContent();
    const dicts = structuredClone(base.dictionaries) as { entries: { senses: { quality: object }[] }[] }[];
    dicts[0]!.entries[0]!.senses[0]!.quality = { status: 'reviewed' };
    const r = new ContentRepository({ ...base, moduleIndex: undefined, loadBody: undefined, modules: loadAllModuleBodiesEager(), dictionaries: dicts });
    expect(validateContent(r).some((i) => i.message.includes('kräver reviewer och date'))).toBe(true);
  });
});
