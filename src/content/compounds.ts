/**
 * 1.5 (P8): the parts of a compound word – "kökssoffa" = kök + soffa. Swedish builds most long nouns by
 * joining words, and seeing the parts makes a new word much easier to remember (and it is a good habit for
 * a learner whose own language builds words from kanji the same way).
 *
 * The split is computed from the dictionary itself, never stored: the last part must be a noun headword
 * (the head decides the word class), the first part a headword of any class, written as it is or with a
 * linking -s or a dropped final -a/-e (skolväska = skola + väska). Both parts have at least three letters.
 * Only two parts: splitting further produced too many false pieces (kon + troll) where the dictionary lacks
 * a word. When more than one split works, the one with the longest head wins, then the one without changes
 * to the first part. Spot-checked on all nouns in 1.5 (see changelog).
 */
import type { LexEntry } from './repository';

export type CompoundPart = { text: string; entryId: string; lemma: string };

type Index = { all: Map<string, LexEntry>; nouns: Map<string, LexEntry> };
let cached: { src: readonly LexEntry[]; idx: Index } | null = null;

function indexOf(lexicon: readonly LexEntry[]): Index {
  if (cached?.src === lexicon) return cached.idx;
  const all = new Map<string, LexEntry>();
  const nouns = new Map<string, LexEntry>();
  for (const e of lexicon) {
    if (/[\s-]/.test(e.lemma)) continue;
    const k = e.lemma.toLowerCase();
    if (CONTENT_POS.has(e.pos) && !all.has(k)) all.set(k, e);
    if (e.pos === 'noun' && !nouns.has(k)) nouns.set(k, e);
  }
  const idx = { all, nouns };
  cached = { src: lexicon, idx };
  return idx;
}

const MIN = 3;
/** Heads that are really derivational endings (bemöt-ande, frihet ≠ fri + het). */
const SUFFIX_LIKE = new Set(['ande', 'ende', 'het', 'else', 'ning', 'ing', 'are', 'ist', 'skap', 'dom', 'lek', 'ism']);
/** First parts that are really prefixes (försvar ≠ för + svar, missbruk). */
const PREFIX_LIKE = new Set(['för', 'förs', 'miss', 'an', 'be', 'ge', 'er', 'bi']);
/** Prepositions, adverbs and the like make prefixes (för-, an-), not compound parts. */
const CONTENT_POS = new Set(['noun', 'verb', 'adjective']);

/** How the written first part maps to a headword: as is, minus a linking s, or with a dropped -a/-e restored. */
function firstPart(text: string, idx: Index): { parts: CompoundPart[]; cost: number } | null {
  if (PREFIX_LIKE.has(text)) return null;
  const tries: { lemma: string; cost: number }[] = [{ lemma: text, cost: 0 }];
  if (text.endsWith('s') && text.length > MIN) tries.push({ lemma: text.slice(0, -1), cost: 1 });
  tries.push({ lemma: `${text}a`, cost: 2 }, { lemma: `${text}e`, cost: 2 });
  for (const t of tries) {
    // A three-letter piece only counts as written (mat, bil); restoring a letter to it guesses too much.
    if (t.cost > 0 && text.length <= MIN) continue;
    // A dropped -a/-e is only restored to a noun (skolväska = skola): the dictionary lacks some common nouns,
    // and "luftmadrass" must not become the verb "lufta".
    const e = t.lemma.length >= MIN ? (t.cost === 2 ? idx.nouns : idx.all).get(t.lemma) : undefined;
    if (e) return { parts: [{ text, entryId: e.id, lemma: e.lemma }], cost: t.cost };
  }
  return null;
}

function splitWith(word: string, idx: Index): CompoundPart[] | null {
  const heads = idx.nouns;
  let best: { parts: CompoundPart[]; head: number; cost: number } | null = null;
  for (let i = MIN; i <= word.length - MIN; i++) {
    const headText = word.slice(i);
    const head = heads.get(headText);
    if (!head || SUFFIX_LIKE.has(headText)) continue;
    const first = firstPart(word.slice(0, i), idx);
    if (!first) continue;
    const cand = { parts: [...first.parts, { text: headText, entryId: head.id, lemma: head.lemma }], head: headText.length, cost: first.cost };
    if (!best || cand.head > best.head || (cand.head === best.head && cand.cost < best.cost)) best = cand;
  }
  return best?.parts ?? null;
}

/** The parts of `entry` if it is a compound noun of headwords in the dictionary; null otherwise. */
export function compoundParts(entry: Pick<LexEntry, 'lemma' | 'pos'>, lexicon: readonly LexEntry[]): CompoundPart[] | null {
  if (entry.pos !== 'noun' || /[\s-]/.test(entry.lemma) || entry.lemma.length < MIN * 2) return null;
  return splitWith(entry.lemma.toLowerCase(), indexOf(lexicon));
}
