/**
 * Two systems (1.6, docs/TRACKS_PLAN.md): Vardagssvenska and Universitetsord are studied on alternating
 * days. `data/tracks/systems.json` is the hand-written configuration (which subjects belong to which system
 * and track, and the rules behind the order); `data/tracks/order.json` is generated from it by
 * `npm run tracks:order` and lists the published modules of each system in recommended order.
 *
 * Pure: no storage, no UI. The module files themselves are untouched – `recommendedOrder` there is still
 * the catalogue order, and published `m.*` IDs never change.
 */
import { z } from 'zod';

const TopicCode = z.string().regex(/^T\d\d$/);

export const TrackArea = z.object({
  /** Catalogue subject, e.g. "R06-A03" (Fysik). */
  area: z.string().regex(/^R\d\d-A\d\d$/),
  /** The topics of the subject that belong to this track. Missing = all of them. */
  topics: z.array(TopicCode).min(1).optional(),
  /** Vardagssvenska: how useful the subject is early on (higher = earlier). */
  priority: z.number().optional(),
  /** Universitetsord: when the subject's ladder starts within its track (0 = first, 1 = last). */
  start: z.number().min(0).max(1).optional(),
  /** Universitetsord: the order of the topics when it differs from the catalogue's. */
  topicOrder: z.array(TopicCode).optional(),
  /**
   * Universitetsord: the subject comes on fixed days instead of taking turns – its `first` university module and
   * then every `every`-th, until its ladder is done (Studiesvenska, etapp 5: day 2 and every third university day).
   */
  lead: z.object({ first: z.number().int().positive(), every: z.number().int().positive() }).optional(),
});
export type TrackArea = z.infer<typeof TrackArea>;

export const Track = z.object({
  id: z.string().regex(/^[a-z]+$/),
  titleSv: z.string(),
  /** Universitetsord: the track's share of the days relative to the other tracks (default 1). */
  weight: z.number().positive().optional(),
  areas: z.array(TrackArea).min(1),
});
export type Track = z.infer<typeof Track>;

export const SYSTEM_IDS = ['vardag', 'universitet'] as const;
export type SystemId = (typeof SYSTEM_IDS)[number];

/**
 * Etapp 8 (1.11): a course is a stretch of a system's days – Grundkurs, Fortsättning and Fördjupning in
 * Universitetsord, Vardag 1–4 in Vardagssvenska. `modules` is its length in modules; the last course has none
 * and takes the rest. A finished course gives a trophy.
 */
export const Course = z.object({
  id: z.string().regex(/^[a-z0-9]+$/),
  titleSv: z.string(),
  titleJa: z.string(),
  modules: z.number().int().positive().optional(),
});
export type Course = z.infer<typeof Course>;

export const TrackSystem = z.object({
  id: z.enum(SYSTEM_IDS),
  titleSv: z.string(),
  descriptionSv: z.string(),
  courses: z.array(Course).min(1),
  tracks: z.array(Track).min(1).max(8),
});
export type TrackSystem = z.infer<typeof TrackSystem>;

const Steps = <T extends z.ZodTypeAny>(value: T) => z.array(z.tuple([z.number().int().positive(), value]));

export const TrackConfig = z.object({
  _comment: z.string().optional(),
  version: z.number().int().positive(),
  systems: z.array(TrackSystem).length(2),
  order: z.object({
    /** The very first module of the path. */
    first: z.string().optional(),
    vardag: z.object({
      _comment: z.string().optional(),
      levelCaps: Steps(z.number()),
      trackWeights: Steps(z.record(z.number())),
      maxUnmet: Steps(z.number().int().nonnegative()),
      areaWindow: z.number().int().positive(),
      areaMax: z.number().int().positive(),
      pull: z.number().nonnegative(),
      pullHorizon: z.number().positive(),
      unmetWeight: z.number().nonnegative(),
      repeatAreaPenalty: z.number().nonnegative(),
      priorityWeight: z.number().nonnegative(),
    }),
    universitet: z.object({
      _comment: z.string().optional(),
      unmetWeight: z.number().nonnegative(),
    }),
  }),
});
export type TrackConfig = z.infer<typeof TrackConfig>;

