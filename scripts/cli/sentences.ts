/**
 * Meningsbanken och luckfrågornas felalternativ (planen "Kapitelprov per underämne", del 1; produktägaren
 * 20 december om felalternativen).
 *
 * npm run sentences -- --brief m.<modul> [m.<modul> …]   underlag: modulens ord med böjningsformer, glosa, definition,
 *                                                       nuvarande exempel och förslag på felalternativ med rätt form
 *                                                       (tools/production/sentences/brief/<modul>.json)
 * npm run sentences -- --brief-next 20                  underlag för de 20 första modulerna på stigen som saknar bank
 * npm run sentences -- --check [m.<modul> …]            kontrollerar filerna i src/content/data/sentences/ (CI)
 * npm run sentences -- --status                         hur långt banken har kommit, i stigens ordning
 *
 * Regler: varje ord har sina nuvarande exempel (nivå 0) och 10 nya (4 på nivå 1, 3 på nivå 2, 3 på nivå 3). Varje
 * mening innehåller ordet och har 3–5 granskade felalternativ (`wrong`) med samma ordklass, genus och böjningsform,
 * som passar grammatiskt men inte logiskt. Nivå 1 klarar ordförrådskontrollen (grundord, ordet självt och allt
 * som lärs ut före och i modulen). Furigana kontrolleras.
 */
import fs from 'node:fs';
import orderJson from '../../src/content/data/tracks/order.json';
import { frozenSequence } from '../../src/content/chapters';
import { checkFurigana } from '../../src/content/furigana';
import { allForms } from '../../src/content/morphology';
import { BANK_LEVELS, SentenceBankFile, WANTED_BANK } from '../../src/content/sentenceBank';
import { TrackOrderFile } from '../../src/content/tracks';
import { VocabularyChecker } from '../../src/content/vocabularyCheck';
import { findFormInSentence, formFor } from '../../src/learning/exercises/generate';
import { args, loadAll } from './_shared';

const DIR = 'src/content/data/sentences';
const BRIEF = 'tools/production/sentences/brief';
const a = args();
const { repo, core } = loadAll();
const seq = frozenSequence(TrackOrderFile.parse(orderJson));
const rank = new Map(seq.map((id, i) => [id, i]));
const checker = new VocabularyChecker(core);
const fileOf = (m: string) => `${DIR}/${m.slice(2)}.json`;
const present = new Set(fs.existsSync(DIR) ? fs.readdirSync(DIR).filter((f) => f.endsWith('.json')).map((f) => `m.${f.replace(/\.json$/, '')}`) : []);
/** The module that owns a sense's bank: the first on the path that teaches it. */
const ownerOf = (senseId: string) => repo.modulesForSense(senseId).map((m) => m.id).sort((x, y) => (rank.get(x) ?? 1e9) - (rank.get(y) ?? 1e9))[0];
/** Words without a module (tools/production/missingWords/BRIEF.md): every sense of the dictionary file x-onskade-ord.json. */
const wantedSenses = (JSON.parse(fs.readFileSync('src/content/data/dictionary/x-onskade-ord.json', 'utf8')) as { entries: { senses: { id: string }[] }[] })
  .entries.flatMap((e) => e.senses.map((s) => s.id)).filter((id) => !ownerOf(id));
const ownSenses = (m: string) => m === WANTED_BANK ? wantedSenses : (repo.getModule(m)?.words ?? []).map((w) => w.senseId).filter((id) => ownerOf(id) === m);

const knownBefore = (() => {
  const cache = { i: -1, known: new Set<string>() };
  return (upTo: number) => {
    if (upTo < cache.i) { cache.i = -1; cache.known = new Set(); }
    for (let i = cache.i + 1; i <= upTo; i++) for (const w of repo.getModule(seq[i]!)?.words ?? []) {
      const ref = repo.getSense(w.senseId); if (ref) for (const f of allForms(ref.entry)) cache.known.add(f.toLowerCase());
    }
    cache.i = Math.max(cache.i, upTo);
    return new Set(cache.known);
  };
})();

const label = (id: string) => {
  const r = repo.getSense(id)!; const i = r.entry.inflection;
  return i.kind === 'noun' ? `${i.gender} ${r.entry.lemma}` : i.kind === 'verb' ? `att ${r.entry.lemma}` : r.entry.lemma;
};

