/**
 * Exercise generators (pure functions of content + seed).
 */
import { stripFurigana } from '../../content/furigana';
import { acceptedForms, allForms, inflectionForms, tokenize } from '../../content/morphology';
import { imageDistractorAllowed, imageFor, quizImageFor } from '../../content/images';
import type { ContentRepository, LexRef, SenseRef } from '../../content/repository';
import type { ExampleSentence, Inflection, VocabularyEntry } from '../../content/schema';
import { noGap, reviewedWrong } from '../../content/sentenceBank';
import { learnConfig } from '../../config/appConfig';
import { createRng, hashString, lazyShuffle, shuffle } from '../../lib/random';
import { canChooseGender, spokenLemma } from '../../content/genus';
import { LISTEN_TYPES, type ChoiceExercise, type ChoiceOption, type ExerciseInstance, type ExerciseType, type GenderExercise, type MatchExercise, type TypedExercise } from './types';

export type GenContext = {
  repo: ContentRepository;
  /** Preferred distractor pool (e.g. the module's words or the learner's known words). */
  poolSenseIds: string[];
  seed: number;
  /** 1.0: listening exercises only when a Swedish voice exists and "Kan inte lyssna nu" is off. */
  canListen?: boolean;
  /** 1.0: the other words of a match exercise (the batch's words). */
  partners?: string[];
  /** Meningsbanken (24 december): the repetition's sentences for the target word, best first (`reviewExamples`). */
  examples?: Record<string, ExampleSentence[]>;
};

const POS_SV: Record<string, string> = {
  noun: 'substantiv', verb: 'verb', adjective: 'adjektiv', adverb: 'adverb', preposition: 'preposition',
  conjunction: 'konjunktion', pronoun: 'pronomen', numeral: 'räkneord', interjection: 'interjektion', phrase: 'fras',
};
export const posSv = (pos: string) => POS_SV[pos] ?? pos;
const POS_JA: Record<string, string> = {
  noun: '{名詞|めいし}', verb: '{動詞|どうし}', adjective: '{形容詞|けいようし}', adverb: '{副詞|ふくし}', preposition: '{前置詞|ぜんちし}',
  conjunction: '{接続詞|せつぞくし}', pronoun: '{代名詞|だいめいし}', numeral: '{数詞|すうし}', interjection: '{間投詞|かんとうし}', phrase: '{表現|ひょうげん}',
};
/** Japanese name of a word class (furigana markup), 1.4.1. */
export const posJa = (pos: string) => POS_JA[pos] ?? '';

function glossTerms(markup: string): string[] {
  return stripFurigana(markup).split(/[、；;,（）()]/).map((s) => s.trim()).filter((s) => s.length > 0);
}

const glossCache = new WeakMap<object, Set<string>>();
/** Gloss terms of a sense, cached per sense object (the repository's data is immutable). */
function glossSet(r: LexRef): Set<string> {
  let s = glossCache.get(r.sense);
  if (!s) { s = new Set(glossTerms(r.sense.ja)); glossCache.set(r.sense, s); }
  return s;
}

/** Senses that must not be offered together with `target` (same word, synonym, shared Japanese gloss). */
function conflictsWith(target: LexRef): (cand: LexRef) => boolean {
  const rel = new Set((target.sense.synonyms ?? []).filter((r) => r.relation !== 'antonym').map((r) => r.senseId));
  const t = glossSet(target);
  return (cand) => {
    if (cand.sense.id === target.sense.id || cand.entry.id === target.entry.id) return true;
    if (rel.has(cand.sense.id)) return true;
    if ((cand.sense.synonyms ?? []).some((r) => r.senseId === target.sense.id && r.relation !== 'antonym')) return true;
    if (cand.entry.lemma === target.entry.lemma) return true;
    for (const x of glossSet(cand)) if (t.has(x)) return true;
    return false;
  };
}

// Kvalitetsplanen A4b: distractors come from the lexicon (lemma, gloss, word class, inflection, tags,
// synonyms), which is always loaded; only the target needs its full entry.
const allSensesCache = new WeakMap<object, LexRef[]>();
function allSenses(repo: ContentRepository): LexRef[] {
  let a = allSensesCache.get(repo);
  if (!a) { a = repo.lexicon.flatMap((e) => e.senses.map((s) => repo.getLex(s.id)!)); allSensesCache.set(repo, a); }
  return a;
}

function distractors(target: SenseRef, ctx: GenContext, n: number, rng: () => number, filter?: (r: LexRef) => boolean): LexRef[] {
  const pool = ctx.poolSenseIds.map((id) => ctx.repo.getLex(id)).filter((r): r is LexRef => !!r);
  const conflicts = conflictsWith(target);
  const ok = (r: LexRef) => !conflicts(r) && (!filter || filter(r));
  const samePos = (r: LexRef) => r.entry.pos === target.entry.pos;
  const poolOk = pool.filter(ok);
  const all = allSenses(ctx.repo);
  // Preference order: pool (same POS), whole vocabulary (same POS), pool, whole vocabulary.
  // The whole-vocabulary stages are shuffled lazily and only as far as needed: filtering and
  // shuffling every sense for each exercise made generation scale with the size of the content.
  function* ordered(): Generator<LexRef> {
    yield* shuffle(poolOk.filter(samePos), rng);
    for (const r of lazyShuffle(all, rng)) if (samePos(r) && ok(r)) yield r;
    yield* shuffle(poolOk, rng);
    for (const r of lazyShuffle(all, rng)) if (ok(r)) yield r;
  }
  const out: LexRef[] = [];
  const seenEntries = new Set<string>();
  // homographs (mod 'courage' / mod 'fashion') are separate entries with the same lemma and forms
  const seenLemmas = new Set<string>([target.entry.lemma]);
  const seenGloss = new Set<string>(glossSet(target));
  for (const r of ordered()) {
    if (out.length >= n) break;
    if (seenEntries.has(r.entry.id) || seenLemmas.has(r.entry.lemma)) continue;
    // two distractors with the same Japanese gloss would show the same label twice
    const g = glossSet(r);
    if ([...g].some((x) => seenGloss.has(x))) continue;
    seenEntries.add(r.entry.id);
    seenLemmas.add(r.entry.lemma);
    for (const x of g) seenGloss.add(x);
    out.push(r);
  }
  return out;
}

