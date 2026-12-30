/**
 * 1.21 (dokumentet "Enskilda ord i Swechan: analys och 15 förslag", produktägarens beslut 30 december):
 * "Lär dig ordet nu", listan "Ord jag vill kunna", kortet när sista övningen är klar, få ord två gånger,
 * "Först" i listan och Ord som saknas.
 */
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { advanceLearnSession, isLearnSessionDone } from './learning/learnPlan';
import { addMissingWord, getMissingText, markMissingSent, missingLines, missingWordsMessage, restoreMissing, takeArrivedWords } from './learning/missingWords';
import {
  addToWanted, commitLearnedWords, deleteWordList, ensureWantedList, finishPracticeLearning, getWordPractice, learnedSoFar, moveFirstInList, practiseNow,
  saveWordPractice, sortLists, startWordPractice, updateWordList, WANTED_LIST_ID, WANTED_LIST_NAME, type WordPractice,
} from './modules/wordPractice';
import { getDb } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { parseHash, href } from './ui/app/router';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { SearchResults } from './ui/dictionary/SearchResults';
import { stopSelecting } from './ui/dictionary/selection';
import { dueSv, ListScreen } from './ui/screens/MyLists';
import { MissingWordsScreen } from './ui/screens/MissingWords';

const senses = (n: number, from = 0) => getContent().lexicon.slice(from, from + n).map((e) => e.senses[0]!.id);
const step = (wp: WordPractice): WordPractice => ({ ...wp, learn: advanceLearnSession(wp.learn!, wp.learn!.plan[wp.learn!.index]!.kind === 'intro' ? 'seen' : 'first') });

describe('1.21: lär dig ordet nu och Ord jag vill kunna', () => {
  beforeEach(async () => { await setupTestEnv(); stopSelecting(); });

  it('a word learned now is put in the standing list and practised at once', async () => {
    const [a] = senses(1, 500);
    const wp = (await practiseNow([a!]))!;
    expect(wp.phase).toBe('learn');
    expect(wp.wanted).toBe(true);
    expect(wp.learnIds).toEqual([a]);
    expect((await getDb().wordLists.get(WANTED_LIST_ID))!.senseIds).toEqual([a]);
    expect((await getDb().wordLists.get(WANTED_LIST_ID))!.name).toBe(WANTED_LIST_NAME);
    // again: the word is not listed twice
    await addToWanted([a!]);
    expect((await getDb().wordLists.get(WANTED_LIST_ID))!.senseIds).toEqual([a]);
  });

  it('one or two words come twice in the round (förslag 11)', async () => {
    const few = (await startWordPractice(senses(1, 520)))!;
    const exercises = (wp: WordPractice, id: string) => wp.learn!.plan.filter((it) => it.kind === 'exercise' && it.senseId === id).length;
    const many = (await startWordPractice(senses(5, 540)))!;
    expect(exercises(few, few.learnIds[0]!)).toBeGreaterThan(exercises(many, many.learnIds[0]!) - 1);
    const three = (await startWordPractice(senses(3, 560)))!;
    const one = (await startWordPractice(senses(1, 580)))!;
    expect(exercises(one, one.learnIds[0]!)).toBeGreaterThan(exercises(three, three.learnIds[0]!) - 1);
  });

  it('the standing list is first, and cannot be renamed or deleted', async () => {
    await ensureWantedList(new Date(1000));
    const db = getDb();
    await db.wordLists.put({ id: 'list.x', name: 'Ny', senseIds: [], createdAt: 5000, updatedAt: 5000 });
    expect(sortLists(await db.wordLists.toArray()).map((l) => l.id)).toEqual([WANTED_LIST_ID, 'list.x']);
    await updateWordList(WANTED_LIST_ID, { name: 'Annat' });
    await deleteWordList(WANTED_LIST_ID);
    expect((await db.wordLists.get(WANTED_LIST_ID))!.name).toBe(WANTED_LIST_NAME);
  });

  it('"Först" moves a word to the top of its list (förslag 13)', async () => {
    const ids = senses(3, 600);
    await addToWanted(ids);
    await moveFirstInList(WANTED_LIST_ID, ids[2]!);
    expect((await getDb().wordLists.get(WANTED_LIST_ID))!.senseIds).toEqual([ids[2], ids[0], ids[1]]);
  });
});

describe('1.21: orden går in i repetitionen när de är färdigövade (förslag 7)', () => {
  beforeEach(async () => { await setupTestEnv(); stopSelecting(); });

  it('leaving in the middle keeps the words whose every step is done', async () => {
    const ids = senses(3, 700);
    let wp = (await startWordPractice(ids))!;
    expect(learnedSoFar(wp)).toEqual([]);
    // until the first word has no step left
    while (!learnedSoFar(wp).length && !isLearnSessionDone(wp.learn!)) wp = step(wp);
    const done = learnedSoFar(wp);
    expect(done.length).toBeGreaterThan(0);
    await saveWordPractice(wp);
    expect(await commitLearnedWords()).toBe(done.length);
    const cards = await getDb().cards.bulkGet(ids);
    expect(ids.filter((_, i) => !!cards[i]).sort()).toEqual([...done].sort());
    // a second call makes no new cards, and the round can still be finished
    expect(await commitLearnedWords()).toBe(0);
    while (!isLearnSessionDone(wp.learn!)) wp = step(wp);
    await saveWordPractice(wp);
    const next = (await finishPracticeLearning())!;
    expect(next.phase).toBe('review');
    expect(await getDb().cards.bulkGet(ids)).not.toContain(undefined);
    // finishing twice (the last exercise, then the button) changes nothing
    expect((await finishPracticeLearning())!.phase).toBe('review');
    expect(await getDb().cards.count()).toBe(3);
  });

  it('a round that is replaced keeps what was learned in it', async () => {
    const ids = senses(2, 720);
    let wp = (await startWordPractice(ids))!;
    while (!isLearnSessionDone(wp.learn!)) wp = step(wp);
    await saveWordPractice(wp);
    await startWordPractice(senses(1, 740));
    expect(await getDb().cards.bulkGet(ids)).not.toContain(undefined);
    expect((await getWordPractice())!.learnIds).toEqual(senses(1, 740));
  });
});

