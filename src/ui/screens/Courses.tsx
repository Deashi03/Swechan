/**
 * 1.11 (etapp 8): the two systems under Kurser (docs/TRACKS_PLAN.md, skiss 10). Kurser shows one card per system
 * with the course the learner is in; a system shows its courses (a trophy for each finished one) and its tracks
 * with the next module, and Universitetsord also the inriktning. A track lists its modules in the order they
 * come, a page at a time. Every screen keeps to at most eight choices.
 */
import { isUnlockAll } from '../../dev/devTools';
import { useLiveQuery } from 'dexie-react-hooks';
import { useMemo, useState } from 'react';
import type { CourseSpan, SystemId, TrackPath } from '../../content/tracks';
import { getContent } from '../../content/repository';
import { getDb } from '../../storage/db';
import { updateSettings } from '../../storage/settings';
import type { ModuleProgressRecord } from '../../storage/types';
import { useSettings, useTrackPath } from '../app/hooks';
import { href, navigate } from '../app/router';
import { Art } from '../art/LazyArt';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { PageHeader } from '../components/PageHeader';
import { ProgressBar } from '../components/Progress';
import { toast } from '../components/Toast';
import { moduleStatusLabel } from './ModuleOverview';

const fmt = (n: number) => n.toLocaleString('sv-SE');

function useDone(): Set<string> | undefined {
  return useLiveQuery(async () => new Set((await getDb().moduleProgress.where('status').equals('completed').toArray()).map((p) => p.moduleId)), []);
}

function useOpened(): Set<string> {
  return useLiveQuery(async () => new Set((await getDb().rewards.toArray()).map((r) => r.id)), [], new Set<string>());
}

/** "Grundkurs · 4 av 274": how far the learner has come in the course she is in. */
function courseLine(path: TrackPath, c: CourseSpan | undefined, done: Set<string>): { title: string; done: number; total: number } | null {
  if (!c) return null;
  const ids = path.modulesOfCourse(c);
  return { title: c.titleSv, done: ids.filter((id) => done.has(id)).length, total: ids.length };
}

/** Kurser, at the top: one card per system, plus the chapters and trophies. */
export function SystemsOverview() {
  const path = useTrackPath();
  const done = useDone();
  const settings = useSettings();
  if (!path || !done) return null;
  const focusTitle = settings.focusPath ? path.studyPaths.find((p) => p.id === settings.focusPath)?.titleSv : undefined;
  const order: SystemId[] = ['universitet', 'vardag'];
  return (
    <section className="stack-sm" aria-label="Två system">
      <div className="section-title" style={{ marginTop: 0 }}>Två system</div>
      {order.map((id) => {
        const sys = path.systems.find((s) => s.id === id)!;
        const line = courseLine(path, path.currentCourse(id, done), done);
        const all = path.modulesOf(id);
        return (
          <a key={id} className={`card clickable system-card ${id}`} href={href({ name: 'system', id })} style={{ textDecoration: 'none', color: 'inherit' }}>
            <div className="row between"><strong>{sys.titleSv}</strong><Icon name="chevron" size={18} /></div>
            {line && (
              <>
                <div className="xsmall muted">{line.title} · {fmt(line.done)} av {fmt(line.total)} moduler</div>
                <ProgressBar value={line.done} max={line.total} label={`${sys.titleSv}, ${line.title}`} />
              </>
            )}
            <div className="xsmall muted">
              {fmt(all.filter((m) => done.has(m)).length)} av {fmt(all.length)} moduler i hela systemet
              {id === 'universitet' && <> · Fokus: {focusTitle ?? 'inget'}</>}
            </div>
          </a>
        );
      })}
      <a className="list-item card" href={href({ name: 'chapters' })} style={{ padding: '10px 16px' }}>
        <span className="icon-circle" aria-hidden><Icon name="chest" size={18} /></span>
        <span className="grow"><strong>Kapitel och pokaler</strong><br /><span className="xsmall muted">En kista efter var tionde modul, en pokal för varje kurs</span></span>
        <Icon name="chevron" size={18} />
      </a>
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
          <li key={c.id} className={`course-chip ${finished ? 'done' : c.id === current?.id ? 'current' : ''}`} aria-label={`${c.titleSv}: ${fmt(n)} av ${fmt(ids.length)} moduler, ${state}${opened.has(`course:${c.id}`) ? ', pokal' : ''}`}>
            {finished && <span className="trophy-mini" aria-hidden><Icon name="trophy" size={14} /></span>}
            <strong>{c.titleSv}</strong>
            <span className="xsmall">{fmt(n)} av {fmt(ids.length)}</span>
          </li>
        );
      })}
    </ol>
  );
}