function assemble(correct: ChoiceOption, wrong: ChoiceOption[], rng: () => number): { options: ChoiceOption[]; correctIndex: number } {
  const options = shuffle([correct, ...wrong], rng);
  return { options, correctIndex: options.indexOf(correct) };
}

const lemmaLabel = (e: Pick<VocabularyEntry, 'inflection' | 'lemma'>) => (e.inflection.kind === 'noun' ? `${e.inflection.gender} ${e.lemma}` : e.lemma);

/**
 * Hide every form of the answer word in a text shown with a recall exercise
 * (feedback 0.4: "the answer is in the question"). Multi-word forms first.
 */
// Forms per entry as word lists (longest form first), computed once. No regex is built per entry:
// a compiled Unicode regex per headword filled V8's code space when a test generated exercises
// for every module word (0.63, ~20 000 entries).
const maskCache = new WeakMap<object, string[][]>();
const LETTER = /\p{L}/u;
const SPACE = /\s/;
const isLetter = (ch: string | undefined) => ch !== undefined && LETTER.test(ch);

/** End index of `parts` (words separated by whitespace) matched at `at` in `lower`, or -1. */
function matchForm(lower: string, at: number, parts: string[]): number {
  let pos = at;
  for (let k = 0; k < parts.length; k++) {
    if (!lower.startsWith(parts[k]!, pos)) return -1;
    pos += parts[k]!.length;
    if (k < parts.length - 1) {
      const start = pos;
      while (pos < lower.length && SPACE.test(lower[pos]!)) pos++;
      if (pos === start) return -1;
    }
  }
  return pos;
}

export function maskAnswer(text: string, entry: VocabularyEntry): string {
  let forms = maskCache.get(entry);
  if (!forms) {
    forms = [...new Set([entry.lemma, ...allForms(entry)].map((f) => f.toLowerCase()))]
      .sort((a, b) => b.length - a.length)
      .map((f) => f.split(' ').filter(Boolean));
    maskCache.set(entry, forms);
  }
  let lower = text.toLowerCase();
  // toLowerCase can change the length for a few non-Swedish letters (İ); lower per code unit so positions line up
  if (lower.length !== text.length) lower = Array.from({ length: text.length }, (_, k) => { const l = text[k]!.toLowerCase(); return l.length === 1 ? l : text[k]!; }).join('');
  let out = '';
  let last = 0;
  for (let i = 0; i < lower.length; i++) {
    if (isLetter(lower[i - 1])) continue;
    for (const parts of forms) {
      const end = matchForm(lower, i, parts);
      if (end > i && !isLetter(lower[end])) {
        out += text.slice(last, i) + '＿＿＿';
        last = end;
        i = end - 1;
        break;
      }
    }
  }
  return out + text.slice(last);
}

function contextLine(ref: SenseRef): string | undefined {
  // Multi-sense headwords: show an example so the intended meaning is unambiguous.
  return ref.entry.senses.length > 1 ? ref.sense.examples[0]!.sv : undefined;
}

export function genMeaningChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const rng = createRng(ctx.seed);
  const wrong = distractors(ref, ctx, learnConfig.choiceCount - 1, rng);
  if (wrong.length < 2) return null;
  const { options, correctIndex } = assemble(
    { senseId: ref.sense.id, label: ref.sense.ja, lang: 'ja' },
    wrong.map((w) => ({ senseId: w.sense.id, label: w.sense.ja, lang: 'ja' as const })),
    rng,
  );
  const ctxLine = contextLine(ref);
  return {
    type: 'meaning_choice', senseId: ref.sense.id, dimension: 'meaning', pos: ref.entry.pos,
    prompt: lemmaLabel(ref.entry), promptLang: 'sv',
    subPrompt: ctxLine, subPromptLang: 'sv',
    instructionSv: ctxLine ? 'Vad betyder ordet i den här meningen?' : 'Vad betyder ordet?',
    instructionJa: ctxLine ? 'この{文|ぶん}では、どういう{意味|いみ}ですか。' : 'どういう{意味|いみ}ですか。',
    options, correctIndex,
    hint: { text: ref.sense.examples[0]!.sv, lang: 'sv' },
    explanation: { text: ref.sense.defJa, lang: 'ja' },
  };
}

export function genReverseChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const rng = createRng(ctx.seed + 1);
  const wrong = distractors(ref, ctx, learnConfig.choiceCount - 1, rng);
  if (wrong.length < 2) return null;
  const { options, correctIndex } = assemble(
    { senseId: ref.sense.id, label: lemmaLabel(ref.entry), lang: 'sv' },
    wrong.map((w) => ({ senseId: w.sense.id, label: lemmaLabel(w.entry), lang: 'sv' as const })),
    rng,
  );
  return {
    type: 'reverse_choice', senseId: ref.sense.id, dimension: 'meaning', pos: ref.entry.pos,
    prompt: maskAnswer(ref.sense.ja, ref.entry), promptLang: 'ja', subPrompt: maskAnswer(ref.sense.defJa, ref.entry), subPromptLang: 'ja',
    instructionSv: 'Vilket svenskt ord passar?', instructionJa: 'どのスウェーデン{語|ご}ですか。',
    options, correctIndex,
    hint: { text: maskAnswer(ref.sense.defSv, ref.entry), lang: 'sv' },
    explanation: { text: ref.sense.examples[0]!.sv, lang: 'sv' },
  };
}

/** Find the form key of `entry` used in `sentence`; returns the token span. */
const PLURAL_CUES = new Set(['två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio', 'elva', 'tolv', 'tjugo', 'trettio', 'fyrtio', 'femtio', 'hundra', 'tusen',
  'många', 'flera', 'några', 'alla', 'få', 'inga', 'båda', 'bägge', 'olika', 'fler', 'flest', 'somliga', 'dessa', 'sådana', 'andra', 'övriga', 'diverse']);

const INDEF_CUES = new Set(['en', 'ett', 'min', 'din', 'sin', 'hans', 'hennes', 'vår', 'er', 'deras', 'dess', 'ingen', 'någon', 'varje', 'vilken', 'annan', 'egen', 'mitt', 'ditt', 'sitt', 'vårt', 'ert', 'inget', 'något', 'vilket', 'annat', 'eget',
  'lite', 'mycket', 'mer', 'mest', 'mindre', 'minst', 'stor', 'liten', 'god', 'bra', 'ny', 'gammal', 'viss', 'sådan', 'all', 'full', 'ingen']);
