/**
 * The recommended order of the two systems (1.6, docs/TRACKS_PLAN.md) – `npm run tracks:order`.
 *
 * Three parts, all pure:
 *   1. `computeNeeds`: for every module, the words its texts use that are taught in other modules.
 *   2. `buildOrder`: the order of each system. Universitetsord follows the subjects' ladders (catalogue
 *      order within a subject, the tracks take turns); Vardagssvenska goes from easy and useful to hard
 *      and is pulled towards the words the university modules need next.
 *   3. `walkPath`: the exact check – which word forms in a module's texts are not yet learned when the
 *      path is followed (same rules as `checkVocabulary`). This is the quality metric that may not get worse.
 */
import { allForms } from '../morphology';
import type { ContentRepository } from '../repository';
import { Level, type Module } from '../schema';
import { configProblems, topicPlace, type SystemId, type TrackConfig, type TrackOrderFile } from '../tracks';
import { VocabularyChecker, forEachModuleText, type CoreVocabulary, type KnownSet, type PathKnowledge } from '../vocabularyCheck';

export type OrderModule = {
  id: string;
  /** Catalogue topic, e.g. "R06-A03-T01". */
  topicId: string;
  area: string;
  system: SystemId;
  track: string;
  words: string[];
  /** Mean level of the words, A1 = 1 … C2 = 6. */
  level: number;
  priority: number;
  catalogOrder: number;
  /** A ten-word or five-word module (etapp 5–6 and 11c: written for the path). In Universitetsord they come first in their subject and their track. */
  ten: boolean;
};

const TOPIC_ID = /^R\d\d-A\d\d-T\d\d$/;

/** The published modules with their place in the configuration. `placements`: topic for modules without a catalogue category. */
export function orderModules(repo: ContentRepository, config: TrackConfig, placements: Record<string, string>): { modules: OrderModule[]; problems: string[] } {
  const problems: string[] = [];
  const modules: OrderModule[] = [];
  for (const m of repo.modules) {
    const topicId = TOPIC_ID.test(m.categoryId) ? m.categoryId : placements[m.id];
    const place = topicId ? topicPlace(config, topicId) : undefined;
    if (!topicId || !place) { problems.push(`${m.id}: ingen plats i något spår (${topicId ?? m.categoryId})`); continue; }
    const levels = m.words.map((w) => {
      const ref = repo.getSense(w.senseId);
      return Level.options.indexOf(ref?.sense.level ?? ref?.entry.level ?? m.level) + 1;
    });
    modules.push({
      id: m.id, topicId, area: place.area.area, system: place.system.id, track: place.track.id,
      words: m.words.map((w) => w.senseId),
      level: levels.reduce((a, b) => a + b, 0) / Math.max(1, levels.length),
      priority: place.area.priority ?? 1.5,
      catalogOrder: m.recommendedOrder,
      ten: m.words.length === 10 || m.words.length === 5,
    });
  }
  problems.push(...configProblems(config, [...new Set(modules.map((m) => m.topicId))]));
  return { modules, problems };
}

/** A word form a module's texts use: `providers` are the alternative sets of senses that make it known. */
export type Need = { token: string; providers: string[][] };

const EMPTY: KnownSet = { has: () => false };

