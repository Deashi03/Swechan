/**
 * Blind test sheets for word visuals (0.19.1). A reviewer who has not drawn the pictures sees only
 * numbered pictures and the module's word list (Swedish + Japanese gloss) and must say which word each
 * picture shows. A picture passes only when the reviewer picks the right word with high confidence.
 *
 *   npm run art:blind -- <outDir> risk            illustrations of adjectives/symbols + adjective animations
 *   npm run art:blind -- <outDir> modules 301-342 every visual in modules with recommendedOrder 301–342
 *   npm run art:blind -- <outDir> senses s.a.1,s.b.1
 *   npm run art:blind -- <outDir> pending          every symbol/adjective visual without a valid blind test record
 *
 * Matching test (kvalitetsplanen A5, for symbol pictures – they are always shown with the Japanese gloss):
 *   npm run art:blind -- <outDir> pending --match
 * The sheet shows every picture of the module, numbered; m<order>.txt lists only the words under test
 * (Swedish + gloss), and the reviewer picks the picture number for each word. Quiz pictures still need the
 * open test above.
 *
 * Record the reviewers' answers afterwards with `npm run art:blind:record -- <outDir>`.
 *
 * Writes <outDir>/m<order>.png (pictures, no labels), m<order>.txt (candidate words) and key.json (answers –
 * never show it to the reviewer). Animations and faces are shown as three frames (start, middle, poster).
 */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { loadAllMotifs, renderWordArt } from '../../src/ui/wordArt/render';
import { Scene, migrateScene, compileScene, renderFrame, frameToSvg } from '../../src/ui/anim/player';
import { faceSvg } from '../../src/ui/face/rig';
import { needsBlindTest, posterOf, visualFingerprintSource, visualHash } from '../../src/content/blindTest';
import type { WordImage } from '../../src/content/images';

const R = 'src/content/data/';
type Img = { senseId: string; kind: string; motif?: string; fallbackMotif?: string; file?: string; symbol?: boolean; blindTest?: { hash: string } };
const reg = JSON.parse(fs.readFileSync(R + 'images/wordVisuals.json', 'utf8')).images as Img[];
const faces = JSON.parse(fs.readFileSync(R + 'faces/faces.json', 'utf8')).faces as Record<string, { durationMs: number; posterMs: number }>;
const senses = new Map<string, { lemma: string; ja: string; pos: string }>();
for (const f of fs.readdirSync(R + 'dictionary')) {
  const d = JSON.parse(fs.readFileSync(R + 'dictionary/' + f, 'utf8'));
  for (const e of (Array.isArray(d) ? d : d.entries ?? [])) for (const s of e.senses ?? []) senses.set(s.id, { lemma: e.lemma, ja: String(s.ja).replace(/\{([^|}]+)\|[^}]+\}/g, '$1'), pos: e.pos });
}
let wantedOnly = new Set<string>();
const modules = fs.readdirSync(R + 'modules').map((f) => JSON.parse(fs.readFileSync(R + 'modules/' + f, 'utf8')) as { id: string; recommendedOrder: number; words: { senseId: string }[] });
// 1.21.3: the words the learner asked for have no module. They get a sheet of their own (m99999), filled up with
// pictures of words that share a tag, so that the reviewer has something to choose between.
{
  const taught = new Set(modules.flatMap((m) => m.words.map((w) => w.senseId)));
  type E = { senses: { id: string; tags?: string[] }[] };
  const read = (f: string) => (JSON.parse(fs.readFileSync(R + 'dictionary/' + f, 'utf8')) as { entries: E[] }).entries.flatMap((e) => e.senses);
  const wanted = read('x-onskade-ord.json').filter((s) => !taught.has(s.id));
  const tags = new Set(wanted.flatMap((s) => s.tags ?? []));
  const pictured = new Set(reg.map((i) => i.senseId));
  const fill = wanted.length >= 10 ? [] : fs.readdirSync(R + 'dictionary').flatMap(read)
    .filter((s) => pictured.has(s.id) && !wanted.some((w) => w.id === s.id) && s.tags?.some((t) => tags.has(t))).slice(0, 10 - wanted.length);
  wantedOnly = new Set(wanted.map((s) => s.id));
  modules.push({ id: 'x-onskade-ord', recommendedOrder: 99999, words: [...wanted, ...fill].map((s) => ({ senseId: s.id })) });
}
const moduleOf = new Map<string, (typeof modules)[number]>();
for (const m of modules) for (const w of m.words) if (m.id !== 'x-onskade-ord' || wantedOnly.has(w.senseId)) moduleOf.set(w.senseId, m);

