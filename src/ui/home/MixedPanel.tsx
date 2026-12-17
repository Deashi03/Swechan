/**
 * 1.12 (etapp 9): a blandmodul's requirements. A blandmodul in Universitetsord builds its texts on words from
 * another ämnesspår and opens when she has reached that step there. The panel shows each requirement with its
 * progress, how many modules remain, about when it opens on the path, and the words from the other track.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { loadTrackPath } from '../../content/trackPathRuntime';
import type { PathCounters, TrackPath, UnmetRequirement } from '../../content/tracks';
import { isUnlockAll } from '../../dev/devTools';
import { moduleLock } from '../../modules/moduleService';
import { getDb } from '../../storage/db';
import { getSettings } from '../../storage/settings';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { ProgressBar } from '../components/Progress';

export type MixedState = { path: TrackPath; done: Set<string>; last: string | undefined; counters: PathCounters; locked: boolean; unmet: UnmetRequirement[] };

/** The path, the completed modules and whether the module is a locked blandmodul. Null while loading or for other modules. */
export function useMixedState(moduleId: string): MixedState | null {
  const [path, setPath] = useState<TrackPath | null>(null);
  useEffect(() => { loadTrackPath().then(setPath).catch(() => setPath(null)); }, []);
  const state = useLiveQuery(async () => {
    const completed = await getDb().moduleProgress.where('status').equals('completed').toArray();
    const lock = await moduleLock(moduleId);
    const focusSince = (await getSettings()).focusPathSince;
    return { completed, lock, focusSince };
  }, [moduleId]);
  if (!path || !state || !path.isMixed(moduleId)) return null;
  const done = new Set(state.completed.map((p) => p.moduleId));
  // Etapp 11: the turn and the focus pattern follow the modules completed as recommended.
  const last = path.lastRecommended(state.completed);
  const counters = path.countersFrom(state.completed, state.focusSince);
  return { path, done, last, counters, locked: state.lock.locked, unmet: state.lock.unmet };
}

const fmt = (n: number) => n.toLocaleString('sv-SE');

export function MixedPanel({ moduleId, state }: { moduleId: string; state: MixedState }) {
  const { path, done, last, counters, locked } = state;
  const repo = getContent();
  const title = (id: string) => path.systems.find((s) => s.id === 'universitet')?.tracks.find((t) => t.id === id)?.titleSv ?? id;
  const reqs = path.requirementsOf(moduleId);
  const [until, setUntil] = useState<number | undefined | null>(null);
  useEffect(() => {
    if (!locked) return;
    // A walk along the path; run it after the first paint.
    const t = setTimeout(() => setUntil(path.modulesUntilOpen(moduleId, done, last, (id) => !!repo.getModule(id), 1500, counters)), 0);
    return () => clearTimeout(t);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [moduleId, locked, done.size, last]);
  const own = path.placeOf(moduleId);
  return (
    <section className={`card mixed-panel ${locked ? 'locked' : ''}`} aria-label="Blandmodul">
      <div className="row" style={{ gap: 8 }}>
        <span className={`mixed-dot trk-${own?.trackId ?? ''}`} aria-hidden />
        <strong className="grow">Blandmodul</strong>
        {locked ? <span className="badge"><Icon name="lock" size={14} /> Låst</span> : <span className="badge universitet">Öppen</span>}
      </div>
      <p className="small" style={{ margin: 0 }}>
        Texten blandar ämnena. Den bygger på ord från {reqs.map((r, i) => <span key={r.track}>{i > 0 && (i === reqs.length - 1 ? ' och ' : ', ')}{title(r.track)}</span>)}, och modulen öppnas när du har kommit så långt där.
      </p>
      {reqs.map((r) => {
        const reached = Math.min(r.step, path.stepReached(r.track, done));
        const left = r.step - reached;
        return (
          <div key={r.track} className="stack-xs">
            <div className="row between small"><span><span className={`mixed-dot trk-${r.track}`} aria-hidden /> {title(r.track)}</span><span className="muted">{left > 0 ? `${fmt(reached)} av ${fmt(r.step)} moduler` : 'Klart'}</span></div>
            <ProgressBar value={reached} max={r.step} label={`${title(r.track)}: ${reached} av ${r.step} moduler`} />
            {left > 0 && <span className="xsmall muted">{left === 1 ? 'En modul kvar' : `${fmt(left)} moduler kvar`} i {title(r.track)}</span>}
          </div>
        );
      })}
      {locked && !isUnlockAll() && (
        <p className="xsmall muted" style={{ margin: 0 }}>
          {until === null ? 'Räknar ut när den öppnas …' : until === undefined ? 'Den öppnas längre fram på stigen.' : `Följer du stigen öppnas den om ungefär ${fmt(until)} ${until === 1 ? 'dag' : 'dagar'}.`}
        </p>
      )}
      <details>
        <summary className="small">Orden från {reqs.length === 1 ? title(reqs[0]!.track) : 'de andra ämnesspåren'}</summary>
        <ul className="fore-words" aria-label="Ord från det andra ämnesspåret">
          {reqs.flatMap((r) => r.words).map((sid) => {
            const ref = repo.getLex(sid);
            return ref ? <li key={sid} className="fore-word" lang="sv"><strong>{ref.entry.lemma}</strong> <Ja text={ref.sense.ja} className="small" /></li> : null;
          })}
        </ul>
      </details>
    </section>
  );
}

/** The classes of a blandmodul's two-coloured badge: its own track and the first track it builds on. */
export function mixedClasses(path: TrackPath, moduleId: string): string {
  const own = path.placeOf(moduleId)?.trackId ?? '';
  const other = path.requirementsOf(moduleId)[0]?.track ?? '';
  return `trk-a-${own} trk-b-${other}`;
}