export function SystemScreen({ id }: { id: SystemId }) {
  const path = useTrackPath();
  const done = useDone();
  const opened = useOpened();
  const settings = useSettings();
  const [picking, setPicking] = useState(false);
  if (!path || !done) return <p className="muted">Laddar …</p>;
  const sys = path.systems.find((s) => s.id === id)!;
  const repo = getContent();
  // Etapp 11: Universitetssvenska is shown as its paths (Studiesvenska, STEM, Humaniora, Samhälle), each with its own courses.
  const paths = id === 'universitet' ? path.studyPaths : [];
  const focus = id === 'universitet' ? settings.focusPath : null;
  const focusTitle = focus ? paths.find((p) => p.id === focus)?.titleSv : undefined;
  return (
    <div className="stack">
      <PageHeader title="Kurser" onBack={() => navigate({ name: 'explore' })} />
      <header className="stack-sm">
        <h1 className={`system-title ${id}`}>{sys.titleSv}</h1>
        <p className="small muted" style={{ margin: 0 }}>{sys.descriptionSv}</p>
      </header>
      {!paths.length && <CourseRow path={path} systemId={id} done={done} opened={opened} />}
      {paths.length > 0 && (
        <button className="card clickable focus-row row" onClick={() => setPicking(true)}>
          <span className="grow small" style={{ textAlign: 'left' }}>Fokus: <strong>{focusTitle ?? 'inget'}</strong><br /><span className="xsmall muted">{focusTitle ? 'Får två av tre universitetsdagar' : 'Alla stigar turas om i ordningen'}</span></span>
          <span className="small" style={{ color: 'var(--c-primary)', fontWeight: 700 }}>{focusTitle ? 'Ändra' : 'Välj'} ›</span>
        </button>
      )}
      {paths.length > 0 && (
        <ul className="list track-list" aria-label="Stigar">
          {paths.map((sp) => {
            const mods = path.modulesOfPath(sp.id);
            const n = mods.filter((m) => done.has(m)).length;
            const next = path.nextInPath(sp.id, done, (m) => !!repo.getModule(m));
            const course = path.currentPathCourse(sp.id, done);
            const first = sp.members.find((m) => 'area' in m);
            const art = first && 'area' in first ? first.area : mods[0] ?? sp.id;
            const finished = n === mods.length;
            return (
              <li key={sp.id}>
                <a className={`card clickable track-card ${id} path-${sp.id}`} href={href({ name: 'studyPath', id: sp.id })} style={{ textDecoration: 'none', color: 'inherit' }} aria-label={`${sp.titleSv}${focus === sp.id ? ', i fokus' : ''}: ${n} av ${mods.length} moduler`}>
                  <Art id={art} size={44} />
                  <span className="grow stack-xs">
                    <span className="row" style={{ gap: 6, flexWrap: 'wrap' }}>
                      <strong>{sp.titleSv}</strong>
                      {focus === sp.id && <span className="badge focus" aria-hidden>★ Fokus</span>}
                      {course && !finished && sp.courses !== false && <span className={`badge ${id}`}>{course.titleSv.replace(` i ${sp.titleSv}`, '')}</span>}
                      {finished && <span className="badge">Klar</span>}
                    </span>
                    <ProgressBar value={n} max={mods.length} label={`${sp.titleSv}: ${n} av ${mods.length}`} />
                    <span className="xsmall muted">{next ? <>Nästa: {repo.getModule(next)!.titleSv} · </> : finished ? 'Alla klara · ' : ''}{fmt(n)} av {fmt(mods.length)}</span>
                  </span>
                </a>
              </li>
            );
          })}
        </ul>
      )}
      {!paths.length && (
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
      )}
      {picking && <FocusSheet path={path} current={settings.focusPath} onClose={() => setPicking(false)} />}
    </div>
  );
}

/**
 * Etapp 11: the focus. The chosen path gets two of three university days (the third is the module that comes
 * naturally next); Studiesvenska keeps its days. The sheet says honestly that the texts are written for the
 * order without focus, and that "Rekommenderad före denna" shows what to do first.
 */
