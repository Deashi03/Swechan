/** 1.17 (punkt 7, steg 1): forms that are plain text instead of links. See content/tools/linkGuard.ts. */
import guard from '../content/data/core/linkGuard.json';

const NO_LINK: ReadonlySet<string> = new Set([...guard.auto, ...guard.manual]);

export function isNoLink(surface: string): boolean {
  return NO_LINK.has(surface.toLowerCase());
}
