/**
 * Segments a Swedish text into spans linked to dictionary entries.
 * Greedy longest match (up to 3 words) so particle verbs like "plocka undan"
 * are recognised as one unit. Used by the interactive reader.
 *
 * 1.17 del 4 (punkt 7): a text can carry `senseLinks`, one note per word whose link would otherwise be a guess
 * (the form belongs to several headwords, is a core word spelled like another headword, or is a word pair that is
 * often not the expression). A note is keyed by the word's number in the text (0 = first word) and holds the sense
 * the word has in that sentence, or "-" for "no link" (a name, or a core word without an entry). A noted span opens
 * exactly that sense. Without a note, a risky form is plain text and a risky word pair is read word by word.
 */
import { tokenize } from '../content/morphology';
import type { DictionaryIndex } from './searchIndex';
import { isNoLink, isNoPair } from './linkGuard';

export type TextSpan = { text: string; entryIds: string[]; isWord: boolean; senseId?: string };
/** Word number in the text → sense id, or "-" (no link). */
export type SenseLinks = Readonly<Record<string, string>>;
export const NO_LINK = '-';

type Tok = ReturnType<typeof tokenize>[number];

/** The word tokens from token `i`: up to `n` words separated only by single spaces. */
function wordRun(tokens: Tok[], i: number, n: number): number[] {
  const out: number[] = [i];
  let j = i + 1;
  while (out.length < n && j + 1 < tokens.length && tokens[j]!.text === ' ' && tokens[j + 1]!.isWord) {
    out.push(j + 1);
    j += 2;
  }
  return out;
}

export function segmentText(text: string, index: DictionaryIndex, links?: SenseLinks, maxWords = 3): TextSpan[] {
  const tokens = tokenize(text);
  const out: TextSpan[] = [];
  let i = 0;
  let w = 0; // number of the current word in the text
  const span = (run: number[], entryIds: string[], senseId?: string): TextSpan => ({
    text: text.slice(tokens[run[0]!]!.start, tokens[run[run.length - 1]!]!.end), entryIds, isWord: true, ...(senseId ? { senseId } : {}),
  });
  const advance = (run: number[]) => { i = run[run.length - 1]! + 1; w += run.length; };
  while (i < tokens.length) {
    const t = tokens[i]!;
    if (!t.isWord) { out.push({ text: t.text, entryIds: [], isWord: false }); i++; continue; }
    const note = links?.[String(w)];
    if (note === NO_LINK) { out.push({ text: t.text, entryIds: [], isWord: true }); i++; w++; continue; }
    if (note) {
      const entryId = index.entryOfSense(note);
      let done = false;
      for (let n = maxWords; n >= 1 && entryId && !done; n--) {
        const run = wordRun(tokens, i, n);
        if (run.length !== n) continue;
        if (index.lookupForm(run.map((k) => tokens[k]!.text).join(' ')).includes(entryId)) {
          out.push(span(run, [entryId], note));
          advance(run);
          done = true;
        }
      }
      if (done) continue;
      // A stale note (the text or the dictionary changed): the plain rules below. `npm run links:check` reports it.
    }
    let matched = false;
    for (let n = maxWords; n >= 2 && !matched; n--) {
      const run = wordRun(tokens, i, n);
      if (run.length !== n) continue;
      const surface = run.map((k) => tokens[k]!.text).join(' ');
      const ids = index.lookupForm(surface);
      if (ids.length && !isNoPair(ids)) {
        out.push(span(run, ids));
        advance(run);
        matched = true;
      }
    }
    if (matched) continue;
    // 1.17 (punkt 7): a core word spelled like another headword has no link until its sense is noted.
    out.push({ text: t.text, entryIds: isNoLink(t.text) ? [] : index.lookupForm(t.text), isWord: true });
    i++;
    w++;
  }
  return out;
}

/** The notes of a part of a text that starts `offset` words in (a sentence pair on the word card). */
export function linksFrom(links: SenseLinks | undefined, offset: number): SenseLinks | undefined {
  if (!links || !offset) return links;
  const out: Record<string, string> = {};
  for (const [k, v] of Object.entries(links)) { const n = Number(k) - offset; if (n >= 0) out[String(n)] = v; }
  return out;
}

/** Number of words in a text (as `segmentText` counts them). */
export function wordCount(text: string): number {
  return tokenize(text).filter((t) => t.isWord).length;
}