/** Generated: the modules of each system in recommended order, each with its track. */
export const TrackOrderFile = z.object({
  _comment: z.string().optional(),
  configVersion: z.number().int().positive(),
  systems: z.object({
    vardag: z.array(z.tuple([z.string(), z.string()])),
    universitet: z.array(z.tuple([z.string(), z.string()])),
  }),
});
export type TrackOrderFile = z.infer<typeof TrackOrderFile>;

/**
 * Etapp 9: blandmoduler. A university module whose texts build on at least six words that another ämnesspår
 * teaches opens when the learner has reached that step there (`step`: modules done in the track). The list is
 * reviewed by hand from the candidates of `npm run tracks:mixed`; `rejected` keeps the false hits with the reason.
 */
export const MixedRequirement = z.object({
  track: z.string().regex(/^[a-z]+$/),
  step: z.number().int().positive(),
  /** The senses from that track that the texts build on (shown in the sheet). */
  words: z.array(z.string()).min(1),
});
export type MixedRequirement = z.infer<typeof MixedRequirement>;

export const MixedFile = z.object({
  _comment: z.string().optional(),
  modules: z.array(z.object({ moduleId: z.string(), requires: z.array(MixedRequirement).min(1), note: z.string().optional() })),
  rejected: z.array(z.object({ moduleId: z.string(), reason: z.string() })),
});
export type MixedFile = z.infer<typeof MixedFile>;

/** A requirement that is not met yet: `reached` modules of the track are done. */
export type UnmetRequirement = MixedRequirement & { reached: number };

export type TopicPlace = { system: TrackSystem; track: Track; area: TrackArea };

/** Where a catalogue topic ("R03-A03-T04") belongs. Every topic belongs to exactly one track (`configProblems`). */
export function topicPlace(config: TrackConfig, topicId: string): TopicPlace | undefined {
  const area = topicId.slice(0, 7);
  const topic = topicId.slice(8);
  for (const system of config.systems) for (const track of system.tracks) for (const a of track.areas) {
    if (a.area === area && (!a.topics || a.topics.includes(topic))) return { system, track, area: a };
  }
  return undefined;
}

/** Problems in the configuration itself: a topic claimed by two tracks, unknown track ids in the weights. */
export function configProblems(config: TrackConfig, topicIds: string[]): string[] {
  const out: string[] = [];
  for (const id of topicIds) {
    const area = id.slice(0, 7);
    const topic = id.slice(8);
    const owners = config.systems.flatMap((s) => s.tracks.filter((t) => t.areas.some((a) => a.area === area && (!a.topics || a.topics.includes(topic)))).map((t) => `${s.id}/${t.id}`));
    if (owners.length !== 1) out.push(`${id}: hör till ${owners.length ? owners.join(' och ') : 'inget spår'}`);
  }
  const vardag = new Set(config.systems.find((s) => s.id === 'vardag')?.tracks.map((t) => t.id));
  for (const [, weights] of config.order.vardag.trackWeights) for (const t of Object.keys(weights)) if (!vardag.has(t)) out.push(`trackWeights: okänt spår ${t}`);
  return out;
}

/**
 * Etapp 8 (1.11): the inriktning. The chosen track of Universitetsord gets every other university day that is
 * not a lead day (Studiesvenska keeps its days), so it comes back every fourth day instead of every fourteenth.
 * Within each track the ladder order is kept; when one side runs out the other fills the days. Pure.
 */
export function focusOrder<T extends readonly [string, string]>(rows: readonly T[], focus: string, isLead: (moduleId: string) => boolean): T[] {
  const mine = rows.filter((r) => !isLead(r[0]) && r[1] === focus);
  const others = rows.filter((r) => !isLead(r[0]) && r[1] !== focus);
  const out: T[] = [];
  let focusTurn = true;
  for (const r of rows) {
    if (isLead(r[0])) { out.push(r); continue; }
    const pick = (focusTurn && mine.length) || !others.length ? mine.shift()! : others.shift()!;
    out.push(pick);
    focusTurn = !focusTurn;
  }
  return out;
}

/** A course with its place in the system's order: modules `from` (inclusive) to `to` (exclusive), 0-based. */
export type CourseSpan = Course & { systemId: SystemId; number: number; from: number; to: number };

