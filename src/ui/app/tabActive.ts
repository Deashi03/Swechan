/**
 * 1.18.3 (system 1, varma flikar): the first pages of the four tabs stay mounted once visited, hidden while
 * another page shows, so a tab switch starts its slide at once and each tab stays where you left it.
 * A component that listens to the window or scrolls it asks `useTabActive()` first: a hidden tab does neither.
 */
import { createContext, useContext, useEffect, useState } from 'react';
import type { Route } from './router';

export const TabActiveContext = createContext(true);
export const useTabActive = (): boolean => useContext(TabActiveContext);
/**
 * 1.18.8: a number that grows each time the tab is shown again. A warm tab stays mounted, so an avatar that
 * plays once on mount had played while the tab was hidden and showed only its last picture: key the avatar
 * on this (and play it only while active) so it plays every time the tab is opened.
 */
export function useTabVisit(): { active: boolean; visit: number } {
  const active = useTabActive();
  const [visit, setVisit] = useState(0);
  useEffect(() => { if (active) setVisit((v) => v + 1); }, [active]);
  return { active, visit };
}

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
  if (r.name === 'dictionary' && !r.entryId && !r.tab && !r.tool) return 'dictionary';
  return null;
}