const NEUTER_CUES = new Set(['ett', 'det', 'detta', 'inget', 'något', 'vilket', 'mitt', 'ditt', 'sitt', 'vårt', 'ert', 'eget', 'annat', 'varje']);

/**
 * Narrow down a surface that matches several forms by the word before it: "två fönster" is plural,
 * "ett fönster" singular; "Slösa inte" first in the sentence is an imperative, "måste trappa ner" an
 * infinitive. Ambiguities left after this must be shared by every option (see formFor).
 */
function resolveFormKeys(keys: string[], prev: string | null, lemma: string): string[] {
  let out = keys;
  if (out.includes('indefSg') && out.includes('indefPl')) {
    const plural = prev !== null && (PLURAL_CUES.has(prev) || /^\d+$/.test(prev));
    out = out.filter((k) => k !== (plural ? 'indefSg' : 'indefPl'));
  }
  // "uppmuntran", "hemlängtan": indefinite after en/min/lite/stor or a genitive, definite first in the sentence,
  // otherwise unknown, and an option must then have one form for both ("Lite kopparn" is never offered).
  if (out.includes('indefSg') && out.includes('defSg')) {
    // A name in definite form ("Parisavtalet", "Kulturrevolutionen") is always definite.
    if (prev === null || /^[A-ZÅÄÖ]/.test(lemma)) out = out.filter((k) => k !== 'indefSg');
    else if (INDEF_CUES.has(prev) || /s$/.test(prev)) out = out.filter((k) => k !== 'defSg');
  }
  // An imperative opens the sentence ("Kör koden", "Slösa inte"); anywhere else it is the other form.
  if (out.includes('imperative') && out.length > 1) out = prev === null ? ['imperative'] : out.filter((k) => k !== 'imperative');
  if (out.includes('supine') && out.includes('pastParticiple')) out = out.filter((k) => k !== (prev !== null && ['har', 'hade', 'ha', 'haft', 'hava'].includes(prev) ? 'pastParticiple' : 'supine'));
  if (out.includes('common') && out.includes('neuter')) out = out.filter((k) => k !== (prev !== null && NEUTER_CUES.has(prev) ? 'common' : 'neuter'));
  return out;
}

export function findFormInSentence(sentence: string, entry: VocabularyEntry): { start: number; end: number; formKey: string | null; formKeys: string[] } | null {
  const tokens = tokenize(sentence).filter((t) => t.isWord);
  const forms = inflectionForms(entry.inflection);
  const formKeyOf = (surface: string): string | null => {
    const s = surface.toLowerCase();
    for (const f of forms) {
      const plain = f.key === 'indefSg' && entry.inflection.kind === 'noun' ? entry.inflection.indefSg : f.form;
      if (plain.toLowerCase() === s || acceptedForms(entry.inflection, f.key).some((x) => x.toLowerCase() === s)) return f.key;
    }
    return s === entry.lemma.toLowerCase() ? 'lemma' : null;
  };
  // Every form the surface could be ("fönster" is both indefSg and indefPl, "slösa" both infinitive and imperative).
  const formKeysOf = (surface: string): string[] => {
    const s = surface.toLowerCase();
    const keys = forms
      .filter((f) => {
        const plain = f.key === 'indefSg' && entry.inflection.kind === 'noun' ? entry.inflection.indefSg : f.form;
        return plain.toLowerCase() === s || acceptedForms(entry.inflection, f.key).some((x) => x.toLowerCase() === s);
      })
      .map((f) => f.key);
    return keys.length ? keys : s === entry.lemma.toLowerCase() ? ['lemma'] : [];
  };
  const wordsInLemma = entry.lemma.split(' ').length;
  for (let i = 0; i + wordsInLemma <= tokens.length; i++) {
    const span = tokens.slice(i, i + wordsInLemma);
    const surface = sentence.slice(span[0]!.start, span[span.length - 1]!.end);
    if (allForms(entry).includes(surface.toLowerCase())) {
      const prev = i > 0 ? tokens[i - 1]!.text.toLowerCase() : null;
      return { start: span[0]!.start, end: span[span.length - 1]!.end, formKey: formKeyOf(surface), formKeys: resolveFormKeys(formKeysOf(surface), prev, entry.lemma) };
    }
  }
  return null;
}

export function formOf(infl: Inflection, key: string | null, lemma: string): string | null {
  if (key === null || key === 'lemma') return lemma;
  if (infl.kind === 'noun' && key === 'indefSg') return infl.indefSg;
  const v = (infl as Record<string, unknown>)[key];
  return typeof v === 'string' ? v : null;
}

/**
 * The form of another word that matches every form the target's surface could be. When the target is
 * ambiguous ("två fönster", "slösa inte", "det kul"), an option must be ambiguous in the same way, or
 * its form gives the answer away ("50 kudde", "rinna inte"). Null if the word has no such form.
 */
export function formFor(infl: Inflection, keys: string[], lemma: string): string | null {
  if (keys.length === 0) return formOf(infl, null, lemma);
  const all = keys.map((k) => formOf(infl, k, lemma));
  return all.every((f) => f !== null && f === all[0]) ? all[0]! : null;
}

/** Do two senses belong to the same topic? Then one may fit the other's sentence just as well. */
function sameTopic(a: LexRef, b: LexRef): boolean {
  const ta = new Set(a.sense.tags ?? []);
  return (b.sense.tags ?? []).some((t) => ta.has(t));
}

