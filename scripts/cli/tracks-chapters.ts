/**
 * Kapitel per underämne (planen "Kapitelprov per underämne", 2026-12-19).
 *
 * npm run tracks:chapters             räknar fram kapitlen ur den frysta ordningen och skriver
 *                                     src/content/data/tracks/chapters.json
 * npm run tracks:chapters -- --check  kontrollerar att filen stämmer med ordningen och modulerna (CI)
 */
import fs from 'node:fs';
import catalogFile from '../../planning/catalog/swechan-catalog.v2.json';
import mapping from '../../src/content/data/catalog/publishedMapping.json';
import orderJson from '../../src/content/data/tracks/order.json';
import { buildChapters, ChapterFile } from '../../src/content/chapters';
import { TrackOrderFile } from '../../src/content/tracks';
import { args, loadAll } from './_shared';

const FILE = 'src/content/data/tracks/chapters.json';
const COMMENT = 'GENERERAD av `npm run tracks:chapters` – redigera inte. Varje underämne (R..-A..) delas i round(n / 10) lika stora kapitel i den frysta ordningen utan fokus (systemen turas om). Kapitelprovet står på stigen efter kapitlets sista modul.';

const { repo } = loadAll();
const order = TrackOrderFile.parse(orderJson);
const titles = new Map((catalogFile as { categories: { catalogCategoryId: string; titleSv: string }[] }).categories.map((c) => [c.catalogCategoryId, c.titleSv]));
const placed = new Map((mapping as { compatibilityPlacements?: { moduleId: string; catalogCategoryId: string }[] }).compatibilityPlacements?.map((p) => [p.moduleId, p.catalogCategoryId]) ?? []);
const AREA = /^R\d\d-A\d\d/;
const areaOf = (id: string) => {
  const cat = repo.getModule(id)?.categoryId;
  const c = cat && AREA.test(cat) ? cat : placed.get(id);
  return c && AREA.test(c) ? c.slice(0, 7) : undefined;
};

const built = { _comment: COMMENT, ...buildChapters(order, areaOf, (a) => titles.get(a) ?? a) };
const text = JSON.stringify(built, null, 1) + '\n';
const missing = order.systems.vardag.concat(order.systems.universitet).map(([id]) => id).filter((id) => !areaOf(id));

if (args().includes('--check')) {
  const problems: string[] = missing.map((id) => `${id}: modulen har inget underämne`);
  const current = fs.existsSync(FILE) ? fs.readFileSync(FILE, 'utf8') : '';
  if (current !== text) problems.push(`${FILE} stämmer inte med ordningen: kör npm run tracks:chapters`);
  else ChapterFile.parse(JSON.parse(current));
  if (problems.length) { console.error(problems.join('\n')); process.exit(1); }
  console.log(`Kapitlen: ${built.chapters.length} kapitel i ${Object.keys(built.areas).length} underämnen. OK.`);
  process.exit(0);
}

if (missing.length) { console.error(missing.map((id) => `${id}: modulen har inget underämne`).join('\n')); process.exit(1); }
fs.writeFileSync(FILE, text);
const sizes = new Map<number, number>();
for (const c of built.chapters) sizes.set(c.modules.length, (sizes.get(c.modules.length) ?? 0) + 1);
console.log(`Skrev ${FILE}: ${built.chapters.length} kapitel i ${Object.keys(built.areas).length} underämnen. Storlekar: ${[...sizes].sort((a, b) => a[0] - b[0]).map(([s, n]) => `${s} moduler × ${n}`).join(', ')}.`);
