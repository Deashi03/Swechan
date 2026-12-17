/**
 * 1.7 (etapp 4): words in a text that the learner has not learned yet ("förhandsord"). A word counts as not
 * learned when the dictionary links it to a headword that some module teaches, the learner has no review card
 * for any of its senses, it is not one of the module's own words, and it is not part of the core vocabulary
 * that every text may use (the same rule as the vocabulary check in content QA, docs/TRACKS_PLAN.md).
 */
import { getDb } from '../storage/db';
import { getDictionaryIndex } from '../dictionary/dictionaryService';
import { segmentText } from '../dictionary/segmentText';
import { getContent, type ContentRepository } from './repository';

export type NewWordContext = {
  /** Headwords the learner has a card for. */
  learned: ReadonlySet<string>;
  /** Lemmas of the core vocabulary (lower case). */
  core: ReadonlySet<string>;
  /** Headwords taught by the module the text belongs to. */
  own: ReadonlySet<string>;
};

let coreLemmas: Promise<Set<string>> | null = null;

/** The core vocabulary, loaded on first use (a separate chunk). */
export function loadCoreLemmas(): Promise<Set<string>> {
  coreLemmas ??= import('./data/core/coreVocabulary.json').then((m) => new Set(m.default.lemmas.map((l: string) => l.toLowerCase())));
  return coreLemmas;
}

/** Is the headword one the learner meets before it has been taught? */
export function isNotYetLearned(entryId: string, ctx: NewWordContext, repo: ContentRepository = getContent()): boolean {
  if (ctx.learned.has(entryId) || ctx.own.has(entryId)) return false;
  const e = repo.getLexEntry(entryId);
  if (!e || ctx.core.has(e.lemma.toLowerCase())) return false;
  return e.senses.some((s) => repo.modulesForSense(s.id).length > 0);
}

/**
 * Is a word in a text new to the learner? A form can belong to several headwords ("orden" is both a plural of
 * "ord" and the headword "orden"); the word only counts as new when none of them is known.
 */
export function isNewInText(entryIds: readonly string[], ctx: NewWordContext, repo: ContentRepository = getContent()): boolean {
  return entryIds.length > 0 && entryIds.every((id) => isNotYetLearned(id, ctx, repo));
}

/** Headwords the learner has a card for. Read-only (safe in live queries). */
export async function learnedEntryIds(repo: ContentRepository = getContent()): Promise<Set<string>> {
  const senses = (await getDb().cards.orderBy('senseId').uniqueKeys()) as string[];
  const out = new Set<string>();
  for (const s of senses) { const id = repo.getLex(s)?.entry.id; if (id) out.add(id); }
  return out;
}

export async function newWordContext(moduleId: string, repo: ContentRepository = getContent()): Promise<NewWordContext> {
  const [learned, core] = await Promise.all([learnedEntryIds(repo), loadCoreLemmas()]);
  const own = new Set((repo.getModule(moduleId)?.words ?? []).map((w) => repo.getLex(w.senseId)?.entry.id).filter((x): x is string => !!x));
  return { learned, core, own };
}

export type ForeWord = { entryId: string; lemma: string; ja: string };

/** The words in a module's text that the learner has not learned yet, in the order they appear. Loads the text. */
export async function foreWords(moduleId: string, repo: ContentRepository = getContent()): Promise<ForeWord[]> {
  const [body, ctx] = await Promise.all([repo.loadModuleBody(moduleId), newWordContext(moduleId, repo)]);
  const index = getDictionaryIndex();
  const out: ForeWord[] = [];
  const seen = new Set<string>();
  for (const [pi, p] of body.reading.paragraphs.entries()) {
    for (const s of segmentText(p, index, body.reading.senseLinks?.[`p${pi}`])) {
      // 1.17 del 4: a form of several headwords without a note is not one word; the learner chooses in the text.
      const id = s.isWord && s.entryIds.length === 1 ? s.entryIds[0] : undefined;
      if (!id || seen.has(id)) continue;
      seen.add(id);
      if (!isNewInText(s.entryIds, ctx, repo)) continue;
      const e = repo.getLexEntry(id)!;
      // The sense a module teaches is the meaning the learner will meet first.
      const sense = (s.senseId ? e.senses.find((x) => x.id === s.senseId) : undefined) ?? e.senses.find((x) => repo.modulesForSense(x.id).length > 0) ?? e.senses[0];
      out.push({ entryId: id, lemma: e.lemma, ja: sense?.ja ?? '' });
    }
  }
  return out;
}

/** Etapp 11: a module that teaches some of the words a text uses, and which of them. */
export type BeforeModule = { moduleId: string; words: ForeWord[] };

/**
 * Etapp 11: "Rekommenderad före denna" – the not-done modules that teach the words of a text the learner has not
 * learned yet, earliest on her path first (`rank`: the module's place on the path). A word taught by several
 * modules counts for the earliest one.
 */
export function recommendedBefore(moduleId: string, words: readonly ForeWord[], done: ReadonlySet<string>, rank: (moduleId: string) => number, repo: ContentRepository = getContent()): BeforeModule[] {
  const by = new Map<string, ForeWord[]>();
  for (const w of words) {
    const e = repo.getLexEntry(w.entryId);
    const teachers = [...new Set((e?.senses ?? []).flatMap((s) => repo.modulesForSense(s.id).map((m) => m.id)))]
      .filter((id) => id !== moduleId && !done.has(id))
      .sort((a, b) => rank(a) - rank(b));
    const t = teachers[0];
    if (t) by.set(t, [...(by.get(t) ?? []), w]);
  }
  return [...by].map(([id, ws]) => ({ moduleId: id, words: ws })).sort((a, b) => rank(a.moduleId) - rank(b.moduleId));
}
