/**
 * 1.17 (del 3, punkt 12): "Välj ord" in the dictionary. The choice lives outside the screens, so that it survives
 * opening a word, searching and going back. `listId` is set while a saved list is being edited.
 */
import { useSyncExternalStore } from 'react';

export type Selection = { active: boolean; ids: string[]; listId?: string };

let state: Selection = { active: false, ids: [] };
const listeners = new Set<() => void>();
const set = (next: Selection) => { state = next; listeners.forEach((l) => l()); };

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
export function clearSelected(): void { set({ ...state, ids: [] }); }