export function genContextChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const rng = createRng(ctx.seed + 2);
  for (const ex of ref.sense.examples) {
    if (noGap(ref.sense.id, ex.sv)) continue; // reviewed: no option would be both grammatical and impossible
    const hit = findFormInSentence(ex.sv, ref.entry);
    if (!hit) continue;
    const surface = ex.sv.slice(hit.start, hit.end);
    const keepCase = (w: string) => (surface[0] === surface[0]!.toUpperCase() ? w[0]!.toUpperCase() + w.slice(1) : w);
    const sameGender = (r: LexRef) =>
      ref.entry.inflection.kind !== 'noun' || (r.entry.inflection.kind === 'noun' && r.entry.inflection.gender === ref.entry.inflection.gender);
    // Same word class, same form AND (for nouns) same gender, so grammar never gives the answer away.
    const sameForm = (r: LexRef) => r.entry.pos === ref.entry.pos && sameGender(r) && formFor(r.entry.inflection, hit.formKeys, r.entry.lemma) !== null;
    // Distractors come from OTHER topics, so only the target fits the sentence
    // ("Det ligger leksaker på ___": not säng/bord, which would also fit).
    // Different words can share a form (mod/mode → modet), so options are de-duplicated by label.
    const seenLabels = new Set([surface.toLowerCase()]);
    // Produktägaren 20 december: every option fits grammatically, only one fits logically. A reviewed
    // sentence carries its own wrong options (the sentence bank); they are used first.
    const reviewed = (reviewedWrong(ref.sense.id, ex.sv) ?? []).map((id) => ctx.repo.getLex(id)).filter((r): r is LexRef => !!r && sameForm(r));
    const chosen = reviewed.length >= learnConfig.choiceCount - 1 ? shuffle(reviewed, rng)
      : [...reviewed, ...distractors(ref, ctx, learnConfig.choiceCount + 2, rng, (r) => sameForm(r) && !sameTopic(ref, r) && !reviewed.includes(r))];
    const wrong = chosen
      .map((w) => ({ senseId: w.sense.id, label: keepCase(formFor(w.entry.inflection, hit.formKeys, w.entry.lemma)!), lang: 'sv' as const }))
      .filter((o) => !seenLabels.has(o.label.toLowerCase()) && !!seenLabels.add(o.label.toLowerCase()))
      .slice(0, learnConfig.choiceCount - 1);
    if (wrong.length < 2) continue;
    const { options, correctIndex } = assemble({ senseId: ref.sense.id, label: keepCase(surface), lang: 'sv' }, wrong, rng);
    return {
      type: 'context_choice', senseId: ref.sense.id, dimension: 'meaning',
      prompt: `${ex.sv.slice(0, hit.start)}＿＿＿${ex.sv.slice(hit.end)}`, promptLang: 'sv',
      instructionSv: 'Vilket ord passar i meningen?', instructionJa: '{文|ぶん}に{合|あ}う{言葉|ことば}はどれですか。',
      options, correctIndex,
      // The Japanese translation would give the answer away – it is a hint and shown with the result.
      hint: { text: ex.ja, lang: 'ja' },
      explanation: { text: ex.sv, lang: 'sv' },
      note: { text: ex.ja, lang: 'ja' },
    };
  }
  return null;
}

export function genSynonymChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const cmp = ctx.repo.comparisonsForSense(ref.sense.id)[0];
  if (!cmp) return null;
  const rng = createRng(ctx.seed + 3);
  const item = cmp.items.find((i) => i.senseId === ref.sense.id)!;
  const opts: ChoiceOption[] = cmp.items.map((i) => ({ senseId: i.senseId, label: ctx.repo.getLex(i.senseId)!.entry.lemma, lang: 'sv' }));
  const correct = opts.find((o) => o.senseId === ref.sense.id)!;
  const options = shuffle(opts, rng);
  return {
    type: 'synonym_choice', senseId: ref.sense.id, dimension: 'meaning',
    prompt: item.noteSv, promptLang: 'sv', subPrompt: item.noteJa, subPromptLang: 'ja',
    instructionSv: 'Vilket av de närliggande orden passar beskrivningen bäst?', instructionJa: '{説明|せつめい}にいちばん{合|あ}う{言葉|ことば}はどれですか。',
    options, correctIndex: options.indexOf(correct),
    hint: { text: cmp.summaryJa, lang: 'ja' },
    explanation: { text: `${item.exampleSv}`, lang: 'sv' },
    comparisonId: cmp.id,
  };
}

export function genSpelling(ref: SenseRef, ctx: GenContext): TypedExercise {
  void ctx;
  const e = ref.entry;
  const accepted = e.inflection.kind === 'noun' ? [e.lemma, `${e.inflection.gender} ${e.lemma}`] : [e.lemma];
  return {
    optionalPrefixes: ['att', 'en', 'ett'], // 1.4.1: "att springa", "ett hus" are never wrong
    type: 'spelling', senseId: ref.sense.id, dimension: 'spelling', pos: ref.entry.pos,
    ...(imageFor(ref.sense.id) ? { image: ref.sense.id } : {}),
    prompt: maskAnswer(ref.sense.ja, ref.entry), promptLang: 'ja', subPrompt: maskAnswer(ref.sense.defJa, ref.entry), subPromptLang: 'ja',
    instructionSv: 'Skriv ordet på svenska.',
    instructionJa: 'スウェーデン{語|ご}で{書|か}いてください。',
    accepted,
    otherForms: allForms(e).filter((f) => !accepted.map((a) => a.toLowerCase()).includes(f)),
    hint: `Börjar på ”${e.lemma.slice(0, 1)}” · ${e.lemma.replace(/ /g, '').length} bokstäver`,
    explanation: { text: e.inflection.kind === 'noun' ? `${e.inflection.gender} ${e.lemma}` : e.lemma, lang: 'sv' },
  };
}

/**
 * Plan 19 december (B11, "en rak översättning som japanskan-appen"): the Swedish word is shown and its Japanese
 * translation is written. Every alternative of the gloss counts, in kanji or in kana (the reading in the
 * furigana), without the parenthesised notes.
 */
export function genMeaningWrite(ref: SenseRef, ctx: GenContext): TypedExercise | null {
  void ctx;
  const accepted = japaneseAnswers(ref.sense.ja);
  if (!accepted.length) return null;
  const e = ref.entry;
  const first = glossAlternatives(ref.sense.ja)[0]!;
  return {
    type: 'meaning_write', senseId: ref.sense.id, dimension: 'meaning', pos: e.pos, answerLang: 'ja',
    prompt: e.inflection.kind === 'noun' ? `${e.inflection.gender} ${e.lemma}` : e.inflection.kind === 'verb' ? `att ${e.lemma}` : e.lemma, promptLang: 'sv',
    instructionSv: 'Skriv ordet på japanska.',
    instructionJa: '{日本語|にほんご}で{書|か}いてください。',
    accepted,
    otherForms: [],
    optionalPrefixes: [],
    hint: `Börjar på ”${first.kana.slice(0, 1)}” · ${[...first.kana].length} kana`,
    explanation: { text: ref.sense.ja, lang: 'ja' },
  };
}

