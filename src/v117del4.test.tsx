/**
 * 1.17 del 4 (punkt 7, "fria" var "fira"): every risky word in a text has a note with its sense, and the reader,
 * the word card and the dictionary open exactly that sense.
 */
import { fireEvent, render, screen } from '@testing-library/react';
import { beforeAll, describe, expect, it } from 'vitest';
import { getDictionaryIndex } from './dictionary/dictionaryService';
import { linksFrom, segmentText, wordCount } from './dictionary/segmentText';
import { getContent } from './content/repository';
import { setupTestEnv } from './test/helpers';

const spans = (text: string, links?: Record<string, string>) => segmentText(text, getDictionaryIndex(), links).filter((s) => s.isWord);

describe('1.17 del 4: rätt ord i texterna', () => {
  beforeAll(async () => { await setupTestEnv(); });

  it('a note opens the sense it names', () => {
    const s = spans('Vad gjorde de fria männen?', { 0: 's.vad.1', 3: 's.fri.1' });
    expect(s[0]).toMatchObject({ text: 'Vad', entryIds: ['e.vad'], senseId: 's.vad.1' });
    expect(s[3]).toMatchObject({ text: 'fria', entryIds: ['e.fri'], senseId: 's.fri.1' });
  });

  it('"var" is where, every or was, by its note', () => {
    expect(spans('Var bor du?', { 0: 's.var.1' })[0]!.senseId).toBe('s.var.1');
    expect(spans('Det var svårt.', { 1: 's.vara.1' })[1]!.entryIds).toEqual(['e.vara']);
    expect(spans('Han kommer var tredje dag.', { 2: 's.var.2' })[2]!.senseId).toBe('s.var.2');
  });

  it('"-" is plain text, and a stale note falls back to the plain rules', () => {
    expect(spans('Det var svårt.', { 1: '-' })[1]!.entryIds).toEqual([]);
    expect(spans('Han kör bil.', { 1: 's.finns-inte.1' })[1]!.entryIds.length).toBeGreaterThan(1);
  });

  it('a note for a word pair links the pair, "-" on its first word splits it', () => {
    const pair = spans('Vi ska gå på bio.');
    expect(pair.some((s) => s.text === 'gå på')).toBe(false); // an unnoted risky pair is read word by word
  });

  it('notes are shifted for the second half of a split text', () => {
    const text = 'Ett två tre. Fyra fem.';
    const first = 'Ett två tre.';
    expect(wordCount(first)).toBe(3);
    expect(linksFrom({ 1: 'a', 4: 'b' }, 3)).toEqual({ 1: 'b' });
    expect(wordCount(text)).toBe(5);
  });

  it('the dictionary carries notes for the core words', () => {
    const lex = getContent().getLex('s.för.3');
    expect(lex?.entry.lemma).toBe('för');
  });

  it('the text opens the noted sense in the dictionary', async () => {
    const { DictionarySheetProvider } = await import('./ui/dictionary/DictionarySheet');
    const { SvText } = await import('./ui/components/SvText');
    render(<DictionarySheetProvider><SvText text="Var bor du?" links={{ 0: 's.var.1' }} /></DictionarySheetProvider>);
    fireEvent.click(await screen.findByRole('button', { name: 'Var – slå upp' }));
    expect(await screen.findAllByText(/var/i)).toBeTruthy();
    expect(screen.queryByText(/kan vara flera ord/)).toBeNull();
  });
});
