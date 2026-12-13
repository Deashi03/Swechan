/**
 * 1.11 (etapp 8): the two systems under Kurser (docs/TRACKS_PLAN.md, skiss 10). Kurser shows one card per system
 * with the course the learner is in; a system shows its courses (a trophy for each finished one) and its tracks
 * with the next module, and Universitetsord also the inriktning. A track lists its modules in the order they
 * come, a page at a time. Every screen keeps to at most eight choices.
 */
import { isUnlockAll } from '../../dev/devTools';
import { useLiveQuery } from 'dexie-react-hooks';
import { useMemo, useState } from 'react';
import { loadTrackPath } from '../../content/trackPathRuntime';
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
  const focusTitle = settings.focusTrack ? path.systems.find((s) => s.id === 'universitet')?.tracks.find((t) => t.id === settings.focusTrack)?.titleSv : undefined;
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
              {id === 'universitet' && <> · Inriktning: {focusTitle ?? 'inte vald'}</>}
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
function CourseRow({ path, systemId, done, opened }: { path: TrackPath; systemId: SystemId; done: Set<string>; opened: Set<string> }) {
  const current = path.currentCourse(systemId, done);
  return (
    <ol className="course-row" aria-label="Kurser">
      {path.coursesOf(systemId).map((c) => {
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
  const focus = id === 'universitet' ? settings.focusTrack : null;
  const focusTitle = focus ? sys.tracks.find((t) => t.id === focus)?.titleSv : undefined;
  return (
    <div className="stack">
      <PageHeader title="Kurser" onBack={() => navigate({ name: 'explore' })} />
      <header className="stack-sm">
        <h1 className={`system-title ${id}`}>{sys.titleSv}</h1>
        <p className="small muted" style={{ margin: 0 }}>{sys.descriptionSv}</p>
      </header>
      <CourseRow path={path} systemId={id} done={done} opened={opened} />
      {id === 'universitet' && (
        <button className="card clickable focus-row row" onClick={() => setPicking(true)}>
          <span className="grow small" style={{ textAlign: 'left' }}>Inriktning: <strong>{focusTitle ?? 'inte vald'}</strong>{focusTitle && <><br /><span className="xsmall muted">Får hälften av universitetsdagarna</span></>}</span>
          <span className="small" style={{ color: 'var(--c-primary)', fontWeight: 700 }}>{focusTitle ? 'Ändra' : 'Välj'} ›</span>
        </button>
      )}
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
                    {focus === t.id && <span className="badge focus">Inriktning</span>}
                  </span>
                  <ProgressBar value={n} max={mods.length} label={`${t.titleSv}: ${n} av ${mods.length}`} />
                  <span className="xsmall muted">{next ? <>Nästa: {repo.getModule(next)!.titleSv} · </> : 'Alla klara · '}{fmt(n)} av {fmt(mods.length)}</span>
                </span>
              </a>
            </li>
          );
        })}
      </ul>
      {picking && <FocusSheet path={path} current={settings.focusTrack} onClose={() => setPicking(false)} />}
    </div>
  );
}

/**
 * The inriktning: the chosen track gets half of the university days. The sheet says what that means in the
 * Grundkurs and, honestly, that the texts of the later modules in the track are not yet reworked for the new order.
 */
