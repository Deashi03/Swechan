/**
 * 1.17 del 4 (punkt 7): notes with the right sense for risky words in the texts (`senseLinks`).
 *   npm run links:check                  CI: every risky word in every text has a fitting note (exit 1 otherwise)
 *   npm run links:annotate -- [--write]  propose notes with the rules (src/content/tools/senseRules.ts); the words the
 *                                        rules cannot decide go to tools/links/queue/*.json for reading in context
 *   npm run links:annotate -- --apply <answers.json>…  add read answers ({ id, choice }) and write the notes
 *   npm run links:annotate -- --stats    counts per form
 *   npm run links:annotate -- --fresh --sample 200 --apply <answers…>   a seeded sample of what the rules decide
 */
import { readFileSync, writeFileSync, readdirSync, mkdirSync, existsSync } from 'node:fs';
import { toolingRepository, allModuleBodies } from '../../src/content/tooling';
import { DictionaryIndex } from '../../src/dictionary/searchIndex';
import core from '../../src/content/data/core/coreVocabulary.json';
import { allLinkTexts, checkText } from '../../src/content/tools/senseLinks';
import { annotateAll, type QueueItem } from '../../src/content/tools/senseRules';

const repo = toolingRepository();
const index = new DictionaryIndex(repo);
const names = new Set((core as { names: string[] }).names);
const DICT = 'src/content/data/dictionary';
const MODS = 'src/content/data/modules';
const dictFiles = readdirSync(DICT).filter((f) => f.endsWith('.json')).sort();
const dictionaries = dictFiles.map((file) => ({ file, raw: readFileSync(`${DICT}/${file}`, 'utf8') })).map((d) => ({ ...d, data: JSON.parse(d.raw) }));
const modules = allModuleBodies(repo);
const moduleFiles = new Map<string, string>();
for (const f of readdirSync(MODS).filter((x) => x.endsWith('.json'))) moduleFiles.set(JSON.parse(readFileSync(`${MODS}/${f}`, 'utf8')).id, f);
const args = process.argv.slice(2);

if (args.includes('--check') || args[0] === 'check') {
  const texts = allLinkTexts(repo, modules, dictionaries.map((d) => ({ file: d.file, entries: d.data.entries })));
  let missing = 0, stale = 0, unused = 0;
  const examples: string[] = [];
  for (const t of texts) for (const p of checkText(t.text, t.links, index, names)) {
    if (p.problem === 'missing') missing++; else if (p.problem === 'stale') stale++; else unused++;
    if (examples.length < 25) examples.push(`${p.problem}: ${t.owner} ${t.key} ord ${p.w} "${p.word}" – ${t.text.slice(0, 90)}`);
  }
  const notes = texts.reduce((n, t) => n + Object.keys(t.links ?? {}).length, 0);
  console.log(`${texts.length} texter, ${notes} anteckningar. Tvetydiga länkar utan anteckning: ${missing}. Anteckningar som inte passar: ${stale}. Oanvända: ${unused}.`);
  if (missing + stale + unused) { for (const e of examples) console.log('  ' + e); console.log('Kör npm run links:annotate och läs de osäkra orden (docs/LINKS.md).'); process.exit(1); }
  process.exit(0);
}

const answers = new Map<string, string>();
const ai = args.indexOf('--apply');
if (ai >= 0) for (const f of args.slice(ai + 1).filter((a) => !a.startsWith('--'))) {
  for (const a of JSON.parse(readFileSync(f, 'utf8')) as { id: string; choice: string }[]) answers.set(a.id, a.choice);
}
// --fresh: decide again as if no text had notes (for a new sample of the rules; never with --write).
const fresh = args.includes('--fresh');
const strip = <T extends { senseLinks?: unknown }>(x: T): T => ({ ...x, senseLinks: undefined });
const res = annotateAll({ repo, index, names, modules: fresh ? modules.map((m) => ({ ...m, reading: strip(m.reading) })) : modules, dictionaries: dictionaries.map((d) => ({ file: d.file, entries: fresh ? d.data.entries.map((e: { senses: { senseLinks?: unknown }[] }) => ({ ...e, senses: e.senses.map(strip) })) : d.data.entries })), answers, moduleFile: (id) => moduleFiles.get(id)!, trace: args.includes('--sample') });
console.log(`Regler: ${res.byRule} anteckningar, lästa svar: ${res.byAnswer}, kvar att läsa: ${res.queue.length}, redan antecknade: ${res.kept}.`);
if (args.includes('--stats')) {
  const by = new Map<string, number>();
  for (const q of res.queue) by.set(q.form, (by.get(q.form) ?? 0) + 1);
  console.log([...by].sort((a, b) => b[1] - a[1]).slice(0, 200).map(([f, n]) => `${f} ${n}`).join(' | '));
}
const qdir = 'tools/links/queue';
if (args.includes('--sample')) {
  // A sample of the rule answers, spread over the forms (seeded, so the same sample comes back).
  const n = Number(args[args.indexOf('--sample') + 1]) || 200;
  let seed = 17;
  const rnd = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
  const pool = [...res.ruled].sort((a, b) => a.id.localeCompare(b.id));
  const picked = new Set<number>();
  while (picked.size < Math.min(n, pool.length)) picked.add(Math.floor(rnd() * pool.length));
  mkdirSync('tools/links', { recursive: true });
  writeFileSync('tools/links/sample.json', JSON.stringify([...picked].map((i) => pool[i]), null, 1) + '\n');
  console.log(`Stickprov: ${picked.size} regelsvar i tools/links/sample.json.`);
}
if (args.includes('--queue')) {
  mkdirSync(qdir, { recursive: true });
  const size = Number(args[args.indexOf('--queue') + 1]) || 400;
  const items: QueueItem[] = res.queue;
  for (let i = 0; i * size < items.length; i++) writeFileSync(`${qdir}/q${String(i).padStart(3, '0')}.json`, JSON.stringify(items.slice(i * size, (i + 1) * size), null, 1) + '\n');
  console.log(`Kön skriven till ${qdir}/ (${Math.ceil(items.length / size)} filer).`);
}
if (args.includes('--write')) {
  for (const m of res.moduleLinks) {
    const file = `${MODS}/${m.file}`;
    if (!existsSync(file)) throw new Error(`Saknar ${file}`);
    const data = JSON.parse(readFileSync(file, 'utf8'));
    const before = JSON.stringify(data.reading.senseLinks ?? null);
    if (Object.keys(m.links).length) data.reading.senseLinks = m.links; else delete data.reading.senseLinks;
    if (JSON.stringify(data.reading.senseLinks ?? null) !== before) writeFileSync(file, JSON.stringify(data, null, 1) + '\n');
  }
  for (const d of dictionaries) {
    let changed = false;
    for (const e of d.data.entries) for (const s of e.senses) {
      const links = res.senseLinks.get(s.id);
      const before = JSON.stringify(s.senseLinks ?? null);
      if (links && Object.keys(links).length) s.senseLinks = links; else delete s.senseLinks;
      if (JSON.stringify(s.senseLinks ?? null) !== before) changed = true;
    }
    if (changed) writeFileSync(`${DICT}/${d.file}`, JSON.stringify(d.data, null, 1) + (d.raw.endsWith('\n') ? '\n' : ''));
  }
  console.log('Anteckningarna är skrivna.');
}
