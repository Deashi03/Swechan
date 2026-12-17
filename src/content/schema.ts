/**
 * Content System – validated data formats.
 *
 * All teaching content (dictionary, categories, modules, grammar notes,
 * synonym comparisons, placement items) is plain JSON validated by these Zod
 * schemas. Components never embed word lists or lesson text.
 */
import { z } from 'zod';

/** Japanese text with `{漢字|かんじ}` furigana markup (see furigana.ts). */
export const JaText = z.string().min(1);
export const Level = z.enum(['A1', 'A2', 'B1', 'B2', 'C1', 'C2']);
export type Level = z.infer<typeof Level>;
/** Module words from this level up must carry a `sense.explanation` (0.8). */
export const EXPLANATION_FROM_LEVEL: Level = 'B2';
export function needsExplanation(level: Level): boolean {
  return Level.options.indexOf(level) >= Level.options.indexOf(EXPLANATION_FROM_LEVEL);
}
export const LEVELS: readonly Level[] = Level.options;

export const PartOfSpeech = z.enum([
  'noun', 'verb', 'adjective', 'adverb', 'preposition', 'conjunction', 'pronoun', 'numeral', 'interjection', 'phrase',
]);
export type PartOfSpeech = z.infer<typeof PartOfSpeech>;

/**
 * Inflection is modelled per word class – there is deliberately no universal
 * paradigm. Every form is stored explicitly (no rule-based generation), so a
 * reviewer can check it and a correction propagates to every module.
 */
export const NounInflection = z.object({
  kind: z.literal('noun'),
  gender: z.enum(['en', 'ett']),
  indefSg: z.string(),
  defSg: z.string(),
  /** null = no plural in normal use (uncountable / mass noun). */
  indefPl: z.string().nullable(),
  defPl: z.string().nullable(),
  variants: z.record(z.array(z.string())).optional(),
});
export const VerbInflection = z.object({
  kind: z.literal('verb'),
  infinitive: z.string(),
  present: z.string(),
  past: z.string(),
  supine: z.string(),
  imperative: z.string(),
  /** Perfect participle (common gender), e.g. "belägrad". Optional. */
  pastParticiple: z.string().optional(),
  /** Conjugation group for teaching (1–4, or irregular). */
  group: z.enum(['1', '2', '3', '4', 'irregular']),
  /** Particle verbs: the stressed particle, e.g. "upp" in "plocka upp". */
  particle: z.string().optional(),
  reflexive: z.boolean().optional(),
  /** Accepted alternative forms, keyed by form name, e.g. { past: ["dammsugde"] }. */
  variants: z.record(z.array(z.string())).optional(),
});
export const AdjectiveInflection = z.object({
  kind: z.literal('adjective'),
  common: z.string(),
  neuter: z.string(),
  plural: z.string(),
  definite: z.string(),
  comparative: z.string().optional(),
  superlative: z.string().optional(),
  indeclinable: z.boolean().optional(),
  variants: z.record(z.array(z.string())).optional(),
});
export const NoInflection = z.object({ kind: z.literal('none') });
export const Inflection = z.discriminatedUnion('kind', [NounInflection, VerbInflection, AdjectiveInflection, NoInflection]);
export type Inflection = z.infer<typeof Inflection>;
export type NounInflection = z.infer<typeof NounInflection>;
export type VerbInflection = z.infer<typeof VerbInflection>;
export type AdjectiveInflection = z.infer<typeof AdjectiveInflection>;

/** 1.17 del 4: notes per text, { text key: { word number: sense id or "-" (no link) } }. */
export const SenseLinksField = z.record(z.record(z.string().regex(/^(-|s\.[\wåäöéü-]+\.\d+)$/)));

export const ExampleSentence = z.object({ sv: z.string(), ja: JaText });
export type ExampleSentence = z.infer<typeof ExampleSentence>;

