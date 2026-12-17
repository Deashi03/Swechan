/**
 * 1.17 del 4 (punkt 7): the notes (`senseLinks`) that say which sense a word in a text has, where the link would
 * otherwise be a guess. Used by `npm run links:annotate` (propose notes), `npm run links:check` (CI: no risky word
 * without a note) and the tests.
 *
 * A word is *risky* when the reader would have to guess:
 *  - its form belongs to more than one headword (för: preposition, conjunction, the verb föra, the bow of a ship),
 *  - it is a core word spelled like another headword (data/core/linkGuard.json `auto` and `manual`),
 *  - it starts a word pair whose expression is often not what the words mean (`pairs`: är för stor ≠ vara för),
 *  - it is a name spelled like a headword (Per → per, Lena → len).
 * Every text that the app shows with links is covered: the module texts (paragraphs, questions and their
 * explanations) and the dictionary's definitions, explanations, usage notes and examples.
 */
import type { ContentRepository } from '../repository';
import type { DictionaryIndex } from '../../dictionary/searchIndex';
import { tokenize } from '../morphology';
import { NO_LINK, type SenseLinks } from '../../dictionary/segmentText';
import { isNoLink, isNoPair } from '../../dictionary/linkGuard';
import type { Module, WordSense } from '../schema';

/** Where a text lives: a module text (`p0`, `q1.prompt`, `q1.expl`) or a sense text (`def`, `expl`, `use`, `ex0`). */
export type TextRef = {
  kind: 'module' | 'dict';
  /** Module id, or the sense id for a dictionary text. */
  owner: string;
  /** Dictionary file (dict) or module file name without extension (module). */
  file: string;
  key: string;
  text: string;
  links?: SenseLinks;
};

export function moduleTexts(m: Module): { key: string; text: string }[] {
  const out = m.reading.paragraphs.map((text, i) => ({ key: `p${i}`, text }));
  for (const q of m.reading.questions) {
    out.push({ key: `${q.id}.prompt`, text: q.kind === 'choice' ? q.promptSv : q.statementSv });
    out.push({ key: `${q.id}.expl`, text: q.explanationSv });
  }
  return out;
}

export function senseTexts(s: Pick<WordSense, 'defSv' | 'explanation' | 'usageNote' | 'examples'>): { key: string; text: string }[] {
  const out = [{ key: 'def', text: s.defSv }];
  if (s.explanation) out.push({ key: 'expl', text: s.explanation.sv });
  if (s.usageNote) out.push({ key: 'use', text: s.usageNote.sv });
  s.examples.forEach((x, i) => out.push({ key: `ex${i}`, text: x.sv }));
  return out;
}

type Tok = { text: string; lower: string; sentenceStart: boolean; comma: boolean };

export type Option = { n: number; entryId: string };
/** One risky word: its place, the candidate spans and why it is risky. */
export type Risk = { w: number; options: Option[]; reason: 'many' | 'guard' | 'pair' | 'name'; words: Tok[] };

