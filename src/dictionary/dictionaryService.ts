import { getContent, letterOf } from '../content/repository';
import { DictionaryIndex, normalizeQuery, type DictionaryHit } from './searchIndex';

let index: DictionaryIndex | null = null;
const shared = () => (index ??= new DictionaryIndex(getContent(), { lazy: true }));

/** The shared search index, complete (finished at once if the idle build has not got there yet). */
export function getDictionaryIndex(): DictionaryIndex {
  const i = shared();
  if (!i.ready) i.buildSome(Infinity);
  return i;
}

type IdleWindow = Window & { requestIdleCallback?: (cb: (d: { timeRemaining(): number }) => void, o?: { timeout: number }) => number };

let warming = false;
const waiting: (() => void)[] = [];

/** The index if it is complete, otherwise null (and the idle build is started). */
export function readyDictionaryIndex(): DictionaryIndex | null {
  if (index?.ready) return index;
  warmDictionaryIndex();
  return null;
}

/** Call `cb` once the index is complete (at once if it already is). */
export function onDictionaryIndexReady(cb: () => void): void {
  if (index?.ready) cb(); else { waiting.push(cb); warmDictionaryIndex(); }
}

/**
 * 1.2: build the index in small portions while the browser is idle (after start, and when the dictionary
 * opens), so that searching never has to wait for it.
 */
export function warmDictionaryIndex(): void {
  if (warming || index?.ready) return;
  warming = true;
  const w = window as IdleWindow;
  const step = (d?: { timeRemaining(): number }) => {
    const i = shared();
    // About 150 headwords take a few ms on a fast phone; stop early when the idle period runs out.
    do { if (i.buildSome(150)) { warming = false; waiting.splice(0).forEach((f) => f()); return; } } while (d && d.timeRemaining() > 12);
    if (w.requestIdleCallback) w.requestIdleCallback(step, { timeout: 1000 }); else setTimeout(step, 50);
  };
  if (w.requestIdleCallback) w.requestIdleCallback(step, { timeout: 1000 }); else setTimeout(step, 50);
}

/**
 * 1.2: search without waiting. With a complete index this is the normal search. Before it is complete,
 * headwords that start with the query are found at once in the alphabetical list (Swedish only), and
 * the caller re-renders with the full result when `onDictionaryIndexReady` fires.
 */
export function quickSearch(q: string, limit: number): DictionaryHit[] {
  const ready = readyDictionaryIndex();
  if (ready) return ready.search(q, limit);
  const nq = normalizeQuery(q);
  if (!nq) return [];
  const repo = getContent();
  const out: DictionaryHit[] = [];
  for (const e of repo.byLetter().get(letterOf(nq)) ?? []) {
    const l = e.lemma.toLowerCase();
    if (l.startsWith(nq)) out.push({ entryId: e.id, kind: 'lemma', matchedKey: l, quality: l === nq ? 0 : 1 });
    if (out.length >= limit) break;
  }
  return out.sort((a, b) => a.quality - b.quality);
}
