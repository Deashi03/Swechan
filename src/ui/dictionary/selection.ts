/**
 * 1.17 (del 3, punkt 12): "Välj ord" in the dictionary. The choice lives outside the screens, so that it survives
 * opening a word, searching and going back. `listId` is set while a saved list is being edited.
 */
import { useSyncExternalStore } from 'react';

export type Selection = { active: boolean; ids: string[]; listId?: string };

/** 1.21 (förslag 2): the choice is kept on the device, so that it is still there when the app has been closed. */
const KEY = 'swechan.wordSelection';
function stored(): Selection {
  try {
    const v = JSON.parse(localStorage.getItem(KEY) ?? 'null') as Selection | null;
    if (v && v.active === true && Array.isArray(v.ids) && v.ids.every((x) => typeof x === 'string')) return { active: true, ids: v.ids, ...(typeof v.listId === 'string' ? { listId: v.listId } : {}) };
  } catch { /* no storage, or not ours: start without a choice */ }
  return { active: false, ids: [] };
}
let state: Selection = stored();
const listeners = new Set<() => void>();
const set = (next: Selection) => {
  state = next;
  try { if (next.active) localStorage.setItem(KEY, JSON.stringify(next)); else localStorage.removeItem(KEY); } catch { /* the choice still lives in memory */ }
  listeners.forEach((l) => l());
};

export const getSelection = (): Selection => state;
export function useSelection(): Selection {
  return useSyncExternalStore((cb) => { listeners.add(cb); return () => listeners.delete(cb); }, () => state, () => state);
}

export function startSelecting(ids: string[] = [], listId?: string): void { set({ active: true, ids: [...new Set(ids)], listId }); }
export function stopSelecting(): void { set({ active: false, ids: [] }); }
export function toggleSelected(senseId: string): void {
  const has = state.ids.includes(senseId);
  set({ ...state, ids: has ? state.ids.filter((x) => x !== senseId) : [...state.ids, senseId] });
}
