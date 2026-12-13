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

export const TrackSystem = z.object({
  id: z.enum(SYSTEM_IDS),
  titleSv: z.string(),
  descriptionSv: z.string(),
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

  constructor(config: TrackConfig, order: TrackOrderFile) {
    this.systems = config.systems;
    this.lists = { vardag: [], universitet: [] };
    for (const system of config.systems) {
      const rows = order.systems[system.id];
      const titles = new Map(system.tracks.map((t) => [t.id, t.titleSv]));
      rows.forEach(([moduleId, trackId], i) => {
        this.lists[system.id].push(moduleId);
        this.places.set(moduleId, { systemId: system.id, systemTitle: system.titleSv, trackId, trackTitle: titles.get(trackId) ?? trackId, position: i + 1, of: rows.length });
      });
    }
  }

  /** The modules of a system in recommended order. */
  modulesOf(systemId: SystemId): readonly string[] { return this.lists[systemId]; }

  placeOf(moduleId: string): ModulePlace | undefined { return this.places.get(moduleId); }

  /** The first module of a system that is not done (and that `exists`). */
  nextIn(systemId: SystemId, done: ReadonlySet<string>, exists: (id: string) => boolean = () => true): string | undefined {
    return this.lists[systemId].find((id) => !done.has(id) && exists(id));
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
