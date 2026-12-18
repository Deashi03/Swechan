/**
 * 1.18.3 (system 1, varma flikar): the first pages of the four tabs stay mounted once visited, hidden while
 * another page shows, so a tab switch starts its slide at once and each tab stays where you left it.
 * A component that listens to the window or scrolls it asks `useTabActive()` first: a hidden tab does neither.
 */
import { createContext, useContext } from 'react';
import type { Route } from './router';

export const TabActiveContext = createContext(true);
export const useTabActive = (): boolean => useContext(TabActiveContext);

export type PaneKey = 'home' | 'explore' | 'review' | 'dictionary';
export const PANES: { key: PaneKey; route: Route }[] = [
  { key: 'home', route: { name: 'home' } },
  { key: 'explore', route: { name: 'explore' } },
  { key: 'review', route: { name: 'review' } },
  { key: 'dictionary', route: { name: 'dictionary' } },
];

/** The pane a route is, or null for every other page (a module, a word, a session …). */
export function paneOf(r: Route): PaneKey | null {
  if (r.name === 'home' || r.name === 'review') return r.name;
  if (r.name === 'explore' && !r.categoryId) return 'explore';
  if (r.name === 'dictionary' && !r.entryId && !r.tab) return 'dictionary';
  return null;
}
