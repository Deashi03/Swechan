/**
 * 1.19: the developer tools are hidden until they are switched on with seven taps on the version row in
 * Inställningar (the same taps hide them again). The choice is kept on the device in localStorage, outside the
 * backup. devConfig.toolsEnabled is the master switch: false removes the tools for everyone.
 */
import { useSyncExternalStore } from 'react';
import { devConfig } from '../config/appConfig';

const KEY = 'swechan.dev';
export const DEV_SWITCH_TAPS = 7;
let on: boolean | null = null;
const listeners = new Set<() => void>();

function read(): boolean {
  try { return localStorage.getItem(KEY) === '1'; } catch { return false; }
}

export function devToolsOn(): boolean {
  if (!devConfig.toolsEnabled) return false;
  if (on === null) on = read();
  return on;
}

export function setDevToolsOn(value: boolean): void {
  on = value;
  try { if (value) localStorage.setItem(KEY, '1'); else localStorage.removeItem(KEY); } catch { /* private mode */ }
  listeners.forEach((l) => l());
}

const subscribe = (l: () => void) => { listeners.add(l); return () => { listeners.delete(l); }; };

/** Re-renders when the tools are switched on or off. */
export function useDevToolsOn(): boolean {
  return useSyncExternalStore(subscribe, devToolsOn, devToolsOn);
}