/** The alternatives of a Japanese gloss ("{険|けわ}しい、{急|きゅう}な（{坂|さか}）"), each in kanji and in kana. */
export function glossAlternatives(ja: string): { kanji: string; kana: string }[] {
  return ja
    .replace(/[（(][^）)]*[）)]/g, '')
    .split(/[、，,；;／/]/)
    .map((part) => ({ kanji: part.replace(/\{([^|}]*)\|[^}]*\}/g, '$1').trim(), kana: part.replace(/\{[^|}]*\|([^}]*)\}/g, '$1').trim() }))
    .filter((a) => a.kanji.length > 0);
}

export function japaneseAnswers(ja: string): string[] {
  return [...new Set(glossAlternatives(ja).flatMap((a) => [a.kanji, a.kana]))];
}

type InflectionTarget = { key: string; frame: [string, string] };

/**
 * Natural sentence frames in which exactly ONE form fits – no grammar terms.
 *   noun:  "Jag tänker på den/det ___."  "… på två ___."  "… på de ___."
 *   verb:  "Hon ___ (complement) nu."  "… i går."  "Hon har ___ …"
 *   adj:   "Det är ___."  "De är ___."  "Den här är ___ än den där."
 * A sense may override the verb subject/complement (`frame`), e.g. "Isen" for smälta.
 */
function inflectionTargets(e: Pick<VocabularyEntry, 'inflection' | 'lemma' | 'pos'>, frame?: { subject?: string; complement?: string }): InflectionTarget[] {
  const i = e.inflection;
  switch (i.kind) {
    case 'noun': {
      const art = i.gender === 'en' ? 'den' : 'det';
      return [
        { key: 'defSg', frame: [`Jag tänker på ${art} `, '.'] },
        ...(i.indefPl ? [{ key: 'indefPl', frame: ['Jag tänker på två ', '.'] as [string, string] }] : []),
        ...(i.defPl ? [{ key: 'defPl', frame: ['Jag tänker på de ', '.'] as [string, string] }] : []),
      ];
    }
    case 'verb': {
      const subject = frame?.subject ?? 'Hon';
      const c = frame?.complement ? ` ${frame.complement}` : '';
      return [
        { key: 'present', frame: [`${subject} `, `${c} nu.`] },
        { key: 'past', frame: [`${subject} `, `${c} i går.`] },
        { key: 'supine', frame: [`${subject} har `, `${c}.`] },
      ];
    }
    case 'adjective':
      if (i.indeclinable) return [];
      return [
        { key: 'neuter', frame: ['Det är ', '.'] },
        { key: 'plural', frame: ['De är ', '.'] },
        ...(i.comparative ? [{ key: 'comparative', frame: ['Den här är ', ' än den där.'] as [string, string] }] : []),
      ];
    default:
      return [];
  }
}

export function hasInflectionExercise(e: Pick<VocabularyEntry, 'inflection' | 'lemma' | 'pos'>): boolean {
  return inflectionTargets(e).length > 0;
}

/** All frames for a sense (used by the content validator and tests). */
export function inflectionFramesFor(ref: SenseRef): { key: string; sentence: string; accepted: string[] }[] {
  return inflectionTargets(ref.entry, ref.sense.frame).map((t) => {
    const accepted = acceptedForms(ref.entry.inflection, t.key);
    return { key: t.key, sentence: `${t.frame[0]}${accepted[0]}${t.frame[1]}`, accepted };
  });
}

export function genInflection(ref: SenseRef, ctx: GenContext): TypedExercise | null {
  const e = ref.entry;
  const targets = inflectionTargets(e, ref.sense.frame);
  if (!targets.length) return null;
  const rng = createRng(ctx.seed + 4);
  const t = targets[Math.floor(rng() * targets.length)]!;
  const accepted = acceptedForms(e.inflection, t.key);
  return {
    type: 'inflection', senseId: ref.sense.id, dimension: 'inflection',
    prompt: lemmaLabel(e), promptLang: 'sv',
    subPrompt: ref.sense.ja, subPromptLang: 'ja',
    instructionSv: 'Skriv ordet i den form som passar i meningen.',
    instructionJa: '{文|ぶん}に{合|あ}う{形|かたち}で{書|か}いてください。',
    frame: t.frame,
    accepted,
    otherForms: allForms(e).filter((f) => !accepted.map((a) => a.toLowerCase()).includes(f)),
    hint: `Börjar på ”${accepted[0]!.slice(0, Math.min(3, accepted[0]!.length - 1))}…”`,
    explanation: { text: inflectionForms(e.inflection).map((f) => f.form).join(' – '), lang: 'sv' },
  };
}

/** Wrong options for a picture exercise: only senses whose picture can never be mistaken for the target (see content/images). */
function imageDistractors(ref: SenseRef, ctx: GenContext, rng: () => number): LexRef[] | null {
  if (!quizImageFor(ref.sense.id)) return null;
  const wrong = distractors(ref, ctx, learnConfig.choiceCount - 1, rng, (r) => imageDistractorAllowed(ref.sense.id, r.sense.id));
  return wrong.length < learnConfig.choiceCount - 1 ? null : wrong;
}

/** Picture → word (0.6). */
export function genImageChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const rng = createRng(ctx.seed + 5);
  const wrong = imageDistractors(ref, ctx, rng);
  if (!wrong) return null;
  const { options, correctIndex } = assemble(
    { senseId: ref.sense.id, label: lemmaLabel(ref.entry), lang: 'sv' },
    wrong.map((w) => ({ senseId: w.sense.id, label: lemmaLabel(w.entry), lang: 'sv' as const })),
    rng,
  );
  return {
    type: 'image_choice', senseId: ref.sense.id, dimension: 'meaning', pos: ref.entry.pos, image: ref.sense.id,
    // The Japanese word is shown under the picture (product owner 0.16): some pictures are hard to read alone.
    prompt: ref.sense.ja, promptLang: 'ja',
    instructionSv: 'Vilket ord passar till bilden?', instructionJa: '{絵|え}に{合|あ}う{言葉|ことば}はどれですか。',
    options, correctIndex,
    explanation: { text: ref.sense.defJa || ref.sense.ja, lang: 'ja' },
    note: { text: ref.sense.examples[0]!.sv, lang: 'sv' },
  };
}

