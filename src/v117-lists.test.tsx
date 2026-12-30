/**
 * 1.17 del 3 (planen "Plan för Swechan 1.17", punkt 11 och 12): bilden på ordbokens ordkort, "Välj ord",
 * "Öva på valda ord" och Mina listor (Dexie version 7).
 */
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { imageFor } from './content/images';
import { advanceLearnSession, isLearnSessionDone } from './learning/learnPlan';
import { addWordsToReview } from './repetition/reviewService';
import { exportBackup, importBackup, migrateBackup } from './storage/backup';
import { DATA_VERSION, getDb, SwechanDB } from './storage/db';
import { setupTestEnv } from './test/helpers';
import {
  createWordList, deleteWordList, finishPracticeLearning, getWordPractice, LEARN_BATCH, saveWordPractice, startWordPractice, suggestListName, updateWordList,
} from './modules/wordPractice';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { getSelection, startSelecting, stopSelecting } from './ui/dictionary/selection';
import { DictionaryScreen } from './ui/screens/DictionaryScreen';
import { parseHash, href } from './ui/app/router';
import { ListScreen, ListsScreen } from './ui/screens/MyLists';
import { WordPracticeScreen } from './ui/screens/WordPractice';

const senses = (n: number, from = 0) => getContent().lexicon.slice(from, from + n).map((e) => e.senses[0]!.id);

describe('1.17 del 3: öva på valda ord', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('learns the new words, then repeats the whole choice; known words are only repeated', async () => {
    const [known, a, b] = senses(3, 100);
    await addWordsToReview([{ senseId: known!, track: 'active', rating: 'good' }], 'personal', new Date(), '2026-03-02', 'Europe/Stockholm');
    let wp = (await startWordPractice([known!, a!, b!]))!;
    expect(wp.phase).toBe('learn');
    expect(wp.learnIds).toEqual([a, b]);
    while (!isLearnSessionDone(wp.learn!)) wp = { ...wp, learn: advanceLearnSession(wp.learn!, wp.learn!.plan[wp.learn!.index]!.kind === 'intro' ? 'seen' : 'first') };
    await saveWordPractice(wp);
    const next = (await finishPracticeLearning())!;
    expect(next.phase).toBe('review');
    expect(next.reviewIds).toEqual([a, b, known]); // the words just learned first
    expect(next.freshIds).toEqual([a, b]);
    expect(await getDb().cards.bulkGet([a!, b!])).not.toContain(undefined);
    expect((await getWordPractice())!.phase).toBe('review');
  });

  it('only known words: straight to the review; at most ten new words per round', async () => {
    const ids = senses(2, 200);
    await addWordsToReview(ids.map((senseId) => ({ senseId, track: 'active' as const, rating: 'good' as const })), 'personal', new Date(), '2026-03-02', 'Europe/Stockholm');
    const wp = (await startWordPractice(ids))!;
    expect(wp.phase).toBe('review');
    expect(wp.reviewIds.sort()).toEqual([...ids].sort());
    const many = (await startWordPractice(senses(14, 300)))!;
    expect(many.learnIds).toHaveLength(LEARN_BATCH);
    expect(await startWordPractice([])).toBeNull();
  });
});

describe('1.17 del 3: Mina listor och databasen', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('creates, renames, changes and deletes lists', async () => {
    expect(await suggestListName()).toBe('Lista 1');
    const ids = senses(3, 50);
    const l = await createWordList('  Mina   verb ', [...ids, ids[0]!]);
    expect(l.name).toBe('Mina verb');
    expect(l.senseIds).toEqual(ids);
    expect(await suggestListName()).toBe('Lista 1');
    await createWordList('', ids);
    expect((await getDb().wordLists.toArray()).map((x) => x.name).sort()).toEqual(['Lista 1', 'Mina verb']);
    await updateWordList(l.id, { name: 'Köket', senseIds: ids.slice(1) });
    expect(await getDb().wordLists.get(l.id)).toMatchObject({ name: 'Köket', senseIds: ids.slice(1) });
    await updateWordList(l.id, { name: '   ' });
    expect((await getDb().wordLists.get(l.id))!.name).toBe('Köket');
    await startWordPractice(ids, l.id);
    expect((await getDb().wordLists.get(l.id))!.lastPracticedAt).toBeTruthy();
    await deleteWordList(l.id);
    expect(await getDb().wordLists.get(l.id)).toBeUndefined();
  });

  it('the lists are in the backup; a backup from version 6 gets an empty list table', async () => {
    expect(DATA_VERSION).toBe(7);
    await createWordList('Resa', senses(2, 10));
    const b = await exportBackup();
    expect(b.backupVersion).toBe(7);
    expect(b.data.wordLists).toHaveLength(1);
    await getDb().wordLists.clear();
    expect((await importBackup(JSON.stringify(b))).ok).toBe(true);
    expect((await getDb().wordLists.toArray())[0]!.name).toBe('Resa');
    const old = JSON.parse(JSON.stringify(b));
    old.backupVersion = 6;
    delete old.data.wordLists;
    const m = migrateBackup(old) as typeof b;
    expect(m.backupVersion).toBe(7);
    expect(m.data.wordLists).toEqual([]);
    expect((await importBackup(JSON.stringify(old))).ok).toBe(true);
  });

  it('db v6 → v7 keeps everything and adds the table', async () => {
    const name = `swechan-v6-${Math.random().toString(36).slice(2)}`;
    const Dexie = (await import('dexie')).default;
    const old = new Dexie(name);
    old.version(6).stores({ meta: 'key', cards: 'id, senseId, due, createdDate', reviewEvents: '++id, senseId, cardId, date, at', moduleProgress: 'moduleId, status, completedDate', dailySessions: 'date', savedWords: 'senseId, savedAt', textReviews: 'date, moduleId', readTexts: 'moduleId', rewards: 'id, kind' });
    await old.open();
    await old.table('savedWords').put({ senseId: 's.arg.1', savedAt: 1, queuedForLearning: false });
    old.close();
    const db = new SwechanDB(name);
    await db.open();
    expect(db.verno).toBe(7);
    expect(await db.savedWords.get('s.arg.1')).toBeTruthy();
    expect(await db.wordLists.count()).toBe(0);
    db.close();
    await Dexie.delete(name);
  });

  it('the routes', () => {
    for (const r of [{ name: 'wordPractice' }, { name: 'lists' }, { name: 'list', id: 'list.abc' }] as const) expect(parseHash(href(r))).toEqual(r);
  });
});

