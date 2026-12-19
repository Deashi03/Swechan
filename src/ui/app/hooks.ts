import { liveQuery } from 'dexie';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState, useSyncExternalStore } from 'react';
import { getMeta } from '../../storage/db';
import { DEFAULT_SETTINGS, getSettings } from '../../storage/settings';
import type { Settings, StreakState } from '../../storage/types';
import { now, onClockChange, todayStudyDate } from '../../lib/clock';
import { loadTrackPath, trackPathIfLoaded } from '../../content/trackPathRuntime';
import type { TrackPath } from '../../content/tracks';

/**
 * 1.16 (etapp 2): a live query that remembers its latest answer between visits. A screen that is opened again
 * draws at once with the values it showed last time and is corrected when the database has answered, instead
 * of starting empty and filling in over several renders. The cache lives in memory only.
 */
const liveCache = new Map<string, unknown>();
export function useCachedLiveQuery<T>(key: string, query: () => T | Promise<T>, deps: unknown[]): T | undefined {
  const fresh = useLiveQuery(async () => ({ v: await query() }), deps);
  useEffect(() => { if (fresh) liveCache.set(key, fresh.v); }, [key, fresh]);
  return fresh ? fresh.v : (liveCache.get(key) as T | undefined);
}
/** Test hook and "Nollställ": forget the remembered answers. */
export function clearLiveCache(): void { liveCache.clear(); }

let lastSettings: Settings = DEFAULT_SETTINGS;
let primedOnboarded: boolean | undefined;
/**
 * 1.16: read what the very first render needs (settings, the onboarding flag) before React starts, so the app
 * draws complete in one step, in the right theme, straight after the start picture.
 */
export async function primeStart(): Promise<void> {
  const [s, o] = await Promise.all([getSettings(), getMeta<boolean>('onboarded')]);
  lastSettings = s;
  primedOnboarded = o ?? false;
}
export const startOnboarded = (): boolean | undefined => primedOnboarded;
/**
 * 1.20.4 (prestanda i modulerna): the settings are read by one live query for the whole app, shared by every
 * component that uses them. Until now each component had a query of its own: a word card with a table of forms
 * and a few speaker buttons opened a dozen database reads when it appeared, and every one of them drew its
 * component a second time when it answered. The query runs while at least one component listens.
 */
const settingsListeners = new Set<() => void>();
let settingsQuery: { unsubscribe: () => void } | null = null;
const sameSettings = (a: Settings, b: Settings) => {
  const ka = Object.keys(a) as (keyof Settings)[];
  return ka.length === Object.keys(b).length && ka.every((k) => a[k] === b[k]);
};
function subscribeSettings(l: () => void): () => void {
  settingsListeners.add(l);
  settingsQuery ??= liveQuery(() => getSettings()).subscribe({
    next: (s) => {
      if (sameSettings(s, lastSettings)) return;
      lastSettings = s;
      settingsListeners.forEach((f) => f());
    },
    error: () => undefined,
  });
  return () => {
    settingsListeners.delete(l);
    if (!settingsListeners.size) { settingsQuery?.unsubscribe(); settingsQuery = null; }
  };
}
const settingsNow = () => lastSettings;
export function useSettings(): Settings {
  return useSyncExternalStore(subscribeSettings, settingsNow);
}

export function useStreak(): StreakState | undefined {
  return useCachedLiveQuery('streak', () => getMeta<StreakState>('streak'), []);
}

let lastToday: string | null = null;
/** Current study date; re-evaluates when the app returns to the foreground or the minute changes. */
export function useToday(): string | null {
  const settings = useSettings();
  const [today, setToday] = useState<string | null>(lastToday);
  useEffect(() => {
    let alive = true;
    const update = () => todayStudyDate(now()).then((d) => { lastToday = d; if (alive) setToday((prev) => (prev === d ? prev : d)); });
    update();
    const id = setInterval(update, 60_000);
    document.addEventListener('visibilitychange', update);
    const off = onClockChange(update);
    return () => { alive = false; clearInterval(id); off(); document.removeEventListener('visibilitychange', update); };
  }, [settings.timeZone]);
  return today;
}


/** 1.11 (etapp 8): the learner's path, rebuilt when the inriktning changes. null while it loads. */
export function useTrackPath(): TrackPath | null {
  const focus = useLiveQuery(async () => (await getSettings()).focusPath ?? '', []);
  const [path, setPath] = useState<TrackPath | null>(trackPathIfLoaded());
  useEffect(() => {
    if (focus === undefined) return;
    let alive = true;
    loadTrackPath().then((p) => alive && setPath(p), () => {});
    return () => { alive = false; };
  }, [focus]);
  return path;
}
