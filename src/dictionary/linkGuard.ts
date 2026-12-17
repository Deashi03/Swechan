/**
 * 1.17 (punkt 7): forms that are plain text, and word pairs that are read word by word, unless the text has a
 * note with the right sense (`senseLinks`, see segmentText.ts). The lists are data/core/linkGuard.json.
 */
import guard from '../content/data/core/linkGuard.json';

const NO_LINK: ReadonlySet<string> = new Set([...guard.auto, ...guard.manual]);
const NO_PAIR: ReadonlySet<string> = new Set(guard.pairs);

export function isNoLink(surface: string): boolean {
  return NO_LINK.has(surface.toLowerCase());
}

/** A word pair (or triple) whose expression is often not what the words mean: "är för stor" is not *vara för*. */
export function isNoPair(entryIds: readonly string[]): boolean {
  return entryIds.some((id) => NO_PAIR.has(id));
}
