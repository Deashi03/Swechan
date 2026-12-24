/**
 * Kapiteltexterna (planen "Kapitelprov per underämne", del 2, från 24 december).
 *
 * npm run chapters:texts -- --brief R06-A03.1 [R01-A01 …]   underlaget för att skriva texten: kapitlets moduler, ord
 *                                                            (med japanska) och de ordformer som är kända vid provet
 *                                                            (skrivs till tools/production/chapterTexts/brief/)
 * npm run chapters:texts -- --brief-all                      underlag för alla 220 kapitel
 * npm run chapters:texts -- --check [kapitel-ID …]           kontrollerar texterna i src/content/data/chapterTexts/ (CI)
 * npm run chapters:texts -- --status                         hur många kapitel som har text
 *
 * Krav (beslut B3, ordförrådskontrollen): 400–600 ord, exakt 8 läsfrågor, minst 12 av kapitlets ord i texten, och
 * noll okända ordformer vid provets plats på den frysta vägen (grundord + allt som lärts ut till och med kapitlets
 * sista modul, i båda systemen). Furigana kontrolleras i de japanska förklaringarna.
 */
import fs from 'node:fs';
import chaptersJson from '../../src/content/data/tracks/chapters.json';
import orderJson from '../../src/content/data/tracks/order.json';
import { ChapterFile, ChapterIndex, frozenSequence, type SubjectChapter } from '../../src/content/chapters';
import { ChapterText } from '../../src/content/chapterTexts';
import { checkFurigana } from '../../src/content/furigana';
import { allForms, tokenize } from '../../src/content/morphology';
import { TrackOrderFile } from '../../src/content/tracks';
import { VocabularyChecker } from '../../src/content/vocabularyCheck';
import { args, loadAll } from './_shared';

const DIR = 'src/content/data/chapterTexts';
const BRIEF = 'tools/production/chapterTexts/brief';
export const WORDS_MIN = 400;
export const WORDS_MAX = 600;
export const QUESTIONS = 8;
export const CHAPTER_WORDS_MIN = 12;

const a = args();
const { repo, core } = loadAll();
const file = ChapterFile.parse(chaptersJson);
const index = new ChapterIndex(file);
const seq = frozenSequence(TrackOrderFile.parse(orderJson));
const rank = new Map(seq.map((id, i) => [id, i]));
const checker = new VocabularyChecker(core);

/** Every form taught up to and including module `upTo` on the frozen path. Built incrementally. */
const knownAt = (() => {
  const cache: { i: number; known: Set<string> } = { i: -1, known: new Set() };
  return (upTo: number): Set<string> => {
    if (upTo < cache.i) { cache.i = -1; cache.known = new Set(); }
    for (let i = cache.i + 1; i <= upTo; i++) {
      for (const w of repo.getModule(seq[i]!)?.words ?? []) {
        const ref = repo.getSense(w.senseId);
        if (ref) for (const f of allForms(ref.entry)) cache.known.add(f.toLowerCase());
      }
    }
    cache.i = Math.max(cache.i, upTo);
    return new Set(cache.known);
  };
})();

const lastRank = (c: SubjectChapter) => rank.get(c.modules.at(-1)!)!;
const chapterSenseIds = (c: SubjectChapter) => [...new Set(c.modules.flatMap((m) => repo.getModule(m)?.words.map((w) => w.senseId) ?? []))];
const wordCount = (t: string) => tokenize(t).filter((x) => x.isWord).length;

function brief(c: SubjectChapter) {
  const senses = chapterSenseIds(c).map((id) => {
    const ref = repo.getSense(id)!;
    const i = ref.entry.inflection;
    const lemma = i.kind === 'noun' ? `${i.gender} ${ref.entry.lemma}` : i.kind === 'verb' ? `att ${ref.entry.lemma}` : ref.entry.lemma;
    return { senseId: id, lemma, pos: ref.entry.pos, level: ref.sense.level ?? ref.entry.level, ja: ref.sense.ja, def: ref.sense.defSv, forms: allForms(ref.entry) };
  });
  const modules = c.modules.map((m) => {
    const mod = repo.getModule(m);
    const body = repo.getLoadedModuleBody(m);
    return { id: m, titleSv: mod?.titleSv ?? m, readingTitle: body?.reading.titleSv, readingStart: body?.reading.paragraphs[0]?.slice(0, 240) };
  });
  return {
    chapterId: c.id,
    titleSv: `${index.titleOf(c)} kap. ${c.number}`,
    area: c.area,
    areaTitle: index.titleOf(c),
    positionOnPath: lastRank(c) + 1,
    rules: `400–600 ord, 8 läsfrågor (choice med 4 alternativ eller truefalse; minst 5 choice), minst ${CHAPTER_WORDS_MIN} av kapitlets ord, inga okända ordformer (kontrollera med npm run chapters:texts -- --check ${c.id}).`,
    modules,
    words: senses,
  };
}

if (a.includes('--brief') || a.includes('--brief-all')) {
  const wanted = a.includes('--brief-all') ? file.chapters : file.chapters.filter((c) => a.some((x) => x === c.id || x === c.area));
  fs.mkdirSync(BRIEF, { recursive: true });
  for (const c of wanted) fs.writeFileSync(`${BRIEF}/${c.id}.json`, JSON.stringify(brief(c), null, 1) + '\n');
  console.log(`${wanted.length} underlag i ${BRIEF}/`);
  process.exit(0);
}

