/**
 * 1.18 (del 1, produktägaren i stället för Ö1): the measurement report. Everything Claude needs to judge the app on
 * the learner's own iPhone, gathered while she uses it and kept on the phone (localStorage, the last 20 visits):
 * start, page changes per page, stops of the main thread, smoothness while scrolling, errors, the speech and the
 * sound, storage and the size of the data. Inställningar → Mätrapport copies it as text to send. Nothing is sent
 * by the app itself, and the measuring costs one comparison per frame.
 */
import { audioLog } from '../feedback/fx';
import { perf, PERF_BUDGET } from './perfMeter';

type PageStat = { navs: number[]; stops: number; worstStop: number; scroll: [number, number, number, number] };
export type Visit = {
  at: number; endAt: number; startMs: number | null; version: string;
  pages: Record<string, PageStat>;
  errors: { at: number; text: string; page: string }[];
  speech?: { asked: number; started: number; retried: number; lost: number };
};
const KEY = 'swechan.measure';
const MAX_VISITS = 20;

const page = () => (typeof location === 'undefined' ? '/' : (location.hash.replace(/^#\/?/, '').split('/').slice(0, 2).join('/') || 'hem'));
let visit: Visit | null = null;
const stat = (p: string): PageStat => (visit!.pages[p] ??= { navs: [], stops: 0, worstStop: 0, scroll: [0, 0, 0, 0] });

let lastScroll = 0;
/** Frame gap while scrolling: ≤ 17, ≤ 33, ≤ 50 and over 50 ms. */
export function measureFrame(gap: number): void {
  if (!visit) return;
  if (gap > PERF_BUDGET.stopMs && gap < 10_000) { const s = stat(page()); s.stops++; s.worstStop = Math.max(s.worstStop, Math.round(gap)); }
  if (performance.now() - lastScroll < 120) { const sc = stat(page()).scroll; sc[gap <= 17.5 ? 0 : gap <= 34 ? 1 : gap <= 50 ? 2 : 3]++; }
}
export function measureNav(to: string, ms: number): void {
  if (!visit) return;
  const p = to.replace(/^\/?/, '').split('/').slice(0, 2).join('/') || 'hem';
  const n = stat(p).navs;
  n.push(ms); if (n.length > 30) n.shift();
}

function read(): Visit[] { try { return JSON.parse(localStorage.getItem(KEY) ?? '[]') as Visit[]; } catch { return []; } }
function save(): void {
  if (!visit) return;
  visit.endAt = Date.now();
  visit.startMs = perf.startMs;
  const sp = speechState?.();
  if (sp) visit.speech = { asked: sp.asked, started: sp.started, retried: sp.retried ?? 0, lost: sp.lost ?? 0 };
  const all = read().filter((v) => v.at !== visit!.at);
  all.push(visit);
  try { localStorage.setItem(KEY, JSON.stringify(all.slice(-MAX_VISITS))); } catch { /* full or private */ }
}

let speechState: (() => { asked: number; started: number; retried?: number; lost?: number }) | null = null;
/** main.tsx: start measuring this visit. */
export function startMeasuring(version: string, speech: () => { asked: number; started: number; retried?: number; lost?: number }): void {
  if (visit || typeof window === 'undefined') return;
  speechState = speech;
  visit = { at: Date.now(), endAt: Date.now(), startMs: null, version, pages: {}, errors: [] };
  window.addEventListener('scroll', () => { lastScroll = performance.now(); }, { passive: true, capture: true });
  const err = (text: string) => { if (visit && visit.errors.length < 30) visit.errors.push({ at: Date.now(), text: text.slice(0, 160), page: page() }); };
  window.addEventListener('error', (e) => err(String(e.message || e.error)));
  window.addEventListener('unhandledrejection', (e) => err(`promise: ${String((e.reason as Error)?.message ?? e.reason)}`));
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') save(); });
  window.addEventListener('pagehide', save);
  setInterval(save, 60_000);
}

export function resetMeasure(): void { try { localStorage.removeItem(KEY); } catch { /* */ } if (visit) { visit.pages = {}; visit.errors = []; } }

const median = (xs: number[]) => { if (!xs.length) return 0; const s = [...xs].sort((a, b) => a - b); return s[Math.floor(s.length / 2)]!; };
const p90 = (xs: number[]) => { if (!xs.length) return 0; const s = [...xs].sort((a, b) => a - b); return s[Math.min(s.length - 1, Math.floor(s.length * 0.9))]!; };

/** The whole report as text. `extra` is what the caller adds (database counts, settings). */
export async function measureReport(extra: Record<string, string | number>): Promise<string> {
  save();
  const visits = read();
  const pages: Record<string, PageStat> = {};
  for (const v of visits) for (const [k, s] of Object.entries(v.pages)) {
    const t = (pages[k] ??= { navs: [], stops: 0, worstStop: 0, scroll: [0, 0, 0, 0] });
    t.navs.push(...s.navs); t.stops += s.stops; t.worstStop = Math.max(t.worstStop, s.worstStop);
    s.scroll.forEach((n, i) => { t.scroll[i] = (t.scroll[i] ?? 0) + n; });
  }
  let storage = '–';
  try { const e = await navigator.storage?.estimate?.(); if (e) storage = `${Math.round((e.usage ?? 0) / 1e6)} MB av ${Math.round((e.quota ?? 0) / 1e6)} MB`; } catch { /* */ }
  const nav = performance.getEntriesByType?.('navigation')[0] as PerformanceNavigationTiming | undefined;
  const res = (performance.getEntriesByType?.('resource') ?? []) as PerformanceResourceTiming[];
  const time = (at: number) => new Date(at).toLocaleString('sv-SE', { dateStyle: 'short', timeStyle: 'short' });
  const standalone = typeof matchMedia !== 'undefined' && matchMedia('(display-mode: standalone)').matches;
  const starts = visits.map((v) => v.startMs).filter((x): x is number => x !== null);
  const sp = visits.reduce((a, v) => ({ asked: a.asked + (v.speech?.asked ?? 0), started: a.started + (v.speech?.started ?? 0), retried: a.retried + (v.speech?.retried ?? 0), lost: a.lost + (v.speech?.lost ?? 0) }), { asked: 0, started: 0, retried: 0, lost: 0 });
  const lines = [
    `Swechan mätrapport · ${visits.at(-1)?.version ?? ''} · ${time(Date.now())}`,
    navigator.userAgent,
    `Skärm ${screen.width}×${screen.height} @${devicePixelRatio}x · ${standalone ? 'hemskärmsapp' : 'webbläsare'} · ${navigator.onLine ? 'online' : 'offline'}`,
    `Lagring: ${storage}`,
    ...Object.entries(extra).map(([k, v]) => `${k}: ${v}`),
    '',
    `Besök: ${visits.length} (sedan ${visits[0] ? time(visits[0].at) : '–'})`,
    `Start: median ${median(starts)} ms, längsta ${starts.length ? Math.max(...starts) : 0} ms (${starts.join(', ')})`,
    nav ? `Detta besök: DOM klar ${Math.round(nav.domContentLoadedEventEnd)} ms, ${res.length} filer, ${Math.round(res.reduce((a, r) => a + (r.transferSize || 0), 0) / 1024)} kB hämtat från nätet` : '',
    `Uppläsning: ${sp.asked} begärda, ${sp.started} startade, ${sp.retried} omförsök, ${sp.lost} uteblev`,
    '',
    'Sida | sidbyten | median | p90 | stopp >50 ms | längsta stopp | scroll ≤17/≤33/≤50/>50 ms',
    ...Object.entries(pages).sort((a, b) => b[1].navs.length - a[1].navs.length).map(([k, s]) =>
      `${k} | ${s.navs.length} | ${median(s.navs)} | ${p90(s.navs)} | ${s.stops} | ${s.worstStop} | ${s.scroll.join('/')}`),
    '',
    'Fel:',
    ...visits.flatMap((v) => v.errors).slice(-20).map((e) => `${time(e.at)} ${e.page}: ${e.text}`),
    '',
    'Ljudlogg (detta besök):',
    ...audioLog.entries.slice(-30).map((e) => `${new Date(e.at).toLocaleTimeString('sv-SE')} ${e.text}`),
  ];
  return lines.filter((l, i, a) => l !== '' || a[i - 1] !== '').join('\n');
}