export const SynonymRelation = z.object({
  senseId: z.string(),
  relation: z.enum(['synonym', 'near', 'antonym', 'related']),
  noteSv: z.string().optional(),
  noteJa: JaText.optional(),
});
export type SynonymRelation = z.infer<typeof SynonymRelation>;

export const ReviewStatus = z.object({
  /** ai-draft = produced with AI assistance, not yet checked by a human reviewer. */
  status: z.enum(['ai-draft', 'reviewed']),
  reviewer: z.string().optional(),
  date: z.string().optional(),
});

export const WordSense = z.object({
  id: z.string().regex(/^s\.[\wåäöéü-]+\.\d+$/),
  /** Short label distinguishing this sense from the headword's other senses, e.g. "substans", "skolämne". */
  labelSv: z.string().optional(),
  /** Japanese gloss with furigana markup. */
  ja: JaText,
  /** Extra Japanese search keys (plain text or markup), e.g. alternative translations. */
  jaAlt: z.array(z.string()).optional(),
  defSv: z.string(),
  defJa: JaText,
  /** Needs a real explanation (technical/historical/abstract), not just a gloss. Affects intro length. */
  concept: z.boolean().default(false),
  examples: z.array(ExampleSentence).min(1),
  collocations: z.array(z.string()).optional(),
  register: z.enum(['neutral', 'informal', 'formal', 'technical', 'historical', 'literary']).default('neutral'),
  usageNote: z.object({ sv: z.string(), ja: JaText }).optional(),
  /**
   * (0.8) A fuller explanation for words that an average Swedish 9th-grader
   * would find hard: what it means in practice, when and why it is used, typical
   * combinations. Shown openly in the word introduction and the dictionary.
   * Required for module words at level B2 and above (`EXPLANATION_FROM_LEVEL`).
   */
  explanation: z.object({ sv: z.string().min(1), ja: JaText }).optional(),
  synonyms: z.array(SynonymRelation).optional(),
  /** Ids of reusable Japanese-language grammar notes (grammarNotes.json). */
  grammarNotes: z.array(z.string()).optional(),
  /** Sentence frame parts for form exercises, e.g. subject "Isen" for "smälta" (default subject "Hon"). */
  frame: z.object({ subject: z.string().optional(), complement: z.string().optional() }).optional(),
  /** Tags (topic labels) for search and grouping. */
  tags: z.array(z.string()).optional(),
  quality: ReviewStatus,
  /**
   * Kvalitetsplanen A6. Display order among the headword's senses: senses with `order` come first (lower
   * first), the others follow in file order. The id number never changes, so the everyday sense can be shown first even if it was
   * added later (e.g. s.arbete.2 "jobb" before s.arbete.1 "i fysik").
   */
  order: z.number().int().positive().optional(),
  /** Level of this sense (default: the entry's level), e.g. arbete "jobb" A1, arbete "i fysik" B2. */
  level: Level.optional(),
  /** Inflection of this sense when it differs from the entry's (homonyms: ett damm "dust" / en damm "pond"). */
  inflection: Inflection.optional(),
  /** 1.17 del 4: notes for the risky words in `def`, `expl`, `use` (usage note) and `ex0`… (examples). */
  senseLinks: SenseLinksField.optional(),
});
export type WordSense = z.infer<typeof WordSense>;

/** Kvalitetsplanen A6: the headword's senses were checked against a dictionary (tools/production/senses.py). */
export const SenseInventory = z.object({
  /** Which dictionary the senses were checked against, e.g. "SO", "SAOL", "Lexin". */
  checkedAgainst: z.string().min(2),
  date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
  /** For a lemma in the core vocabulary: the id of its basic (everyday) sense. */
  coreSense: z.string().regex(/^s\./).optional(),
  /** Common senses deliberately left out, and why. */
  note: z.string().optional(),
});
export type SenseInventory = z.infer<typeof SenseInventory>;

