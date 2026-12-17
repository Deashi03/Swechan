/**
 * 1.17 (punkt 7, steg 1): text forms that must not be links. The texts may use the core vocabulary freely, but
 * most core words have no dictionary entry. When a core word is spelled like another headword the reader linked
 * it to that headword: "vad" (what) opened *vad* (the calf), "var" (was) opened *var* (pus), "fria" (plural of
 * *fri*) opened the verb *fria*. Until every such occurrence carries its sense (steg 3), the form is plain text.
 *
 * Two parts, both in data/core/linkGuard.json:
 *  - `auto`: a core word whose only headword is a homograph with a qualifier in its id (e.vad-kropp, e.var-sår)
 *    and no plain entry (no e.vad). Recomputed by `npm run links:guard` and checked in CI.
 *  - `manual`: forms reviewed by hand (1.17 investigation) where the headword is clearly another word.
 */
import type { ContentRepository } from '../repository';
import type { DictionaryIndex } from '../../dictionary/searchIndex';
import { VocabularyChecker, type CoreVocabulary } from '../vocabularyCheck';
import { tokenize } from '../morphology';
import type { Module } from '../schema';

export function textsOf(m: Module): string[] {
  const out: string[] = [...(m.reading?.paragraphs ?? [])];
  for (const q of (m.reading?.questions ?? []) as unknown as Record<string, unknown>[]) {
    for (const [k, v] of Object.entries(q)) if (k.endsWith('Sv') && typeof v === 'string') out.push(v);
    if (Array.isArray(q.options)) for (const o of q.options) if (typeof o === 'string') out.push(o);
  }
  return out;
}

/** The `auto` part: forms in the module texts that only reach a qualified homograph of a core word. */
export function autoNoLink(repo: ContentRepository, index: DictionaryIndex, core: CoreVocabulary, modules: Module[]): string[] {
  const checker = new VocabularyChecker(core);
  const ids = new Set(repo.lexicon.map((e) => e.id));
  const out = new Set<string>();
  const seen = new Set<string>();
  for (const m of modules) for (const t of textsOf(m)) for (const tok of tokenize(t)) {
    if (!tok.isWord) continue;
    const w = tok.text.toLowerCase();
    if (seen.has(w)) continue;
    seen.add(w);
    const found = index.lookupForm(w);
    if (found.length !== 1 || !checker.isCoreKnown(w)) continue;
    const e = repo.getLexEntry(found[0]!);
    if (!e) continue;
    const qualified = e.id.slice(2).includes('-') && e.id.slice(2) !== e.lemma.replace(/ /g, '-');
    if (qualified && !ids.has(`e.${e.lemma}`) && !ids.has(`e.${e.lemma.toLowerCase()}`)) out.add(w);
  }
  return [...out].sort((a, b) => a.localeCompare(b, 'sv'));
}