export function courseSpans(system: TrackSystem, moduleCount: number): CourseSpan[] {
  let from = 0;
  return system.courses.map((c, i) => {
    const last = i === system.courses.length - 1;
    const to = last ? moduleCount : Math.min(moduleCount, from + (c.modules ?? 0));
    const span = { ...c, systemId: system.id, number: i + 1, from, to };
    from = to;
    return span;
  }).filter((c) => c.to > c.from);
}

export type ModulePlace = {
  systemId: SystemId;
  systemTitle: string;
  trackId: string;
  trackTitle: string;
  /** 1-based place in the system's order. */
  position: number;
  /** Number of modules in the system. */
  of: number;
};

/** The recommended path at runtime: lookups and "which module is next". */
export class TrackPath {
  readonly systems: TrackSystem[];
  private readonly lists: Record<SystemId, string[]>;
  private readonly places = new Map<string, ModulePlace>();

  /** Etapp 8: the chosen track of Universitetsord (inriktning), or null. */
  readonly focus: string | null;
  private readonly spans: Record<SystemId, CourseSpan[]>;

  /** Etapp 9: the requirements of the blandmoduler. */
  private readonly mixed = new Map<string, MixedRequirement[]>();
  private readonly trackLists = new Map<string, string[]>();

  constructor(config: TrackConfig, order: TrackOrderFile, focus?: { trackId: string; isLead: (moduleId: string) => boolean } | null, mixed?: MixedFile | null) {
    this.systems = config.systems;
    for (const m of mixed?.modules ?? []) this.mixed.set(m.moduleId, m.requires);
    this.lists = { vardag: [], universitet: [] };
    const uni = config.systems.find((s) => s.id === 'universitet');
    this.focus = focus && uni?.tracks.some((t) => t.id === focus.trackId) ? focus.trackId : null;
    for (const system of config.systems) {
      const rows = system.id === 'universitet' && this.focus && focus ? focusOrder(order.systems[system.id], this.focus, focus.isLead) : order.systems[system.id];
      const titles = new Map(system.tracks.map((t) => [t.id, t.titleSv]));
      rows.forEach(([moduleId, trackId], i) => {
        this.lists[system.id].push(moduleId);
        this.places.set(moduleId, { systemId: system.id, systemTitle: system.titleSv, trackId, trackTitle: titles.get(trackId) ?? trackId, position: i + 1, of: rows.length });
      });
    }
    this.spans = { vardag: [], universitet: [] };
    for (const system of config.systems) this.spans[system.id] = courseSpans(system, this.lists[system.id].length);
    for (const system of config.systems) for (const t of system.tracks) this.trackLists.set(`${system.id}/${t.id}`, this.lists[system.id].filter((id) => this.places.get(id)?.trackId === t.id));
  }

  /** Etapp 9: the requirements of a blandmodul (empty for other modules). */
  requirementsOf(moduleId: string): readonly MixedRequirement[] { return this.mixed.get(moduleId) ?? []; }

  isMixed(moduleId: string): boolean { return this.mixed.has(moduleId); }

  /** The blandmoduler in the order of Universitetsord. */
  mixedModules(): string[] { return this.lists.universitet.filter((id) => this.mixed.has(id)); }

  /** The step reached in a track of Universitetsord: how many of its modules are done. */
  stepReached(trackId: string, done: ReadonlySet<string>): number {
    return (this.trackLists.get(`universitet/${trackId}`) ?? []).filter((id) => done.has(id)).length;
  }

  /** How many modules a track of Universitetsord has. */
  trackLength(trackId: string): number { return this.trackLists.get(`universitet/${trackId}`)?.length ?? 0; }

  /** The requirements of a blandmodul that are not met with `done`. Empty: the module is open. */
  unmetRequirements(moduleId: string, done: ReadonlySet<string>): UnmetRequirement[] {
    const req = this.mixed.get(moduleId);
    if (!req) return [];
    return req.map((r) => ({ ...r, reached: this.stepReached(r.track, done) })).filter((r) => r.reached < r.step);
  }

  isLocked(moduleId: string, done: ReadonlySet<string>): boolean { return this.unmetRequirements(moduleId, done).length > 0; }