export function computeNeeds(repo: ContentRepository, core: CoreVocabulary, bodies: Module[]): Map<string, Need[]> {
  const checker = new VocabularyChecker(core);
  const formsOf = new Map<string, Set<string>>();
  const formIndex = new Map<string, Set<string>>();
  const wordIndex = new Map<string, Set<string>>();
  const add = (m: Map<string, Set<string>>, k: string, v: string) => { let s = m.get(k); if (!s) m.set(k, (s = new Set())); s.add(v); };
  for (const b of bodies) for (const w of b.words) {
    if (formsOf.has(w.senseId)) continue;
    const ref = repo.getSense(w.senseId);
    if (!ref) continue;
    const forms = new Set(allForms(ref.entry));
    formsOf.set(w.senseId, forms);
    for (const f of forms) { add(formIndex, f, w.senseId); if (f.includes(' ')) for (const part of f.split(' ')) add(wordIndex, part, w.senseId); }
  }
  const withSenses = (known: KnownSet, ids: string[]): KnownSet => {
    const sets = ids.map((id) => formsOf.get(id)!);
    return { has: (w) => known.has(w) || sets.some((s) => s.has(w)) };
  };
  const out = new Map<string, Need[]>();
  for (const body of bodies) {
    const needs = new Map<string, Need>();
    forEachModuleText(repo, body, EMPTY, (_where, text, known) => {
      if (!text) return;
      const seen = new Set<string>();
      for (const raw of checker.unknownWords(text, known)) {
        const u = raw.toLowerCase();
        if (seen.has(u)) continue;
        seen.add(u);
        const cands = new Set<string>();
        for (let i = 0; i < u.length; i++) for (let j = i + 2; j <= u.length; j++) formIndex.get(u.slice(i, j))?.forEach((x) => cands.add(x));
        wordIndex.get(u)?.forEach((x) => cands.add(x));
        const gone = (ids: string[]) => !checker.unknownWords(text, withSenses(known, ids)).some((x) => x.toLowerCase() === u);
        const list = [...cands].sort();
        const providers: string[][] = list.filter((id) => gone([id])).map((id) => [id]);
        const single = new Set(providers.map((p) => p[0]!));
        const rest = list.filter((id) => !single.has(id));
        // compounds of two target words ("istid" + "landskap")
        for (let a = 0; a < rest.length; a++) for (let b = a + 1; b < rest.length; b++) {
          if (checker.isKnown(raw, withSenses(known, [rest[a]!, rest[b]!]))) providers.push([rest[a]!, rest[b]!]);
        }
        const key = `${u}|${providers.map((p) => p.join('+')).join(',')}`;
        if (!needs.has(key)) needs.set(key, { token: u, providers });
      }
    });
    out.set(body.id, [...needs.values()].filter((n) => n.providers.length > 0));
  }
  return out;
}

type Sim = { vardag: string[]; universitet: string[] };

const stepValue = <T>(steps: [number, T][], pos: number, fallback: T): T => steps.find(([limit]) => pos <= limit)?.[1] ?? fallback;

