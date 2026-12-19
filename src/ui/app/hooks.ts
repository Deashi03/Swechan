import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { getMeta } from '../../storage/db';
import { DEFAULT_SETTINGS, getSettings } from '../../storage/settings';
import type { Settings, StreakState } from '../../storage/types';
import { getDb } from '../../storage/db';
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
export function useSettings(): Settings {
  const s = useLiveQuery(() => getSettings(), [], lastSettings);
  lastSettings = s;
  return s;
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

export function useSavedSet(): Set<string> {
  const rows = useLiveQuery(() => getDb().savedWords.toArray(), [], []);
  return new Set(rows.map((r) => r.senseId));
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
