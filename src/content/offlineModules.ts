/**
 * Device-local record of which lesson bodies have been loaded at least once
 * with the current app version (the service worker caches the fetched chunk,
 * so they are then available offline). Stored in localStorage – it describes
 * this device's cache, not learning progress. Keyed by app version because a
 * new version's service worker drops the old cache.
 */
import { APP_VERSION } from '../config/appConfig';

const KEY = `swechan.offlineModules.${APP_VERSION}`;

// 1.2: read once into memory and write at most once per second (it was read and rewritten for each of
// 2 021 modules after start, which grew quadratically).
let ids: Set<string> | null = null;
let timer: ReturnType<typeof setTimeout> | null = null;

function read(): Set<string> {
  if (!ids) {
    try { ids = new Set(JSON.parse(localStorage.getItem(KEY) ?? '[]') as string[]); } catch { ids = new Set(); }
  }
  return ids;
}

function flush(): void {
  timer = null;
  try { localStorage.setItem(KEY, JSON.stringify([...read()])); } catch { /* storage unavailable – only a convenience */ }
}

export function markModuleOffline(id: string): void {
  const set = read();
  if (set.has(id)) return;
  set.add(id);
  timer ??= setTimeout(flush, 1000);
}

export function isModuleOffline(id: string): boolean {
  return read().has(id);
}

/** For tests. */
export function resetOfflineModulesForTests(): void { ids = null; if (timer) clearTimeout(timer); timer = null; }
