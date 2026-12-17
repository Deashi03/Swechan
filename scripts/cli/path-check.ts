/**
 * npm run path:check -- <modul-ID …>          okända ordformer längs den rekommenderade vägen för de angivna modulerna
 * npm run path:check -- --units 1-40           tiomodulerna 1–40 i Grundkursens omskärning (tools/production/grundkurs/units.json)
 * npm run path:check -- --track TEK            alla tiomoduler i ett spår (STU, SAM, HIS, NAT, MAT, TEK)
 * npm run path:check -- --grundkurs            hela Grundkursen i Universitetsord (de första 275 universitetsdagarna)
 * npm run path:check -- --vunits 1-40          tiomodulerna 1–40 i Vardag 1 (tools/production/vardag1/units.json)
 * npm run path:check -- --vtrack hem           alla tiomoduler i Vardag 1 i ett spår (hem, manniskan, samtal, samhalle, fritid)
 * npm run path:check -- --vardag1              hela Vardag 1 i Vardagssvenska (de första 274 vardagsdagarna)
 * Tillägg: --json (maskinläsbart), --summary (bara antal per modul).
 *
 * Samma regel som `npm run tracks:order -- --check`: en text får använda grundord, modulens egna ord enligt
 * ordförrådskontrollens regler och allt som lärs ut tidigare på vägen (båda systemen). Ordningen är den inlagda
 * order.json. En ny tiomodul som ännu heter m.gk-NNN i ordningen hittas på sina tio ord.
 */
import fs from 'node:fs';
import orderJson from '../../src/content/data/tracks/order.json';
import configJson from '../../src/content/data/tracks/systems.json';
import { TrackConfig, TrackOrderFile, TrackPath } from '../../src/content/tracks';
import { walkPath } from '../../src/content/tools/trackOrder';
import { args, loadAll } from './_shared';

type Unit = { n: number; track: string; moduleId: string | null; words: string[] };
const units = (JSON.parse(fs.readFileSync('tools/production/grundkurs/units.json', 'utf8')) as { units: Unit[] }).units;
const vunits = (JSON.parse(fs.readFileSync('tools/production/vardag1/units.json', 'utf8')) as { units: Unit[] }).units;

const a = args();
const json = a.includes('--json');
const summary = a.includes('--summary');
const { repo, core } = loadAll();

// a ten-word module is found by its words while its ID is still provisional
const byWords = new Map(repo.modules.filter((m) => m.words.length === 10).map((m) => [m.words.map((w) => w.senseId).join('|'), m.id]));
const realId = (id: string) => {
  if (repo.getModule(id)) return id;
  const m = /^m\.(gk|vd)-(\d+)$/.exec(id);
  const u = m ? (m[1] === 'gk' ? units : vunits).find((x) => x.n === Number(m[2])) : undefined;
  return (u && byWords.get(u.words.join('|'))) ?? id;
};
const unitId = (u: Unit) => u.moduleId ?? byWords.get(u.words.join('|')) ?? `m.gk-${String(u.n).padStart(3, '0')}`;
const vunitId = (u: Unit) => u.moduleId ?? byWords.get(u.words.join('|')) ?? `m.vd-${String(u.n).padStart(3, '0')}`;

const tp = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const sequence = tp.sequence().map((id) => ({ id: realId(id), system: tp.placeOf(id)!.systemId }));

let wanted: string[] = [];
const val = (flag: string) => a[a.indexOf(flag) + 1]!;
if (a.includes('--units')) {
  const [lo, hi] = val('--units').split('-').map(Number);
  wanted = units.filter((u) => u.n >= lo! && u.n <= (hi ?? lo!)).map(unitId);
} else if (a.includes('--track')) {
  wanted = units.filter((u) => u.track === val('--track')).map(unitId);
} else if (a.includes('--vunits')) {
  const [lo, hi] = val('--vunits').split('-').map(Number);
  wanted = vunits.filter((u) => u.n >= lo! && u.n <= (hi ?? lo!)).map(vunitId);
} else if (a.includes('--vtrack')) {
  wanted = vunits.filter((u) => u.track === val('--vtrack')).map(vunitId);
} else if (a.includes('--vardag1')) {
  wanted = sequence.filter((s) => s.system === 'vardag').slice(0, 274).map((s) => s.id);
} else if (a.includes('--grundkurs')) {
  wanted = sequence.filter((s) => s.system === 'universitet').slice(0, 275).map((s) => s.id);
} else wanted = a.filter((x) => x.startsWith('m.')).map(realId);
const set = new Set(wanted);
const last = Math.max(...sequence.map((s, i) => (set.has(s.id) ? i : -1)));
if (last < 0) { console.error('Ingen av modulerna finns på vägen.'); process.exit(1); }

const walked = walkPath(repo, core, sequence.slice(0, last + 1)).filter((m) => set.has(m.moduleId));
const total = walked.reduce((n, m) => n + m.unknown.length, 0);
if (json) {
  console.log(JSON.stringify({ total, modules: walked }, null, 1));
} else {
  for (const m of walked) {
    console.log(`${m.moduleId}: ${m.unknown.length} okända ordformer${m.unknown.length ? ` [${m.unknown.join(', ')}]` : ''}`);
    if (!summary) for (const c of m.cases) console.log(`   ${c.where.replace(`${m.moduleId} › `, '')}: [${c.unknown.join(', ')}] ${c.text.length > 160 ? c.text.slice(0, 160) + '…' : c.text}`);
  }
  console.log(`Summa: ${total} okända ordformer i ${walked.length} moduler (${walked.filter((m) => !m.unknown.length).length} utan).`);
}