describe('1.17 del 3: ordboken', () => {
  beforeEach(async () => { await setupTestEnv(); stopSelecting(); });
  afterEach(() => { cleanup(); stopSelecting(); });

  it('"Välj ord": tapping rows chooses them, and the choice is saved as a list', async () => {
    const { container } = render(<DictionarySheetProvider><DictionaryScreen /></DictionarySheetProvider>);
    fireEvent.click(screen.getByRole('button', { name: /Välj ord/ }));
    fireEvent.click(screen.getByRole('tab', { name: 'K' }));
    const rows = container.querySelectorAll<HTMLButtonElement>('button.list-item');
    fireEvent.click(rows[0]!);
    fireEvent.click(rows[1]!);
    fireEvent.click(rows[1]!);
    fireEvent.click(rows[2]!);
    expect(screen.getByText('2 ord valda')).toBeTruthy();
    expect(getSelection().ids).toHaveLength(2);
    fireEvent.click(screen.getByRole('button', { name: 'Spara som lista' }));
    fireEvent.change(await screen.findByLabelText('Listans namn'), { target: { value: 'K-ord' } });
    fireEvent.click(screen.getByRole('button', { name: 'Spara i Mina listor' }));
    await waitFor(async () => expect((await getDb().wordLists.toArray()).filter((l) => l.id !== 'list.wanted').map((l) => [l.name, l.senseIds.length])).toEqual([['K-ord', 2]]));
    expect(getSelection().active).toBe(false);
  });

  it('editing a list starts with its words chosen', () => {
    startSelecting(senses(2), 'list.x');
    render(<DictionarySheetProvider><DictionaryScreen /></DictionarySheetProvider>);
    expect(screen.getByText('2 ord valda')).toBeTruthy();
    expect(screen.getByRole('button', { name: 'Spara listan' })).toBeTruthy();
  });

  it('the word card shows the picture of the sense (punkt 11)', async () => {
    const entry = getContent().lexicon.find((e) => e.senses.length === 1 && imageFor(e.senses[0]!.id)?.kind === 'illustration')!;
    const { container } = render(<DictionarySheetProvider><DictionaryScreen entryId={entry.id} /></DictionarySheetProvider>);
    await waitFor(() => expect(container.querySelector('[data-testid="entry-picture"]')).toBeTruthy());
    expect(container.querySelector('[data-testid="entry-picture"] [role="img"]')!.getAttribute('aria-label')).toBe(entry.lemma);
  });
});

describe('1.17 del 3: skärmarna', () => {
  beforeEach(async () => { await setupTestEnv(); });
  afterEach(async () => { cleanup(); await new Promise((r) => setTimeout(r, 200)); });

  it('Mina listor shows the lists, a list shows its words with "ny" or "i repetition"', async () => {
    const ids = senses(2, 400);
    await addWordsToReview([{ senseId: ids[0]!, track: 'active', rating: 'good' }], 'personal', new Date(), '2026-03-02', 'Europe/Stockholm');
    const l = await createWordList('Vecka 1', ids);
    render(<ListsScreen />);
    expect(await screen.findByText('Vecka 1')).toBeTruthy();
    expect(screen.getByRole('button', { name: 'Öva på Vecka 1' })).toBeTruthy();
    cleanup();
    render(<DictionarySheetProvider><ListScreen id={l.id} /></DictionarySheetProvider>);
    const words = await screen.findByRole('list', { name: 'Orden i listan' });
    await waitFor(() => expect([...words.querySelectorAll('.badge')].map((b) => b.textContent)).toEqual(['i repetition', 'ny']));
    fireEvent.click(screen.getByRole('button', { name: new RegExp(`^Ta bort ${getContent().getLex(ids[1]!)!.entry.lemma} ur listan`) }));
    await waitFor(async () => expect((await getDb().wordLists.get(l.id))!.senseIds).toEqual([ids[0]]));
  });

  it('"Öva på valda ord" opens the word introduction of a new word', async () => {
    const [id] = senses(1, 500);
    await startWordPractice([id!]);
    render(<DictionarySheetProvider><WordPracticeScreen /></DictionarySheetProvider>);
    const lemma = getContent().getLex(id!)!.entry.lemma;
    await waitFor(() => expect(document.body.textContent).toContain(lemma));
  });
});
