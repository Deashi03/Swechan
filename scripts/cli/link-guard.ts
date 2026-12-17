/**
 * 1.17 (punkt 7): recompute the `auto` part of data/core/linkGuard.json (forms that must not be links).
 * `npm run links:guard` writes it; `-- --check` fails if the file is out of date (CI).
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { allModuleBodies, toolingRepository } from '../../src/content/tooling';
import { DictionaryIndex } from '../../src/dictionary/searchIndex';
import { autoNoLink } from '../../src/content/tools/linkGuard';
import core from '../../src/content/data/core/coreVocabulary.json';
import type { CoreVocabulary } from '../../src/content/vocabularyCheck';

const file = 'src/content/data/core/linkGuard.json';
const repo = toolingRepository();
const cur0 = JSON.parse(readFileSync(file, 'utf8')) as { allow?: string[] };
const allow = new Set(cur0.allow ?? []);
const auto = autoNoLink(repo, new DictionaryIndex(repo), core as unknown as CoreVocabulary, allModuleBodies(repo)).filter((w) => !allow.has(w));
const cur = JSON.parse(readFileSync(file, 'utf8')) as { _comment: string; auto: string[]; manual: string[]; allow?: string[] };
if (process.argv.includes('--check')) {
  const same = JSON.stringify(cur.auto) === JSON.stringify(auto);
  console.log(same ? `linkGuard.json är aktuell (${auto.length} + ${cur.manual.length} former).` : 'linkGuard.json är inaktuell: kör npm run links:guard');
  process.exit(same ? 0 : 1);
}
writeFileSync(file, `${JSON.stringify({ ...cur, auto }, null, 1)}\n`);
console.log(`${auto.length} automatiska och ${cur.manual.length} handgranskade former.`);