describe('1.21: Ord som saknas (förslag 5)', () => {
  beforeEach(async () => { await setupTestEnv(); stopSelecting(); });
  afterEach(cleanup);

  it('words are written down once, copied with the finished modules, and found when they arrive', async () => {
    expect(await addMissingWord('  snöröjning ')).toBe(true);
    expect(await addMissingWord('Snöröjning')).toBe(false);
    await addMissingWord('qqqxyz');
    expect(missingLines(await getMissingText())).toEqual(['snöröjning', 'qqqxyz']);
    const text = missingWordsMessage(['snöröjning'], ['m.a', 'm.b'], '1.21');
    expect(text).toContain('- snöröjning');
    expect(text).toContain('Klara moduler (2):\nm.a, m.b');
    expect(text).toContain('tools/production/missingWords/BRIEF.md');
    expect(missingWordsMessage(['x'], [])).toContain('(inga ännu)');

    const lemma = getContent().lexicon[800]!;
    await markMissingSent(['qqqxyz', lemma.lemma.toUpperCase()]);
    expect(await getMissingText()).toBe('');
    const found = await takeArrivedWords(getContent());
    expect(found).toEqual([{ word: lemma.lemma.toUpperCase(), senseId: lemma.senses[0]!.id }]);
    expect(await takeArrivedWords(getContent())).toEqual([]); // told once; the other word still waits
    await restoreMissing(['qqqxyz']);
    expect(await getMissingText()).toBe('qqqxyz');
  });

  it('no hits: the search can be written down as a missing word', async () => {
    render(<DictionarySheetProvider><SearchResults hits={[]} onOpen={() => undefined} query="qqqxyz" /></DictionarySheetProvider>);
    fireEvent.click(screen.getByRole('button', { name: /Skriv upp ”qqqxyz”/ }));
    await waitFor(async () => expect(await getMissingText()).toBe('qqqxyz'));
  });

  it('"Kopiera och radera" copies the list and empties it; "Ångra" writes it back', async () => {
    let copied = '';
    Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: async (t: string) => { copied = t; } } });
    await addMissingWord('qqqxyz');
    await getDb().moduleProgress.put({ moduleId: 'm.test', contentVersion: 1, status: 'completed', startedAt: 1, completedAt: 2, steps: {} as never });
    render(<MissingWordsScreen />);
    fireEvent.click(await screen.findByRole('button', { name: 'Kopiera och radera' }));
    await waitFor(() => expect(copied).toContain('- qqqxyz'));
    expect(copied).toContain('m.test');
    await waitFor(async () => expect(await getMissingText()).toBe(''));
    fireEvent.click(await screen.findByRole('button', { name: 'Ångra' }));
    await waitFor(async () => expect(await getMissingText()).toBe('qqqxyz'));
  });

  it('the route', () => {
    expect(parseHash('#/dictionary/missing')).toEqual({ name: 'dictionary', tab: 'missing' });
    expect(href({ name: 'dictionary', tab: 'missing' })).toBe('#/dictionary/missing');
  });
});

describe('1.21: betydelser och läget i listan (förslag 3, 4 och 15)', () => {
  beforeEach(async () => { await setupTestEnv(); stopSelecting(); });
  afterEach(cleanup);

  it('the plus of a hit shows the meanings of the word and starts the practice of the chosen one', async () => {
    const entry = getContent().lexicon.find((e) => e.senses.length > 1)!;
    render(<DictionarySheetProvider><SearchResults hits={[{ entryId: entry.id, kind: 'lemma', matchedKey: entry.lemma, quality: 0 } as never]} onOpen={() => undefined} /></DictionarySheetProvider>);
    fireEvent.click(await screen.findByRole('button', { name: `Lär dig ${entry.lemma}` }));
    const rows = await screen.findByRole('list', { name: `Betydelser av ${entry.lemma}` });
    const buttons = [...rows.querySelectorAll('button')];
    expect(buttons).toHaveLength(entry.senses.length);
    // the second meaning instead of the first
    fireEvent.click(buttons[0]!);
    fireEvent.click(buttons[1]!);
    fireEvent.click(screen.getByRole('button', { name: 'Lär dig ordet nu' }));
    await waitFor(async () => expect((await getWordPractice())?.learnIds).toEqual([entry.senses[1]!.id]));
    expect((await getDb().wordLists.get(WANTED_LIST_ID))!.senseIds).toEqual([entry.senses[1]!.id]);
  });

  it('a list says when each word comes back', async () => {
    expect(dueSv(1000, 2000)).toBe('kommer igen i dag');
    expect(dueSv(86_400_000, 1)).toBe('kommer igen i morgon');
    expect(dueSv(3 * 86_400_000, 1)).toBe('kommer igen om 3 dagar');
    const ids = senses(2, 900);
    await addToWanted(ids);
    render(<DictionarySheetProvider><ListScreen id={WANTED_LIST_ID} /></DictionarySheetProvider>);
    expect(await screen.findByRole('button', { name: /Lär dig .* först/ })).toBeTruthy();
    expect(screen.queryByText('Byt namn')).toBeNull();
    expect(screen.queryByText('Ta bort listan')).toBeNull();
  });
});
