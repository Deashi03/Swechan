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