  /**
   * About how many modules on the recommended path until a locked blandmodul opens (0 when it is open), if every
   * recommendation is followed; undefined when it does not open within `limit` modules.
   */
  modulesUntilOpen(moduleId: string, done: ReadonlySet<string>, lastCompleted: string | undefined, exists: (id: string) => boolean = () => true, limit = 1500): number | undefined {
    const seen = new Set(done);
    let last = lastCompleted;
    for (let n = 0; n <= limit; n++) {
      if (!this.isLocked(moduleId, seen)) return n;
      const next = this.recommend(seen, last, exists);
      if (!next) return undefined;
      seen.add(next);
      last = next;
    }
    return undefined;
  }

  /** Etapp 8: the courses of a system with their places in the order. */
  coursesOf(systemId: SystemId): readonly CourseSpan[] { return this.spans[systemId]; }

  /** The course a module belongs to. */
  courseOf(moduleId: string): CourseSpan | undefined {
    const p = this.places.get(moduleId);
    return p ? this.spans[p.systemId].find((c) => p.position - 1 >= c.from && p.position - 1 < c.to) : undefined;
  }

  /** The course the learner is in: the one with the first module that is not done (the last one when all are). */
  currentCourse(systemId: SystemId, done: ReadonlySet<string>): CourseSpan | undefined {
    const list = this.lists[systemId];
    const spans = this.spans[systemId];
    return spans.find((c) => list.slice(c.from, c.to).some((id) => !done.has(id))) ?? spans.at(-1);
  }

  /** The modules of a course, in order. */
  modulesOfCourse(course: CourseSpan): readonly string[] { return this.lists[course.systemId].slice(course.from, course.to); }

  /** The modules of a track, in the order they come in the system. */
  modulesOfTrack(systemId: SystemId, trackId: string): string[] {
    return this.lists[systemId].filter((id) => this.places.get(id)?.trackId === trackId);
  }

  /** The modules of a system in recommended order. */
  modulesOf(systemId: SystemId): readonly string[] { return this.lists[systemId]; }

  placeOf(moduleId: string): ModulePlace | undefined { return this.places.get(moduleId); }

  /** The first module of a system that is not done, that `exists` and that is not a locked blandmodul. */
  nextIn(systemId: SystemId, done: ReadonlySet<string>, exists: (id: string) => boolean = () => true): string | undefined {
    // Etapp 9: a locked blandmodul waits (only with an inriktning; on the path without one it is always open).
    return this.lists[systemId].find((id) => !done.has(id) && exists(id) && !(this.mixed.has(id) && this.isLocked(id, done)));
  }

  /**
   * The system whose turn it is: the other one than the system of the module completed most recently
   * (`lastCompleted`), Vardagssvenska when nothing is completed yet. A module outside both systems does not count.
   */
  turn(lastCompleted: string | undefined): SystemId {
    const last = lastCompleted ? this.places.get(lastCompleted)?.systemId : undefined;
    return last === 'vardag' ? 'universitet' : 'vardag';
  }

  /**
   * The recommended module: the next one in the system whose turn it is, or in the other system when that
   * one is finished. `steps` ahead (0 = now, 1 = the module after it, …) assumes each recommendation is followed.
   */
  recommend(done: ReadonlySet<string>, lastCompleted: string | undefined, exists: (id: string) => boolean = () => true, steps = 0): string | undefined {
    const seen = new Set(done);
    let system = this.turn(lastCompleted);
    let pick: string | undefined;
    for (let i = 0; i <= steps; i++) {
      const other: SystemId = system === 'vardag' ? 'universitet' : 'vardag';
      pick = this.nextIn(system, seen, exists) ?? this.nextIn(other, seen, exists);
      if (!pick) return undefined;
      seen.add(pick);
      system = this.places.get(pick)!.systemId === 'vardag' ? 'universitet' : 'vardag';
    }
    return pick;
  }

  /** The whole path as one sequence: the systems alternate, Vardagssvenska first, until both are finished. */
  sequence(): string[] {
    const out: string[] = [];
    const done = new Set<string>();
    let last: string | undefined;
    for (;;) {
      const next = this.recommend(done, last);
      if (!next) return out;
      out.push(next); done.add(next); last = next;
    }
  }
}
