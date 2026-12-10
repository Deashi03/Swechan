/**
 * en/ett (1.1). Nouns are read aloud with their article ("ett kök"), so that the gender is heard every
 * time the word is, and the gender exercise asks for it. Plural-only nouns ("glasögon") have no usable
 * article, and the exercise also leaves out mass nouns, where "en/ett" + the word sounds unnatural.
 */
import type { VocabularyEntry } from './schema';

type EntryLike = Pick<VocabularyEntry, 'lemma' | 'inflection'>;

/** "en" or "ett" when the noun is used with an article in the singular; otherwise null. */
export function articleFor(entry: EntryLike): 'en' | 'ett' | null {
  const infl = entry.inflection;
  if (infl.kind !== 'noun') return null;
  if (infl.indefPl !== null && infl.indefSg === infl.indefPl && entry.lemma === infl.indefPl && infl.defSg === infl.defPl) return null; // plural only
  if (entry.lemma.toLowerCase() !== infl.indefSg.toLowerCase()) return null;
  return infl.gender;
}

/** The text read aloud for a word: nouns with their article, verbs with "att" (1.2). */
export function spokenLemma(entry: EntryLike): string {
  if (entry.inflection.kind === 'verb') return /^att\s/i.test(entry.lemma) ? entry.lemma : `att ${entry.lemma}`; // 1.2: "att springa"
  const a = articleFor(entry);
  return a ? `${a} ${entry.lemma}` : entry.lemma;
}

/** Can the learner be asked "en or ett?" for this word? Countable single-word-form nouns only. */
export function canChooseGender(entry: EntryLike): boolean {
  const infl = entry.inflection;
  return infl.kind === 'noun' && infl.indefPl !== null && articleFor(entry) !== null && !/\s/.test(entry.lemma) && /^\p{Ll}/u.test(entry.lemma);
}
