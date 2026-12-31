/**
 * 1.21 (förslag 5, produktägaren 30 december: "som i japanskan-appen"): words the learner looked for and did not
 * find in the dictionary. They are written down here, copied with "Kopiera och radera" and pasted in the Claude
 * project, where they are added to the dictionary in a later release (tools/production/missingWords/BRIEF.md).
 * The copied words are remembered, so that the app can tell when one of them has come to the dictionary.
 * Stored in meta (follows the backup).
 */
import { APP_VERSION } from '../config/appConfig';
import type { ContentRepository } from '../content/repository';
import { getDb, getMeta, setMeta } from '../storage/db';

export const MISSING_MAX = 2000;
type Sent = { words: string[] };

export const missingLines = (text: string): string[] => [...new Set(text.split('\n').map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean))];
export const missingCount = (text: string): number => missingLines(text).length;

export async function getMissingText(): Promise<string> {
  return (await getMeta<string>('missingWords')) ?? '';
}
export async function setMissingText(text: string): Promise<void> {
  await setMeta('missingWords', text.slice(0, MISSING_MAX));
}

/** Puts a word last in the list. False if it already stands there. */
export async function addMissingWord(word: string): Promise<boolean> {
  const w = word.replace(/\s+/g, ' ').trim();
  if (!w) return false;
  const lines = missingLines(await getMissingText());
  if (lines.some((l) => l.toLowerCase() === w.toLowerCase())) return false;
  await setMissingText([...lines, w].join('\n'));
  return true;
}

/** The modules the learner has finished, in the order they were finished. */
export async function completedModuleIds(): Promise<string[]> {
  const rows = await getDb().moduleProgress.toArray();
  return rows.filter((p) => p.status === 'completed').sort((a, b) => (a.completedAt ?? 0) - (b.completedAt ?? 0)).map((p) => p.moduleId);
}

/** The text that is copied: what to do, the words, and the modules whose words the learner already knows. Pure. */
export function missingWordsMessage(words: string[], moduleIds: string[], version: string = APP_VERSION): string {
  return [
    'Swechan: ord som saknas i ordboken',
    '',
    'Lägg in orden nedan i Swechans ordbok enligt tools/production/missingWords/BRIEF.md i Swechan-repot:',
    'en ordpost per ord med japanska, förklaring, exempel och bild, tio övningsmeningar per ord till repetitionen,',
    'och textövningar som använder de nya orden tillsammans med ord ur modulerna som redan är klara.',
    'Slå sedan ihop och publicera.',
    '',
    `Ord (${words.length}):`,
    ...words.map((w) => `- ${w}`),
    '',
    `Klara moduler (${moduleIds.length}):`,
    moduleIds.length ? moduleIds.join(', ') : '(inga ännu)',
    '',
    `Appversion: ${version}`,
    '',
  ].join('\n');
}

/** After "Kopiera och radera": the list is emptied and its words are remembered as sent. */
export async function markMissingSent(words: string[]): Promise<void> {
  const old = (await getMeta<Sent>('missingSent'))?.words ?? [];
  await setMeta('missingSent', { words: [...new Set([...old, ...words])].slice(-200) } satisfies Sent);
  await setMissingText('');
}

/** "Ångra": the words are written back and no longer count as sent. */
export async function restoreMissing(words: string[]): Promise<void> {
  const old = (await getMeta<Sent>('missingSent'))?.words ?? [];
  await setMeta('missingSent', { words: old.filter((w) => !words.includes(w)) } satisfies Sent);
  await setMissingText(words.join('\n'));
}

/**
 * The sent words that are headwords of the dictionary now. They are taken out of the sent words and returned
 * with the first sense of each, so that the caller can put them in "Ord jag vill kunna".
 */
export async function takeArrivedWords(repo: ContentRepository): Promise<{ word: string; senseId: string }[]> {
  const sent = (await getMeta<Sent>('missingSent'))?.words ?? [];
  if (!sent.length || !repo.lexiconReady) return [];
  const want = new Map(sent.map((w) => [w.toLowerCase(), w]));
  const found: { word: string; senseId: string }[] = [];
  for (const e of repo.lexicon) {
    const w = want.get(e.lemma.toLowerCase());
    if (w && e.senses[0]) { found.push({ word: w, senseId: e.senses[0].id }); want.delete(e.lemma.toLowerCase()); }
  }
  if (found.length) await setMeta('missingSent', { words: [...want.values()] } satisfies Sent);
  return found;
}