export const VocabularyEntry = z.object({
  id: z.string().regex(/^e\.[\wåäöéü-]+$/),
  lemma: z.string(),
  pos: PartOfSpeech,
  level: Level,
  inflection: Inflection,
  /** Optional stress/pronunciation hint in Swedish, e.g. "betoning på andra stavelsen". */
  pronunciationNote: z.string().optional(),
  senses: z.array(WordSense).min(1),
  senseInventory: SenseInventory.optional(),
});
export type VocabularyEntry = z.infer<typeof VocabularyEntry>;

export const DictionaryFile = z.object({ entries: z.array(VocabularyEntry) });

export const GrammarNote = z.object({
  id: z.string(),
  titleSv: z.string(),
  titleJa: JaText,
  bodyJa: JaText,
  examples: z.array(ExampleSentence),
});
export type GrammarNote = z.infer<typeof GrammarNote>;
export const GrammarNotesFile = z.object({ notes: z.array(GrammarNote) });

export const Comparison = z.object({
  id: z.string(),
  titleSv: z.string(),
  titleJa: JaText,
  summarySv: z.string(),
  summaryJa: JaText,
  items: z
    .array(
      z.object({
        senseId: z.string(),
        /** 1 (weak) – 5 (strong), when the group differs in intensity. */
        intensity: z.number().int().min(1).max(5).optional(),
        formality: z.enum(['informal', 'neutral', 'formal']).optional(),
        noteSv: z.string(),
        noteJa: JaText,
        exampleSv: z.string(),
      }),
    )
    .min(2),
});
export type Comparison = z.infer<typeof Comparison>;
export const ComparisonsFile = z.object({ comparisons: z.array(Comparison) });

export const Category = z.object({
  id: z.string().regex(/^c\.[\w.-]+$/),
  parentId: z.string().nullable(),
  nameSv: z.string(),
  nameJa: JaText,
  order: z.number(),
  icon: z.string().optional(),
});
export type Category = z.infer<typeof Category>;
export const CategoriesFile = z.object({ categories: z.array(Category) });

export const ChoiceQuestion = z.object({
  kind: z.literal('choice'),
  id: z.string(),
  /** Question type, for analysis: detail | cause | usage | inference */
  focus: z.enum(['detail', 'cause', 'usage', 'inference']),
  promptSv: z.string(),
  options: z.array(z.string()).min(2).max(5),
  correctIndex: z.number().int().min(0),
  explanationSv: z.string(),
  explanationJa: JaText.optional(),
});
export const TrueFalseQuestion = z.object({
  kind: z.literal('truefalse'),
  id: z.string(),
  focus: z.enum(['detail', 'cause', 'usage', 'inference']),
  statementSv: z.string(),
  correct: z.boolean(),
  explanationSv: z.string(),
  explanationJa: JaText.optional(),
});
export const ReadingQuestion = z.discriminatedUnion('kind', [ChoiceQuestion, TrueFalseQuestion]);
export type ReadingQuestion = z.infer<typeof ReadingQuestion>;

export const ModuleWord = z.object({
  senseId: z.string(),
  /** true = productive (active) vocabulary: spelling & inflection are trained and prioritised. */
  active: z.boolean(),
});
export type ModuleWord = z.infer<typeof ModuleWord>;

export const FactSource = z.object({
  text: z.string().min(1),
  source: z.string().min(3),
  checked: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
  recheck: z.enum(['årligen', 'aldrig']),
});
export type FactSource = z.infer<typeof FactSource>;