/** One pass over the whole path. `uPrev`: the university order of the previous pass, for the pull. */
function simulate(config: TrackConfig, mods: OrderModule[], needs: Map<string, Need[]>, uPrev: string[] | undefined): Sim {
  const V = config.order.vardag;
  const U = config.order.universitet;
  const byId = new Map(mods.map((m) => [m.id, m]));
  const needOf = (id: string) => needs.get(id) ?? [];

  // --- what is learned so far, and how many needs of each module are still unmet ---
  const learned = new Set<string>();
  const met = new Map<string, boolean[]>();
  const unmet = new Map<string, number>();
  const senseToNeeds = new Map<string, [string, number][]>();
  for (const m of mods) {
    const ns = needOf(m.id);
    met.set(m.id, ns.map(() => false));
    unmet.set(m.id, ns.length);
    ns.forEach((n, i) => { for (const s of new Set(n.providers.flat())) { let l = senseToNeeds.get(s); if (!l) senseToNeeds.set(s, (l = [])); l.push([m.id, i]); } });
  }
  const learn = (id: string) => {
    for (const s of byId.get(id)!.words) {
      if (learned.has(s)) continue;
      learned.add(s);
      for (const [x, i] of senseToNeeds.get(s) ?? []) {
        const flags = met.get(x)!;
        if (flags[i]) continue;
        if (needOf(x)[i]!.providers.some((p) => p.every((y) => learned.has(y)))) { flags[i] = true; unmet.set(x, unmet.get(x)! - 1); }
      }
    }
  };

  // --- the pull: everyday senses that university modules need, with the place of the module that needs them ---
  const inU = new Set<string>();
  const inV = new Set<string>();
  for (const m of mods) for (const s of m.words) (m.system === 'universitet' ? inU : inV).add(s);
  const demand = new Map<string, number[]>();
  if (uPrev && V.pull > 0) {
    uPrev.forEach((id, i) => {
      for (const n of needOf(id)) {
        if (n.providers.some((p) => p.every((s) => inU.has(s)))) continue; // the university system teaches it itself
        const everyday = n.providers.find((p) => p.every((s) => inV.has(s)));
        if (everyday) for (const s of everyday) { let l = demand.get(s); if (!l) demand.set(s, (l = [])); l.push(i + 1); }
      }
    });
  }

  // --- Vardagssvenska ---
  const vRem = new Set(mods.filter((m) => m.system === 'vardag').map((m) => m.id));
  const vBase = new Map(mods.map((m) => [m.id, m.level - V.priorityWeight * (m.priority - 1.5)]));
  const vTracks = config.systems.find((s) => s.id === 'vardag')!.tracks.map((t) => t.id);
  const vCred = new Map<string, number>(vTracks.map((t) => [t, 0]));
  const vAreas: string[] = [];
  let vLastTrack: string | undefined;
  let vPos = 0;
  let uReal = 1;
  const takeV = (id: string) => { const m = byId.get(id)!; vRem.delete(id); vAreas.push(m.area); vLastTrack = m.track; return id; };
  const pickV = (): string | undefined => {
    vPos++;
    if (!vRem.size) return undefined;
    if (vPos === 1 && config.order.first && vRem.has(config.order.first)) return takeV(config.order.first);
    const rem = [...vRem].map((id) => byId.get(id)!);
    const k = stepValue(V.maxUnmet, vPos, 99999);
    let cands = rem.filter((m) => unmet.get(m.id)! <= k);
    if (!cands.length) { const min = Math.min(...rem.map((m) => unmet.get(m.id)!)); cands = rem.filter((m) => unmet.get(m.id) === min); }
    const cap = stepValue(V.levelCaps, vPos, 9);
    const capped = cands.filter((m) => m.level - 0.25 * (m.priority - 1.5) <= cap);
    if (capped.length) cands = capped;
    const recent = vAreas.slice(-V.areaWindow);
    const spread = cands.filter((m) => recent.filter((a) => a === m.area).length < V.areaMax);
    if (spread.length) cands = spread;
    const remT = new Map<string, number>();
    for (const m of rem) remT.set(m.track, (remT.get(m.track) ?? 0) + 1);
    const W: Record<string, number> = stepValue<Record<string, number> | undefined>(V.trackWeights, vPos, undefined) ?? Object.fromEntries(remT);
    const live = vTracks.filter((t) => (remT.get(t) ?? 0) > 0 && W[t] !== undefined);
    const total = vTracks.reduce((a, t) => a + (W[t] ?? 0), 0);
    for (const t of live) vCred.set(t, Math.min(vCred.get(t)! + W[t]!, 1.5 * total));
    const withCands = vTracks.filter((t) => cands.some((m) => m.track === t));
    const opts = withCands.filter((t) => t !== vLastTrack).length ? withCands.filter((t) => t !== vLastTrack) : withCands;
    let track = opts[0]!;
    for (const t of opts) if (vCred.get(t)! > vCred.get(track)! || (vCred.get(t) === vCred.get(track) && (W[t] ?? 0) > (W[track] ?? 0))) track = t;
    vCred.set(track, vCred.get(track)! - live.reduce((a, t) => a + W[t]!, 0));
    const last3 = vAreas.slice(-3);
    const eff = (m: OrderModule) => {
      let b = 0;
      if (V.pull > 0) for (const s of m.words) for (const p of demand.get(s) ?? []) if (p >= uReal) b += Math.exp(-(p - uReal) / V.pullHorizon);
      return vBase.get(m.id)! + V.unmetWeight * unmet.get(m.id)! + (last3.includes(m.area) ? V.repeatAreaPenalty : 0) - V.pull * Math.log1p(b);
    };
    let best: OrderModule | undefined;
    let bestScore = Infinity;
    for (const m of cands.filter((x) => x.track === track).sort((a, b) => a.catalogOrder - b.catalogOrder || a.id.localeCompare(b.id))) {
      const score = eff(m);
      if (score < bestScore - 1e-9) { best = m; bestScore = score; }
    }
    return takeV(best!.id);
  };

  // --- Universitetsord: one ladder per subject ---
  const uSystem = config.systems.find((s) => s.id === 'universitet')!;
  type Ladder = { area: string; track: string; start: number; ids: string[]; head: number; lead?: { first: number; every: number } };
  const ladders: Ladder[] = [];
  for (const t of uSystem.tracks) for (const a of t.areas) {
    const topicRank = (topicId: string) => { const code = topicId.slice(8); const i = a.topicOrder?.indexOf(code) ?? -1; return i >= 0 ? i : 100 + Number(code.slice(1)); };
    const ids = mods.filter((m) => m.system === 'universitet' && m.track === t.id && m.area === a.area)
      // ten-word modules follow their cut (recommendedOrder), the older modules the catalogue's topics
      .sort((x, y) => Number(y.ten) - Number(x.ten) || (x.ten && y.ten ? 0 : topicRank(x.topicId) - topicRank(y.topicId)) || x.catalogOrder - y.catalogOrder || x.id.localeCompare(y.id)).map((m) => m.id);
    if (ids.length) ladders.push({ area: a.area, track: t.id, start: a.start ?? 0, ids, head: 0, ...(a.lead ? { lead: a.lead } : {}) });
  }
  const uCred = new Map<string, number>(uSystem.tracks.map((t) => [t.id, 0]));
  let uLastTrack: string | undefined;
  let uPos = 0;
  const pickU = (): string | undefined => {
    uPos++;
    // a leading subject (Studiesvenska) takes its fixed days and is otherwise left out of the turns
    const lead = ladders.find((l) => l.lead && l.head < l.ids.length && uPos >= l.lead.first && (uPos - l.lead.first) % l.lead.every === 0);
    if (lead) { uLastTrack = lead.track; uReal++; return lead.ids[lead.head++]; }
    const live = ladders.filter((l) => l.head < l.ids.length && !l.lead);
    if (!live.length) {
      const rest = ladders.find((l) => l.head < l.ids.length);
      if (!rest) return undefined;
      uLastTrack = rest.track; uReal++;
      return rest.ids[rest.head++];
    }
    const tracks = uSystem.tracks.filter((t) => live.some((l) => l.track === t.id));
    const total = tracks.reduce((a, t) => a + (t.weight ?? 1), 0);
    for (const t of tracks) uCred.set(t.id, Math.min(uCred.get(t.id)! + (t.weight ?? 1) / total, 1.5));
    const opts = tracks.filter((t) => t.id !== uLastTrack).length ? tracks.filter((t) => t.id !== uLastTrack) : tracks;
    let track = opts[0]!;
    for (const t of opts) if (uCred.get(t.id)! > uCred.get(track.id)! + 1e-9) track = t;
    uCred.set(track.id, uCred.get(track.id)! - 1);
    let ladder: Ladder | undefined;
    let bestScore = Infinity;
    for (const l of live.filter((x) => x.track === track.id)) {
      // the ten-word modules of a worked course come before the older modules of every subject in the track
      const score = (byId.get(l.ids[l.head]!)!.ten ? 0 : 10) + l.start + l.head / l.ids.length + U.unmetWeight * unmet.get(l.ids[l.head]!)!;
      if (score < bestScore - 1e-9) { ladder = l; bestScore = score; }
    }
    uLastTrack = track.id;
    uReal++;
    return ladder!.ids[ladder!.head++];
  };

  // --- the systems alternate, Vardagssvenska first ---
  const sim: Sim = { vardag: [], universitet: [] };
  let turn: SystemId = 'vardag';
  let vDone = false;
  let uDone = false;
  while (!(vDone && uDone)) {
    const system: SystemId = turn === 'vardag' ? (vDone ? 'universitet' : 'vardag') : (uDone ? 'vardag' : 'universitet');
    const id = system === 'vardag' ? pickV() : pickU();
    if (!id) { if (system === 'vardag') vDone = true; else uDone = true; continue; }
    sim[system].push(id);
    learn(id);
    turn = system === 'vardag' ? 'universitet' : 'vardag';
  }
  return sim;
}

