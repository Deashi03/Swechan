/**
 * Kurser: the three stigar (Vardagssvenska, Grundsvenska, Universitet) and the screens under them.
 * - SystemsOverview: the three stig buttons on the Kurser tab, with the chosen stig drawn below as part of the page.
 * - UniversityPages: STEM, Humaniora and Samhälle as pages of a sideways scroll-snap pager (1.18.10), each with its
 *   own stig; FocusSheet chooses which of them is in focus.
 * - SystemScreen, CourseScreen, TrackScreen and PathScreen: a system, a course, a track or a study path as a stig.
 * A stig is drawn by StigView/PathView. History: 1.11 (etapp 8) introduced the two systems, 1.16 the drawn stigar.
 */
import { PageSkeleton } from '../components/Skeleton';
import { reduced } from '../../feedback/fx';
import { fmt } from '../../lib/format';
import { useLiveQuery } from 'dexie-react-hooks';
import { startTransition, useEffect, useLayoutEffect, useMemo, useRef, useState, useSyncExternalStore } from 'react';
import { useTabActive } from '../app/tabActive';
import type { SystemId, TrackPath } from '../../content/tracks';
import { getContent } from '../../content/repository';
import { getDb } from '../../storage/db';
import { updateSettings } from '../../storage/settings';
import { useSettings, useToday, useTrackPath } from '../app/hooks';
import { goBack, href, navigate } from '../app/router';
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
import { showStigarNext } from './Explore';


function useDone(): Set<string> | undefined {
  return useLiveQuery(async () => new Set((await getDb().moduleProgress.where('status').equals('completed').toArray()).map((p) => p.moduleId)), []);
}

/** The senses the learner has cards for (learned words). */
function useLearned(): Set<string> | undefined {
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
 * Kurser, at the top. 1.17 (del 2, punkt 9): the stigar live here (until 1.17 on the home screen).
 * 1.18.1 (produktägaren 18 december): the three stig buttons are always at the top, whichever stig is shown –
 * Universitet too opens here, in place, so no stig needs a back arrow. Universitet's STEM, Humaniora and
 * Samhälle are pages that are swiped like the iPhone's home screen. What used to lie above the stig (the search,
 * Ämnen och Min kö, the courses, the focus) is a slim row of tools in the same band, so nothing is out of reach
 * while scrolling, and "Nästa modul" (PathView) leads back to Urara.
 */
