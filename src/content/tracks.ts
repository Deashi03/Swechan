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
import type { ChapterIndex } from './chapters';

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

/**
 * Etapp 11: a path (stig) of Universitetssvenska – STEM, Humaniora, Samhälle and the short Studiesvenska. A path
 * groups tracks, subjects (`area`) or single modules; a module belongs to the most specific member (module, then
 * subject, then track). Every university module belongs to exactly one path (tested). A path with `lead` keeps its
 * own days with or without focus (Studiesvenska: university day 1 and every third); it cannot be the focus.
 */
export const PathMember = z.union([
  z.object({ track: z.string().regex(/^[a-z]+$/) }),
  /** 1.16: `titleSv` names the subject as a stig of its own in the university view. */
  z.object({ area: z.string().regex(/^R\d\d-A\d\d$/), titleSv: z.string().optional() }),
  z.object({ module: z.string().startsWith('m.') }),
]);
export type PathMember = z.infer<typeof PathMember>;

export const StudyPath = z.object({
  id: z.string().regex(/^[a-z]+$/),
  titleSv: z.string(),
  titleJa: z.string(),
  descriptionSv: z.string(),
  members: z.array(PathMember).min(1),
  lead: z.object({ first: z.number().int().positive(), every: z.number().int().positive() }).optional(),
  /** false: the path is one course of its own (Studiesvenska) instead of Grundkurs, Fortsättning and Fördjupning. */
  courses: z.boolean().optional(),
  /** Etapp 11c: the number of words in the path's own modules when it is not the usual 10 or 15–20 (Studiesvenska: 5). */
  moduleWords: z.number().int().positive().optional(),
  /** 1.16 (etapp 3): the path is shown as a stig of its own beside the systems (Grundsvenska), not among the university paths. */
  standalone: z.boolean().optional(),
});
export type StudyPath = z.infer<typeof StudyPath>;

export const TrackSystem = z.object({
  id: z.enum(SYSTEM_IDS),
  titleSv: z.string(),
  descriptionSv: z.string(),
  courses: z.array(Course).min(1),
  tracks: z.array(Track).min(1).max(8),
  /** Etapp 11: Universitetssvenska's paths. */
  paths: z.array(StudyPath).max(8).optional(),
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
      /** Etapp 11: the university days with a path in focus, repeated (default focus, focus, natural). */
      focusPattern: z.array(z.enum(['focus', 'natural'])).min(1).optional(),
      /**
       * Etapp 11: a text is rewritten (care pass) when, with a path in focus, it needs more not-done modules before
       * it than this, per course id. A course that is missing has no limit (Fördjupning).
       */
      rewriteLimits: z.record(z.number().int().nonnegative()).optional(),
    }),
  }),
});
export type TrackConfig = z.infer<typeof TrackConfig>;

/** Etapp 11c: the subjects (R08-A07) whose own modules have another word count than 10 or 15–20, from the paths'
 *  `moduleWords` (Studiesvenska: 5). The module named as a member of such a path keeps its own count. */
export function moduleWordsByArea(config: TrackConfig): Map<string, number> {
  const out = new Map<string, number>();
  for (const s of config.systems) for (const p of s.paths ?? []) {
    if (!p.moduleWords) continue;
    for (const m of p.members) if ('area' in m) out.set(m.area, p.moduleWords);
  }
  return out;
}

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

/** A course with its place in the system's order: modules `from` (inclusive) to `to` (exclusive), 0-based. */
export type CourseSpan = Course & { systemId: SystemId; number: number; from: number; to: number; /** Etapp 11: the course of one path. */ pathId?: string };

/**
 * Etapp 11: counters for the choice of a university module, taken from the learner's history
 * (`pathCounters`). Only modules completed as the day's recommended module count.
 */
export type PathCounters = {
  /** University modules completed as recommended (all time): decides the Studiesvenska days. */
  uniDays: number;
  /** University modules outside the lead path completed as recommended since the focus was chosen. */
  patternDays: number;
};
export const NO_COUNTERS: PathCounters = { uniDays: 0, patternDays: 0 };

/** A completed module as the path needs it. `recommended` missing = recommended (records before etapp 11). */
export type CompletedModule = { moduleId: string; completedAt?: number; recommended?: boolean };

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