export function words(text: string): Tok[] {
  const toks = tokenize(text);
  const out: Tok[] = [];
  let start = true;
  let comma = false;
  for (const t of toks) {
    if (!t.isWord) { if (/[.!?:–—"”»(]/.test(t.text)) start = true; if (/[,;]/.test(t.text)) comma = true; continue; }
    out.push({ text: t.text, lower: t.text.toLowerCase(), sentenceStart: start, comma });
    start = false;
    comma = false;
  }
  return out;
}

export type Names = ReadonlySet<string>;

/** The candidate spans that start at word w (longest first). */
export function optionsAt(ws: Tok[], w: number, index: DictionaryIndex, maxWords = 3): Option[] {
  const out: Option[] = [];
  for (let n = Math.min(maxWords, ws.length - w); n >= 1; n--) {
    const surface = ws.slice(w, w + n).map((t) => t.text).join(' ');
    for (const id of index.lookupForm(surface)) out.push({ n, entryId: id });
  }
  return out;
}

/**
 * The risk at word w as the reader would see it without a note, or null. `n` is how many words the reader's span
 * covers when there is no note (so the caller can continue after it).
 */
export function riskAt(ws: Tok[], w: number, index: DictionaryIndex, names: Names): { risk: Risk | null; n: number } {
  const t = ws[w]!;
  const options = optionsAt(ws, w, index);
  if (!options.length) return { risk: null, n: 1 };
  const longest = options[0]!.n;
  if (/^[A-ZÅÄÖ]/.test(t.text) && !options.some((o) => index.lemmaOf(o.entryId) === t.text) && (names.has(t.text) || (t.text.endsWith('s') && names.has(t.text.slice(0, -1)))) && longest === 1) {
    return { risk: { w, options, reason: 'name', words: ws }, n: 1 };
  }
  let pair = false;
  for (let n = longest; n >= 2; n--) {
    const ids = options.filter((o) => o.n === n).map((o) => o.entryId);
    if (!ids.length) continue;
    if (isNoPair(ids)) { pair = true; continue; }
    // The reader shows the expression (a safe pair), or must guess between several.
    return { risk: ids.length > 1 ? { w, options, reason: 'many', words: ws } : null, n };
  }
  if (pair) return { risk: { w, options, reason: 'pair', words: ws }, n: 1 };
  if (isNoLink(t.text)) return { risk: { w, options, reason: 'guard', words: ws }, n: 1 };
  if (options.length > 1) return { risk: { w, options, reason: 'many', words: ws }, n: 1 };
  return { risk: null, n: 1 };
}

/** How many words a note covers (the span the reader will show for it). */
export function noteSpan(ws: Tok[], w: number, note: string, index: DictionaryIndex): number {
  if (note === NO_LINK) return 1;
  const entryId = index.entryOfSense(note);
  if (!entryId) return 0;
  for (const o of optionsAt(ws, w, index)) if (o.entryId === entryId) return o.n;
  return 0;
}

export type Problem = { w: number; word: string; problem: 'missing' | 'stale' | 'unused' };

/**
 * Walks a text as the reader does and lists the risky words without a note, notes that no longer fit (the text or
 * the dictionary changed), and notes on words that the reader never starts a span with.
 */
export function checkText(text: string, links: SenseLinks | undefined, index: DictionaryIndex, names: Names): Problem[] {
  const ws = words(text);
  const out: Problem[] = [];
  const used = new Set<string>();
  let w = 0;
  while (w < ws.length) {
    const note = links?.[String(w)];
    if (note) {
      used.add(String(w));
      const n = noteSpan(ws, w, note, index);
      if (!n) { out.push({ w, word: ws[w]!.text, problem: 'stale' }); w++; continue; }
      w += n;
      continue;
    }
    const { risk, n } = riskAt(ws, w, index, names);
    if (risk) out.push({ w, word: ws[w]!.text, problem: 'missing' });
    w += n;
  }
  for (const k of Object.keys(links ?? {})) if (!used.has(k)) out.push({ w: Number(k), word: ws[Number(k)]?.text ?? '?', problem: 'unused' });
  return out;
}

/** Every text with links in the content, with its notes. */
export function allLinkTexts(repo: ContentRepository, modules: Module[], dictionaries: { file: string; entries: { id: string; senses: WordSense[] }[] }[]): TextRef[] {
  const out: TextRef[] = [];
  for (const m of modules) {
    const notes = m.reading.senseLinks ?? {};
    for (const t of moduleTexts(m)) out.push({ kind: 'module', owner: m.id, file: m.id, key: t.key, text: t.text, links: notes[t.key] });
  }
  for (const d of dictionaries) for (const e of d.entries) for (const s of e.senses) {
    for (const t of senseTexts(s)) out.push({ kind: 'dict', owner: s.id, file: d.file, key: t.key, text: t.text, links: s.senseLinks?.[t.key] });
  }
  void repo;
  return out;
}
