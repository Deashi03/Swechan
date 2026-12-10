/**
 * Eget uttal (1.0, efter japanska appen 0.14): telefonens svenska röst läser ibland ett ord fel.
 * Användaren kan då skriva hur ordet ska låta ("Fel uttal?"), och den texten används överallt där
 * ordet läses upp – ensamt, i lästexten och mitt i exempelmeningar.
 *
 * Rättningarna är användardata: de sparas i meta-tabellen under nyckeln `pronunciations`
 * (skriven form med små bokstäver → text som ska läsas), följer med i säkerhetskopian och
 * behålls när utvecklingsläget nollställer progressionen.
 */
import { useSyncExternalStore } from 'react';
import { getMeta, setMeta } from '../storage/db';

export type SayMap = Record<string, string>;
type Compiled = { re: RegExp; say: Map<string, string> } | null;

let map: SayMap = {};
let compiled: Compiled = null;
let loaded: Promise<void> | null = null;
const listeners = new Set<() => void>();

const escape = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

const norm = (s: string) => s.trim().toLowerCase().replace(/\s+/g, ' ');

/** Whole words only, case-insensitive, longest written form first (so "glass" never changes
 * "glasstrut"). One pass over the text, so a replacement is never replaced again. */
export function compile(m: SayMap): Compiled {
  const entries = Object.entries(m)
    .filter(([from, to]) => from.trim() && to.trim() && norm(from) !== norm(to))
    .sort((a, b) => b[0].trim().length - a[0].trim().length);
  if (!entries.length) return null;
  const alt = entries.map(([from]) => escape(from.trim()).replace(/\s+/g, '\\s+')).join('|');
  return { re: new RegExp(`(?<![\\p{L}\\p{N}])(?:${alt})(?![\\p{L}\\p{N}])`, 'giu'), say: new Map(entries.map(([from, to]) => [norm(from), to.trim()])) };
}

/** Replace the corrected words in `text` with how they should sound. */
export function applyPronunciations(text: string, list: Compiled = compiled): string {
  if (!list) return text;
  return text.replace(list.re, (w) => list.say.get(norm(w)) ?? w);
}

function publish(next: SayMap) {
  map = next;
  compiled = compile(next);
  listeners.forEach((l) => l());
}

/** Read the corrections once (startup). Safe to call many times. */
export function loadPronunciations(): Promise<void> {
  loaded ??= getMeta<SayMap>('pronunciations').then((m) => publish(m ?? {})).catch(() => undefined);
  return loaded;
}

/** Tests and imports: forget the cached copy so the next load reads the database again. */
export function reloadPronunciations(): Promise<void> {
  loaded = null;
  return loadPronunciations();
}

export const pronunciationKey = (word: string) => word.trim().toLowerCase();

/** Save (or with an empty `say`, remove) the correction for `word`. */
export async function setPronunciation(word: string, say: string | null): Promise<void> {
  await loadPronunciations();
  const next = { ...map };
  const key = pronunciationKey(word);
  if (say && say.trim() && say.trim().toLowerCase() !== key) next[key] = say.trim();
  else delete next[key];
  await setMeta('pronunciations', next);
  publish(next);
}

export const getPronunciation = (word: string): string | undefined => map[pronunciationKey(word)];

export function usePronunciation(word: string): string | undefined {
  return useSyncExternalStore((l) => { listeners.add(l); return () => listeners.delete(l); }, () => map[pronunciationKey(word)]);
}

/** All corrections (the settings screen lists them). */
export function usePronunciationMap(): SayMap {
  return useSyncExternalStore((l) => { listeners.add(l); return () => listeners.delete(l); }, () => map);
}
