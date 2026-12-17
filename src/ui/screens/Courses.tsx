/**
 * 1.11 (etapp 8): the two systems under Kurser (docs/TRACKS_PLAN.md, skiss 10). Kurser shows one card per system
 * with the course the learner is in; a system shows its courses (a trophy for each finished one) and its tracks
 * with the next module, and Universitetsord also the inriktning. A track lists its modules in the order they
 * come, a page at a time. Every screen keeps to at most eight choices.
 */
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState } from 'react';
import type { SystemId, TrackPath } from '../../content/tracks';
import { getContent } from '../../content/repository';
import { getDb } from '../../storage/db';
import { updateSettings } from '../../storage/settings';
import { useSettings, useToday, useTrackPath } from '../app/hooks';
import { goBack, href } from '../app/router';
import { Art } from '../art/LazyArt';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { PageHeader } from '../components/PageHeader';
import { ProgressBar } from '../components/Progress';
import { toast } from '../components/Toast';
import { StigView } from '../home/StigView';
import { homeStigar } from '../home/stigar';
import { recommendedModule } from '../../modules/moduleService';

const fmt = (n: number) => n.toLocaleString('sv-SE');

function useDone(): Set<string> | undefined {
  return useLiveQuery(async () => new Set((await getDb().moduleProgress.where('status').equals('completed').toArray()).map((p) => p.moduleId)), []);
}

/** The senses the learner has cards for (learned words). */
export function useLearned(): Set<string> | undefined {
  return useLiveQuery(async () => new Set((await getDb().cards.orderBy('senseId').uniqueKeys()) as string[]), []);
}

/** 1.17: today's recommended module, so that the stig marks it "Rekommenderad i dag". */
function useRecommendedId(): string | undefined {
  return useLiveQuery(async () => (await recommendedModule())?.id, []);
}

/** 1.16/1.18 (del 1, B1): the module finished last today – Urara hops from it once, on whichever stig it is drawn. */
export function useHop(): { from: string; onStart: () => void } | undefined {
  const today = useToday();
  const day = useLiveQuery(() => (today ? getDb().dailySessions.get(today) : undefined), [today]);
  const hopFrom = day?.modulesCompleted[day.modulesCompleted.length - 1];
  return useMemo(() => {
    if (!hopFrom) return undefined;
    try { if (localStorage.getItem('swechan.hopSeen') === hopFrom) return undefined; } catch { return undefined; }
    return { from: hopFrom, onStart: () => { try { localStorage.setItem('swechan.hopSeen', hopFrom); } catch { /* private mode */ } } };
  }, [hopFrom]);
}

function useOpened(): Set<string> {
  return useLiveQuery(async () => new Set((await getDb().rewards.toArray()).map((r) => r.id)), [], new Set<string>());
}

/**
 * Kurser, at the top. 1.17 (del 2, punkt 9): the stigar live here (until 1.17 on the home screen). Three buttons
 * choose the stig; Vardagssvenska and Grundsvenska are drawn below, whole and freely scrollable, and Universitet
 * opens STEM, Humaniora and Samhälle. Urara hops here from the module she finished to the next one.
 */
export function SystemsOverview() {
  const path = useTrackPath();
  const done = useDone();
  const learned = useLearned();
  const recId = useRecommendedId();
  const [stig, setStig] = useState<string>(() => { try { return localStorage.getItem('swechan.homeStig') ?? 'vardag'; } catch { return 'vardag'; } });
  const choose = (id: string) => { setStig(id); try { localStorage.setItem('swechan.homeStig', id); } catch { /* private mode */ } };
  const hop = useHop();
  if (!path || !done) return null;
  const repo = getContent();
  const newWordsOf = (id: string) => (repo.getModule(id)?.words ?? []).filter((w) => !learned?.has(w.senseId)).length;
  const stigar = homeStigar(path);
  const shown = stigar.find((st) => st.id === stig && st.id !== 'universitet') ?? stigar[0]!;
  return (
    <section className="stack-sm" aria-label="Tre stigar">
      {/* 1.18 (del 1, B4): the three buttons stay at the top while the stig scrolls. */}
      <div className="stig-bar">
      <div className="system-bars three" role="group" aria-label="Stigar">
        {stigar.map((st) => {
          const course = st.system && st.id !== 'universitet' ? path.currentCourse(st.system, done) : undefined;
          const ids = course ? path.modulesOfCourse(course) : st.ids;
          const doneN = ids.filter((id) => done.has(id)).length;
          const label = `${st.titleSv}${course ? `, ${course.titleSv}` : ''}: ${doneN} av ${ids.length} moduler`;
          const body = (
            <>
              <strong>{st.titleSv}</strong>
              <ProgressBar value={doneN} max={ids.length} label={st.titleSv} onPrimary />
              <span className="xsmall">{fmt(doneN)} av {fmt(ids.length)}</span>
            </>
          );
          return st.id === 'universitet'
            ? <a key={st.id} className={`system-bar ${st.tone}`} href={href(st.route)} aria-label={`${label}. Öppna Universitet`}>{body}</a>
            : <button key={st.id} type="button" className={`system-bar ${st.tone}${shown.id === st.id ? ' on' : ''}`} aria-pressed={shown.id === st.id} aria-label={label} onClick={() => choose(st.id)}>{body}</button>;
        })}
      </div>
      </div>
      <a className="row xsmall stig-open" href={href(shown.route)}>Kurser och spår i {shown.titleSv} <Icon name="chevron" size={14} /></a>
      {/* 1.17.1 (S1): the stig is part of the page, and the page scrolls it. */}
      <StigView key={shown.id} path={path} ids={shown.ids} done={done} tone={shown.tone} title={shown.titleSv} newWordsOf={newWordsOf} currentId={recId} hop={hop} urara={{ name: 'urara', play: false, label: 'Urara' }} page />
    </section>
  );
}

