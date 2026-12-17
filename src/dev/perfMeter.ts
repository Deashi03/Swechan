/**
 * 1.16 (etapp 1): the meter. Measures on the learner's own phone what the performance work is judged by:
 * how long the start takes, how long each page change takes (tap → the new page is drawn), and every stop
 * of the main thread (a frame that took longer than 50 ms). Always on and cheap: one timestamp per page
 * change and one comparison per frame while the app is visible. Shown in Inställningar → Utvecklarverktyg,
 * with a report that can be copied. Nothing is stored or sent anywhere.
 */
import { measureFrame, measureNav } from './measure';

export type PerfNav = { at: number; to: string; ms: number };
export type PerfStop = { at: number; ms: number; page: string };

const MAX = 60;
/** Budgets (docs: "allt i appen ska vara mjukt"): a page change is drawn within 150 ms, no stop is over 50 ms. */
export const PERF_BUDGET = { navMs: 150, stopMs: 50, warmStartMs: 500 };

export const perf = {
  /** ms from the start of the page load to the first complete render of the app. */
  startMs: null as number | null,
  navs: [] as PerfNav[],
  stops: [] as PerfStop[],
  frames: 0,
};

const page = () => (typeof location === 'undefined' ? '' : location.hash.replace(/^#/, '') || '/');
const push = <T,>(list: T[], item: T) => { list.push(item); if (list.length > MAX) list.shift(); };

/** Called when the first screen has been drawn (main.tsx). */
export function markStarted(): void {
  if (perf.startMs !== null || typeof performance === 'undefined') return;
  requestAnimationFrame(() => { perf.startMs = Math.round(performance.now()); });
}

let pending: { t: number; to: string } | null = null;
/** Called on every page change (router): the time until the second frame after it is the page's opening time. */
export function markNavigation(to: string): void {
  if (typeof performance === 'undefined' || typeof requestAnimationFrame === 'undefined') return;
  const mine = { t: performance.now(), to };
  pending = mine;
  requestAnimationFrame(() => requestAnimationFrame(() => {
    if (pending !== mine) return;
    pending = null;
    const ms = Math.round(performance.now() - mine.t);
    push(perf.navs, { at: Date.now(), to, ms });
    measureNav(to, ms);
  }));
}

let watching = false;
/** Watch the frames: a gap over 50 ms between two frames while the app is visible is a stop. */
export function watchFrames(): void {
  if (watching || typeof requestAnimationFrame === 'undefined') return;
  watching = true;
  let last = 0;
  const tick = (t: number) => {
    if (last && document.visibilityState === 'visible') {
      perf.frames++;
      const gap = t - last;
      if (gap > PERF_BUDGET.stopMs && gap < 10_000) push(perf.stops, { at: Date.now(), ms: Math.round(gap), page: page() });
      measureFrame(gap);
    }
    last = document.visibilityState === 'visible' ? t : 0;
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
  document.addEventListener('visibilitychange', () => { last = 0; });
}

export function resetPerf(): void { perf.navs.length = 0; perf.stops.length = 0; perf.frames = 0; }

const median = (xs: number[]) => { if (!xs.length) return 0; const s = [...xs].sort((a, b) => a - b); return s[Math.floor(s.length / 2)]!; };

export function perfSummary() {
  const nav = perf.navs.map((n) => n.ms);
  return {
    startMs: perf.startMs,
    navCount: nav.length,
    navMedian: median(nav),
    navWorst: nav.length ? Math.max(...nav) : 0,
    navOver: nav.filter((x) => x > PERF_BUDGET.navMs).length,
    stopCount: perf.stops.length,
    stopWorst: perf.stops.length ? Math.max(...perf.stops.map((s) => s.ms)) : 0,
    frames: perf.frames,
  };
}

/** The report to copy and send. */
export function perfReport(version: string): string {
  const s = perfSummary();
  const time = (at: number) => new Date(at).toLocaleTimeString('sv-SE');
  return [
    `Swechan ${version} – mätare`,
    typeof navigator !== 'undefined' ? navigator.userAgent : '',
    `Start: ${s.startMs ?? '–'} ms`,
    `Sidbyten: ${s.navCount} st, median ${s.navMedian} ms, längsta ${s.navWorst} ms, över ${PERF_BUDGET.navMs} ms: ${s.navOver}`,
    `Stopp över ${PERF_BUDGET.stopMs} ms: ${s.stopCount} st, längsta ${s.stopWorst} ms (av ${s.frames} bildrutor)`,
    '',
    'Sidbyten:',
    ...perf.navs.map((n) => `${time(n.at)} ${n.ms} ms ${n.to}`),
    '',
    'Stopp:',
    ...perf.stops.map((p) => `${time(p.at)} ${p.ms} ms ${p.page}`),
  ].join('\n');
}