function FocusSheet({ path, current, onClose }: { path: TrackPath; current: string | null; onClose: () => void }) {
  const [choice, setChoice] = useState<string | null>(current);
  const options = path.focusablePaths();
  const save = async () => {
    await updateSettings({ focusPath: choice, focusPathSince: choice ? Date.now() : null });
    toast(choice ? `Fokus: ${options.find((p) => p.id === choice)?.titleSv}` : 'Inget fokus');
    onClose();
  };
  return (
    <BottomSheet title="Fokus" onClose={onClose}>
      <div className="stack focus-sheet">
        <p className="small" style={{ margin: 0 }}>Välj stigen du ska läsa. Den får två av tre universitetsdagar, och den tredje dagen kommer modulen som står på tur i den vanliga ordningen. Studiesvenska behåller sina dagar.</p>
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

const TRACK_PAGE = 6;

/** A track: its modules in the order they come, six at a time, starting at the page with the next module. */
export function TrackScreen({ system, track }: { system: SystemId; track: string }) {
  const path = useTrackPath();
  if (!path) return <p className="muted">Laddar …</p>;
  const sys = path.systems.find((s) => s.id === system);
  const t = sys?.tracks.find((x) => x.id === track);
  if (!sys || !t) return <div className="stack"><p>Spåret finns inte.</p><a className="btn secondary" href={href({ name: 'explore' })}>Till Kurser</a></div>;
  return <ModuleList path={path} back={sys.titleSv} onBack={() => navigate({ name: 'system', id: system })} title={t.titleSv} art={t.areas[0]!.area} ids={path.modulesOfTrack(system, track)} />;
}

/** Etapp 11: a path of Universitetssvenska – its courses (a trophy for each finished one) and its modules in order. */
export function PathScreen({ id }: { id: string }) {
  const path = useTrackPath();
  const done = useDone();
  const opened = useOpened();
  const settings = useSettings();
  if (!path || !done) return <p className="muted">Laddar …</p>;
  const sp = path.studyPaths.find((p) => p.id === id);
  if (!sp) return <div className="stack"><p>Stigen finns inte.</p><a className="btn secondary" href={href({ name: 'explore' })}>Till Kurser</a></div>;
  const first = sp.members.find((m) => 'area' in m);
  const ids = path.modulesOfPath(id);
  const art = first && 'area' in first ? first.area : ids[0] ?? id;
  return (
    <ModuleList path={path} back="Universitetssvenska" onBack={() => navigate({ name: 'system', id: 'universitet' })} title={sp.titleSv} art={art} ids={ids} className={`path-${id}`}
      intro={<>
        <p className="small muted" style={{ margin: 0 }}>{sp.descriptionSv}{settings.focusPath === id ? ' ★ I fokus: två av tre universitetsdagar.' : ''}</p>
        {sp.courses !== false && <CourseRow path={path} systemId="universitet" pathId={id} done={done} opened={opened} />}
      </>} />
  );
}

function ModuleList({ path, back, onBack, title, art, ids, intro, className }: { path: TrackPath; back: string; onBack: () => void; title: string; art: string; ids: readonly string[]; intro?: React.ReactNode; className?: string }) {
  const done = useDone();
  const progress = useLiveQuery(async () => new Map((await getDb().moduleProgress.toArray()).map((p) => [p.moduleId, p] as [string, ModuleProgressRecord])), [], new Map<string, ModuleProgressRecord>());
  const repo = getContent();
  const mods = useMemo(() => ids.filter((id) => repo.getModule(id)), [ids, repo]);
  const nextIndex = done ? mods.findIndex((id) => !done.has(id)) : -1;
  const [page, setPage] = useState<number | null>(null);
  if (!done) return <p className="muted">Laddar …</p>;
  const pages = Math.max(1, Math.ceil(mods.length / TRACK_PAGE));
  const p = page ?? Math.max(0, Math.floor(Math.max(0, nextIndex) / TRACK_PAGE));
  const visible = mods.slice(p * TRACK_PAGE, (p + 1) * TRACK_PAGE);
  const n = mods.filter((m) => done.has(m)).length;
  return (
    <div className={`stack ${className ?? ''}`}>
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
      <ol className="list card" style={{ padding: '0 16px' }} aria-label="Moduler" start={p * TRACK_PAGE + 1}>
        {visible.map((id, i) => {
          const m = repo.getModule(id)!;
          const course = path.pathCourseOf(id) ?? path.courseOf(id);
          const isNext = p * TRACK_PAGE + i === nextIndex;
          // 1.12 (etapp 9): a blandmodul that is not open yet (started ones stay open).
          const pr = progress.get(id);
          const lockedRow = !isUnlockAll() && path.isMixed(id) && !done.has(id) && !(pr && (pr.steps.learn !== 'not_started' || pr.steps.read !== 'not_started')) && path.isLocked(id, done);
          return (
            <li key={id}>
              <a className={`list-item ${isNext ? 'track-next' : ''}`} href={href({ name: 'module', id })}>
                <Art id={id} size={40} />
                <span className="grow">
                  <strong>{m.titleSv}</strong>{isNext && <span className="badge focus" style={{ marginLeft: 6 }}>Nästa</span>}<br />
                  <span className="xsmall muted">{course ? `${course.titleSv} · ` : ''}{path.isMixed(id) ? 'Blandmodul · ' : ''}{lockedRow ? 'Låst' : moduleStatusLabel(progress.get(id))}</span>
                </span>
                {done.has(id) ? <span className="ok-dot"><Icon name="check" size={14} /></span> : lockedRow ? <Icon name="lock" size={18} /> : <Icon name="chevron" size={18} />}
              </a>
            </li>
          );
        })}
      </ol>
      {pages > 1 && (
        <div className="row between small">
          <button className="btn ghost small" disabled={p === 0} onClick={() => setPage(p - 1)}>‹ Föregående</button>
          <span className="muted">Sida {p + 1} av {pages}</span>
          <button className="btn ghost small" disabled={p >= pages - 1} onClick={() => setPage(p + 1)}>Nästa ›</button>
        </div>
      )}
    </div>
  );
}