const present = fs.existsSync(DIR) ? fs.readdirSync(DIR).filter((f) => f.endsWith('.json')) : [];

if (a.includes('--status')) {
  const ids = new Set(present.map((f) => f.replace(/\.json$/, '')));
  const byArea = new Map<string, { done: number; all: number }>();
  for (const c of file.chapters) {
    const s = byArea.get(c.area) ?? { done: 0, all: 0 };
    s.all++; if (ids.has(c.id)) s.done++;
    byArea.set(c.area, s);
  }
  for (const [area, s] of byArea) console.log(`${area} ${file.areas[area]!.titleSv}: ${s.done}/${s.all}`);
  console.log(`Summa: ${ids.size} av ${file.chapters.length} kapitel har text.`);
  process.exit(0);
}

if (a.includes('--check')) {
  const only = a.filter((x) => /^R\d\d-A\d\d\.\d+$/.test(x));
  const files = only.length ? only.map((id) => `${id}.json`) : present;
  const problems: string[] = [];
  // check in path order so the known set grows incrementally
  const items = files.map((f) => ({ f, c: index.get(f.replace(/\.json$/, '')) })).sort((x, y) => (x.c ? lastRank(x.c) : -1) - (y.c ? lastRank(y.c) : -1));
  for (const { f, c } of items) {
    const say = (m: string) => problems.push(`${f}: ${m}`);
    if (!c) { say('inget kapitel med det ID:t'); continue; }
    if (!fs.existsSync(`${DIR}/${f}`)) { say('filen saknas'); continue; }
    const parsed = ChapterText.safeParse(JSON.parse(fs.readFileSync(`${DIR}/${f}`, 'utf8')));
    if (!parsed.success) { say(`formatet: ${parsed.error.issues.map((i) => `${i.path.join('.')} ${i.message}`).join('; ')}`); continue; }
    const t = parsed.data;
    if (t.chapterId !== c.id) say(`chapterId ${t.chapterId} ≠ ${c.id}`);
    const body = t.paragraphs.join('\n');
    const n = wordCount(body);
    if (n < WORDS_MIN || n > WORDS_MAX) say(`${n} ord (ska vara ${WORDS_MIN}–${WORDS_MAX})`);
    if (t.questions.length !== QUESTIONS) say(`${t.questions.length} frågor (ska vara ${QUESTIONS})`);
    if (new Set(t.questions.map((q) => q.id)).size !== t.questions.length) say('två frågor har samma id');
    const choices = t.questions.filter((q) => q.kind === 'choice');
    if (choices.length < 5) say(`${choices.length} flervalsfrågor (minst 5)`);
    for (const q of t.questions) {
      if (q.kind === 'choice') {
        if (q.options.length !== 4) say(`${q.id}: ${q.options.length} alternativ (ska vara 4)`);
        if (q.correctIndex >= q.options.length) say(`${q.id}: correctIndex utanför alternativen`);
        if (new Set(q.options.map((o) => o.toLowerCase())).size !== q.options.length) say(`${q.id}: två alternativ är lika`);
      }
      if (!q.explanationJa) say(`${q.id}: japansk förklaring saknas`);
      else for (const i of checkFurigana(q.explanationJa)) say(`${q.id}: furigana: ${i.message}`);
    }
    // the chapter's own words
    const tokens = new Set(tokenize(body).filter((x) => x.isWord).map((x) => x.text.toLowerCase()));
    const lower = body.toLowerCase();
    const used = chapterSenseIds(c).filter((id) => {
      const ref = repo.getSense(id);
      return !!ref && allForms(ref.entry).some((f) => (f.includes(' ') ? lower.includes(f.toLowerCase()) : tokens.has(f.toLowerCase())));
    });
    if (used.length < CHAPTER_WORDS_MIN) say(`${used.length} av kapitlets ord i texten (minst ${CHAPTER_WORDS_MIN})`);
    // vocabulary at the test's place on the path
    const known = knownAt(lastRank(c));
    const texts: [string, string][] = [['rubrik', t.titleSv], ...t.paragraphs.map((p, i) => [`stycke ${i + 1}`, p] as [string, string])];
    for (const q of t.questions) {
      if (q.kind === 'choice') { texts.push([`${q.id} fråga`, q.promptSv]); q.options.forEach((o, i) => texts.push([`${q.id} alternativ ${i + 1}`, o])); }
      else texts.push([`${q.id} påstående`, q.statementSv]);
      texts.push([`${q.id} förklaring`, q.explanationSv]);
    }
    for (const [where, text] of texts) {
      const u = [...new Set(checker.unknownWords(text, known).map((x) => x.toLowerCase()))];
      if (u.length) say(`${where}: okända ordformer [${u.join(', ')}]`);
    }
  }
  if (problems.length) { console.error(problems.join('\n')); console.error(`\n${problems.length} problem i ${items.length} kapiteltexter.`); process.exit(1); }
  console.log(`Kapiteltexterna: ${items.length} av ${file.chapters.length} kapitel har text. OK.`);
  process.exit(0);
}

console.error('Ange --brief <kapitel-ID|underämne …>, --brief-all, --check [kapitel-ID …] eller --status.');
process.exit(1);
