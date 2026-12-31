/**
 * 1.21.3: the words the learner asked for ("Ord som saknas", tools/production/missingWords/BRIEF.md) belong to no
 * module, so the module rules do not reach them. This check gives them the same standard: a picture, an
 * explanation, example sentences in both languages, and the ten practice sentences of the sentence bank.
 * The form of the bank sentences (furigana, vocabulary, wrong options) is checked by `npm run sentences -- --check`.
 */
import wantedJson from '../data/dictionary/x-onskade-ord.json';
import bankJson from '../data/sentences/x-onskade-ord.json';
import { imageFor } from '../images';
import type { ContentRepository } from '../repository';
import { BANK_LEVELS, SentenceBankFile, type BankSentence } from '../sentenceBank';

export const WANTED_MIN_EXAMPLES = 2;

/** Every sense of the dictionary file for wanted words. */
export function wantedSenseIds(): string[] {
  return (wantedJson as { entries: { senses: { id: string }[] }[] }).entries.flatMap((e) => e.senses.map((s) => s.id));
}

export function checkWantedWords(
  repo: ContentRepository,
  ids: string[] = wantedSenseIds(),
  bank: Record<string, BankSentence[]> = SentenceBankFile.parse(bankJson).senses,
  hasImage: (senseId: string) => boolean = (id) => !!imageFor(id),
): string[] {
  const issues: string[] = [];
  for (const id of ids) {
    const ref = repo.getSense(id);
    if (!ref) { issues.push(`${id}: finns inte i ordboken`); continue; }
    if (!hasImage(id)) issues.push(`${id}: bild saknas`);
    if (!ref.sense.explanation) issues.push(`${id}: förklaring saknas`);
    if (ref.sense.examples.length < WANTED_MIN_EXAMPLES) issues.push(`${id}: ${ref.sense.examples.length} exempelmeningar (minst ${WANTED_MIN_EXAMPLES})`);
    if (repo.modulesForSense(id).length) continue; // a module teaches it now: its bank is the module's
    for (const l of [1, 2, 3] as const) {
      const n = (bank[id] ?? []).filter((s) => s.level === l).length;
      if (n !== BANK_LEVELS[l]) issues.push(`${id}: ${n} övningsmeningar på nivå ${l} (ska vara ${BANK_LEVELS[l]})`);
    }
  }
  return issues;
}
