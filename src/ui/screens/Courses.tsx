/**
 * 1.11 (etapp 8): the two systems under Kurser (docs/TRACKS_PLAN.md, skiss 10). Kurser shows one card per system
 * with the course the learner is in; a system shows its courses (a trophy for each finished one) and its tracks
 * with the next module, and Universitetsord also the inriktning. A track lists its modules in the order they
 * come, a page at a time. Every screen keeps to at most eight choices.
 */
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { startTransition, useEffect, useMemo, useRef, useState } from 'react';
import { flushSync } from 'react-dom';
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
    setStig(id);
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
  const pageId = paths[page]?.id;
  return (
    <section className="stack-sm" aria-label="Tre stigar">
      <div className="stig-bar">
      <div className="system-bars three" role="group" aria-label="Stigar">
        {stigar.map((st) => {
          const course = st.system && st.id !== 'universitet' ? path.currentCourse(st.system, done) : undefined;
          const ids = course ? path.modulesOfCourse(course) : st.ids;
          const doneN = ids.filter((id) => done.has(id)).length;
          const label = `${st.titleSv}${course ? `, ${course.titleSv}` : ''}: ${doneN} av ${ids.length} moduler`;
          return (
            <button key={st.id} type="button" className={`system-bar ${st.tone}${shown.id === st.id ? ' on' : ''}`} aria-pressed={shown.id === st.id} aria-label={label} onClick={() => choose(st.id)}>
              <strong>{st.titleSv}</strong>
              <ProgressBar value={doneN} max={ids.length} label={st.titleSv} onPrimary />
              <span className="xsmall">{fmt(doneN)} av {fmt(ids.length)}</span>
            </button>
          );
        })}
      </div>
      <div className="stig-tools">
        {uni ? (
          <div className={`uni-dots tone-${pageId}`}>
            <strong className="uni-dots-name" aria-live="polite">{paths[page]?.titleSv}{focus === pageId && <span className="uni-dot-star" aria-label=", i fokus"> ★</span>}</strong>
            <span role="tablist" aria-label="Universitetets stigar" className="uni-dots-row">
              {paths.map((sp, i) => (
                <button key={sp.id} type="button" role="tab" id={`uni-tab-${sp.id}`} aria-selected={i === page} aria-controls="uni-page" aria-label={sp.titleSv} className={`uni-dot tone-${sp.id}${i === page ? ' on' : ''}`} onClick={() => setPage(i)}>
                  <span className="uni-dot-mark" aria-hidden />
                </button>
              ))}
            </span>
          </div>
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
 * 1.18.1 (produktägaren 18 december: "swipa mellan som en iPhone"): STEM, Humaniora and Samhälle as pages. The
 * page follows the finger sideways and snaps to the next or back; a short flick is enough. Only one page is
 * drawn (1.17.2: never a sideways scroller as tall as a stig), and the transform is only there during the swipe.
 */
/** 1.18.9: how long (ms) the slid-in picture stays after the new page's second frame. */
const HOLD_MS = 120;

function UniversityPages({ path, done, paths, page, setPage, newWordsOf, recId, hop }: {
  path: TrackPath; done: Set<string>; paths: ReturnType<TrackPath['universityPaths']>; page: number; setPage: (i: number) => void;
  newWordsOf: (id: string) => number; recId?: string; hop?: ReturnType<typeof useHop>;
}) {
  const box = useRef<HTMLDivElement>(null);
  const drag = useRef<{ x: number; y: number; t: number; dx: number; on: boolean } | null>(null);
  const clipOff = useRef<number | undefined>(undefined);
  const settings = useSettings();
  const repo = getContent();
  const win = useRef<HTMLDivElement>(null);
  const peeks = useRef<HTMLDivElement>(null);
  const [peeking, setPeeking] = useState(false);
  // 1.18.5 (produktägaren: "Direkt till stigen"): the neighbouring pages are the real stigar, built a moment
  // after a page has settled (or at once when a swipe starts before that), never a card in their place.
  const [peeksFor, setPeeksFor] = useState(-1);
  useEffect(() => {
    const t = window.setTimeout(() => startTransition(() => setPeeksFor(page)), 350);
    return () => clearTimeout(t);
  }, [page]);
  const unwindow = useRef<((keepPeeks?: boolean) => void) | null>(null);
  const resetPeeks = () => { if (peeks.current) for (const k of ['transform', 'transition', 'left', 'width'] as const) peeks.current.style[k] = ''; };
  /** 1.18.9: the neighbour's still picture stays over the new page until that page has been painted. */
  const holdOff = useRef(0);
  const endHold = () => { if (!holdOff.current) return; clearTimeout(holdOff.current); holdOff.current = 0; resetPeeks(); setPeeking(false); };
  /**
   * 1.18.2: a moving page is first put in a window the size of the screen. iOS paints a transformed layer as
   * tall as the whole stig (tens of thousands of pixels) blank for a moment, so only the screen-sized window moves.
   * The page keeps its place on the screen inside it, and the frame keeps its height so nothing scrolls.
   */
  const openWindow = () => {
    const w = win.current, frame = w?.parentElement;
    if (!w || !frame) return;
    const place = () => { const el = box.current; if (el) el.style.top = `${frame.getBoundingClientRect().top}px`; };
    if (!unwindow.current) {
      const fr = frame.getBoundingClientRect();
      placePeeks(fr); // while the page still lies in its ordinary place
      frame.style.minHeight = `${fr.height}px`;
      Object.assign(w.style, { position: 'fixed', top: '0', bottom: '0', left: `${fr.left}px`, width: `${fr.width}px`, overflow: 'hidden', zIndex: '1' });
      window.addEventListener('scroll', place, { passive: true });
      unwindow.current = (keepPeeks = false) => {
        window.removeEventListener('scroll', place);
        for (const k of ['position', 'top', 'bottom', 'left', 'width', 'overflow', 'zIndex', 'transform', 'transition', 'opacity'] as const) w.style[k] = '';
        frame.style.minHeight = '';
        if (box.current) { box.current.style.position = ''; box.current.style.top = ''; }
        if (!keepPeeks) resetPeeks();
        unwindow.current = null;
      };
    }
    const el = box.current;
    if (el) { el.style.position = 'relative'; place(); }
  };
  /**
   * 1.18.5: each neighbouring stig is placed where it will stand when it has been swiped in – with Urara's module
   * in the middle of the screen, as the stig scrolls itself when it opens – so the page that slides in is the
   * page you land on. The layer is as wide as the frame and lies right beside it, so there is no gap.
   */
  const landing = useRef<{ prev?: number; next?: number }>({});
  const placePeeks = (fr: DOMRect) => {
    const pk = peeks.current, cur = box.current;
    if (!pk || !cur) return;
    Object.assign(pk.style, { left: `${fr.left}px`, width: `${fr.width}px` });
    const h = window.innerHeight || 800;
    const docTop = cur.getBoundingClientRect().top + window.scrollY;
    // What lies below the stig on the page now (the rest of the panel, the room for the tab bar) lies below the
    // neighbour's stig too, so the neighbour stops where the page will stop scrolling.
    const ownCanvas = cur.querySelector<HTMLElement>('.path-canvas');
    const below = ownCanvas ? Math.max(0, document.documentElement.scrollHeight - (ownCanvas.getBoundingClientRect().bottom + window.scrollY)) : 0;
    landing.current = {};
    for (const sec of pk.querySelectorAll<HTMLElement>('.uni-peek > .uni-page')) {
      sec.style.top = '0px';
      const canvas = sec.querySelector<HTMLElement>('[data-current-y]');
      if (!canvas) continue;
      const off = canvas.getBoundingClientRect().top - sec.getBoundingClientRect().top;
      const y = off + Number(canvas.dataset.currentY);
      const max = Math.max(0, docTop + off + canvas.offsetHeight + below - h);
      const scroll = Math.min(max, Math.max(0, docTop + y - h / 2));
      sec.style.top = `${docTop - scroll}px`;
      landing.current[sec.parentElement!.classList.contains('prev') ? 'prev' : 'next'] = scroll;
    }
  };
  useEffect(() => () => { clearTimeout(clipOff.current); clearTimeout(holdOff.current); unwindow.current?.(); }, []);
  const set = (dx: number, ms = 0) => {
    const w = win.current;
    if (!w) return;
    clearTimeout(clipOff.current);
    if (holdOff.current) { clearTimeout(holdOff.current); holdOff.current = 0; resetPeeks(); }
    if (dx) openWindow();
    const tr = ms ? `transform ${ms}ms cubic-bezier(0.22, 1, 0.36, 1)` : 'none';
    w.style.transition = tr;
    w.style.transform = dx ? `translate3d(${dx}px, 0, 0)` : '';
    // 1.18.3: the neighbouring pages follow the finger, like the home screens of an iPhone.
    const pk = peeks.current;
    if (pk) { pk.style.transition = tr; pk.style.transform = dx ? `translate3d(${dx}px, 0, 0)` : ''; }
    if (dx) setPeeking(true);
    else clipOff.current = window.setTimeout(() => { unwindow.current?.(); setPeeking(false); }, ms + 40);
  };
  const turn = (to: number) => {
    const el = box.current;
    if (to < 0 || to >= paths.length || to === page || !el) { set(0, 220); return; }
    const w = el.clientWidth || 360;
    const dir = to > page ? 1 : -1;
    if (reducedMotion()) { set(0); setPage(to); return; }
    set(-dir * w, 200);
    // 1.18.4: when the neighbour's preview has slid in, the screen-sized window is put away first and the new page
    // is then built at once, in the same task, in its ordinary place on the page. No frame in between is drawn,
    // so the preview is replaced by the real page – never by an empty page or the wrong preview – and the new
    // stig scrolls to Urara on the real page, not inside the window.
    // 1.18.6 (produktägaren: skärmen blixtrade till efter svepet): the page is first scrolled to where the new
    // stig will stand, while only the neighbour's still picture is on the screen, and the new page is built in
    // the next frame. So the document never shrinks under the scroll in the same frame as the new page is laid
    // out (iOS then drew the sticky stig buttons blank for a frame).
    setTimeout(() => {
      clearTimeout(clipOff.current);
      const y = landing.current[dir > 0 ? 'next' : 'prev'];
      const frame = win.current?.parentElement;
      document.documentElement.dataset.pageTurn = '1';
      if (y !== undefined && frame) {
        const need = y + (window.innerHeight || 800) - (frame.getBoundingClientRect().top + window.scrollY);
        frame.style.minHeight = `${Math.max(frame.offsetHeight, Math.ceil(need))}px`;
        window.scrollTo(0, y);
      }
      requestAnimationFrame(() => {
        // 1.18.9 (produktägaren: efter svepet blixtrar skärmen blå och sedan grön): the new page is built under the
        // neighbour's still picture, which stays where it slid in until Safari has painted the new stig (its empty
        // panel came first, then the steps). Then the picture goes, and the same stig lies under it.
        unwindow.current?.(true);
        flushSync(() => setPage(to));
        delete document.documentElement.dataset.pageTurn;
        window.dispatchEvent(new Event('scroll'));
        requestAnimationFrame(() => requestAnimationFrame(() => { holdOff.current = window.setTimeout(endHold, HOLD_MS); }));
      });
    }, 200);
  };
  const onDown = (e: React.PointerEvent) => { if (e.pointerType === 'mouse' && e.button !== 0) return; drag.current = { x: e.clientX, y: e.clientY, t: performance.now(), dx: 0, on: false }; };
  const onMove = (e: React.PointerEvent) => {
    const d = drag.current;
    if (!d) return;
    const dx = e.clientX - d.x, dy = e.clientY - d.y;
    if (!d.on) {
      if (Math.abs(dy) > 10 && Math.abs(dy) > Math.abs(dx)) { drag.current = null; return; }
      if (Math.abs(dx) < 10) return;
      d.on = true;
      if (peeksFor !== page) flushSync(() => setPeeksFor(page));
    }
    // Rubber band at the first and the last page.
    const edge = (dx > 0 && page === 0) || (dx < 0 && page === paths.length - 1);
    d.dx = edge ? dx * 0.3 : dx;
    set(d.dx);
  };
  const onUp = () => {
    const d = drag.current;
    drag.current = null;
    if (!d?.on) return;
    const w = box.current?.clientWidth || 360;
    const v = d.dx / Math.max(1, performance.now() - d.t);
    if (d.dx < -w * 0.25 || v < -0.5) turn(page + 1);
    else if (d.dx > w * 0.25 || v > 0.5) turn(page - 1);
    else set(0, 220);
  };
  const sp = paths[page];
  if (!sp) return null;
  const mods = path.modulesOfPath(sp.id);
  const n = mods.filter((m) => done.has(m)).length;
  const ids = mods.filter((m) => repo.getModule(m));
  return (
    <div className="uni-pages" onPointerDown={onDown} onPointerMove={onMove} onPointerUp={onUp} onPointerCancel={() => { drag.current = null; set(0, 220); }}>
      <div ref={win} className="uni-window">
      <section ref={box} key={sp.id} className={`uni-page tone-${sp.id}`} role="tabpanel" id="uni-page" aria-labelledby={`uni-tab-${sp.id}`}>
        <div className="stack-xs uni-page-head">
          <span className="small muted">{sp.descriptionSv}{settings.focusPath === sp.id ? ' Fokus: får två av tre universitetsdagar.' : ''}</span>
          <ProgressBar value={n} max={mods.length} label={`${sp.titleSv}: ${n} av ${mods.length}`} />
          <span className="xsmall muted">{fmt(n)} av {fmt(mods.length)} moduler klara</span>
        </div>
        <StigView path={path} ids={ids} done={done} tone={sp.id} title={sp.titleSv} newWordsOf={newWordsOf} currentId={recId} hop={hop} page />
      </section>
      </div>
      <div ref={peeks} className={`uni-peeks${peeking ? ' on' : ''}`} aria-hidden inert>
        {/* 1.18.9: drawn for the page they were built for, so the one that slid in stays while the new page is painted. */}
        {peeksFor >= 0 && peeksFor > 0 && <PagePeek path={path} done={done} sp={paths[peeksFor - 1]!} side="prev" newWordsOf={newWordsOf} recId={recId} />}
        {peeksFor >= 0 && peeksFor < paths.length - 1 && <PagePeek path={path} done={done} sp={paths[peeksFor + 1]!} side="next" newWordsOf={newWordsOf} recId={recId} />}
      </div>
    </div>
  );
}

/** 1.18.5: the neighbouring university page while it is swiped in: the same head and stig as the page itself,
 *  drawn still around Urara's module (placed by `placePeeks`). */
function PagePeek({ path, done, sp, side, newWordsOf, recId }: {
  path: TrackPath; done: Set<string>; sp: ReturnType<TrackPath['universityPaths']>[number]; side: 'prev' | 'next';
  newWordsOf: (id: string) => number; recId?: string;
}) {
  const repo = getContent();
  const settings = useSettings();
  const mods = path.modulesOfPath(sp.id);
  const n = mods.filter((m) => done.has(m)).length;
  const ids = useMemo(() => mods.filter((m) => repo.getModule(m)), [mods, repo]);
  return (
    <div className={`uni-peek ${side}`}>
      <section className={`uni-page tone-${sp.id}`}>
        <div className="stack-xs uni-page-head">
          <span className="small muted">{sp.descriptionSv}{settings.focusPath === sp.id ? ' Fokus: får två av tre universitetsdagar.' : ''}</span>
          <ProgressBar value={n} max={mods.length} label={`${sp.titleSv}: ${n} av ${mods.length}`} />
          <span className="xsmall muted">{fmt(n)} av {fmt(mods.length)} moduler klara</span>
        </div>
        <StigView path={path} ids={ids} done={done} tone={sp.id} title={sp.titleSv} newWordsOf={newWordsOf} currentId={recId} page peek />
      </section>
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

const reducedMotion = () => document.documentElement.classList.contains('reduce-motion') || (!document.documentElement.classList.contains('full-motion') && !!window.matchMedia?.('(prefers-reduced-motion: reduce)').matches);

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