/** Word → picture (0.6). */
export function genImagePick(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const rng = createRng(ctx.seed + 6);
  const wrong = imageDistractors(ref, ctx, rng);
  if (!wrong) return null;
  const opt = (r: LexRef): ChoiceOption => ({ senseId: r.sense.id, label: lemmaLabel(r.entry), lang: 'sv', image: r.sense.id, ja: r.sense.ja });
  const { options, correctIndex } = assemble(opt(ref), wrong.map(opt), rng);
  return {
    type: 'image_pick', senseId: ref.sense.id, dimension: 'meaning', pos: ref.entry.pos,
    prompt: lemmaLabel(ref.entry), promptLang: 'sv',
    instructionSv: 'Vilken bild passar till ordet?', instructionJa: '{言葉|ことば}に{合|あ}う{絵|え}はどれですか。',
    options, correctIndex,
    explanation: { text: ref.sense.ja, lang: 'ja' },
    note: { text: ref.sense.examples[0]!.sv, lang: 'sv' },
  };
}

/** Listening 1 (1.0): the word is read aloud → choose its Japanese meaning. */
export function genListenChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  if (!ctx.canListen) return null;
  const rng = createRng(ctx.seed + 11);
  const wrong = distractors(ref, ctx, learnConfig.choiceCount - 1, rng);
  if (wrong.length < 2) return null;
  const { options, correctIndex } = assemble(
    { senseId: ref.sense.id, label: ref.sense.ja, lang: 'ja' },
    wrong.map((w) => ({ senseId: w.sense.id, label: w.sense.ja, lang: 'ja' as const })),
    rng,
  );
  return {
    type: 'listen_choice', senseId: ref.sense.id, dimension: 'meaning',
    listen: spokenLemma(ref.entry), prompt: '', promptLang: 'sv',
    instructionSv: 'Lyssna. Vad betyder ordet?', instructionJa: '{聞|き}いてください。どういう{意味|いみ}ですか。',
    options, correctIndex,
    hint: { text: ref.sense.defSv ? maskAnswer(ref.sense.defSv, ref.entry) : ref.sense.examples[0]!.sv, lang: 'sv' },
  };
}

/** Listening 2 (1.0): an example sentence is read aloud → choose its Japanese translation. The wrong
 * translations come from the session's other words and are about as long as the right one, so that
 * the length never gives the answer away (japanska appen: "gissning ska inte löna sig"). */
export function genListenSentence(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  if (!ctx.canListen) return null;
  const rng = createRng(ctx.seed + 13);
  const ex = ref.sense.examples[ref.sense.examples.length > 1 ? Math.floor(rng() * 2) : 0]!;
  const conflicts = conflictsWith(ref);
  const seen = new Set<string>([ex.ja]);
  const cands: { senseId: string; ja: string }[] = [];
  for (const id of ctx.poolSenseIds) {
    const full = ctx.repo.getSense(id);
    const lex = ctx.repo.getLex(id);
    if (!full || !lex || conflicts(lex)) continue;
    for (const e of full.sense.examples) if (!seen.has(e.ja)) { seen.add(e.ja); cands.push({ senseId: id, ja: e.ja }); }
  }
  const len = (t: string) => stripFurigana(t).length;
  const target = len(ex.ja);
  const close = shuffle(cands, rng).sort((a, b) => Math.abs(len(a.ja) - target) - Math.abs(len(b.ja) - target));
  const picked: typeof cands = [];
  const usedSenses = new Set<string>();
  for (const c of close) {
    if (picked.length >= learnConfig.choiceCount - 1) break;
    if (usedSenses.has(c.senseId)) continue;
    usedSenses.add(c.senseId);
    picked.push(c);
  }
  if (picked.length < 2) return null;
  const { options, correctIndex } = assemble(
    { senseId: ref.sense.id, label: ex.ja, lang: 'ja' },
    picked.map((c) => ({ senseId: c.senseId, label: c.ja, lang: 'ja' as const })),
    rng,
  );
  return {
    type: 'listen_sentence', senseId: ref.sense.id, dimension: 'meaning',
    listen: ex.sv, prompt: '', promptLang: 'sv',
    instructionSv: 'Lyssna. Vad betyder meningen?', instructionJa: '{聞|き}いてください。{文|ぶん}の{意味|いみ}はどれですか。',
    options, correctIndex,
    hint: { text: lemmaLabel(ref.entry), lang: 'sv' },
    example: { sv: ex.sv, ja: ex.ja },
  };
}

/** Drag each word to its meaning (1.0): the word and up to three of the batch's other words. */
export function genMatch(ref: SenseRef, ctx: GenContext): MatchExercise | null {
  const rng = createRng(ctx.seed + 17);
  const words: LexRef[] = [ref];
  const glosses = new Set(glossSet(ref));
  const lemmas = new Set([ref.entry.lemma]);
  for (const id of ctx.partners ?? []) {
    if (words.length >= 4) break;
    const r = ctx.repo.getLex(id);
    if (!r || lemmas.has(r.entry.lemma)) continue;
    const g = glossSet(r);
    if ([...g].some((x) => glosses.has(x))) continue;
    for (const x of g) glosses.add(x);
    lemmas.add(r.entry.lemma);
    words.push(r);
  }
  if (words.length < 3) return null;
  return {
    type: 'match', senseId: ref.sense.id, dimension: 'meaning',
    instructionSv: 'Para ihop orden med deras betydelse', instructionJa: '{言葉|ことば}と{意味|いみ}を{組|く}み{合|あ}わせてください。',
    words: shuffle(words, rng).map((w) => ({ senseId: w.sense.id, label: lemmaLabel(w.entry) })),
    meanings: shuffle(words, rng).map((w) => ({ senseId: w.sense.id, label: w.sense.ja })),
  };
}

/** en or ett for four nouns (1.1): the word and three of the session's other nouns where the choice exists. */
export function genGender(ref: SenseRef, ctx: GenContext): GenderExercise | null {
  if (!canChooseGender(ref.entry)) return null;
  const rng = createRng(ctx.seed + 19);
  const words: LexRef[] = [ref];
  const lemmas = new Set([ref.entry.lemma]);
  for (const id of ctx.partners ?? []) {
    if (words.length >= 4) break;
    const r = ctx.repo.getLex(id);
    if (!r || lemmas.has(r.entry.lemma) || !canChooseGender(r.entry)) continue;
    lemmas.add(r.entry.lemma);
    words.push(r);
  }
  if (words.length < 4) return null;
  return {
    type: 'gender_choice', senseId: ref.sense.id, dimension: 'meaning',
    instructionSv: 'En eller ett? Välj för varje ord', instructionJa: 'en ですか、ett ですか。それぞれ{選|えら}んでください。',
    words: shuffle(words, rng).map((w) => ({ senseId: w.sense.id, label: w.entry.lemma, gender: (w.entry.inflection as { gender: 'en' | 'ett' }).gender, ja: w.sense.ja })),
  };
}