const argv = process.argv.slice(2).filter((a) => a !== '--match');
const match = process.argv.includes('--match');
const [outDir, mode = 'risk', arg = ''] = argv;
if (!outDir) throw new Error('usage: art:blind <outDir> risk|modules A-B|senses ids|pending');
let pick: Img[];
if (mode === 'modules') { const [a, b] = arg.split('-').map(Number); pick = reg.filter((i) => { const m = moduleOf.get(i.senseId); return m && m.recommendedOrder >= a! && m.recommendedOrder <= (b ?? a)!; }); }
else if (mode === 'senses') { const ids = new Set(arg.split(',')); pick = reg.filter((i) => ids.has(i.senseId)); }
else if (mode === 'pending') {
  await loadAllMotifs();
  const io = { renderMotif: renderWordArt, sceneFile: (f: string) => fs.readFileSync(`public/anim/scenes/${f}.json`, 'utf8'), faceScene: (s: string) => faces[s] };
  pick = reg.filter((i) => needsBlindTest(i as unknown as WordImage, senses.get(i.senseId)?.pos, moduleOf.has(i.senseId)) && i.blindTest?.hash !== visualHash(visualFingerprintSource(i as unknown as WordImage, io) ?? ''));
}
else pick = reg.filter((i) => i.symbol || senses.get(i.senseId)?.pos === 'adjective');
pick = pick.filter((i) => i.kind !== 'photo' && moduleOf.has(i.senseId));
if (match) pick = pick.filter((i) => !(i as { quiz?: boolean }).quiz);

const require = createRequire(import.meta.url);
let pw: { chromium: { launch: () => Promise<any> } };
try { pw = require('playwright'); } catch { pw = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }
const { chromium } = pw;
await loadAllMotifs();
const cellSvg = (i: Img): string => {
  // the poster frame (kvalitetsplanen B5): a sheet must not catch a moving() part in its start position
  if (i.kind === 'illustration') return posterOf(renderWordArt(i.motif!) ?? '');
  if (i.kind === 'animation') {
    const sc = compileScene(Scene.parse(migrateScene(JSON.parse(fs.readFileSync(path.join('public/anim/scenes', `${i.file}.json`), 'utf8')))));
    return [0, sc.posterMs / 2, sc.posterMs].map((t) => frameToSvg(renderFrame(sc, t))).join('');
  }
  const f = faces[i.senseId]!;
  return [0, f.posterMs / 2, f.posterMs].map((t, k) => faceSvg(f as never, t, `b${k}`)).join('');
};
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const byModule = new Map<number, Img[]>();
for (const i of pick) { const o = moduleOf.get(i.senseId)!.recommendedOrder; byModule.set(o, [...(byModule.get(o) ?? []), i]); }
fs.mkdirSync(outDir, { recursive: true });
const key: Record<string, unknown> = {};
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1000, height: 800 } });
for (const [order, tested] of [...byModule].sort((a, b) => a[0] - b[0])) {
  const mod = modules.find((x) => x.recommendedOrder === order)!;
  // matching test: every picture of the module is a candidate; only the tested words are listed
  const imgs = match ? reg.filter((i) => i.kind !== 'photo' && mod.words.some((w) => w.senseId === i.senseId)) : tested;
  const shuffled = [...imgs].sort(() => rnd() - 0.5);
  const pictures = Object.fromEntries(shuffled.map((i, n) => [n + 1, i.senseId]));
  key[`m${order}`] = match
    ? { method: 'match', pictures, words: Object.fromEntries(tested.map((i) => [i.senseId, shuffled.findIndex((x) => x.senseId === i.senseId) + 1])) }
    : pictures;
  const cells = shuffled.map((i, n) => `<figure class="${i.kind === 'illustration' ? '' : 'wide'}"><b>${n + 1}</b><div>${cellSvg(i)}</div></figure>`).join('');
  fs.writeFileSync(path.join(outDir, `m${order}.html`), `<!doctype html><meta charset="utf-8"><style>body{margin:0;padding:10px;background:#fff;width:980px;font:700 18px system-ui}.g{display:flex;flex-wrap:wrap;gap:10px}figure{margin:0;width:230px;text-align:center}figure.wide{width:470px}figure div{display:flex;gap:4px}svg{width:220px;height:220px}figure.wide svg{width:150px;height:150px}</style><div class="g">${cells}</div>`);
  await page.goto('file://' + path.resolve(outDir, `m${order}.html`));
  await page.screenshot({ path: path.join(outDir, `m${order}.png`), fullPage: true });
  const listed = match ? tested.map((i) => i.senseId) : mod.words.map((w) => w.senseId);
  const words = listed.map((id) => senses.get(id)).filter(Boolean).map((s) => `${s!.lemma} — ${s!.ja}`).sort((a, b) => a.localeCompare(b, 'sv'));
  fs.writeFileSync(path.join(outDir, `m${order}.txt`), words.join('\n') + '\n');
}
await browser.close();
fs.writeFileSync(path.join(outDir, 'key.json'), JSON.stringify(key, null, 1));
console.log(`Skrev ${byModule.size} ${match ? 'matchningsark' : 'blindark'} (${pick.length} bilder) till ${outDir}`);
if (match) console.log('Granskaren svarar i answers_<namn>.json: { "m<order>": { "<ord>": { "pick": <bildnummer>, "conf": "high|medium|low", "problem": "…" } } }');