export const ReadingText = z.object({
  titleSv: z.string(),
  paragraphs: z.array(z.string()).min(1),
  questions: z.array(ReadingQuestion).min(3),
  /**
   * Where the facts were checked. Kvalitetsplanen A7: { text, source, checked, recheck } – what is claimed,
   * where it was checked, when, and whether it must be re-checked every year (laws, amounts, ages).
   * Free text is accepted only in modules from before the contract (standard 1).
   */
  factSources: z.array(z.union([z.string(), FactSource])).optional(),
  /**
   * 1.17 del 4 (punkt 7): which sense a risky word has, per text: `p0`… (paragraphs), `<question id>.prompt` and
   * `<question id>.expl`, each { word number: sense id or "-" }. See src/dictionary/segmentText.ts.
   */
  senseLinks: SenseLinksField.optional(),
});
export type ReadingText = z.infer<typeof ReadingText>;

export const ConversationConfig = z.object({
  scenarioSv: z.string(),
  discussionPoints: z.array(z.string()).min(2),
  /** How many of the active words to emphasise (default: all active words). */
  focusCount: z.number().int().positive().optional(),
});
export type ConversationConfig = z.infer<typeof ConversationConfig>;

export const Module = z.object({
  id: z.string().regex(/^m\.[\w.-]+$/),
  contentVersion: z.number().int().positive(),
  updatedAt: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
  titleSv: z.string(),
  titleJa: JaText,
  descriptionSv: z.string(),
  descriptionJa: JaText,
  categoryId: z.string(),
  tags: z.array(z.string()),
  level: Level,
  /** Recommended (never required) earlier modules. */
  prerequisites: z.array(z.string()),
  related: z.array(z.string()),
  /** Order hint for "Dagens modul" recommendations (lower first). */
  recommendedOrder: z.number(),
  /** 15–20 words per module (shorter modules are less demoralising; decided in 0.3.1). Ten-word modules (two systems,
   *  docs/TRACKS_PLAN.md) have exactly 10: the new subjects from catalogue v2 are written that way from the start.
   *  Five-word modules (etapp 11c): only in a path with `moduleWords: 5` in tracks/systems.json (Studiesvenska), checked
   *  in contentValidation.test.ts and `module:validate`. */
  words: z.array(ModuleWord).min(5).max(20).refine((w) => w.length === 5 || w.length === 10 || w.length >= 15, 'En modul har exakt 5 ord (femordsmodul i Studiesvenska), exakt 10 ord (tiomodul) eller 15–20 ord'),
  /** Etapp 11c: how many times each word's practice rounds come in step 1 (default 1). The five-word modules of
   *  Studiesvenska have 2, so that every word comes twice in the module's exercises. */
  practiceRounds: z.number().int().min(1).max(3).optional(),
  reading: ReadingText,
  conversation: ConversationConfig,
  /**
   * Kvalitetsplanen A7: 2 = the module meets the quality contract (quality/contract.json), checked by
   * `npm run audit:content`. Missing = a module from before the contract (listed in quality/legacy-modules.json).
   * Every new module has standard 2.
   */
  standard: z.literal(2).optional(),
});
export type Module = z.infer<typeof Module>;

/**
 * Module index entry (0.4 phase D): everything except the lesson body
 * (reading text + conversation). Loaded eagerly; bodies are lazy-loaded.
 */
export const ModuleMeta = Module.omit({ reading: true, conversation: true }).extend({
  /** File name of the full lesson in src/content/data/modules/. */
  bodyFile: z.string().regex(/^[\w.-]+\.json$/),
});
export type ModuleMeta = z.infer<typeof ModuleMeta>;
export const ModuleIndexFile = z.object({ modules: z.array(ModuleMeta) });

export const PlacementItem = z.object({
  id: z.string(),
  level: Level,
  kind: z.enum(['meaning', 'spelling', 'inflection']),
  /** meaning: Swedish word shown; spelling: Japanese cue shown; inflection: instruction */
  promptSv: z.string(),
  promptJa: JaText.optional(),
  options: z.array(z.string()).optional(),
  /** Correct option (meaning) or accepted typed answers. */
  answers: z.array(z.string()).min(1),
});
export type PlacementItem = z.infer<typeof PlacementItem>;
export const PlacementFile = z.object({ items: z.array(PlacementItem) });