function FocusSheet({ path, current, onClose }: { path: TrackPath; current: string | null; onClose: () => void }) {
  const uni = path.systems.find((s) => s.id === 'universitet')!;
  const [choice, setChoice] = useState<string | null>(current);
  // Studiesvenska keeps its own days whatever the inriktning: it is not counted as part of the track.
  const lead = new Set(uni.tracks.flatMap((t) => t.areas.filter((a) => a.lead).map((a) => a.area)));
  const counts = useLiveQuery(async () => {
    const out: Record<string, number> = {};
    for (const t of [null, ...uni.tracks.map((x) => x.id)]) {
      const p = await loadTrackPath(t);
      const first = p.coursesOf('universitet')[0];
      const ids = first ? p.modulesOfCourse(first) : [];
      for (const tr of uni.tracks) if (t === null || t === tr.id) out[`${t ?? ''}|${tr.id}`] = ids.filter((m) => p.placeOf(m)?.trackId === tr.id && !lead.has(getContent().getModule(m)?.categoryId.slice(0, 7) ?? '')).length;
    }
    return out;
  }, [uni]);
  const firstTitle = path.coursesOf('universitet')[0]?.titleSv ?? 'Grundkursen';
  const save = async () => {
    await updateSettings({ focusTrack: choice });
    toast(choice ? `Inriktning: ${uni.tracks.find((t) => t.id === choice)?.titleSv}` : 'Ingen inriktning');
    onClose();
  };
  return (
    <BottomSheet title="Inriktning" onClose={onClose}>
      <div className="stack focus-sheet">
        <p className="small" style={{ margin: 0 }}>Välj ämnet du ska läsa. Det får hälften av universitetsdagarna och kommer tillbaka var fjärde dag. De andra ämnena fortsätter i lugnare takt, och Studiesvenska behåller sina dagar.</p>
        <Ja as="p" className="xsmall muted" text="{大学|だいがく}で{学|まな}ぶ{分野|ぶんや}を{選|えら}ぶと、{大学|だいがく}の{日|ひ}の{半分|はんぶん}がその{分野|ぶんや}になります。" />
        <ul className="list" role="radiogroup" aria-label="Inriktning">
          {[null, ...uni.tracks.map((t) => t.id)].map((t) => {
            const title = t ? uni.tracks.find((x) => x.id === t)!.titleSv : 'Ingen inriktning';
            const now = t && counts ? counts[`|${t}`] : undefined;
            const after = t && counts ? counts[`${t}|${t}`] : undefined;
            return (
              <li key={t ?? 'none'}>
                <button className={`list-item focus-option ${choice === t ? 'selected' : ''}`} role="radio" aria-checked={choice === t} onClick={() => setChoice(t)}>
                  <span className={`radio-dot ${choice === t ? 'on' : ''}`} aria-hidden />
                  <span className="grow" style={{ textAlign: 'left' }}>
                    <strong>{title}</strong>
                    {t && now !== undefined && after !== undefined && <><br /><span className="xsmall muted">{firstTitle}: {after} moduler i ämnet i stället för {now}</span></>}
                    {!t && <><br /><span className="xsmall muted">Alla sex ämnen turas om lika mycket</span></>}
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
        {choice && (
          <p className="xsmall muted" style={{ margin: 0 }}>
            Modulerna i ditt ämne kommer tidigare än deras texter är skrivna för. Ord som du inte har lärt dig än är streckade i texterna och har japansk förklaring. Det du redan har gjort är kvar, och du kan ändra inriktning när du vill.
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
  const done = useDone();
  const progress = useLiveQuery(async () => new Map((await getDb().moduleProgress.toArray()).map((p) => [p.moduleId, p] as [string, ModuleProgressRecord])), [], new Map<string, ModuleProgressRecord>());
  const repo = getContent();
  const mods = useMemo(() => (path ? path.modulesOfTrack(system, track).filter((id) => repo.getModule(id)) : []), [path, system, track, repo]);
  const nextIndex = done ? mods.findIndex((id) => !done.has(id)) : -1;
  const [page, setPage] = useState<number | null>(null);
  if (!path || !done) return <p className="muted">Laddar …</p>;
  const sys = path.systems.find((s) => s.id === system);
  const t = sys?.tracks.find((x) => x.id === track);
  if (!sys || !t) return <div className="stack"><p>Spåret finns inte.</p><a className="btn secondary" href={href({ name: 'explore' })}>Till Kurser</a></div>;
  const pages = Math.max(1, Math.ceil(mods.length / TRACK_PAGE));
  const p = page ?? Math.max(0, Math.floor(Math.max(0, nextIndex) / TRACK_PAGE));
  const visible = mods.slice(p * TRACK_PAGE, (p + 1) * TRACK_PAGE);
  const n = mods.filter((m) => done.has(m)).length;
  return (
    <div className="stack">
      <PageHeader title={sys.titleSv} onBack={() => navigate({ name: 'system', id: system })} />
      <header className="row" style={{ gap: 12 }}>
        <Art id={t.areas[0]!.area} size={52} />
        <div className="grow stack-xs">
          <h1 style={{ margin: 0 }}>{t.titleSv}</h1>
          <ProgressBar value={n} max={mods.length} label={`${t.titleSv}: ${n} av ${mods.length}`} />
          <span className="xsmall muted">{fmt(n)} av {fmt(mods.length)} moduler klara</span>
        </div>
      </header>
      <ol className="list card" style={{ padding: '0 16px' }} aria-label="Moduler i spåret" start={p * TRACK_PAGE + 1}>
        {visible.map((id, i) => {
          const m = repo.getModule(id)!;
          const course = path.courseOf(id);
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
