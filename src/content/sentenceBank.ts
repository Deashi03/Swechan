/**
 * Meningsbanken (planen "Kapitelprov per underämne", del 1, från 24 december; beslut C1–C4 19 december).
 *
 * Every module word gets ten more example sentences for the repetition: 4 at level 1 (simple, core vocabulary),
 * 3 at level 2 (everyday) and 3 at level 3 (longer or more formal). The word's dictionary examples stay and are
 * part of the bank too (C4). The repetition picks the level from how well the word is known (`levelWeights`).
 *
 * The same file holds the reviewed wrong options for the gap question ("Vilket ord passar i meningen?"):
 * `wrong` lists senses whose form fits the sentence grammatically but not logically (produktägaren
 * 20 december: "alla alternativ ska vara grammatiskt korrekta men där bara ett alternativ är logiskt möjligt").
 * A sentence with `wrong` uses those options in the modules and the repetition instead of chosen ones.
 *
 * One file per module, `data/sentences/<module id without "m.">.json`, for the module's own words (the first
 * module on the path that teaches the sense). Each file is its own lazily loaded chunk. Words that no module
 * teaches (the learner's "Ord som saknas", 1.21.3) have theirs in `x-onskade-ord.json`.
 */
import { z } from 'zod';
import { JaText, type ExampleSentence } from './schema';
import type { ContentRepository } from './repository';

export const BankSentence = z.object({
  sv: z.string().min(3),
  ja: JaText,
  /** 1 = simple (core vocabulary), 2 = everyday, 3 = longer or more formal; 0 = the word's dictionary example. */
  level: z.union([z.literal(0), z.literal(1), z.literal(2), z.literal(3)]),
  /** Reviewed wrong options for the gap question: sense ids, grammatically fitting but logically impossible. */
  wrong: z.array(z.string().regex(/^s\./)).min(3).max(5).optional(),
  /**
   * false = never a gap question: no option of the same word class is both grammatical and impossible (a
   * conjunction like "medan", the only numeral "halvannan"). The exercise then takes another sentence or type.
   */
  gap: z.literal(false).optional(),
});
export type BankSentence = z.infer<typeof BankSentence>;

export const SentenceBankFile = z.object({
  moduleId: z.string().startsWith('m.'),
  senses: z.record(z.string().regex(/^s\./), z.array(BankSentence).min(1)),
});
export type SentenceBankFile = z.infer<typeof SentenceBankFile>;

export const BANK_LEVELS = { 1: 4, 2: 3, 3: 3 } as const;

const files = import.meta.glob<{ default: unknown }>('./data/sentences/*.json');
const fileOfModule = (moduleId: string) => `./data/sentences/${moduleId.slice(2)}.json`;

const loaded = new Map<string, Map<string, BankSentence[]>>();
const loading = new Map<string, Promise<void>>();
const bySense = new Map<string, BankSentence[]>();

/** The bank of the words the learner asked for (dictionary file `x-onskade-ord.json`): they belong to no module. */
export const WANTED_BANK = 'm.x-onskade-ord';

function moduleOf(repo: ContentRepository, senseId: string): string | undefined {
  const mods = repo.modulesForSense(senseId);
  if (!mods.length) return fileOfModule(WANTED_BANK) in files ? WANTED_BANK : undefined;
  return mods.find((m) => fileOfModule(m.id) in files)?.id;
}

/** Load the bank files behind these senses. Senses without a bank are skipped; a failed load is retried next time. */
export function ensureBank(repo: ContentRepository, senseIds: Iterable<string>): Promise<void> {
  const wanted = new Set<string>();
  for (const id of senseIds) { const m = moduleOf(repo, id); if (m && !loaded.has(m)) wanted.add(m); }
  return Promise.all([...wanted].map((m) => {
    let p = loading.get(m);
    if (!p) {
      p = files[fileOfModule(m)]!().then((raw) => {
        const f = SentenceBankFile.parse(raw.default);
        const map = new Map(Object.entries(f.senses));
        loaded.set(m, map);
        for (const [id, list] of map) bySense.set(id, [...(bySense.get(id) ?? []), ...list]);
      });
      p.catch(() => loading.delete(m));
      loading.set(m, p);
    }
    return p;
  })).then(() => undefined, () => undefined);
}

/** Are the banks of these senses loaded (or do they have none)? */
export function bankLoaded(repo: ContentRepository, senseIds: Iterable<string>): boolean {
  for (const id of senseIds) { const m = moduleOf(repo, id); if (m && !loaded.has(m)) return false; }
  return true;
}

/** The loaded bank of a sense (empty when it has none or it is not loaded yet). */
export function bankFor(senseId: string): BankSentence[] {
  return bySense.get(senseId) ?? [];
}

/** The reviewed wrong options for a sentence of this sense, if any. */
export function reviewedWrong(senseId: string, sv: string): string[] | undefined {
  return bySense.get(senseId)?.find((s) => s.sv === sv)?.wrong;
}

/** Was this sentence reviewed as unfit for a gap question? */
export function noGap(senseId: string, sv: string): boolean {
  return bySense.get(senseId)?.find((s) => s.sv === sv)?.gap === false;
}

/** For tests: forget what is loaded, or put a bank in place without a file. */
export function resetBankForTests(add?: Record<string, BankSentence[]>): void {
  loaded.clear(); loading.clear(); bySense.clear();
  if (add) for (const [id, list] of Object.entries(add)) bySense.set(id, list);
}

/**
 * How often each level comes, by the word's stability in days (the plan: under 5 days mostly level 1, under
 * 21 days mostly level 2, after that mostly level 3; the neighbouring levels now and then). Level 0 (the
 * dictionary examples) counts as level 1.
 */
export function levelWeights(stability: number): [number, number, number] {
  if (stability < 5) return [0.75, 0.25, 0];
  if (stability < 21) return [0.2, 0.6, 0.2];
  return [0, 0.3, 0.7];
}

/**
 * The sentences a repetition exercise should use for this word, best first: one sentence picked at the level
 * the stability calls for, then the rest of the bank. `null` when the word has no bank (the generators then
 * use the dictionary examples as before).
 */
export function reviewExamples(senseId: string, stability: number, rng: () => number): ExampleSentence[] | null {
  const bank = bankFor(senseId);
  if (!bank.length) return null;
  const w = levelWeights(stability);
  const lvl = (s: BankSentence) => (s.level === 0 ? 1 : s.level);
  let r = rng();
  let want: 1 | 2 | 3 = 3;
  for (const l of [1, 2, 3] as const) { const wl = w[l - 1]!; if (r < wl) { want = l; break; } r -= wl; }
  // the nearest level that exists
  const order = [want, ...([1, 2, 3] as const).filter((l) => l !== want).sort((a, b) => Math.abs(a - want) - Math.abs(b - want))];
  for (const l of order) {
    const at = bank.filter((s) => lvl(s) === l);
    if (!at.length) continue;
    const first = at[Math.floor(rng() * at.length)]!;
    const rest = bank.filter((s) => s !== first);
    // shuffle the rest so that a generator walking the list (the gap question) does not always end on the same one
    for (let i = rest.length - 1; i > 0; i--) { const j = Math.floor(rng() * (i + 1)); const t = rest[i]!; rest[i] = rest[j]!; rest[j] = t; }
    return [first, ...rest].map(({ sv, ja }) => ({ sv, ja }));
  }
  return null;
}