/** The courses of a system as a row of chips; a finished course has its trophy. */
function CourseRow({ path, systemId, pathId, done, opened }: { path: TrackPath; systemId: SystemId; pathId?: string; done: Set<string>; opened: Set<string> }) {
  const current = pathId ? path.currentPathCourse(pathId, done) : path.currentCourse(systemId, done);
  const courses = pathId ? path.pathCourses(pathId) : path.coursesOf(systemId);
  return (
    <ol className="course-row" aria-label="Kurser">
      {courses.map((c) => {
        const ids = path.modulesOfCourse(c);
        const n = ids.filter((id) => done.has(id)).length;
        const finished = n === ids.length;
        const state = finished ? 'klar' : c.id === current?.id ? 'pågår' : 'kommer';
        return (
          <li key={c.id}>
            {/* 1.17 (punkt 4): the chip looked like a button and did nothing; it opens the course as a stig. */}
            <a className={`course-chip ${finished ? 'done' : c.id === current?.id ? 'current' : ''}`} href={href({ name: 'course', id: c.id })} aria-label={`${c.titleSv}: ${fmt(n)} av ${fmt(ids.length)} moduler, ${state}${opened.has(`course:${c.id}`) ? ', pokal' : ''}. Öppna kursen`}>
              {finished && <span className="trophy-mini" aria-hidden><Icon name="trophy" size={14} /></span>}
              <strong>{c.titleSv}</strong>
              <span className="xsmall">{fmt(n)} av {fmt(ids.length)}</span>
            </a>
          </li>
        );
      })}
    </ol>
  );
}

export function SystemScreen({ id, initialPath }: { id: SystemId; initialPath?: string }) {
  const path = useTrackPath();
  const done = useDone();
  const opened = useOpened();
  if (!path || !done) return <PageSkeleton />;
  if (id === 'universitet') return <UniversityView path={path} done={done} initialPath={initialPath} />;
  const sys = path.systems.find((s) => s.id === id)!;
  const repo = getContent();
  return (
    <div className="stack">
      <PageHeader title="Kurser" onBack={() => goBack({ name: 'explore' })} />
      <header className="stack-sm">
        <h1 className={`system-title ${id}`}>{sys.titleSv}</h1>
        <p className="small muted" style={{ margin: 0 }}>{sys.descriptionSv}</p>
      </header>
      <CourseRow path={path} systemId={id} done={done} opened={opened} />
      <ul className="list track-list" aria-label="Spår">
        {sys.tracks.map((t) => {
          const mods = path.modulesOfTrack(id, t.id);
          const n = mods.filter((m) => done.has(m)).length;
          const next = mods.find((m) => !done.has(m) && repo.getModule(m));
          const course = next ? path.courseOf(next) : undefined;
          return (
            <li key={t.id}>
              <a className={`card clickable track-card ${id}`} href={href({ name: 'track', system: id, track: t.id })} style={{ textDecoration: 'none', color: 'inherit' }}>
                <Art id={t.areas[0]!.area} size={44} />
                <span className="grow stack-xs">
                  <span className="row" style={{ gap: 6, flexWrap: 'wrap' }}>
                    <strong>{t.titleSv}</strong>
                    {course && <span className={`badge ${id}`}>{course.titleSv}</span>}
                  </span>
                  <ProgressBar value={n} max={mods.length} label={`${t.titleSv}: ${n} av ${mods.length}`} />
                  <span className="xsmall muted">{next ? <>Nästa: {repo.getModule(next)!.titleSv} · </> : 'Alla klara · '}{fmt(n)} av {fmt(mods.length)}</span>
                </span>
              </a>
            </li>
          );
        })}
      </ul>
    </div>
  );
}

