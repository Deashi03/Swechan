import { getContent, type LexRef } from '../content/repository';
import { hashString } from '../lib/random';
import { wordOfTheDayConfig } from '../config/appConfig';

/**
 * "Dagens svenska ord": a deterministic pick per study date (same word all
 * day, on every device). Prefers headwords with a cultural/usage note or a
 * concrete everyday word; any dictionary sense can appear.
 */
export function wordOfTheDay(date: string): LexRef | undefined {
  const repo = getContent();
  // Kvalitetsplanen A4b: picked from the lexicon (always loaded); the sheet loads the full entry.
  // 1.16: the list of senses is built once per repository (it was rebuilt on every render of the home screen).
  // 1.20: some days have a fixed word (julafton: god jul), see wordOfTheDayConfig.
  const fixedId = wordOfTheDayConfig.fixed[date.slice(5, 10)];
  const fixed = fixedId ? repo.getLex(fixedId) : undefined;
  if (fixed) return fixed;
  const senses = repo.allLexRefs();
  if (!senses.length) return undefined;
  return senses[hashString(`wotd:${date}`) % senses.length];
}
