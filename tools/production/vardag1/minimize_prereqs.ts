/**
 * Etapp 7 (Vardag 1; samma som grundkurs/minimize_prereqs.ts i etapp 6), efter `rewire_prereqs.py --bare`: ger varje äldre modul de förkunskaper som dess texter behöver.
 *
 * Före omskärningen kunde en äldre modul luta sig mot hela förkunskapskedjan genom en modul som nu har blivit
 * en tiomodul (med andra ord) eller en hänvisning. För varje äldre modul vars texter nu har okända ordformer
 * väljs moduler ur den gamla kedjans ordhållare (tools/production/vardag1/prereq_pref.json, skrivs av rewire_prereqs.py) –
 * girigt den som gör flest texter läsbara – tills texterna är lika läsbara som med hela kedjan. Bara de
 * modulerna läggs till som förkunskaper, så listan i modulöversikten förblir kort. En kandidat ur den gamla
 * kedjan var redan nåbar före omskärningen, så den ger inget nytt beroende (kedjorna hade cirklar redan då).
 * Kör: npx vite-node tools/production/vardag1/minimize_prereqs.ts, sedan samma med --wide för det som
 * återstår (där den gamla kedjan inte kan användas utan en cirkel).
 */
import fs from 'node:fs';
import type { ContentRepository } from '../../../src/content/repository';
import { allForms } from '../../../src/content/morphology';
import { recommendedPathKnowledge } from '../../../src/content/tools/recommendedPath';
import { forEachModuleText, VocabularyChecker, type KnownSet } from '../../../src/content/vocabularyCheck';
import { loadAll } from '../../../scripts/cli/_shared';

const { repo, core } = loadAll();
const checker = new VocabularyChecker(core);
const pref: Record<string, string[]> = JSON.parse(fs.readFileSync('tools/production/vardag1/prereq_pref.json', 'utf8'));
const path = recommendedPathKnowledge(repo);

const formsCache = new Map<string, Set<string>>(); // a module's own forms
const formsOf = (id: string) => {
  let s = formsCache.get(id);
  if (!s) { s = new Set(); for (const w of repo.getModule(id)?.words ?? []) { const r = repo.getSense(w.senseId); if (r) for (const f of allForms(r.entry)) s.add(f); } formsCache.set(id, s); }
  return s;
};
// forms known through a candidate and its whole prerequisite chain (memo)
const memo = new Map<string, Set<string>>();
const chainForms = (id: string): Set<string> => {
  let s = memo.get(id);
  if (s) return s;
  s = new Set<string>();
  const seen = new Set<string>(); const stack = [id];
  while (stack.length) {
    const x = stack.pop()!; if (seen.has(x)) continue; seen.add(x);
    for (const f of formsOf(x)) s.add(f);
    stack.push(...(repo.getModule(x)?.prerequisites ?? []));
  }
  memo.set(id, s);
  return s;
};
const reaches = (from: string, to: string) => {
  const seen = new Set<string>(); const stack = [from];
  while (stack.length) { const x = stack.pop()!; if (x === to) return true; if (seen.has(x)) continue; seen.add(x); stack.push(...(repo.getModule(x)?.prerequisites ?? [])); }
  return false;
};
// not memoised: the chains of older modules are long, and only the candidates (ten-word modules and a few
// others) are looked up many times
const baseOf = (id: string): Set<string> => {
  const s = new Set<string>();
  const seen = new Set<string>(); const stack = [...repo.getModule(id)!.prerequisites];
  while (stack.length) {
    const x = stack.pop()!; if (seen.has(x)) continue; seen.add(x);
    for (const f of formsOf(x)) s.add(f);
    stack.push(...(repo.getModule(x)?.prerequisites ?? []));
  }
  return s;
};
const unknownCount = (r: ContentRepository, id: string, base: Set<string>, extra: Set<string>[]) => {
  const m = r.getLoadedModuleBody(id)!;
  const onPath = path.before(id);
  const known: KnownSet = { has: (w) => base.has(w) || extra.some((e) => e.has(w)) || !!onPath?.has(w) };
  let n = 0;
  forEachModuleText(r, m, known, (_w, text, k) => { if (text) n += new Set(checker.unknownWords(text, k)).size; });
  return n;
};