/** The page of the university view the learner looked at last (kept while the app is open). */
let lastUniPage: string | null = null;

/**
 * 1.16 (etapp 3, produktägarens beslut 17 december): Universitet. STEM, Humaniora and Samhälle lie side by side;
 * the learner swipes sideways between them or taps a tab. Each of them shows its own stigar (Naturvetenskap,
 * Matematik, Teknik & data …) as columns beside each other, with the next modules of each; a column opens the
 * whole drawn stig. Grundsvenska is a stig of its own (Kurser and the home screen) and is not shown here.
 */
function UniversityView({ path, done, initialPath }: { path: TrackPath; done: Set<string>; initialPath?: string }) {
  const settings = useSettings();
  const repo = getContent();
  const learned = useLearned();
  const newWordsOf = (id: string) => (repo.getModule(id)?.words ?? []).filter((w) => !learned?.has(w.senseId)).length;
  const recId = useRecommendedId();
  const hop = useHop();
  const paths = path.universityPaths();
  const sys = path.systems.find((s) => s.id === 'universitet')!;
  const [picking, setPicking] = useState(false);
  const start = Math.max(0, paths.findIndex((p) => p.id === (initialPath ?? lastUniPage ?? settings.focusPath)));
  const [page, setPage] = useState(start);
  useEffect(() => { lastUniPage = paths[page]?.id ?? null; }, [page, paths]);
  // 1.17.2: one page at a time, no sideways scroller. A scroller as tall as a whole stig was a surface tens of
  // thousands of pixels tall that iOS Safari left blank or stopped between two pages. A swipe still turns the page.
  const go = (i: number) => {
    if (i < 0 || i >= paths.length || i === page) return;
    setPage(i);
  };
  const swipe = useRef<{ x: number; y: number } | null>(null);
  const onDown = (e: React.PointerEvent) => { swipe.current = { x: e.clientX, y: e.clientY }; };
  const onUp = (e: React.PointerEvent) => {
    const s0 = swipe.current;
    swipe.current = null;
    if (!s0) return;
    const dx = e.clientX - s0.x, dy = e.clientY - s0.y;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 1.6 * Math.abs(dy)) go(page + (dx < 0 ? 1 : -1));
  };
  const focus = settings.focusPath;
  const focusTitle = focus ? paths.find((p) => p.id === focus)?.titleSv : undefined;
  return (
    <div className="stack uni-view">
      <PageHeader title="Kurser" onBack={() => goBack({ name: 'explore' })} />
      <header className="stack-sm">
        <h1 className="system-title universitet">Universitet</h1>
        <p className="small muted" style={{ margin: 0 }}>{sys.descriptionSv}</p>
      </header>
      <button className="card clickable focus-row row" onClick={() => setPicking(true)}>
        <span className="grow small" style={{ textAlign: 'left' }}>Fokus: <strong>{focusTitle ?? 'inget'}</strong><br /><span className="xsmall muted">{focusTitle ? 'Får två av tre universitetsdagar' : 'Alla stigar turas om i ordningen'}</span></span>
        <span className="small" style={{ color: 'var(--c-primary)', fontWeight: 700 }}>{focusTitle ? 'Ändra' : 'Välj'} ›</span>
      </button>
      {/* 1.17.1: the tabs sit on a band of their own at the top of the screen, never on top of the stigar. */}
      <div className="uni-tabs-bar">
      <div className="uni-tabs" role="tablist" aria-label="Stigar">
        {paths.map((sp, i) => (
          <button key={sp.id} role="tab" id={`uni-tab-${sp.id}`} aria-selected={i === page} aria-controls={`uni-page-${sp.id}`} className={`uni-tab tone-${sp.id}${i === page ? ' on' : ''}`} onClick={() => go(i)}>
            {sp.titleSv}{focus === sp.id && <span aria-label=", i fokus"> ★</span>}
          </button>
        ))}
      </div>
      </div>
      <div className="uni-pages" onPointerDown={onDown} onPointerUp={onUp} onPointerCancel={() => { swipe.current = null; }}>
        {paths.map((sp, i) => {
          if (i !== page) return null;
          const mods = path.modulesOfPath(sp.id);
          const n = mods.filter((m) => done.has(m)).length;
          const ids = mods.filter((m) => repo.getModule(m));
          return (
            <section key={sp.id} className={`uni-page tone-${sp.id}`} role="tabpanel" id={`uni-page-${sp.id}`} aria-labelledby={`uni-tab-${sp.id}`}>
              <div className="stack-sm">
                <div className="row between">
                  <span className="small muted">{sp.descriptionSv}</span>
                  {focus === sp.id && <span className="badge focus">★ Fokus</span>}
                </div>
                <ProgressBar value={n} max={mods.length} label={`${sp.titleSv}: ${n} av ${mods.length}`} />
                <span className="xsmall muted">{fmt(n)} av {fmt(mods.length)} moduler klara</span>
              </div>
              {/* 1.17.2 (produktägaren): Universitet has three stigar, STEM, Humaniora and Samhälle, with no further
                  division – one stig each, in the order the modules come. */}
              <StigView path={path} ids={ids} done={done} tone={sp.id} title={sp.titleSv} newWordsOf={newWordsOf} currentId={recId} hop={hop} page />
            </section>
          );
        })}
      </div>
      {picking && <FocusSheet path={path} current={settings.focusPath} onClose={() => setPicking(false)} onSaved={(id) => { const i = paths.findIndex((p) => p.id === id); if (i >= 0) go(i); }} />}
    </div>
  );
}

