/**
 * 1.6 (etapp 1): the recommended path at runtime. The configuration and the generated order are loaded on
 * first use (a separate chunk, so the start bundle does not grow) and kept for the session.
 * 1.11 (etapp 8): the path follows the learner's inriktning (`settings.focusTrack`): one path per inriktning,
 * built when it is first asked for.
 * Etapp 11: the focus is a path of Universitetssvenska (`settings.focusPath`), and the path knows which module
 * belongs to which path.
 * 1.12 (etapp 9): the path knows the blandmoduler (`data/tracks/mixed.json`) and their requirements.
 */
import { getSettings } from '../storage/settings';
import { getContent } from './repository';
import type { MixedFile, ModulePlace, TrackConfig, TrackOrderFile, TrackPath } from './tracks';

type Loaded = { t: typeof import('./tracks'); config: TrackConfig; order: TrackOrderFile; mixed: MixedFile };

let loading: Promise<Loaded> | null = null;
const paths = new Map<string, TrackPath>();
let last: TrackPath | null = null;

function loadData(): Promise<Loaded> {
  loading ??= Promise.all([import('./tracks'), import('./data/tracks/systems.json'), import('./data/tracks/order.json'), import('./data/tracks/mixed.json')]).then(([t, config, order, mixed]) => ({
    t, config: t.TrackConfig.parse(config.default), order: t.TrackOrderFile.parse(order.default), mixed: t.MixedFile.parse(mixed.default),
  }));
  return loading;
}

/** A module's subject ("R08-A07"), for the paths that group subjects (etapp 11). */
const areaOf = (id: string) => getContent().getModule(id)?.categoryId.slice(0, 7);

/** The path for a focus (etapp 11: a path id; `undefined`: the learner's own, from the settings). */
export async function loadTrackPath(focus?: string | null): Promise<TrackPath> {
  const f = focus === undefined ? (await getSettings()).focusPath : focus;
  const { t, config, order, mixed } = await loadData();
  const key = f ?? '';
  let path = paths.get(key);
  if (!path) {
    path = new t.TrackPath(config, order, f, mixed, areaOf);
    paths.set(key, path);
  }
  if (focus === undefined) last = path;
  return path;
}

/** The learner's path if it is already loaded (synchronous lookups in the UI); `loadTrackPath()` loads it. */
export function trackPathIfLoaded(): TrackPath | null {
  return last;
}

export async function modulePlace(moduleId: string): Promise<ModulePlace | null> {
  return (await loadTrackPath()).placeOf(moduleId) ?? null;
}
