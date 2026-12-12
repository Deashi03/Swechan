/**
 * 1.6 (etapp 1): the recommended path at runtime. The configuration and the generated order are loaded on
 * first use (a separate chunk, so the start bundle does not grow) and kept for the session.
 */
import type { ModulePlace, TrackPath } from './tracks';

let loading: Promise<TrackPath> | null = null;
let loaded: TrackPath | null = null;

export function loadTrackPath(): Promise<TrackPath> {
  loading ??= Promise.all([import('./tracks'), import('./data/tracks/systems.json'), import('./data/tracks/order.json')]).then(([t, config, order]) => {
    loaded = new t.TrackPath(t.TrackConfig.parse(config.default), t.TrackOrderFile.parse(order.default));
    return loaded;
  });
  return loading;
}

/** The path if it is already loaded (synchronous lookups in the UI); `loadTrackPath()` loads it. */
export function trackPathIfLoaded(): TrackPath | null {
  return loaded;
}

export async function modulePlace(moduleId: string): Promise<ModulePlace | null> {
  return (await loadTrackPath()).placeOf(moduleId) ?? null;
}
