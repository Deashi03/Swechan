/**
 * 1.5 (produktägarens önskemål 11 december, 1.4.4 punkt 4): tapping a tab slides the page over like the pages
 * of the iPhone home screen. Built on the browser's own page transitions (View Transitions, Safari 18+): the
 * browser takes a picture of the old page, draws the new one, and moves both on the graphics card. The tab bar
 * has a layer of its own and stays still, like the dock. Each tab remembers how far down it was scrolled.
 * The motion is a critically damped spring (no overshoot), written as a CSS linear() curve in global.css.
 * Without View Transitions, or with "Minska rörelse", the page changes as before (reduced motion: a short fade).
 */
import { flushSync } from 'react-dom';
import { reduced } from '../../feedback/fx';
import { navigate, type Route } from './router';
import { paneOf } from './tabActive';

export const TABS: { route: Route; label: string; icon: string; match: Route['name'][] }[] = [
  // 1.17 (del 2, D2): Statistik is in Urara's menu on the home screen, so it belongs to Hem.
  { route: { name: 'home' }, label: 'Hem', icon: 'home', match: ['home', 'settings', 'chapters', 'lists', 'list'] },
  { route: { name: 'explore' }, label: 'Kurser', icon: 'explore', match: ['explore', 'module', 'catalogModule', 'system', 'track', 'studyPath', 'course'] },
  { route: { name: 'review' }, label: 'Repetition', icon: 'review', match: ['review'] },
  { route: { name: 'dictionary' }, label: 'Ordbok', icon: 'book', match: ['dictionary'] },
];

/** The tab a route belongs to (Inställningar belongs to Hem), or -1 for the focus pages outside the tabs. */
export function tabIndexOf(r: Route): number {
  return TABS.findIndex((t) => t.match.includes(r.name));
}

/** Is the route the first page of its tab (not a module or a category inside Kurser)? */
const isTabRoot = (r: Route, i: number) => JSON.stringify(r) === JSON.stringify(TABS[i]!.route);

/** Scroll position per tab, so that coming back to a tab shows it where it was. */
const scrollOf = new Map<number, number>();
/** The last page of each tab, so coming back to Kurser shows the module you were in. */
const routeOf = new Map<number, Route>();
/** 1.17.2: tabs that have been shown once. Their data is in memory, so the slide starts without waiting. */
const seen = new Set<number>();

type VT = { finished: Promise<void>; ready: Promise<void>; updateCallbackDone?: Promise<void> };
type DocVT = Document & { startViewTransition?: (cb: () => void | Promise<void>) => VT };

/** The new page reads its data from the database first. Wait (at most `maxMs`) until it has, so the page
 *  that slides in is complete instead of filling in during the motion. */
function settled(maxMs = 80): Promise<void> {
  const start = performance.now();
  return new Promise((resolve) => {
    const check = () => {
      // 1.18.3: the page that shows – a kept tab pane that is not hidden, or the page itself.
      const screen = document.querySelector('.screen');
      const main = screen?.querySelector(':scope > .tab-pane:not([hidden])') ?? screen;
      const loading = !main || main.childElementCount === 0 || !!main.querySelector('[aria-busy="true"]') || /Laddar…/.test(main.textContent ?? '');
      if (!loading || performance.now() - start > maxMs) resolve();
      else setTimeout(check, 16);
    };
    // Timers, not requestAnimationFrame: the browser does not draw frames while the transition waits for the
    // new page, so an animation-frame loop would never run and the transition would time out after 4 s.
    setTimeout(check, 0);
  });
}

export function slideTo(current: Route, target: number): void {
  const from = tabIndexOf(current);
  // The tab you are on: first page of the tab, or (already there) a smooth scroll to the top.
  if (from === target) {
    if (isTabRoot(current, target)) window.scrollTo({ top: 0, behavior: reduced() ? 'auto' : 'smooth' });
    else navigate(TABS[target]!.route);
    return;
  }
  if (from >= 0) { scrollOf.set(from, window.scrollY); routeOf.set(from, current); }
  const route = routeOf.get(target) ?? TABS[target]!.route;
  const y = scrollOf.get(target) ?? 0;
  const go = () => { navigate(route, { viaTab: true }); window.scrollTo(0, y); };
  // 1.18.3: a tab that is kept, built ahead or visited, is already complete: nothing to wait for.
  const kept = !!document.querySelector(`.screen > .tab-pane[data-pane="${paneOf(route) ?? ''}"]`);
  const wait = !seen.has(target) && !kept;
  if (from >= 0) seen.add(from);
  seen.add(target);
  const doc = document as DocVT;
  if (!doc.startViewTransition) { go(); return; }
  const html = document.documentElement;
  html.dataset.tabSlide = reduced() ? 'fade' : from < 0 || target > from ? 'left' : 'right';
  try {
    const vt = doc.startViewTransition(async () => { flushSync(go); if (wait) { await settled(); window.scrollTo(0, y); } });
    // 1.17.2: an aborted slide (the viewport changed size, another slide started) is not an error: the page has
    // already changed. Catch every promise of the transition so nothing is left unhandled.
    vt.ready.catch(() => {});
    vt.updateCallbackDone?.catch(() => {});
    vt.finished.catch(() => {}).finally(() => { delete html.dataset.tabSlide; });
  } catch {
    delete html.dataset.tabSlide;
    go();
  }
}