function brief(m: string) {
  const words = ownSenses(m).map((id) => {
    const ref = repo.getSense(id)!;
    // candidates: same word class (and gender), from other modules, known before this one on the path
    const r = rank.get(m) ?? 0;
    const cands = repo.modules.filter((x) => (rank.get(x.id) ?? 1e9) <= r && x.id !== m).flatMap((x) => x.words.map((w) => w.senseId))
      .map((sid) => repo.getSense(sid)).filter((x): x is NonNullable<typeof x> => !!x && x.entry.pos === ref.entry.pos && x.entry.lemma !== ref.entry.lemma
        && (ref.entry.inflection.kind !== 'noun' || (x.entry.inflection.kind === 'noun' && x.entry.inflection.gender === ref.entry.inflection.gender)));
    // early on the path there are few known words: fill with A1–A2 words of the same kind from the whole dictionary
    const easy = repo.entries.flatMap((e) => e.senses.map((sense) => repo.getSense(sense.id)!)).filter((x) => !!x && ['A1', 'A2'].includes(x.sense.level ?? x.entry.level)
      && x.entry.pos === ref.entry.pos && x.entry.lemma !== ref.entry.lemma
      && (ref.entry.inflection.kind !== 'noun' || (x.entry.inflection.kind === 'noun' && x.entry.inflection.gender === ref.entry.inflection.gender)));
    const uniq = [...new Map([...easy.slice(0, 120), ...cands].map((c) => [c.sense.id, c])).values()];
    return {
      senseId: id, word: label(id), pos: ref.entry.pos, level: ref.sense.level ?? ref.entry.level, ja: ref.sense.ja, def: ref.sense.defSv,
      forms: allForms(ref.entry), examples: ref.sense.examples,
      wrongCandidates: uniq.slice(-80).map((c) => `${c.sense.id} (${label(c.sense.id)}: ${c.sense.ja.replace(/\{([^|}]*)\|[^}]*\}/g, '$1')})`),
    };
  });
  return { moduleId: m, titleSv: repo.getModule(m)?.titleSv, positionOnPath: (rank.get(m) ?? -1) + 1, words };
}

if (a.includes('--brief') || a.includes('--brief-next')) {
  const n = a.includes('--brief-next') ? Number(a[a.indexOf('--brief-next') + 1] ?? 10) : 0;
  // --part 0|1|2 of 3: every third module on the path, so that three threads all work on the earliest modules
  const part = a.includes('--part') ? Number(a[a.indexOf('--part') + 1]) : -1;
  const onPath = seq.filter((m) => ownSenses(m).length).filter((_, i) => part < 0 || i % 3 === part);
  const wanted = n ? onPath.filter((m) => !present.has(m)).slice(0, n) : a.filter((x) => x.startsWith('m.'));
  fs.mkdirSync(BRIEF, { recursive: true });
  for (const m of wanted) fs.writeFileSync(`${BRIEF}/${m.slice(2)}.json`, JSON.stringify(brief(m), null, 1) + '\n');
  console.log(`${wanted.length} underlag i ${BRIEF}/: ${wanted.join(' ')}`);
  process.exit(0);
}

if (a.includes('--status')) {
  const withOwn = seq.filter((m) => ownSenses(m).length);
  const done = withOwn.filter((m) => present.has(m));
  const full = done.filter((m) => Object.values((JSON.parse(fs.readFileSync(fileOf(m), 'utf8')) as { senses: Record<string, { level: number }[]> }).senses).every((l) => l.some((x) => x.level > 0)));
  const firstGap = withOwn.findIndex((m) => !present.has(m));
  console.log(`${done.length} av ${withOwn.length} moduler på stigen har granskade felalternativ, ${full.length} har också de tio nya meningarna. Obruten följd från början: ${firstGap < 0 ? withOwn.length : firstGap} moduler.`);
  process.exit(0);
}

