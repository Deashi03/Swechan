/**
 * Tester för uppdatering 1.2 (prestanda, docs/PERF_PLAN_1.2.md): prioriterad förladdning, ordbokens
 * bokstavslista, sökindex i portioner, snabbsökning före indexet och sparade offlinemoduler.
 */
import { getContent, letterOf } from './content/repository';
import { isModuleOffline, markModuleOffline, resetOfflineModulesForTests } from './content/offlineModules';
import { DictionaryIndex } from './dictionary/searchIndex';
import { quickSearch } from './dictionary/dictionaryService';
import { getDb } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { priorityTasks, runIdle } from './ui/app/prefetch';

const repo = getContent();

describe('ordbokens bokstavslista', () => {
  it('bokstaven tas från första tecknet, é räknas som e', () => {
    expect(letterOf('kök')).toBe('k');
    expect(letterOf('Öl')).toBe('ö');
    expect(letterOf('éclair')).toBe('e');
    expect(letterOf('3D-skrivare')).toBe('#');
  });
  it('alla ord finns under en bokstav, i svensk ordning', () => {
    const groups = repo.byLetter();
    expect([...groups.values()].reduce((n, l) => n + l.length, 0)).toBe(repo.lexicon.length);
    const sv = new Intl.Collator('sv');
    for (const list of groups.values()) for (let i = 1; i < list.length; i++) expect(sv.compare(list[i - 1]!.lemma, list[i]!.lemma)).toBeLessThanOrEqual(0);
    expect(groups.get('k')!.every((e) => letterOf(e.lemma) === 'k')).toBe(true);
  });
});

describe('sökindex i portioner', () => {
  const queries = ['kök', 'köket', 'k', 'tvätt', 'だいどころ', '台所', 'springa', 'sprang'];
  it('ger samma träffar som ett index som byggs på en gång', () => {
    const whole = new DictionaryIndex(repo);
    const parts = new DictionaryIndex(repo, { lazy: true });
    expect(parts.ready).toBe(false);
    let n = 0;
    while (!parts.buildSome(2000)) n++;
    expect(n).toBeGreaterThan(3);
    for (const q of queries) expect(parts.search(q, 30)).toEqual(whole.search(q, 30));
    expect(parts.lookupForm('köket')).toEqual(whole.lookupForm('köket'));
  });
  it('ett halvfärdigt index blir klart vid första sökningen', () => {
    const i = new DictionaryIndex(repo, { lazy: true });
    i.buildSome(100);
    expect(i.search('kök', 5).length).toBeGreaterThan(0);
    expect(i.ready).toBe(true);
  });
  it('snabbsökningen hittar uppslagsord direkt, innan indexet är klart', () => {
    const hits = quickSearch('kök', 10);
    expect(hits[0]).toMatchObject({ entryId: 'e.kök', quality: 0 });
    expect(hits.every((h) => repo.getLexEntry(h.entryId)!.lemma.toLowerCase().startsWith('kök'))).toBe(true);
  });
});

describe('prioriterad förladdning', () => {
  beforeEach(() => setupTestEnv());
  it('laddar bara dagens modul och påbörjade moduler, inte alla 2 000', async () => {
    const started = repo.modules[5]!.id;
    await getDb().moduleProgress.put({ moduleId: started, status: 'in_progress', startedAt: Date.now() } as never);
    const tasks = await priorityTasks();
    expect(tasks.length).toBeGreaterThan(0);
    expect(tasks.length).toBeLessThan(10);
  });
  it('kör uppgifterna en i taget och rapporterar förloppet', async () => {
    const order: number[] = [];
    const progress: number[] = [];
    await runIdle([1, 2, 3].map((n) => async () => { order.push(n); }), { onProgress: (d) => progress.push(d), ignoreFocus: true });
    expect(order).toEqual([1, 2, 3]);
    expect(progress).toEqual([1, 2, 3]);
  });
});

describe('sparade offlinemoduler', () => {
  beforeEach(() => { localStorage.clear(); resetOfflineModulesForTests(); vi.useFakeTimers(); });
  afterEach(() => vi.useRealTimers());
  it('skrivs högst en gång per sekund och läses från minnet', () => {
    const set = vi.spyOn(Storage.prototype, 'setItem');
    for (let i = 0; i < 50; i++) markModuleOffline(`m.test-${i}`);
    expect(isModuleOffline('m.test-7')).toBe(true);
    expect(set).not.toHaveBeenCalled();
    vi.advanceTimersByTime(1100);
    expect(set).toHaveBeenCalledTimes(1);
    resetOfflineModulesForTests();
    expect(isModuleOffline('m.test-49')).toBe(true);
    set.mockRestore();
  });
});
