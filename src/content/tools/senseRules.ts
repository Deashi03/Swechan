/**
 * 1.17 del 4 (punkt 7): rules that propose the note (`senseLinks`) for a risky word from its sentence. A rule only
 * answers when the sentence decides the sense with little doubt; every other word goes to a queue that is read in
 * context (tools/links/queue, see docs/LINKS.md). The rules are deliberately few and plain, so that they can be
 * checked: a sample of their answers is read the same way as the queue.
 */
import type { ContentRepository } from '../repository';
import type { DictionaryIndex } from '../../dictionary/searchIndex';
import { NO_LINK, type SenseLinks } from '../../dictionary/segmentText';
import { stripFurigana } from '../furigana';
import type { Module, WordSense } from '../schema';
import { moduleTexts, noteSpan, riskAt, senseTexts, words, type Names, type Risk } from './senseLinks';
import { firstSense, ruleFor } from './senseRuleTable';

export type QueueOption = { choice: string; n: number; lemma: string; pos: string; ja: string; label?: string };
export type QueueItem = { id: string; form: string; sentence: string; options: QueueOption[] };

export type RuleCtx = {
  risk: Risk;
  /** Headwords the text is about: the module's own words, or the entry the dictionary text belongs to. */
  own: ReadonlySet<string>;
  /** For a dictionary text: its sense. */
  ownSense?: string;
  /** For a module text: the sense the module teaches, per headword. */
  ownSenses?: ReadonlyMap<string, string>;
  /** The text's key (p0, q1.expl, def, ex0 …). */
  key: string;
  repo: ContentRepository;
};

/** The headwords added in 1.17 for the core vocabulary, and other function words: never "the module's word". */
const FUNCTION_POS = new Set(['preposition', 'conjunction', 'pronoun', 'adverb', 'interjection']);

export function senseOfEntry(repo: ContentRepository, entryId: string, prefer?: string): string | undefined {
  const e = repo.getLexEntry(entryId);
  return e ? firstSense(e, prefer) : undefined;
}

/** The generic rules; the per-form table (senseRuleTable.ts) comes first. */
export function decide(ctx: RuleCtx): string | null {
  const { risk, own, repo } = ctx;
  if (risk.reason === 'name') return NO_LINK;
  const byForm = ruleFor(ctx);
  if (byForm !== undefined) return byForm;
  // The text's own word (the word a dictionary example illustrates, or a word the module teaches) when the other
  // candidates are not everyday function words or core words with the same spelling.
  const ownHits = risk.options.filter((o) => own.has(o.entryId));
  if (ownHits.length === 1) {
    const others = risk.options.filter((o) => o.entryId !== ownHits[0]!.entryId);
    const safe = others.every((o) => {
      const e = repo.getLexEntry(o.entryId);
      return !!e && !FUNCTION_POS.has(e.pos) && !CORE_IDS.has(o.entryId) && o.n === ownHits[0]!.n;
    });
    if (safe) return senseOfEntry(repo, ownHits[0]!.entryId, ctx.ownSense ?? ctx.ownSenses?.get(ownHits[0]!.entryId)) ?? null;
  }
  return null;
}

/** Ids of the core entries (dictionary/core.json), filled by annotateAll. */
export const CORE_IDS = new Set<string>();

function plainJa(s: string): string { return stripFurigana(s); }