/** The order of both systems. Deterministic: the same content and configuration give the same order. */
export function buildOrder(config: TrackConfig, mods: OrderModule[], needs: Map<string, Need[]>, passes = 4): TrackOrderFile {
  let sim = simulate(config, mods, needs, undefined);
  for (let i = 1; i < passes; i++) sim = simulate(config, mods, needs, sim.universitet);
  const track = new Map(mods.map((m) => [m.id, m.track]));
  const rows = (ids: string[]) => ids.map((id) => [id, track.get(id)!] as [string, string]);
  return {
    _comment: 'GENERERAD FIL – redigera inte. Ordningen räknas fram ur systems.json och innehållet med `npm run tracks:order`.',
    configVersion: config.version,
    systems: { vardag: rows(sim.vardag), universitet: rows(sim.universitet) },
  };
}

/** What a committed order must fulfil whatever the content looks like. */
export function orderProblems(config: TrackConfig, mods: OrderModule[], order: TrackOrderFile): string[] {
  const out: string[] = [];
  const byId = new Map(mods.map((m) => [m.id, m]));
  const seen = new Set<string>();
  for (const system of config.systems) {
    const heads = new Map<string, number>();
    for (const [id, trackId] of order.systems[system.id]) {
      const m = byId.get(id);
      if (!m) { out.push(`${id}: finns i ordningen men är inte en publicerad modul`); continue; }
      if (seen.has(id)) out.push(`${id}: står två gånger i ordningen`);
      seen.add(id);
      if (m.system !== system.id || m.track !== trackId) out.push(`${id}: står i ${system.id}/${trackId} men hör enligt inställningarna till ${m.system}/${m.track}`);
      if (system.id === 'universitet') {
        // the ladder: within a subject the modules come in the configured order
        const area = system.tracks.find((t) => t.id === m.track)?.areas.find((a) => a.area === m.area);
        const code = m.topicId.slice(8);
        const i = area?.topicOrder?.indexOf(code) ?? -1;
        const rank = m.ten ? m.catalogOrder : 1e12 + (i >= 0 ? i : 100 + Number(code.slice(1))) * 1e6 + m.catalogOrder;
        if ((heads.get(m.area) ?? -1) > rank) out.push(`${id}: kommer före ett tidigare steg i ämnets trappa (${m.area})`);
        heads.set(m.area, rank);
      }
    }
  }
  for (const m of mods) if (!seen.has(m.id)) out.push(`${m.id}: saknas i ordningen – kör \`npm run tracks:order\``);
  if (order.configVersion !== config.version) out.push(`order.json är räknad för inställningarnas version ${order.configVersion}, inte ${config.version}`);
  return out;
}

