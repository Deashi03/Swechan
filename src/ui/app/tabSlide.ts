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
  { route: { name: 'home' }, label: 'Hem', icon: 'home', match: ['home', 'settings', 'chapters', 'lists', 'list', 'urara', 'help'] },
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
  // 1.18.7: between two kept panes the real pages move, not pictures of them (see slidePanes).
  if (!wait && !reduced() && slidePanes(from >= 0 && target > from ? 'left' : 'right', route, go)) return;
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

/** The slide in progress, finished at once if another one starts. */
let finishSlide: (() => void) | null = null;

/**
 * 1.18.7 (produktägaren: saker "flippar" efter menybyte – Dagens ord, och stigknapparna går från suddiga till
 * klara): Safari draws a page transition with pictures of the pages, and the pictures are softer and paler than
 * the page, and show the back of a turned card. So between two kept panes the panes themselves move. Each is
 * put in a fixed box the size of the screen that is scrolled as far as the window was, with the screen's padding,
 * so it looks exactly as before; only the screen-sized boxes move (never a layer as tall as a stig, 1.18.2).
 * The window keeps its scroll the whole time, and when the new pane goes back into the page it lands where the
 * window already is – no scroll and no layout change in the same frame.
 */
function slidePanes(dir: 'left' | 'right', route: Route, go: () => void): boolean {
  const screen = document.querySelector<HTMLElement>('.screen');
  const key = paneOf(route);
  const oldEl = screen?.querySelector<HTMLElement>(':scope > .tab-pane:not([hidden])');
  const newEl = key ? screen?.querySelector<HTMLElement>(`:scope > .tab-pane[data-pane="${key}"]`) : null;
  if (!screen || !oldEl || !newEl || oldEl === newEl || typeof oldEl.animate !== 'function') return false;
  finishSlide?.();
  const html = document.documentElement;
  const sr = screen.getBoundingClientRect();
  const cs = getComputedStyle(screen);
  const h = window.innerHeight;
  // The box is scrolled, not padded, as far as it can be: a sticky band inside sticks to the box's padding
  // edge, so padding above the pane would hold the stig buttons too low.
  const box = (el: HTMLElement) => {
    const ref = el.firstElementChild as HTMLElement | null;
    const before = ref?.getBoundingClientRect().top ?? 0;
    const top = el.getBoundingClientRect().top + window.scrollY;
    const scroll = window.scrollY;
    Object.assign(el.style, {
      display: 'block', position: 'fixed', top: '0', left: `${sr.left}px`, width: `${sr.width}px`, height: `${h}px`,
      boxSizing: 'border-box', paddingTop: `${Math.max(0, top - scroll)}px`, paddingLeft: cs.paddingLeft, paddingRight: cs.paddingRight,
      // the room above the pane is added below, so the box can be scrolled exactly as far as the window
      paddingBottom: `calc(${cs.paddingBottom} + ${Math.min(top, scroll) + 64}px)`, overflow: 'hidden', zIndex: '1', background: 'var(--c-bg)',
    });
    el.scrollTop = Math.max(0, scroll - top);
    // A margin that collapsed through the pane in the page does not collapse in the box: measure and even out.
    const shift = (ref?.getBoundingClientRect().top ?? 0) - before;
    if (shift) el.scrollTop += shift;
  };
  const unbox = (el: HTMLElement) => {
    for (const k of ['display', 'position', 'top', 'left', 'width', 'height', 'boxSizing', 'paddingTop', 'paddingLeft', 'paddingRight', 'paddingBottom', 'overflow', 'zIndex', 'background', 'transform'] as const) el.style[k] = '';
  };
  html.dataset.paneSlide = dir;
  // The old pane is held where it is while the new one is shown in the page and scrolled to its place.
  screen.style.minHeight = `${document.documentElement.scrollHeight}px`;
  box(oldEl);
  // go() scrolls to the tab's place; a stig shown for the first time then scrolls to Urara (PathView).
  flushSync(go);
  screen.style.minHeight = '';
  // Then the new pane too goes into a box, and the page keeps its height, so the window stays at its scroll.
  screen.style.minHeight = `${screen.offsetHeight}px`;
  const at = window.scrollY;
  box(newEl);
  const w = window.innerWidth || sr.width;
  const sign = dir === 'left' ? 1 : -1;
  const timing = { duration: 340, easing: getComputedStyle(html).getPropertyValue('--spring').trim() || 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'both' as const };
  const a = oldEl.animate([{ transform: 'translate3d(0, 0, 0)' }, { transform: `translate3d(${-sign * w}px, 0, 0)` }], timing);
  const b = newEl.animate([{ transform: `translate3d(${sign * w}px, 0, 0)` }, { transform: 'translate3d(0, 0, 0)' }], timing);
  let done = false;
  const finish = () => {
    if (done) return;
    done = true;
    finishSlide = null;
    a.cancel(); b.cancel();
    unbox(oldEl); unbox(newEl);
    screen.style.minHeight = '';
    if (Math.abs(window.scrollY - at) > 1) window.scrollTo(0, at);
    delete html.dataset.paneSlide;
    window.dispatchEvent(new Event('scroll'));
  };
  finishSlide = finish;
  b.finished.then(finish, finish);
  return true;
}