function sentenceAround(text: string, ws: ReturnType<typeof words>, w: number, n: number): string {
  // Mark the word(s) and cut the text to the sentence they are in.
  let pos = 0;
  const starts: number[] = [];
  const lower = text;
  for (const t of ws) { const at = lower.indexOf(t.text, pos); starts.push(at); pos = at + t.text.length; }
  const a = starts[w]!;
  const last = ws[w + n - 1]!;
  const b = starts[w + n - 1]! + last.text.length;
  const marked = `${text.slice(0, a)}[[${text.slice(a, b)}]]${text.slice(b)}`;
  const parts = marked.match(/[^.!?]+[.!?]*["”»]*\s*/g) ?? [marked];
  const i = parts.findIndex((p) => p.includes('[['));
  const j = parts.findIndex((p) => p.includes(']]'));
  return parts.slice(Math.max(0, i), j + 1).join('').trim();
}

export function queueItem(id: string, text: string, risk: Risk, repo: ContentRepository): QueueItem {
  const ws = risk.words;
  const options: QueueOption[] = [];
  for (const o of risk.options) {
    const e = repo.getLexEntry(o.entryId);
    if (!e) continue;
    for (const s of e.senses) options.push({ choice: s.id, n: o.n, lemma: e.lemma, pos: e.pos, ja: plainJa(s.ja), ...(s.labelSv ? { label: s.labelSv } : {}) });
  }
  options.push({ choice: NO_LINK, n: 1, lemma: '(ingen länk)', pos: '', ja: 'ordet finns inte i ordboken med den betydelsen, eller är ett namn' });
  const n = risk.options[0]!.n;
  return { id, form: ws.slice(risk.w, risk.w + n).map((t) => t.text).join(' ').toLowerCase(), sentence: sentenceAround(text, ws, risk.w, risk.reason === 'pair' || n === 1 ? n : n), options };
}

type Dict = { file: string; entries: { id: string; senses: WordSense[] }[] };

export type AnnotateResult = {
  moduleLinks: { file: string; links: Record<string, SenseLinks> }[];
  senseLinks: Map<string, Record<string, SenseLinks>>;
  queue: QueueItem[];
  byRule: number;
  byAnswer: number;
  kept: number;
  /** The rule answers, as queue items with the choice (for reading a sample). */
  ruled: (QueueItem & { choice: string })[];
};

export function annotateAll(a: { repo: ContentRepository; index: DictionaryIndex; names: Names; modules: Module[]; dictionaries: Dict[]; answers: ReadonlyMap<string, string>; moduleFile: (id: string) => string; trace?: boolean }): AnnotateResult {
  const { repo, index, names, answers } = a;
  for (const d of a.dictionaries) if (d.file === 'core.json') for (const e of d.entries) CORE_IDS.add(e.id);
  const res: AnnotateResult = { moduleLinks: [], senseLinks: new Map(), queue: [], byRule: 0, byAnswer: 0, kept: 0, ruled: [] };
  const doText = (owner: string, key: string, text: string, prev: SenseLinks | undefined, own: ReadonlySet<string>, ownSense?: string, ownSenses?: ReadonlyMap<string, string>): SenseLinks => {
    const ws = words(text);
    const out: Record<string, string> = {};
    let w = 0;
    while (w < ws.length) {
      const id = `${owner}|${key}|${w}`;
      const answer = answers.get(id);
      const kept = prev?.[String(w)];
      const { risk, n } = riskAt(ws, w, index, names);
      if (!risk && !answer) { w += n; continue; }
      let choice: string | null = null;
      if (answer && noteSpan(ws, w, answer, index)) { choice = answer; res.byAnswer++; }
      else if (kept && noteSpan(ws, w, kept, index)) { choice = kept; res.kept++; }
      else if (risk) {
        choice = decide({ risk, own, ownSense, ownSenses, repo, key });
        if (choice && !noteSpan(ws, w, choice, index)) choice = null;
        if (choice) { res.byRule++; if (a.trace) res.ruled.push({ ...queueItem(id, text, risk, repo), choice }); }
      }
      if (choice) { out[String(w)] = choice; w += noteSpan(ws, w, choice, index); continue; }
      if (risk) res.queue.push(queueItem(id, text, risk, repo));
      w += 1;
    }
    return out;
  };
  for (const m of a.modules) {
    const ownSenses = new Map<string, string>();
    for (const x of m.words) { const id = repo.getLex(x.senseId)?.entry.id; if (id && !ownSenses.has(id)) ownSenses.set(id, x.senseId); }
    const own = new Set(ownSenses.keys());
    const links: Record<string, SenseLinks> = {};
    for (const t of moduleTexts(m)) {
      const l = doText(m.id, t.key, t.text, m.reading.senseLinks?.[t.key], own, undefined, ownSenses);
      if (Object.keys(l).length) links[t.key] = l;
    }
    res.moduleLinks.push({ file: a.moduleFile(m.id), links });
  }
  for (const d of a.dictionaries) for (const e of d.entries) for (const s of e.senses) {
    const own = new Set([e.id]);
    const links: Record<string, SenseLinks> = {};
    for (const t of senseTexts(s)) {
      const l = doText(s.id, t.key, t.text, s.senseLinks?.[t.key], own, s.id);
      if (Object.keys(l).length) links[t.key] = l;
    }
    if (Object.keys(links).length) res.senseLinks.set(s.id, links);
  }
  return res;
}