if (a.includes('--check')) {
  const only = a.filter((x) => x.startsWith('m.'));
  const mods = (only.length ? only : [...present]).sort((x, y) => (rank.get(x) ?? 1e9) - (rank.get(y) ?? 1e9));
  const problems: string[] = [];
  for (const m of mods) {
    const say = (s: string) => problems.push(`${m}: ${s}`);
    if (!fs.existsSync(fileOf(m))) { say('filen saknas'); continue; }
    const parsed = SentenceBankFile.safeParse(JSON.parse(fs.readFileSync(fileOf(m), 'utf8')));
    if (!parsed.success) { say(`formatet: ${parsed.error.issues.slice(0, 5).map((i) => `${i.path.join('.')} ${i.message}`).join('; ')}`); continue; }
    const f = parsed.data;
    if (f.moduleId !== m) say(`moduleId ${f.moduleId} ≠ filnamnet`);
    const own = ownSenses(m);
    for (const id of own) if (!f.senses[id]) say(`${id} saknas`);
    const r = rank.get(m);
    const known = r === undefined ? new Set<string>() : knownBefore(r);
    const seen = new Set<string>();
    for (const [id, list] of Object.entries(f.senses)) {
      const ref = repo.getSense(id);
      if (!ref) { say(`${id}: finns inte i ordboken`); continue; }
      if (!own.includes(id)) say(`${id}: hör inte till modulen (eller lärs ut tidigare på stigen)`);
      // Stage 1 (the gap-question review) may come first: only the dictionary examples with reviewed wrong options.
      const fresh = list.filter((s) => s.level > 0).length;
      if (fresh || m === WANTED_BANK) for (const l of [1, 2, 3] as const) {
        const n = list.filter((s) => s.level === l).length;
        if (n !== BANK_LEVELS[l]) say(`${id}: ${n} meningar på nivå ${l} (ska vara ${BANK_LEVELS[l]})`);
      }
      const dict = ref.sense.examples.map((e) => e.sv);
      for (const e of dict) if (findFormInSentence(e, ref.entry) && !list.some((s) => s.level === 0 && s.sv === e)) say(`${id}: exemplet "${e}" saknas som nivå 0`);
      const ownForms = new Set(allForms(ref.entry).map((x) => x.toLowerCase()));
      for (const s of list) {
        const where = `${id} "${s.sv.length > 60 ? s.sv.slice(0, 60) + '…' : s.sv}"`;
        if (s.level === 0 && !dict.includes(s.sv)) say(`${where}: nivå 0 är bara för ordbokens exempel`);
        if (seen.has(s.sv)) say(`${where}: meningen finns redan`);
        seen.add(s.sv);
        for (const i of checkFurigana(s.ja)) say(`${where}: furigana: ${i.message}`);
        const hit = findFormInSentence(s.sv, ref.entry);
        // a dictionary example without the word's form never becomes a gap question; it needs no wrong options
        if (!hit) { if (s.level > 0) say(`${where}: ordet finns inte i meningen`); continue; }
        if (s.level === 1) {
          const u = [...new Set(checker.unknownWords(s.sv, new Set([...known, ...ownForms])).map((x) => x.toLowerCase()))];
          if (u.length) say(`${where}: nivå 1 med okända ordformer [${u.join(', ')}]`);
        }
        if (s.gap === false) { if (s.wrong) say(`${where}: gap: false och felalternativ samtidigt`); continue; }
        if (!s.wrong) { say(`${where}: felalternativ saknas (eller gap: false om inget alternativ kan vara både grammatiskt och omöjligt)`); continue; }
        const lemmas = new Set<string>([ref.entry.lemma]);
        for (const w of s.wrong) {
          const o = repo.getSense(w) ?? repo.getLex(w);
          if (!o) { say(`${where}: felalternativet ${w} finns inte`); continue; }
          if (lemmas.has(o.entry.lemma)) say(`${where}: felalternativet ${w} har samma uppslagsord som ett annat alternativ`);
          lemmas.add(o.entry.lemma);
          if (o.entry.pos !== ref.entry.pos) say(`${where}: ${w} har en annan ordklass`);
          else if (ref.entry.inflection.kind === 'noun' && (o.entry.inflection.kind !== 'noun' || o.entry.inflection.gender !== ref.entry.inflection.gender)) say(`${where}: ${w} har ett annat genus`);
          else if (formFor(o.entry.inflection, hit.formKeys, o.entry.lemma) === null) say(`${where}: ${w} saknar formen som meningen kräver (eller har inte samma tvetydiga form)`);
        }
      }
    }
  }
  if (problems.length) { console.error(problems.join('\n')); console.error(`\n${problems.length} problem i ${mods.length} moduler.`); process.exit(1); }
  console.log(`Meningsbanken: ${mods.length} moduler. OK.`);
  process.exit(0);
}
console.error('Ange --brief m.<modul> …, --brief-next N, --check [m.<modul> …] eller --status.');
process.exit(1);