/** 1.5 (P3): dictation – the word is read aloud and written. The meaning is the hint (homophones). */
export function genDictation(ref: SenseRef, ctx: GenContext): TypedExercise | null {
  if (!ctx.canListen) return null;
  const base = genSpelling(ref, ctx);
  const e = ref.entry;
  return {
    ...base,
    type: 'dictation',
    image: undefined,
    listen: spokenLemma(e),
    prompt: '', promptLang: 'sv', subPrompt: undefined, subPromptLang: undefined,
    instructionSv: 'Lyssna och skriv ordet.',
    instructionJa: '{聞|き}いて、{言葉|ことば}を{書|か}いてください。',
    hint: `${stripFurigana(ref.sense.ja)} · börjar på ”${e.lemma.slice(0, 1)}”`,
  };
}

/**
 * 1.5 (P5): write the missing word of an example sentence in the form the sentence needs. The Japanese
 * translation is the prompt; only for words that are already mature (engine: three weeks' stability).
 */
export function genSentenceWrite(ref: SenseRef, ctx: GenContext): TypedExercise | null {
  void ctx;
  for (const ex of ref.sense.examples) {
    const hit = findFormInSentence(ex.sv, ref.entry);
    if (!hit) continue;
    const surface = ex.sv.slice(hit.start, hit.end);
    const before = ex.sv.slice(0, hit.start);
    const after = ex.sv.slice(hit.end);
    // A sentence that is only the word gives nothing to work with.
    if (!before.trim() && !after.replace(/[.!?]/g, '').trim()) continue;
    const accepted = [surface];
    return {
      type: 'sentence_write', senseId: ref.sense.id, dimension: 'spelling', pos: ref.entry.pos,
      prompt: ex.ja, promptLang: 'ja',
      instructionSv: 'Skriv ordet som fattas, i rätt form.',
      instructionJa: '{文|ぶん}に{合|あ}う{形|かたち}で、{足|た}りない{言葉|ことば}を{書|か}いてください。',
      frame: [before, after],
      accepted,
      otherForms: allForms(ref.entry).filter((f) => f !== surface.toLowerCase()),
      hint: `Grundform: ${ref.entry.lemma}`,
      explanation: { text: ex.sv, lang: 'sv' },
    };
  }
  return null;
}

/** 1.5 (P6): en or ett for one noun in the review. The Japanese meaning is shown, so it is about the gender only. */
export function genArticleChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  if (!canChooseGender(ref.entry) || ref.entry.inflection.kind !== 'noun') return null;
  const rng = createRng(ctx.seed + 23);
  const lemma = ref.entry.lemma;
  const right = ref.entry.inflection.gender;
  const other = right === 'en' ? 'ett' : 'en';
  const { options, correctIndex } = assemble({ senseId: ref.sense.id, label: `${right} ${lemma}`, lang: 'sv' }, [{ senseId: null, label: `${other} ${lemma}`, lang: 'sv' }], rng);
  // The options always read "en …" before "ett …", so the order never hints.
  const ordered = [...options].sort((a, b) => a.label.localeCompare(b.label, 'sv'));
  return {
    type: 'article_choice', senseId: ref.sense.id, dimension: 'inflection', pos: ref.entry.pos,
    prompt: lemma, promptLang: 'sv', subPrompt: ref.sense.ja, subPromptLang: 'ja',
    instructionSv: 'En eller ett?', instructionJa: 'en ですか、ett ですか。',
    options: ordered, correctIndex: ordered.indexOf(options[correctIndex]!),
    explanation: { text: ref.sense.examples[0]?.sv ?? `${right} ${lemma}`, lang: 'sv' },
  };
}

/**
 * 1.18 (del 2, P6): which preposition goes with the word. Taken from the word's own examples: a noun with the
 * preposition right in front of it ("Det ligger leksaker på golvet"), a verb with the preposition right after it
 * ("Jag tänker på dig"). The other options are the prepositions most often mixed up with it.
 */
const PREPS = ['på', 'i', 'vid', 'till', 'av', 'om', 'med', 'för', 'från', 'hos'] as const;
const PREP_CONFUSED: Record<string, string[]> = {
  på: ['i', 'vid', 'till'], i: ['på', 'vid', 'till'], vid: ['på', 'i', 'hos'], till: ['på', 'i', 'för'],
  av: ['från', 'med', 'om'], om: ['på', 'för', 'av'], med: ['av', 'hos', 'för'], för: ['till', 'om', 'åt'],
  från: ['av', 'till', 'ur'], hos: ['vid', 'på', 'med'],
};
/** Only a preposition the dictionary itself ties to the word (a collocation or the usage note), so that the
 *  question tests a fixed expression ("på golvet") and not one of several prepositions that would all fit. */