/**
 * Etapp 11: the focus. The chosen path gets two of three university days (the third is the module that comes
 * naturally next); Studiesvenska keeps its days. The sheet says honestly that the texts are written for the
 * order without focus, and that "Rekommenderad före denna" shows what to do first.
 */
function FocusSheet({ path, current, onClose, onSaved }: { path: TrackPath; current: string | null; onClose: () => void; onSaved?: (id: string | null) => void }) {
  const [choice, setChoice] = useState<string | null>(current);
  const options = path.focusablePaths();
  const save = async () => {
    await updateSettings({ focusPath: choice, focusPathSince: choice ? Date.now() : null });
    toast(choice ? `Fokus: ${options.find((p) => p.id === choice)?.titleSv}` : 'Inget fokus');
    onSaved?.(choice);
    onClose();
  };
  return (
    <BottomSheet title="Fokus" onClose={onClose}>
      <div className="stack focus-sheet">
        <p className="small" style={{ margin: 0 }}>Välj stigen du ska läsa. Den får två av tre universitetsdagar, och den tredje dagen kommer modulen som står på tur i den vanliga ordningen. Grundsvenska behåller sina dagar.</p>
        <Ja as="p" className="xsmall muted" text="{選|えら}んだ{道|みち}が{大学|だいがく}の{日|ひ}の3{分|ぶん}の2になります。" />
        <ul className="list" role="radiogroup" aria-label="Fokus">
          {[null, ...options.map((p) => p.id)].map((t) => {
            const sp = t ? options.find((x) => x.id === t)! : null;
            return (
              <li key={t ?? 'none'}>
                <button className={`list-item focus-option ${choice === t ? 'selected' : ''}`} role="radio" aria-checked={choice === t} onClick={() => setChoice(t)}>
                  <span className={`radio-dot ${choice === t ? 'on' : ''}`} aria-hidden />
                  <span className="grow" style={{ textAlign: 'left' }}>
                    <strong>{sp ? sp.titleSv : 'Inget fokus'}</strong><br />
                    <span className="xsmall muted">{sp ? `${sp.descriptionSv} ${fmt(path.modulesOfPath(sp.id).length)} moduler.` : 'Stigarna turas om i den vanliga ordningen'}</span>
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
        {choice && (
          <p className="xsmall muted" style={{ margin: 0 }}>
            Modulerna i stigen kommer tidigare än texterna räknade med. Ord som du inte har lärt dig än är streckade och har japansk förklaring, och modulen visar vilka moduler som är rekommenderade före den. Det du redan har gjort är kvar, och du kan byta fokus när du vill. Ett nytt fokus börjar mönstret om.
          </p>
        )}
        <button className="btn block" onClick={() => void save()} disabled={choice === current}>Spara</button>
      </div>
    </BottomSheet>
  );
}

/** A track of Vardagssvenska as a drawn stig (1.16: until 1.15 a list, six modules at a time). */
export function TrackScreen({ system, track }: { system: SystemId; track: string }) {
  const path = useTrackPath();
  if (!path) return <PageSkeleton />;
  const sys = path.systems.find((s) => s.id === system);
  const t = sys?.tracks.find((x) => x.id === track);
  if (!sys || !t) return <div className="stack"><p>Spåret finns inte.</p><a className="btn secondary" href={href({ name: 'explore' })}>Till Kurser</a></div>;
  return <StigScreen path={path} back={sys.titleSv} onBack={() => goBack({ name: 'system', id: system })} title={t.titleSv} art={t.areas[0]!.area} ids={path.modulesOfTrack(system, track)} tone={system} />;
}

/**
 * Etapp 11: a path of Universitetssvenska. 1.16 (etapp 3): Grundsvenska is a drawn stig of its own; STEM, Humaniora
 * and Samhälle open the university view on their page, and a stig inside them (`section`) is drawn whole.
 */
export function PathScreen({ id, section }: { id: string; section?: string }) {
  const path = useTrackPath();
  const done = useDone();
  const opened = useOpened();
  if (!path || !done) return <PageSkeleton />;
  const sp = path.studyPaths.find((p) => p.id === id);
  if (!sp) return <div className="stack"><p>Stigen finns inte.</p><a className="btn secondary" href={href({ name: 'explore' })}>Till Kurser</a></div>;
  const sections = path.pathSections(id);
  // 1.17.2: no stigar inside STEM, Humaniora and Samhälle any more; an old link to one opens the whole stig.
  void section;
  if (!sp.standalone) return <SystemScreen id="universitet" initialPath={id} />;
  return (
    <StigScreen path={path} back="Kurser" onBack={() => goBack({ name: 'explore' })} title={sp.titleSv} art={sections[0]?.art ?? id} ids={path.modulesOfPath(id)} tone="grund"
      intro={<>
        <p className="small muted" style={{ margin: 0 }}>{sp.descriptionSv}</p>
        {sp.courses !== false && <CourseRow path={path} systemId="universitet" pathId={id} done={done} opened={opened} />}
      </>} />
  );
}

/** 1.17 (punkt 4): a course of a system or a university path, drawn as a stig. */
export function CourseScreen({ id }: { id: string }) {
  const path = useTrackPath();
  if (!path) return <PageSkeleton />;
  const all = [...path.systems.flatMap((s) => path.coursesOf(s.id)), ...path.studyPaths.flatMap((p) => path.pathCourses(p.id))];
  const c = all.find((x) => x.id === id);
  if (!c) return <div className="stack"><p>Kursen finns inte.</p><a className="btn secondary" href={href({ name: 'explore' })}>Till Kurser</a></div>;
  const ids = path.modulesOfCourse(c);
  const sp = c.pathId ? path.studyPaths.find((p) => p.id === c.pathId) : undefined;
  const back = sp ? sp.titleSv : path.systems.find((s) => s.id === c.systemId)?.titleSv ?? 'Kurser';
  const art = sp ? path.pathSections(sp.id)[0]?.art ?? sp.id : path.systems.find((s) => s.id === c.systemId)?.tracks[0]?.areas[0]?.area ?? c.systemId;
  const onBack = () => goBack(sp ? { name: 'studyPath', id: sp.id } : { name: 'system', id: c.systemId });
  return <StigScreen path={path} back={back} onBack={onBack} title={c.titleSv} art={art} ids={ids} tone={sp?.id ?? c.systemId} />;
}

/** A whole stig: its header with the progress, and the drawn stig. */
function StigScreen({ path, back, onBack, title, art, ids, intro, tone }: { path: TrackPath; back: string; onBack: () => void; title: string; art: string; ids: readonly string[]; intro?: React.ReactNode; tone: string }) {
  const done = useDone();
  const learned = useLearned();
  const recId = useRecommendedId();
  const hop = useHop();
  const repo = getContent();
  const mods = useMemo(() => ids.filter((id) => repo.getModule(id)), [ids, repo]);
  if (!done) return <PageSkeleton />;
  const n = mods.filter((m) => done.has(m)).length;
  const newWordsOf = (id: string) => (repo.getModule(id)?.words ?? []).filter((w) => !learned?.has(w.senseId)).length;
  return (
    <div className={`stack tone-${tone}`}>
      <PageHeader title={back} onBack={onBack} />
      <header className="row" style={{ gap: 12 }}>
        <Art id={art} size={52} />
        <div className="grow stack-xs">
          <h1 style={{ margin: 0 }}>{title}</h1>
          <ProgressBar value={n} max={mods.length} label={`${title}: ${n} av ${mods.length}`} />
          <span className="xsmall muted">{fmt(n)} av {fmt(mods.length)} moduler klara</span>
        </div>
      </header>
      {intro}
      <StigView path={path} ids={mods} done={done} tone={tone} newWordsOf={newWordsOf} currentId={recId} hop={hop} page />
    </div>
  );
}