const WIDE = process.argv.includes('--wide');
const formOwners = new Map<string, string[]>();
for (const m of repo.modules) for (const f of formsOf(m.id)) { const l = formOwners.get(f) ?? []; l.push(m.id); formOwners.set(f, l); }
/** Modules whose forms match an unknown token exactly or as a part of a compound (≥ 4 letters). */
const widePool = (id: string, base: Set<string>): string[] => {
  const m = repo.getLoadedModuleBody(id)!;
  const onPath = path.before(id);
  const tokens = new Set<string>();
  forEachModuleText(repo, m, { has: (w) => base.has(w) || !!onPath?.has(w) }, (_w, text, k) => { if (text) for (const t of checker.unknownWords(text, k)) tokens.add(t.toLowerCase()); });
  const out = new Set<string>();
  for (const [f, owners] of formOwners) {
    if (f.length < 4 && !tokens.has(f)) continue;
    for (const t of tokens) if (t === f || (f.length >= 4 && t.includes(f))) { for (const o of owners) out.add(o); break; }
  }
  return [...out];
};
const added = new Map<string, string[]>();
const order = [...repo.modules].filter((m) => m.words.length !== 10).sort((a, b) => a.recommendedOrder - b.recommendedOrder);
for (let round = 1; round <= 3; round++) {
  let changed = 0, rest = 0;
  for (const meta of order) {
    const id = meta.id;
    const base = baseOf(id);
    let now = unknownCount(repo, id, base, []);
    if (!now) continue;
    // first the old chain; with --wide (second pass) any module that teaches a form the texts lack
    // A candidate from the old chain was already reachable from the module before the cut, so it adds no
    // dependency that did not exist (the old graph has cycles through the long catalogue chains, and the
    // prerequisite closure tolerates them). --wide candidates must not close a new cycle.
    const pool = (WIDE ? widePool(id, base).filter((c) => !reaches(c, id)) : pref[id] ?? []).filter((c) => c !== id && !meta.prerequisites.includes(c));
    const goal = unknownCount(repo, id, base, pool.map(chainForms));
    const chosen: Set<string>[] = [];
    while (now > goal) {
      let best: string | undefined, bestN = now;
      for (const c of pool) { if (meta.prerequisites.includes(c)) continue; const n = unknownCount(repo, id, base, [...chosen, chainForms(c)]); if (n < bestN) { bestN = n; best = c; } }
      if (!best) break;
      chosen.push(chainForms(best));
      meta.prerequisites.push(best);
      const body = repo.getLoadedModuleBody(id)!;
      if (body.prerequisites !== meta.prerequisites) body.prerequisites.push(best);
      added.set(id, [...(added.get(id) ?? []), best]);
      now = bestN; changed++;
    }
    rest += now;
  }
  console.log(`omgång ${round}: ${changed} förkunskaper tillagda, ${rest} okända ordformer kvar i äldre moduler`);
  if (!changed) break;
}
for (const [id, list] of added) {
  const file = `src/content/data/modules/${id.slice(2)}.json`;
  const raw = fs.readFileSync(file, 'utf8');
  const m = JSON.parse(raw);
  for (const p of list) if (!m.prerequisites.includes(p)) m.prerequisites.push(p);
  fs.writeFileSync(file, JSON.stringify(m, null, 1) + (raw.endsWith('\n') ? '\n' : ''));
}
console.log(`${added.size} äldre moduler fick förkunskaper tillagda (${[...added.values()].reduce((n, l) => n + l.length, 0)} länkar).`);
