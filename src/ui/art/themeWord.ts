/**
 * 1.17 (del 2, punkt 2): a theme picture for the modules that have none (about 1 100 of the tiomoduler from
 * 1.13–1.15). Instead of drawing new pictures, the module borrows the picture of one of its own words, as the
 * word card shows it. The word is chosen the same way every time:
 *   1. a word whose lemma is in the module's title ("Sol och solsken" → sol),
 *   2. otherwise the first word whose picture may be used in picture exercises (`quiz`, not a symbol),
 *   3. otherwise the first word with any drawn picture.
 * Only drawn pictures (motifs) are used, never a photo, so that the stig stays light: an animation's still
 * fallback picture counts. `npm run art:theme` writes a contact sheet of every borrowed picture.
 */
import { getContent } from '../../content/repository';
import { imageFor, type WordImage } from '../../content/images';

export type ThemeWord = { senseId: string; motif: string };

const motifOf = (img: WordImage | undefined): string | undefined =>
  !img ? undefined : img.kind === 'illustration' ? img.motif : img.kind === 'photo' ? undefined : img.fallbackMotif;

/** "s.ta-på-sig.1" → "ta på sig" */
export const lemmaOf = (senseId: string): string => senseId.replace(/^s\./, '').replace(/\.\d+$/, '').replace(/-/g, ' ');

const norm = (t: string) => t.toLocaleLowerCase('sv-SE');

/** The title's words, so that "sol" matches "Sol och solsken" but not "Konsol". */
function titleHas(title: string, lemma: string): boolean {
  const words = norm(title).split(/[^\p{L}]+/u).filter(Boolean);
  const l = norm(lemma);
  if (l.includes(' ')) return norm(title).includes(l);
  return words.some((w) => w === l || (l.length >= 4 && w.startsWith(l)));
}

const cache = new Map<string, ThemeWord | null>();

/** Pure: the borrowed picture for a module with this title and these words. */
export function pickThemeWord(titleSv: string, words: readonly { senseId: string }[]): ThemeWord | null {
  const withArt = words
    .map((w) => ({ senseId: w.senseId, img: imageFor(w.senseId) }))
    .map((w) => ({ ...w, motif: motifOf(w.img) }))
    .filter((w): w is { senseId: string; img: WordImage; motif: string } => !!w.motif);
  const clear = (w: { img: WordImage }) => w.img.quiz && !w.img.symbol;
  const named = (w: { senseId: string }) => titleHas(titleSv, lemmaOf(w.senseId));
  const chosen = withArt.find((w) => clear(w) && named(w)) ?? withArt.find(named) ?? withArt.find(clear) ?? withArt[0];
  return chosen ? { senseId: chosen.senseId, motif: chosen.motif } : null;
}

export function themeWordFor(moduleId: string): ThemeWord | null {
  const hit = cache.get(moduleId);
  if (hit !== undefined) return hit;
  const m = getContent().getModule(moduleId);
  const pick = m ? pickThemeWord(m.titleSv, m.words) : null;
  cache.set(moduleId, pick);
  return pick;
}