function fixedWith(ref: SenseRef, prep: string): boolean {
  const stem = ref.entry.lemma.toLowerCase().slice(0, Math.max(3, Math.min(5, ref.entry.lemma.length - 1)));
  const has = (t: string | undefined) => !!t && t.toLowerCase().split(/[\s,.;:()–]+/).includes(prep) && t.toLowerCase().includes(stem);
  return (ref.sense.collocations ?? []).some(has) || has(ref.sense.usageNote?.sv);
}
export function prepositionFrame(ref: SenseRef): { ex: { sv: string; ja: string }; at: number; prep: string } | null {
  if (ref.entry.lemma.includes(' ')) return null;
  const verb = ref.entry.pos === 'verb';
  if (!verb && ref.entry.pos !== 'noun') return null;
  for (const ex of ref.sense.examples) {
    const hit = findFormInSentence(ex.sv, ref.entry);
    if (!hit) continue;
    const words = tokenize(ex.sv).filter((t) => t.isWord);
    const i = words.findIndex((t) => t.start === hit.start);
    const p = verb ? words[i + 1] : words[i - 1];
    if (!p || (verb && p.start < hit.end)) continue;
    const prep = ex.sv.slice(p.start, p.end);
    if (!(PREPS as readonly string[]).includes(prep) || !fixedWith(ref, prep)) continue;
    return { ex, at: p.start, prep };
  }
  return null;
}
export function genPrepositionChoice(ref: SenseRef, ctx: GenContext): ChoiceExercise | null {
  const f = prepositionFrame(ref);
  if (!f) return null;
  const rng = createRng(ctx.seed + 29);
  const wrong = (PREP_CONFUSED[f.prep] ?? []).slice(0, 2).map((w) => ({ senseId: null, label: w, lang: 'sv' as const }));
  const { options, correctIndex } = assemble({ senseId: ref.sense.id, label: f.prep, lang: 'sv' }, wrong, rng);
  return {
    type: 'preposition_choice', senseId: ref.sense.id, dimension: 'meaning', pos: ref.entry.pos,
    prompt: `${f.ex.sv.slice(0, f.at)}＿＿＿${f.ex.sv.slice(f.at + f.prep.length)}`, promptLang: 'sv',
    instructionSv: 'Vilken preposition passar?', instructionJa: '{合|あ}う{前置詞|ぜんちし}はどれですか。',
    options, correctIndex,
    hint: { text: f.ex.ja, lang: 'ja' },
    explanation: { text: f.ex.sv, lang: 'sv' },
    note: { text: f.ex.ja, lang: 'ja' },
  };
}

/**
 * 1.5 (P7): "Träna paret" – three sentences where the learner chooses between two words they mix up. Each
 * sentence is an example of one of the two; the other is offered in the same form where it has one.
 */
export function genPairDrill(a: string, b: string, repo: ContentRepository, count = 3): ChoiceExercise[] {
  const refA = repo.getSense(a), refB = repo.getSense(b);
  if (!refA || !refB) return [];
  const make = (target: SenseRef, other: SenseRef, ex: { sv: string; ja: string }): ChoiceExercise | null => {
    const hit = findFormInSentence(ex.sv, target.entry);
    if (!hit) return null;
    const surface = ex.sv.slice(hit.start, hit.end);
    const keepCase = (w: string) => (surface[0] === surface[0]!.toUpperCase() ? w[0]!.toUpperCase() + w.slice(1) : w);
    const otherForm = other.entry.pos === target.entry.pos ? formOf(other.entry.inflection, hit.formKey, other.entry.lemma) : null;
    const otherLabel = keepCase(otherForm ?? other.entry.lemma);
    if (otherLabel.toLowerCase() === surface.toLowerCase()) return null;
    const options: ChoiceOption[] = [{ senseId: target.sense.id, label: keepCase(surface), lang: 'sv' }, { senseId: other.sense.id, label: otherLabel, lang: 'sv' }]
      .sort((x, y) => x.label.localeCompare(y.label, 'sv')) as ChoiceOption[];
    return {
      type: 'context_choice', senseId: target.sense.id, dimension: 'meaning', pos: target.entry.pos,
      prompt: `${ex.sv.slice(0, hit.start)}＿＿＿${ex.sv.slice(hit.end)}`, promptLang: 'sv',
      instructionSv: 'Vilket av de två orden passar?', instructionJa: 'どちらの{言葉|ことば}が{合|あ}いますか。',
      options, correctIndex: options.findIndex((o) => o.senseId === target.sense.id),
      hint: { text: ex.ja, lang: 'ja' },
      explanation: { text: ex.sv, lang: 'sv' },
      note: { text: ex.ja, lang: 'ja' },
    };
  };
  const fromA = refA.sense.examples.map((ex) => make(refA, refB, ex)).filter((x): x is ChoiceExercise => !!x);
  const fromB = refB.sense.examples.map((ex) => make(refB, refA, ex)).filter((x): x is ChoiceExercise => !!x);
  const out: ChoiceExercise[] = [];
  for (let i = 0; out.length < count && (i < fromA.length || i < fromB.length); i++) {
    if (fromA[i]) out.push(fromA[i]!);
    if (out.length < count && fromB[i]) out.push(fromB[i]!);
  }
  return out;
}

const GENERATORS: Record<ExerciseType, (ref: SenseRef, ctx: GenContext) => ExerciseInstance | null> = {
  meaning_choice: genMeaningChoice,
  reverse_choice: genReverseChoice,
  context_choice: genContextChoice,
  synonym_choice: genSynonymChoice,
  image_choice: genImageChoice,
  image_pick: genImagePick,
  listen_choice: genListenChoice,
  listen_sentence: genListenSentence,
  match: genMatch,
  gender_choice: genGender,
  spelling: genSpelling,
  inflection: genInflection,
  dictation: genDictation,
  sentence_write: genSentenceWrite,
  article_choice: genArticleChoice,
  preposition_choice: genPrepositionChoice,
  meaning_write: genMeaningWrite,
};

const FALLBACK: ExerciseType[] = ['reverse_choice', 'meaning_choice'];
/** Without a voice (or with "Kan inte lyssna nu") a listening exercise becomes the matching reading exercise. */
const LISTEN_FALLBACK: ExerciseType[] = ['meaning_choice', 'reverse_choice'];

/** Generate an exercise; falls back to a simpler meaning exercise if the requested type is not applicable. */
export function generateExercise(type: ExerciseType, senseId: string, ctx: GenContext): ExerciseInstance | null {
  const found = ctx.repo.getSense(senseId);
  if (!found) return null;
  // Meningsbanken: the repetition hands over the sentences picked for the word's stability.
  const own = ctx.examples?.[senseId];
  const ref: SenseRef = own?.length ? { ...found, sense: { ...found.sense, examples: own } } : found;
  const seeded = { ...ctx, seed: ctx.seed ^ hashString(senseId + type) };
  const first = GENERATORS[type](ref, seeded);
  if (first) return first;
  // 1.5: a writing or inflection variant that does not apply falls back to its plain form, not to a choice.
  if (type === 'dictation' || type === 'sentence_write') return GENERATORS.spelling(ref, seeded);
  if (type === 'meaning_write') { const x = GENERATORS.reverse_choice(ref, seeded); if (x) return x; }
  if (type === 'article_choice') { const x = GENERATORS.inflection(ref, seeded); if (x) return x; }
  for (const fb of LISTEN_TYPES.includes(type) ? LISTEN_FALLBACK : FALLBACK) {
    const x = GENERATORS[fb](ref, seeded);
    if (x) return x;
  }
  return null;
}
