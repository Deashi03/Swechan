/**
 * 1.18.8: produktägarens val ur planen "ordboken, startsidan och Uraras meny" – the dictionary's tools,
 * Urara's page and their addresses.
 */
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { onDictionaryIndexReady } from './dictionary/dictionaryService';
import { setupTestEnv } from './test/helpers';
import { href, parseHash } from './ui/app/router';
import { paneOf } from './ui/app/tabActive';
import { tabIndexOf } from './ui/app/tabSlide';
import { DictToolScreen, hitEntries, nounLine, resetDictTools } from './ui/screens/DictTools';

describe('1.18.8: addresses', () => {
  it('the tools and Urara\'s page have addresses of their own, and are not warm tabs', () => {
    for (const tool of ['inflect', 'compare', 'gender', 'phrases'] as const) {
      const r = { name: 'dictionary' as const, tool };
      expect(href(r)).toBe(`#/dictionary/tool/${tool}`);
      expect(parseHash(href(r))).toEqual(r);
      expect(paneOf(r)).toBeNull();
      expect(tabIndexOf(r)).toBe(3);
    }
    expect(parseHash('#/dictionary/tool/nope')).toEqual({ name: 'dictionary' });
    expect(parseHash('#/urara')).toEqual({ name: 'urara' });
    expect(tabIndexOf({ name: 'urara' })).toBe(0);
  });
});

describe('1.18.8: the dictionary\'s tools', () => {
  // The tools search forms and Japanese, which the full index finds (the quick search before it finds only headwords).
  beforeEach(async () => { await setupTestEnv(); await new Promise<void>((r) => onDictionaryIndexReady(r)); }, 30_000);
  afterEach(cleanup);

  it('nounLine says all four forms with the gender', () => {
    expect(nounLine({ kind: 'noun', gender: 'ett', indefSg: 'hus', defSg: 'huset', indefPl: 'hus', defPl: 'husen' })).toBe('ett hus – huset – hus – husen');
    expect(nounLine({ kind: 'noun', gender: 'en', indefSg: 'mjölk', defSg: 'mjölken', indefPl: null, defPl: null })).toBe('en mjölk – mjölken');
  });

  it('hitEntries keeps each entry once and only those that pass', () => {
    const e = getContent().lexicon.find((x) => x.inflection?.kind === 'noun')!;
    const hits = [{ entryId: e.id, kind: 'lemma', matchedKey: e.lemma, quality: 0 }, { entryId: e.id, kind: 'form', matchedKey: e.lemma, quality: 1 }] as Parameters<typeof hitEntries>[0];
    expect(hitEntries(hits).length).toBe(1);
    expect(hitEntries(hits, (x) => x.pos === 'verb').length).toBe(0);
  });

  it('en eller ett shows the gender of a noun large', async () => {
    const e = getContent().lexicon.find((x) => x.inflection?.kind === 'noun' && x.lemma === 'kök') ?? getContent().lexicon.find((x) => x.inflection?.kind === 'noun')!;
    render(<DictToolScreen tool="gender" />);
    fireEvent.change(screen.getByLabelText('Substantiv'), { target: { value: e.lemma } });
    const inf = e.inflection as { gender: string };
    await waitFor(() => expect(screen.getByRole('list', { name: 'Genus' }).querySelector('.gender-word')?.textContent).toBe(inf.gender));
  });

  it('Böjning finds the base word from a form and shows its table', async () => {
    const v = getContent().lexicon.find((x) => x.inflection?.kind === 'verb' && x.inflection.past !== x.lemma && x.inflection.past.length > 3)!;
    render(<DictToolScreen tool="inflect" />);
    fireEvent.change(screen.getByLabelText('Form att slå upp'), { target: { value: (v.inflection as { past: string }).past } });
    expect(await screen.findByRole('region', { name: /^Böjning av / })).toBeTruthy();
  });

  it('Fraser lists only phrases', () => {
    const { container } = render(<DictToolScreen tool="phrases" />);
    const phrases = getContent().lexicon.filter((x) => x.pos === 'phrase').length;
    expect(screen.getByText(`${phrases.toLocaleString('sv-SE')} fraser`)).toBeTruthy();
    expect(container.querySelectorAll('.list-item').length).toBe(Math.min(60, phrases));
  });
});

describe('1.18.9: feedback after 1.18.8', () => {
  beforeEach(async () => { await setupTestEnv(); resetDictTools(); await new Promise<void>((r) => onDictionaryIndexReady(r)); }, 30_000);
  afterEach(cleanup);

  it('Jämför ord keeps both words when you come back from a word card', async () => {
    const [x, y] = getContent().lexicon.filter((e) => e.pos === 'adjective').slice(0, 2);
    const first = render(<DictToolScreen tool="compare" />);
    fireEvent.change(screen.getByLabelText('Första ordet'), { target: { value: x!.lemma } });
    fireEvent.click((await screen.findAllByRole('button', { name: new RegExp(`^${x!.lemma}`) }))[0]!);
    fireEvent.change(screen.getByLabelText('Andra ordet'), { target: { value: y!.lemma } });
    fireEvent.click((await screen.findAllByRole('button', { name: new RegExp(`^${y!.lemma}`) }))[0]!);
    first.unmount();
    render(<DictToolScreen tool="compare" />);
    expect(screen.queryByLabelText('Första ordet')).toBeNull();
    expect(screen.getAllByRole('button', { name: 'Byt' }).length).toBe(2);
  });

  it('a touch on the tab bar that moves is a swipe, not a tap', async () => {
    const { TabBar } = await import('./ui/components/TabBar');
    // jsdom has no PointerEvent: one with pointerType and the mouse's coordinates.
    if (!('PointerEvent' in window)) {
      class PE extends MouseEvent { pointerType: string; constructor(t: string, init: PointerEventInit = {}) { super(t, init); this.pointerType = init.pointerType ?? 'mouse'; } }
      (window as unknown as { PointerEvent: typeof PE }).PointerEvent = PE;
    }
    window.location.hash = '#/explore';
    render(<TabBar current={{ name: 'explore' }} />);
    const rep = screen.getByRole('link', { name: 'Repetition' });
    fireEvent.pointerDown(rep, { pointerType: 'touch', button: 0, clientX: 200, clientY: 800 });
    fireEvent.pointerMove(rep, { pointerType: 'touch', clientX: 120, clientY: 790 });
    fireEvent.pointerUp(rep, { pointerType: 'touch' });
    await new Promise((r) => setTimeout(r, 50));
    expect(window.location.hash).toBe('#/explore');
    fireEvent.pointerDown(rep, { pointerType: 'touch', button: 0, clientX: 200, clientY: 800 });
    fireEvent.pointerUp(rep, { pointerType: 'touch' });
    await new Promise((r) => setTimeout(r, 400));
    expect(window.location.hash).toBe('#/review');
  });
});

describe('1.18.11: en or ett in front of a written answer', () => {
  it('is never an error, and a typo after it is still a near miss', async () => {
    const { checkTypedAnswer } = await import('./learning/answerCheck');
    const p = ['att', 'en', 'ett'];
    expect(checkTypedAnswer('en dammsugare', ['dammsugare'], [], p).correct).toBe(true);
    expect(checkTypedAnswer('ett hus', ['hus'], [], p).correct).toBe(true);
    expect(checkTypedAnswer('en damsugare', ['dammsugare'], [], p)).toMatchObject({ correct: false, nearMiss: 'typo' });
  });
});
