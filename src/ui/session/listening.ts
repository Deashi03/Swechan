/**
 * "Kan inte lyssna nu" (1.0, efter japanska appen): lyssningsövningar byts mot vanliga
 * betydelseövningar tills appen stängs. Ett tillfälligt läge – sparas inte i användardatan.
 */
import { useSyncExternalStore } from 'react';

const KEY = 'swechan:noListen';
let noListen = (() => { try { return sessionStorage.getItem(KEY) === '1'; } catch { return false; } })();
const listeners = new Set<() => void>();

export const getNoListen = () => noListen;

export function setNoListen(value: boolean): void {
  noListen = value;
  try { sessionStorage.setItem(KEY, value ? '1' : '0'); } catch { /* privat läge */ }
  listeners.forEach((l) => l());
}

export function useNoListen(): boolean {
  return useSyncExternalStore((l) => { listeners.add(l); return () => listeners.delete(l); }, () => noListen);
}