/** 1.16 (etapp 3): a stig inside a university path. */
export type PathSection = { key: string; pathId: string; titleSv: string; art: string; ids: string[] };

export type ModulePlace = {
  systemId: SystemId;
  /**
   * The name of the stig the learner sees the module under (1.19): "Vardagssvenska", "Grundsvenska" (a standalone
   * path is a stig of its own and never called Universitet) or "Universitet · STEM".
   */
  systemTitle: string;
  /** 1.19: the module's 1-based place in its own stig and the stig's length, for a module of a study path. */
  stigPosition?: number;
  stigOf?: number;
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
  /** Kapitel per underämne (2026-12-19): set by the runtime loader; null in tools and tests that do not load it. */
  chapters: ChapterIndex | null = null;
  private readonly lists: Record<SystemId, string[]>;
  private readonly places = new Map<string, ModulePlace>();

  /** Etapp 11: the path of Universitetssvenska in focus, or null. A lead path (Studiesvenska) is never the focus. */
  readonly focus: string | null;
  private readonly spans: Record<SystemId, CourseSpan[]>;

  /** Etapp 9: the requirements of the blandmoduler. */
  private readonly mixed = new Map<string, MixedRequirement[]>();
  private readonly trackLists = new Map<string, string[]>();

  /** Etapp 11: the paths, which module belongs to which, and each path's modules in the order of the system. */
  readonly studyPaths: StudyPath[];
  private readonly pathOfModule = new Map<string, string>();
  private readonly pathLists = new Map<string, string[]>();
  private readonly pathSpans = new Map<string, CourseSpan[]>();
  /** 1.16 (etapp 3): the stigar inside a path – one per track or subject member, modules in the order of the system. */
  private readonly sections = new Map<string, PathSection[]>();
  private readonly leadPath: StudyPath | undefined;
  private readonly nonLead: string[];
  private readonly pattern: ('focus' | 'natural')[];

  /**
   * `focus`: the id of a path of Universitetssvenska (etapp 11). `areaOf` gives a module's subject ("R08-A07"),
   * needed for paths that group subjects; without it only track and module members are matched.
   */
  constructor(config: TrackConfig, order: TrackOrderFile, focus?: string | null, mixed?: MixedFile | null, areaOf?: (moduleId: string) => string | undefined) {
    this.systems = config.systems;
    for (const m of mixed?.modules ?? []) this.mixed.set(m.moduleId, m.requires);
    this.lists = { vardag: [], universitet: [] };
    const uni = config.systems.find((s) => s.id === 'universitet');
    this.studyPaths = uni?.paths ?? [];
    this.leadPath = this.studyPaths.find((p) => p.lead);
    this.focus = focus && this.studyPaths.some((p) => p.id === focus && !p.lead) ? focus : null;
    this.pattern = config.order.universitet.focusPattern ?? ['focus', 'focus', 'natural'];
    for (const system of config.systems) {
      const rows = order.systems[system.id];
      const titles = new Map(system.tracks.map((t) => [t.id, t.titleSv]));
      rows.forEach(([moduleId, trackId], i) => {
        this.lists[system.id].push(moduleId);
        this.places.set(moduleId, { systemId: system.id, systemTitle: system.titleSv, trackId, trackTitle: titles.get(trackId) ?? trackId, position: i + 1, of: rows.length });
      });
    }
    this.spans = { vardag: [], universitet: [] };
    for (const system of config.systems) this.spans[system.id] = courseSpans(system, this.lists[system.id].length);
    for (const system of config.systems) for (const t of system.tracks) this.trackLists.set(`${system.id}/${t.id}`, this.lists[system.id].filter((id) => this.places.get(id)?.trackId === t.id));
    // Etapp 11: the paths. The most specific member wins: a module, then a subject, then a track.
    const byModule = new Map<string, string>();
    const byArea = new Map<string, string>();
    const byTrack = new Map<string, string>();
    for (const sp of this.studyPaths) for (const m of sp.members) {
      if ('module' in m) byModule.set(m.module, sp.id);
      else if ('area' in m) byArea.set(m.area, sp.id);
      else byTrack.set(m.track, sp.id);
    }
    for (const sp of this.studyPaths) this.pathLists.set(sp.id, []);
    const trackTitles = new Map((uni?.tracks ?? []).map((t) => [t.id, t.titleSv]));
    const sectionOf = new Map<string, PathSection>();
    for (const sp of this.studyPaths) {
      const list: PathSection[] = [];
      for (const m of sp.members) {
        if ('module' in m) continue;
        const key = 'area' in m ? m.area : m.track;
        const sec: PathSection = { key, pathId: sp.id, titleSv: 'area' in m ? m.titleSv ?? sp.titleSv : trackTitles.get(m.track) ?? m.track, art: 'area' in m ? m.area : uni?.tracks.find((t) => t.id === m.track)?.areas[0]?.area ?? key, ids: [] };
        list.push(sec);
        sectionOf.set(`${sp.id}/${'area' in m ? 'a' : 't'}/${key}`, sec);
      }
      this.sections.set(sp.id, list);
    }
    for (const id of this.lists.universitet) {
      const area = areaOf?.(id);
      const trackId = this.places.get(id)!.trackId;
      const pid = byModule.get(id) ?? (area ? byArea.get(area) : undefined) ?? byTrack.get(trackId);
      if (!pid) continue;
      this.pathOfModule.set(id, pid);
      this.pathLists.get(pid)!.push(id);
      // The stig inside the path: the subject's own if the path has one, else the track's, else the first.
      const sec = (area ? sectionOf.get(`${pid}/a/${area}`) : undefined) ?? sectionOf.get(`${pid}/t/${trackId}`) ?? this.sections.get(pid)?.[0];
      sec?.ids.push(id);
    }
    // 1.19: a module is presented under its own stig. Only the names and the shown count; the order is untouched.
    for (const sp of this.studyPaths) {
      const list = this.pathLists.get(sp.id)!;
      list.forEach((id, i) => {
        const p = this.places.get(id)!;
        this.places.set(id, { ...p, systemTitle: sp.standalone ? sp.titleSv : `${uni?.titleSv ?? 'Universitet'} · ${sp.titleSv}`, stigPosition: i + 1, stigOf: list.length });
      });
    }
    this.nonLead = this.lists.universitet.filter((id) => !this.leadPath || this.pathOfModule.get(id) !== this.leadPath.id);
    for (const sp of this.studyPaths) {
      const list = this.pathLists.get(sp.id)!;
      if (sp.courses === false) {
        this.pathSpans.set(sp.id, list.length ? [{ id: sp.id, titleSv: sp.titleSv, titleJa: sp.titleJa, systemId: 'universitet', number: 1, from: 0, to: this.lists.universitet.length, pathId: sp.id }] : []);
        continue;
      }
      this.pathSpans.set(sp.id, this.spans.universitet
        .map((c) => ({ ...c, id: `${sp.id}-${c.id}`, titleSv: `${c.titleSv} i ${sp.titleSv}`, titleJa: `${sp.titleJa}の${c.titleJa}`, pathId: sp.id }))
        .filter((c) => list.some((id) => this.inSpan(id, c))));
    }
  }

  private inSpan(moduleId: string, c: CourseSpan): boolean {
    const p = this.places.get(moduleId);
    return !!p && p.systemId === c.systemId && p.position - 1 >= c.from && p.position - 1 < c.to;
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
  modulesUntilOpen(moduleId: string, done: ReadonlySet<string>, lastCompleted: string | undefined, exists: (id: string) => boolean = () => true, limit = 1500, counters: PathCounters = NO_COUNTERS): number | undefined {
    const seen = new Set(done);
    let last = lastCompleted;
    let c = counters;
    for (let n = 0; n <= limit; n++) {
      if (!this.isLocked(moduleId, seen)) return n;
      const next = this.step(seen, last, exists, c);
      if (!next) return undefined;
      seen.add(next.pick);
      last = next.pick;
      c = next.counters;
    }
    return undefined;
  }

  /** Etapp 8: the courses of a system with their places in the order. */
  coursesOf(systemId: SystemId): readonly CourseSpan[] { return this.spans[systemId]; }

  /** The course a module belongs to (in its system, by its place in the order without focus). */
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

  /** The modules of a course, in order. A course of a path has only that path's modules. */
  modulesOfCourse(course: CourseSpan): readonly string[] {
    if (course.pathId) return (this.pathLists.get(course.pathId) ?? []).filter((id) => this.inSpan(id, course));
    return this.lists[course.systemId].slice(course.from, course.to);
  }

  /** The modules of a track, in the order they come in the system. */
  modulesOfTrack(systemId: SystemId, trackId: string): string[] {
    return this.lists[systemId].filter((id) => this.places.get(id)?.trackId === trackId);
  }

  /** The modules of a system in recommended order. */
  modulesOf(systemId: SystemId): readonly string[] { return this.lists[systemId]; }

  placeOf(moduleId: string): ModulePlace | undefined { return this.places.get(moduleId); }

  // ── Etapp 11: paths ────────────────────────────────────────────────────────────────────────────────────

  /** The path a university module belongs to. */
  pathOf(moduleId: string): StudyPath | undefined {
    const id = this.pathOfModule.get(moduleId);
    return id ? this.studyPaths.find((p) => p.id === id) : undefined;
  }

  /** The modules of a path in the path's own order (the order of the system). */
  modulesOfPath(pathId: string): readonly string[] { return this.pathLists.get(pathId) ?? []; }

  /** 1.16 (etapp 3): the stigar inside a path (Naturvetenskap, Matematik and Teknik & data in STEM). */
  pathSections(pathId: string): readonly PathSection[] { return this.sections.get(pathId) ?? []; }
  /** 1.16 (etapp 3): the university paths shown in the university view (all but the standalone ones). */
  universityPaths(): StudyPath[] { return this.studyPaths.filter((p) => !p.standalone); }
  /** 1.16 (etapp 3): the paths shown as a stig of their own beside the systems (Grundsvenska). */
  standalonePaths(): StudyPath[] { return this.studyPaths.filter((p) => p.standalone); }

  /** The paths that can be the focus (all but the lead path). */
  focusablePaths(): StudyPath[] { return this.studyPaths.filter((p) => !p.lead); }

  isLeadModule(moduleId: string): boolean { return !!this.leadPath && this.pathOfModule.get(moduleId) === this.leadPath.id; }

  /** The courses of a path (Grundkurs i STEM …; a path with `courses: false` is one course). */
  pathCourses(pathId: string): readonly CourseSpan[] { return this.pathSpans.get(pathId) ?? []; }

  /** The course of a path that a university module belongs to. */
  pathCourseOf(moduleId: string): CourseSpan | undefined {
    const pid = this.pathOfModule.get(moduleId);
    return pid ? this.pathCourses(pid).find((c) => this.modulesOfCourse(c).includes(moduleId)) : undefined;
  }

  /** The course of a path the learner is in (the last one when all are done). */
  currentPathCourse(pathId: string, done: ReadonlySet<string>): CourseSpan | undefined {
    const spans = this.pathCourses(pathId);
    return spans.find((c) => this.modulesOfCourse(c).some((id) => !done.has(id))) ?? spans.at(-1);
  }

  /** The courses that a course is one of: its path's or its system's. */
  siblingCourses(course: CourseSpan): readonly CourseSpan[] {
    return course.pathId ? this.pathCourses(course.pathId) : this.coursesOf(course.systemId);
  }

  /** The next open module of a path. */
  nextInPath(pathId: string, done: ReadonlySet<string>, exists: (id: string) => boolean = () => true): string | undefined {
    return this.firstOpen(this.modulesOfPath(pathId), done, exists);
  }

  private firstOpen(list: readonly string[], done: ReadonlySet<string>, exists: (id: string) => boolean): string | undefined {
    return list.find((id) => !done.has(id) && exists(id) && !(this.mixed.has(id) && this.isLocked(id, done)));
  }

  /** The first module of a system that is not done, that `exists` and that is not a locked blandmodul. */
  nextIn(systemId: SystemId, done: ReadonlySet<string>, exists: (id: string) => boolean = () => true): string | undefined {
    // Etapp 9: a locked blandmodul waits (only with an inriktning; on the path without one it is always open).
    return this.firstOpen(this.lists[systemId], done, exists);
  }

  /**
   * Etapp 11: the module of a system for the day. Vardagssvenska, and Universitetssvenska without focus: the
   * next module in the order (exactly as in etapp 10). With a path in focus: Studiesvenska on its days (lead),
   * otherwise the focus pattern – *focus* is the next module of the focus path, *natural* the next module in the
   * order without focus (outside Studiesvenska, in any path). When one runs out, the other fills the day.
   */
  pickIn(systemId: SystemId, done: ReadonlySet<string>, exists: (id: string) => boolean, counters: PathCounters): string | undefined {
    if (systemId === 'vardag' || !this.focus) return this.nextIn(systemId, done, exists);
    const leadList = this.leadPath ? this.modulesOfPath(this.leadPath.id) : [];
    const lead = this.leadPath?.lead;
    if (lead) {
      const p = counters.uniDays + 1;
      if (p === lead.first || (p > lead.first && (p - lead.first) % lead.every === 0)) {
        const sv = this.firstOpen(leadList, done, exists);
        if (sv) return sv;
      }
    }
    const kind = this.pattern[counters.patternDays % this.pattern.length];
    const f = this.firstOpen(this.modulesOfPath(this.focus), done, exists);
    const nat = this.firstOpen(this.nonLead, done, exists);
    return (kind === 'focus' ? f ?? nat : nat ?? f) ?? this.firstOpen(leadList, done, exists);
  }

  /** One step on the path: the module for the day and the counters after it. */
  step(done: ReadonlySet<string>, lastCompleted: string | undefined, exists: (id: string) => boolean = () => true, counters: PathCounters = NO_COUNTERS): { pick: string; counters: PathCounters } | undefined {
    const system = this.turn(lastCompleted);
    const other: SystemId = system === 'vardag' ? 'universitet' : 'vardag';
    const pick = this.pickIn(system, done, exists, counters) ?? this.pickIn(other, done, exists, counters);
    if (!pick) return undefined;
    return { pick, counters: this.advance(counters, pick) };
  }

  /** The counters after a module completed as recommended. */
  advance(counters: PathCounters, moduleId: string): PathCounters {
    if (this.places.get(moduleId)?.systemId !== 'universitet') return counters;
    return { uniDays: counters.uniDays + 1, patternDays: counters.patternDays + (this.isLeadModule(moduleId) ? 0 : 1) };
  }

  /**
   * Etapp 11: the counters from the learner's history. Only modules completed as recommended count; `focusSince`
   * (when the focus was chosen) restarts the focus pattern.
   */
  countersFrom(completed: readonly CompletedModule[], focusSince?: number | null): PathCounters {
    let uniDays = 0;
    let patternDays = 0;
    for (const c of completed) {
      if (c.recommended === false || this.places.get(c.moduleId)?.systemId !== 'universitet') continue;
      uniDays++;
      if (!this.isLeadModule(c.moduleId) && (c.completedAt ?? 0) >= (focusSince ?? 0)) patternDays++;
    }
    return { uniDays, patternDays };
  }

  /** Etapp 11: the module completed most recently as recommended (it decides the turn). Free study does not count. */
  lastRecommended(completed: readonly CompletedModule[]): string | undefined {
    let best: CompletedModule | undefined;
    for (const c of completed) {
      if (c.recommended === false || !this.places.get(c.moduleId)) continue;
      if (!best || (c.completedAt ?? 0) >= (best.completedAt ?? 0)) best = c;
    }
    return best?.moduleId;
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
  recommend(done: ReadonlySet<string>, lastCompleted: string | undefined, exists: (id: string) => boolean = () => true, steps = 0, counters: PathCounters = NO_COUNTERS): string | undefined {
    const seen = new Set(done);
    let last = lastCompleted;
    let c = counters;
    let pick: string | undefined;
    for (let i = 0; i <= steps; i++) {
      const next = this.step(seen, last, exists, c);
      if (!next) return undefined;
      pick = next.pick;
      seen.add(pick);
      last = pick;
      c = next.counters;
    }
    return pick;
  }

  private seqIndex: Map<string, number> | null = null;

  /** A module's place in `sequence()` (computed once). Modules outside the path come last. */
  sequenceIndex(moduleId: string): number {
    this.seqIndex ??= new Map(this.sequence().map((id, i) => [id, i]));
    return this.seqIndex.get(moduleId) ?? Number.MAX_SAFE_INTEGER;
  }

  /** The whole path as one sequence: the systems alternate, Vardagssvenska first, until both are finished. */
  sequence(): string[] {
    const out: string[] = [];
    const done = new Set<string>();
    let last: string | undefined;
    let c = NO_COUNTERS;
    for (;;) {
      const next = this.step(done, last, undefined, c);
      if (!next) return out;
      out.push(next.pick); done.add(next.pick); last = next.pick; c = next.counters;
    }
  }
}
