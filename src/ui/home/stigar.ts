/**
 * 1.16 (etapp 3, produktägarens beslut 17 december): the three stigar the learner sees – Vardagssvenska,
 * Grundsvenska and Universitet. Grundsvenska is the university path marked `standalone` in
 * data/tracks/systems.json; the order of the days (docs/TRACKS_PLAN.md) is not changed by this view.
 */
import type { SystemId, TrackPath } from '../../content/tracks';
import type { Route } from '../app/router';

export type HomeStig = {
  id: string;
  titleSv: string;
  /** Colour class: vardag, grund, universitet. */
  tone: string;
  /** The system, for Vardagssvenska and Universitet. */
  system?: SystemId;
  /** The path, for Grundsvenska. */
  pathId?: string;
  /** The stig's modules in order (Universitet: without the standalone paths). */
  ids: readonly string[];
  route: Route;
};

export function homeStigar(path: TrackPath): HomeStig[] {
  const own = path.standalonePaths();
  const ownIds = new Set(own.flatMap((p) => path.modulesOfPath(p.id)));
  const title = (id: SystemId) => path.systems.find((s) => s.id === id)?.titleSv ?? id;
  return [
    { id: 'vardag', titleSv: title('vardag'), tone: 'vardag', system: 'vardag', ids: path.modulesOf('vardag'), route: { name: 'system', id: 'vardag' } },
    ...own.map((p) => ({ id: p.id, titleSv: p.titleSv, tone: 'grund', pathId: p.id, ids: path.modulesOfPath(p.id), route: { name: 'studyPath', id: p.id } as Route })),
    { id: 'universitet', titleSv: 'Universitet', tone: 'universitet', system: 'universitet', ids: path.modulesOf('universitet').filter((m) => !ownIds.has(m)), route: { name: 'system', id: 'universitet' } },
  ];
}

/**
 * 1.18 (del 1, B1): where the learner goes after a finished module – the stig the module lies on, with that stig
 * chosen, so that Urara's hop plays there. Vardagssvenska and Grundsvenska are in Kurser; a university module
 * opens its stig in Universitet.
 */
export function stigRouteFor(path: TrackPath, moduleId: string): Route {
  const st = homeStigar(path).find((s) => s.id !== 'universitet' && s.ids.includes(moduleId));
  if (st) {
    try { localStorage.setItem('swechan.homeStig', st.id); } catch { /* private mode */ }
    return { name: 'explore' };
  }
  // 1.18.1: Universitet is in Kurser too, on the page of the module's path.
  const up = path.universityPaths().find((p) => path.modulesOfPath(p.id).includes(moduleId));
  if (up) {
    try { localStorage.setItem('swechan.homeStig', 'universitet'); localStorage.setItem('swechan.uniPage', up.id); } catch { /* private mode */ }
  }
  return { name: 'explore' };
}
