/**
 * Etapp 9 (docs/TRACKS_PLAN.md): blandmoduler. A university module whose texts build on words that another
 * ämnesspår of Universitetsord teaches is a blandmodul: it opens when the learner has reached that step in the
 * other track. `mixedCandidates` finds the candidates mechanically (the rule of the plan: at least six words of
 * the same other track, taught earlier on the path); the list in `data/tracks/mixed.json` is the reviewed one,
 * and `mixedProblems` checks that every reviewed entry still holds. Pure.
 */
import type { ContentRepository } from '../repository';
import type { MixedFile, SystemId, TrackConfig, TrackPath } from '../tracks';
import type { Need } from './trackOrder';

/** The rule of the plan: at least this many words from one and the same other track. */
export const MIXED_MIN_WORDS = 6;

export type MixedSource = {
  trackId: string;
  /** The step in that track (1-based) that teaches the last of the words: the requirement. */
  step: number;
  /** The senses the texts use from that track, each with the step that teaches it. */
  senses: { senseId: string; lemma: string; step: number; token: string }[];
};

export type MixedCandidate = {
  moduleId: string;
  titleSv: string;
  trackId: string;
  /** 1-based place in Universitetsord and in the module's own track. */
  position: number;
  stepInTrack: number;
  sources: MixedSource[];
};

/** Areas that keep their own days (Studiesvenska): their words are meant for every subject and never make a module mixed. */
export function leadAreaSet(config: TrackConfig): Set<string> {
  return new Set(config.systems.flatMap((s) => s.tracks.flatMap((t) => t.areas.filter((a) => a.lead).map((a) => a.area))));
}

export function mixedCandidates(repo: ContentRepository, config: TrackConfig, path: TrackPath, needs: Map<string, Need[]>, min = MIXED_MIN_WORDS): MixedCandidate[] {
  const lead = leadAreaSet(config);
  const isLead = (id: string) => lead.has(repo.getModule(id)?.categoryId.slice(0, 7) ?? '');
  // Where every sense is taught first on the whole path (the systems alternating).
  const seq = path.sequence();
  const at = new Map(seq.map((id, i) => [id, i]));
  const home = new Map<string, string>();
  for (const id of seq) for (const w of repo.getModule(id)?.words ?? []) if (!home.has(w.senseId)) home.set(w.senseId, id);
  const stepOf = new Map<string, number>();
  for (const t of config.systems.find((s) => s.id === 'universitet')!.tracks) path.modulesOfTrack('universitet', t.id).forEach((id, i) => stepOf.set(id, i + 1));
  const uni: SystemId = 'universitet';
  const out: MixedCandidate[] = [];
  for (const id of path.modulesOf(uni)) {
    const place = path.placeOf(id)!;
    if (isLead(id)) continue;
    const i = at.get(id)!;
    const per = new Map<string, Map<string, { step: number; token: string }>>();
    for (const n of needs.get(id) ?? []) {
      const alt = n.providers.find((p) => p.every((s) => home.has(s)));
      if (!alt) continue;
      for (const s of alt) {
        const h = home.get(s)!;
        if (h === id) continue;
        const hp = path.placeOf(h);
        if (!hp || hp.systemId !== uni || hp.trackId === place.trackId || isLead(h)) continue;
        if ((at.get(h) ?? Infinity) >= i) continue;
        let m = per.get(hp.trackId);
        if (!m) per.set(hp.trackId, (m = new Map()));
        if (!m.has(s)) m.set(s, { step: stepOf.get(h)!, token: n.token });
      }
    }
    const sources: MixedSource[] = [...per.entries()].filter(([, m]) => m.size >= min).map(([trackId, m]) => ({
      trackId,
      step: Math.max(...[...m.values()].map((v) => v.step)),
      senses: [...m.entries()].map(([senseId, v]) => ({ senseId, lemma: repo.getSense(senseId)?.entry.lemma ?? senseId, step: v.step, token: v.token })).sort((a, b) => a.step - b.step),
    })).sort((a, b) => b.senses.length - a.senses.length);
    if (!sources.length) continue;
    out.push({ moduleId: id, titleSv: repo.getModule(id)?.titleSv ?? id, trackId: place.trackId, position: place.position, stepInTrack: stepOf.get(id)!, sources });
  }
  return out;
}

/**
 * Problems with the reviewed list: unknown modules and tracks, a source that no longer has six words from that
 * track in the texts, a requirement that differs from what the words need, and – on the path without an
 * inriktning – a blandmodul that would be locked when the path reaches it (the plan: always open on the path).
 */
export function mixedProblems(file: MixedFile, config: TrackConfig, path: TrackPath, candidates: MixedCandidate[], min = MIXED_MIN_WORDS): string[] {
  const out: string[] = [];
  const tracks = new Set(config.systems.find((s) => s.id === 'universitet')!.tracks.map((t) => t.id));
  const byId = new Map(candidates.map((c) => [c.moduleId, c]));
  const seen = new Set<string>();
  for (const e of file.modules) {
    if (seen.has(e.moduleId)) out.push(`${e.moduleId}: står två gånger`);
    seen.add(e.moduleId);
    const place = path.placeOf(e.moduleId);
    if (!place || place.systemId !== 'universitet') { out.push(`${e.moduleId}: inte en modul i Universitetsord`); continue; }
    const c = byId.get(e.moduleId);
    for (const r of e.requires) {
      if (!tracks.has(r.track)) { out.push(`${e.moduleId}: okänt spår ${r.track}`); continue; }
      if (r.track === place.trackId) out.push(`${e.moduleId}: kravet gäller modulens eget spår`);
      const src = c?.sources.find((s) => s.trackId === r.track);
      const words = r.words.filter((w) => src?.senses.some((s) => s.senseId === w));
      if (words.length < min) out.push(`${e.moduleId}: texterna bygger nu på ${words.length} av de granskade orden från ${r.track} (minst ${min}) – läs igenom modulen igen`);
      const need = Math.max(0, ...words.map((w) => src!.senses.find((s) => s.senseId === w)!.step));
      if (words.length && need !== r.step) out.push(`${e.moduleId}: kravet i ${r.track} är steg ${r.step}, men orden lärs ut till och med steg ${need}`);
    }
  }
  for (const r of file.rejected) if (seen.has(r.moduleId)) out.push(`${r.moduleId}: både godkänd och bortvald`);
  // The plan: on the recommended path a blandmodul is always open when she gets there.
  const done = new Set<string>();
  for (const id of path.sequence()) {
    const locked = path.unmetRequirements(id, done);
    if (locked.length) out.push(`${id}: låst när vägen når den (${locked.map((r) => `${r.track} steg ${r.step}, ${r.reached} klara`).join('; ')})`);
    done.add(id);
  }
  return out;
}

/** Candidates that are neither reviewed nor rejected (new after a change of the texts or the order). */
export function unreviewed(file: MixedFile, candidates: MixedCandidate[]): MixedCandidate[] {
  const known = new Set([...file.modules.map((m) => m.moduleId), ...file.rejected.map((r) => r.moduleId)]);
  return candidates.filter((c) => !known.has(c.moduleId));
}