export type PathCase = { where: string; unknown: string[]; text: string };
export type PathModule = { moduleId: string; system: SystemId; unknown: string[]; cases: PathCase[] };

/**
 * Follows the path and reports, module by module, the word forms in its texts that are neither core
 * vocabulary nor learned earlier on the path. Same rules as `checkVocabulary`, with "the modules before
 * on the path" in place of "the prerequisite modules".
 */
export function walkPath(repo: ContentRepository, core: CoreVocabulary, sequence: { id: string; system: SystemId }[]): PathModule[] {
  const checker = new VocabularyChecker(core);
  const known = new Set<string>();
  const out: PathModule[] = [];
  for (const step of sequence) {
    const body = repo.getLoadedModuleBody(step.id);
    if (!body) continue;
    const unknown = new Set<string>();
    const cases: PathCase[] = [];
    forEachModuleText(repo, body, known, (where, text, k) => {
      if (!text) return;
      const u = [...new Set(checker.unknownWords(text, k).map((x) => x.toLowerCase()))];
      if (!u.length) return;
      u.forEach((x) => unknown.add(x));
      cases.push({ where, unknown: u, text });
    });
    out.push({ moduleId: step.id, system: step.system, unknown: [...unknown], cases });
    for (const w of body.words) { const ref = repo.getSense(w.senseId); if (ref) for (const f of allForms(ref.entry)) known.add(f); }
  }
  return out;
}

export type PathSummary = {
  /** Distinct unknown word forms per module, summed over the path. The gated number. */
  unknownForms: number;
  modules: number;
  bySystem: Record<SystemId, { modules: number; unknownForms: number; withoutUnknown: number; firstModules: number; firstUnknownForms: number }>;
};

/** `first`: how many modules at the start of each system the "first" figures cover. */
export function summarisePath(path: PathModule[], first = 150): PathSummary {
  const blank = () => ({ modules: 0, unknownForms: 0, withoutUnknown: 0, firstModules: 0, firstUnknownForms: 0 });
  const bySystem: PathSummary['bySystem'] = { vardag: blank(), universitet: blank() };
  for (const m of path) {
    const s = bySystem[m.system];
    s.modules++;
    s.unknownForms += m.unknown.length;
    if (!m.unknown.length) s.withoutUnknown++;
    if (s.modules <= first) { s.firstModules++; s.firstUnknownForms += m.unknown.length; }
  }
  return { unknownForms: bySystem.vardag.unknownForms + bySystem.universitet.unknownForms, modules: path.length, bySystem };
}

/** For the vocabulary check: every word form with the first place on the path where it is taught. */
export function pathKnowledge(repo: ContentRepository, sequence: string[]): PathKnowledge {
  const first = new Map<string, number>();
  const place = new Map<string, number>();
  sequence.forEach((id, i) => {
    place.set(id, i);
    const m = repo.getModule(id);
    if (m) for (const w of m.words) { const ref = repo.getSense(w.senseId); if (ref) for (const f of allForms(ref.entry)) if (!first.has(f)) first.set(f, i); }
  });
  return { before: (id) => { const i = place.get(id); return i === undefined ? undefined : { has: (w) => (first.get(w) ?? Infinity) < i }; } };
}