export function SystemsOverview({ onSearch, onTopics }: { onSearch?: () => void; onTopics?: () => void }) {
  const path = useTrackPath();
  const done = useDone();
  const learned = useLearned();
  const recId = useRecommendedId();
  const settings = useSettings();
  const [stig, setStig] = useState<string>(() => { try { return localStorage.getItem('swechan.homeStig') ?? 'vardag'; } catch { return 'vardag'; } });
  const choose = (id: string) => {
    if (id === stig) { window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
    // 1.19.2: the stig is drawn as a transition, so the button answers at once (StigButtons) and a second tap
    // on another stig is never kept waiting behind the first one's drawing.
    startTransition(() => setStig(id));
    try { localStorage.setItem('swechan.homeStig', id); } catch { /* private mode */ }
  };
  const hop = useHop();
  const [uniPage, setUniPage] = useState<string | null>(() => { try { return localStorage.getItem('swechan.uniPage'); } catch { return null; } });
  const [picking, setPicking] = useState(false);
  // 1.18.3: a link to a stig (a university path, a finished module) chooses it here even while Kurser is kept open.
  useEffect(() => {
    const on = () => {
      try {
        setStig(localStorage.getItem('swechan.homeStig') ?? 'vardag');
        setUniPage(localStorage.getItem('swechan.uniPage'));
      } catch { /* private mode */ }
    };
    window.addEventListener('swechan:stigar', on);
    return () => window.removeEventListener('swechan:stigar', on);
  }, []);
  // The tools work before the stigar are read, so Ämnen and the search are never waiting on them.
  if (!path || !done) return (
    <section className="stack-sm" aria-label="Tre stigar">
      <div className="stig-bar"><div className="stig-tools"><span /><span className="stig-tool-icons">
        {onTopics && <button type="button" className="stig-tool" onClick={onTopics} aria-label="Ämnen och Min kö"><Icon name="menu" size={18} /></button>}
        {onSearch && <button type="button" className="stig-tool" onClick={onSearch} aria-label="Sök moduler, ämnen och ord"><Icon name="search" size={18} /></button>}
      </span></div></div>
    </section>
  );
  const repo = getContent();
  const newWordsOf = (id: string) => (repo.getModule(id)?.words ?? []).filter((w) => !learned?.has(w.senseId)).length;
  const stigar = homeStigar(path);
  const shown = stigar.find((st) => st.id === stig) ?? stigar[0]!;
  const uni = shown.id === 'universitet';
  const paths = path.universityPaths().filter((p) => !p.standalone);
  const page = Math.max(0, paths.findIndex((p) => p.id === (uniPage ?? settings.focusPath)));
  const setPage = (i: number) => { const id = paths[i]?.id ?? null; setUniPage(id); try { if (id) localStorage.setItem('swechan.uniPage', id); } catch { /* private mode */ } };
  const focus = settings.focusPath;
  return (
    <section className="stack-sm" aria-label="Tre stigar">
      <div className="stig-bar">
      <StigButtons stigar={stigar} shownId={shown.id} path={path} done={done} choose={choose} />
      <div className="stig-tools">
        {uni ? (
          <UniDots paths={paths} page={page} focus={focus} setPage={setPage} />
        ) : (
          <a className="stig-tool-link xsmall" href={href(shown.route)}>Kurser och spår <Icon name="chevron" size={12} /></a>
        )}
        <span className="stig-tool-icons">
          {uni && (
            <button type="button" className={`stig-tool${focus ? ' on' : ''}`} onClick={() => setPicking(true)} aria-label={`Fokus: ${focus ? paths.find((p) => p.id === focus)?.titleSv : 'inget'}. Välj fokus`}>
              <Icon name="star" size={18} />
            </button>
          )}
          {onTopics && <button type="button" className="stig-tool" onClick={onTopics} aria-label="Ämnen och Min kö"><Icon name="menu" size={18} /></button>}
          {onSearch && <button type="button" className="stig-tool" onClick={onSearch} aria-label="Sök moduler, ämnen och ord"><Icon name="search" size={18} /></button>}
        </span>
      </div>
      </div>
      {uni ? (
        <UniversityPages path={path} done={done} paths={paths} page={page} setPage={setPage} newWordsOf={newWordsOf} recId={recId} hop={hop} />
      ) : (
        <StigView key={shown.id} path={path} ids={shown.ids} done={done} tone={shown.tone} title={shown.titleSv} newWordsOf={newWordsOf} currentId={recId} hop={hop} urara={{ name: 'urara', play: false, label: 'Urara' }} page />
      )}
      {picking && <FocusSheet path={path} current={settings.focusPath} onClose={() => setPicking(false)} onSaved={(id) => { const i = paths.findIndex((p) => p.id === id); if (i >= 0) setPage(i); }} />}
    </section>
  );
}

/**
 * The three stig buttons. 1.19.2 (produktägaren: varje knapp ska svara direkt): the button you tap is marked in
 * the same frame, on its own, while the stig it opens (up to three pages of a thousand modules) is drawn after it.
 */
export function StigButtons({ stigar, shownId, path, done, choose }: { stigar: ReturnType<typeof homeStigar>; shownId: string; path: TrackPath; done: Set<string>; choose: (id: string) => void }) {
  const [pressed, setPressed] = useState<string | null>(null);
  useEffect(() => setPressed(null), [shownId]);
  const on = pressed ?? shownId;
  return (
    <div className="system-bars three" role="group" aria-label="Stigar">
      {stigar.map((st) => {
        const course = st.system && st.id !== 'universitet' ? path.currentCourse(st.system, done) : undefined;
        const ids = course ? path.modulesOfCourse(course) : st.ids;
        const doneN = ids.filter((id) => done.has(id)).length;
        const label = `${st.titleSv}${course ? `, ${course.titleSv}` : ''}: ${doneN} av ${ids.length} moduler`;
        return (
          <button key={st.id} type="button" className={`system-bar ${st.tone}${on === st.id ? ' on' : ''}`} aria-pressed={on === st.id} aria-label={label} onClick={() => { if (st.id !== shownId) setPressed(st.id); choose(st.id); }}>
            <strong>{st.titleSv}</strong>
            <ProgressBar value={doneN} max={ids.length} label={st.titleSv} onPrimary />
            <span className="xsmall">{fmt(doneN)} av {fmt(ids.length)}</span>
          </button>
        );
      })}
    </div>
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
  if (id === 'universitet') return <UniversityRedirect initialPath={initialPath} />;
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

/**
 * 1.18.11 (produktägaren: rubriken ändras en halv sekund efter svepet): the page the pager is over right now, while
 * the finger moves – the name and the dots follow it at once, the way the dots of the iPhone's home screen do. Kept
 * outside React state, so a swipe renders only the dots, never the stigar.
 */
let liveUni = -1;
const liveSubs = new Set<() => void>();
function setLiveUni(i: number): void { if (i !== liveUni) { liveUni = i; liveSubs.forEach((f) => f()); } }
const subscribeLive = (f: () => void) => { liveSubs.add(f); return () => { liveSubs.delete(f); }; };

function UniDots({ paths, page, focus, setPage }: { paths: ReturnType<TrackPath['universityPaths']>; page: number; focus?: string | null; setPage: (i: number) => void }) {
  const live = useSyncExternalStore(subscribeLive, () => liveUni);
  const at = live >= 0 && live < paths.length ? live : page;
  const id = paths[at]?.id;
  return (
    <div className={`uni-dots tone-${id}`}>
      <strong className="uni-dots-name" aria-live="polite">{paths[at]?.titleSv}{focus === id && <span className="uni-dot-star" aria-hidden> ★</span>}</strong>
      <span role="tablist" aria-label="Universitetets stigar" className="uni-dots-row">
        {paths.map((sp, i) => (
          <button key={sp.id} type="button" role="tab" id={`uni-tab-${sp.id}`} aria-selected={i === at} aria-controls="uni-page" aria-label={focus === sp.id ? `${sp.titleSv}, i fokus` : sp.titleSv} className={`uni-dot tone-${sp.id}${i === at ? ' on' : ''}`} onClick={() => setPage(i)}>
            <span className="uni-dot-mark" aria-hidden />
          </button>
        ))}
      </span>
    </div>
  );
}

/**
 * 1.18.10 (produktägaren: "bygg om det med en annan metod"): STEM, Humaniora and Samhälle are pages of the browser's
 * own sideways scroller with scroll snap, as web.dev recommends for carousels and pagers. The finger moves the pages
 * natively, so no script runs during a swipe and nothing is built when it ends: all three pages are always drawn.
 * Each page scrolls its stig in its own box, the height of the screen, so no layer is taller than the screen
 * (WebKit draws a moving layer tens of thousands of pixels tall blank for a moment, bug 241458) and each page keeps
 * Urara in the middle by itself. Before 1.18.10 the page was moved by hand with transforms, a window and pictures
 * of the neighbouring pages (1.18.1–1.18.9); all of that is gone.
 */
function UniversityPages({ path, done, paths, page, setPage, newWordsOf, recId, hop }: {
  path: TrackPath; done: Set<string>; paths: ReturnType<TrackPath['universityPaths']>; page: number; setPage: (i: number) => void;
  newWordsOf: (id: string) => number; recId?: string; hop?: ReturnType<typeof useHop>;
}) {
  const pager = useRef<HTMLDivElement>(null);
  const settings = useSettings();
  const repo = getContent();
  const active = useTabActive();
  // The pager fills the screen from where it starts down to the tab bar, so the window itself does not scroll.
  const [height, setHeight] = useState<number | undefined>(undefined);
  useLayoutEffect(() => {
    if (!active) return;
    const measure = () => {
      const el = pager.current;
      if (!el) return;
      const top = el.getBoundingClientRect().top + window.scrollY;
      const bar = document.querySelector<HTMLElement>('.tabbar')?.offsetHeight ?? 0;
      setHeight(Math.max(320, Math.round((window.innerHeight || 700) - top - bar)));
    };
    measure();
    window.addEventListener('resize', measure);
    return () => window.removeEventListener('resize', measure);
  }, [active]);
  // The page the scroller has come to rest on is the page (the dots and the name follow it).
  const settling = useRef(0);
  useEffect(() => { setLiveUni(-1); return () => setLiveUni(-1); }, []);
  const onScroll = () => {
    const el0 = pager.current;
    if (el0?.clientWidth) setLiveUni(Math.max(0, Math.min(paths.length - 1, Math.round(el0.scrollLeft / el0.clientWidth))));
    settle();
  };
  // 1.19.2: while a finger holds the pager the page is not settled, however still it is held. Settling there
  // rendered the stigar and scrolled the pager to the nearest page under the finger, and the swipe that
  // followed started late.
  const touching = useRef(false);
  const settle = () => {
    clearTimeout(settling.current);
    settling.current = window.setTimeout(() => {
      const el = pager.current;
      if (!el || !el.clientWidth || touching.current) return;
      const i = Math.round(el.scrollLeft / el.clientWidth);
      if (i !== page && i >= 0 && i < paths.length) setPage(i);
    }, 90);
  };
  const onTouch = (e: React.TouchEvent) => { touching.current = e.touches.length > 0; if (!touching.current) settle(); };
  useEffect(() => () => clearTimeout(settling.current), []);
  // A tap on a dot, the focus or a link scrolls the pager to the page (at once the first time).
  const placed = useRef(false);
  useLayoutEffect(() => {
    const el = pager.current;
    if (!el || !el.clientWidth) return;
    const left = page * el.clientWidth;
    if (Math.abs(el.scrollLeft - left) < 2) { placed.current = true; return; }
    el.scrollTo({ left, behavior: placed.current && !reduced() ? 'smooth' : 'auto' });
    placed.current = true;
  }, [page, height, active]);
  return (
    <div ref={pager} className="uni-pager" style={height ? { height } : undefined} onScroll={onScroll} onTouchStart={onTouch} onTouchEnd={onTouch} onTouchCancel={onTouch}>
      {paths.map((sp, i) => {
        const mods = path.modulesOfPath(sp.id);
        const n = mods.filter((m) => done.has(m)).length;
        const ids = mods.filter((m) => repo.getModule(m));
        const on = i === page;
        return (
          <section key={sp.id} className={`uni-page tone-${sp.id}${on ? ' on' : ''}`} role="tabpanel" id={on ? 'uni-page' : undefined} aria-labelledby={`uni-tab-${sp.id}`} aria-hidden={on ? undefined : true} inert={!on}>
            <StigView path={path} ids={ids} done={done} tone={sp.id} title={sp.titleSv} newWordsOf={newWordsOf} currentId={recId} hop={on ? hop : undefined} pager shown={on}
              above={(
                <div className="stack-xs uni-page-head">
                  <span className="small muted">{sp.descriptionSv}{settings.focusPath === sp.id ? ' Fokus: får två av tre universitetsdagar.' : ''}</span>
                  <ProgressBar value={n} max={mods.length} label={`${sp.titleSv}: ${n} av ${mods.length}`} />
                  <span className="xsmall muted">{fmt(n)} av {fmt(mods.length)} moduler klara</span>
                </div>
              )} />
          </section>
        );
      })}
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

/** 1.18.1: Universitet lives in Kurser now; the old address (the blue card, links) opens it there. */
function UniversityRedirect({ initialPath }: { initialPath?: string }) {
  useEffect(() => {
    try {
      localStorage.setItem('swechan.homeStig', 'universitet');
      if (initialPath) localStorage.setItem('swechan.uniPage', initialPath);
    } catch { /* private mode */ }
    showStigarNext();
    navigate({ name: 'explore' }, { replace: true });
  }, [initialPath]);
  return <PageSkeleton />;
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
 * A study path. Grundsvenska is a drawn stig of its own; STEM, Humaniora and Samhälle open the university view
 * on their page. `section` is kept for old links to a stig inside them (removed in 1.17.2).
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
      {/* 1.18.1: the back arrow stays at the top while the stig scrolls. */}
      <div className="stig-band"><PageHeader title={back} onBack={onBack} /></div>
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
