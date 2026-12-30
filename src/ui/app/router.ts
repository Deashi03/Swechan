import { markNavigation } from '../../dev/perfMeter';
/**
 * Minimal hash router (works on GitHub Pages and any static host, no server rewrites).
 */
import { useSyncExternalStore } from 'react';
import { resolveModuleAlias } from '../../content/moduleAliases';

/** 1.18.8: the dictionary's four tools. */
export type DictTool = 'inflect' | 'compare' | 'gender' | 'phrases';
export const DICT_TOOLS: DictTool[] = ['inflect', 'compare', 'gender', 'phrases'];

export type Route =
  | { name: 'home' }
  | { name: 'explore'; categoryId?: string }
  | { name: 'module'; id: string }
  | { name: 'catalogModule'; id: string }
  | { name: 'learn'; id: string }
  | { name: 'read'; id: string }
  | { name: 'converse'; id: string }
  | { name: 'review' }
  | { name: 'reviewSession'; mode: 'daily' | 'extra' }
  | { name: 'textReview' }
  | { name: 'personalLearn' }
  /* 1.20.1: the tutorial module of the introduction */
  | { name: 'tutorial' }
  /* 1.20.2: the help page, where every part of the introduction can be shown again */
  | { name: 'help' }
  /* 1.17 (del 3, punkt 12): "Öva på valda ord" and Mina listor */
  | { name: 'wordPractice' }
  | { name: 'lists' }
  | { name: 'list'; id: string }
  | { name: 'pairDrill'; a: string; b: string }
  /* 1.18 (del 2, Q8) */
  | { name: 'missedDrill' }
  | { name: 'dictionary'; entryId?: string; tab?: 'saved' | /** 1.21: Ord som saknas */ 'missing'; /** 1.18.8: one of the dictionary's tools. */ tool?: DictTool }
  /* 1.18.8: Urara's page (until 1.18.8 a side drawer) */
  | { name: 'urara' }
  | { name: 'settings' }
  | { name: 'stats' }
  | { name: 'placement' }
  | { name: 'welcome' }
  /* 1.17 (del 2): the daily greeting, the first screen once a day after 03:00 */
  | { name: 'greeting' }
  /* 1.11 (etapp 8) */
  | { name: 'system'; id: 'vardag' | 'universitet' }
  | { name: 'track'; system: 'vardag' | 'universitet'; track: string }
  /* Etapp 11: a path of Universitetssvenska */
  | { name: 'studyPath'; id: string; /** 1.16: a stig inside the path (a track or a subject). */ section?: string }
  /* 1.17 (punkt 4): one course (Vardag 1, Fortsättning i Samhälle …) as a stig */
  | { name: 'course'; id: string }
  | { name: 'chapters' }
  | { name: 'reward' }
  | { name: 'chapterTalk'; chapter: number }
  | { name: 'chapterTest'; chapter: number }
  /* Kapitel per underämne (2026-12-19): the chapter test of a subject chapter, "R06-A03.1" */
  | { name: 'subjectTest'; id: string }
  | { name: 'quickRound' }
  | { name: 'bonus' };

export function parseHash(hash: string): Route {
  const parts = hash.replace(/^#\/?/, '').split('/').filter(Boolean).map(decodeURIComponent);
  const [a, b, c, d] = parts;
  switch (a) {
    case undefined: return { name: 'home' };
    case 'explore': return b ? { name: 'explore', categoryId: b } : { name: 'explore' };
    case 'tutorial': return { name: 'tutorial' };
    case 'help': return { name: 'help' };
    case 'module':
      if (!b) return { name: 'explore' };
      // 1.9: an old module ID (etapp 6) opens the module that teaches its words now
      if (c === 'learn' || c === 'read' || c === 'converse') return { name: c, id: resolveModuleAlias(b) };
      return { name: 'module', id: resolveModuleAlias(b) };
    case 'review':
      if (b === 'session') return { name: 'reviewSession', mode: c === 'extra' ? 'extra' : 'daily' };
      if (b === 'personal') return { name: 'personalLearn' };
      if (b === 'text') return { name: 'textReview' };
      if (b === 'words') return { name: 'wordPractice' };
      if (b === 'missed') return { name: 'missedDrill' };
      if (b === 'quick') return { name: 'quickRound' };
      if (b === 'bonus') return { name: 'bonus' };
      if (b === 'pair' && c && d) return { name: 'pairDrill', a: c, b: d };
      return { name: 'review' };
    case 'dictionary':
      if (b === 'saved') return { name: 'dictionary', tab: 'saved' };
      if (b === 'missing') return { name: 'dictionary', tab: 'missing' };
      if (b === 'tool') return c && (DICT_TOOLS as string[]).includes(c) ? { name: 'dictionary', tool: c as DictTool } : { name: 'dictionary' };
      return b ? { name: 'dictionary', entryId: b } : { name: 'dictionary' };
    case 'catalog': return b ? { name: 'catalogModule', id: b } : { name: 'explore' };
    case 'settings': return { name: 'settings' };
    case 'stats': return { name: 'stats' };
    case 'placement': return { name: 'placement' };
    case 'welcome': return { name: 'welcome' };
    case 'greeting': return { name: 'greeting' };
    case 'courses':
      if (b === 'kurs' && c) return { name: 'course', id: c };
      if (b !== 'vardag' && b !== 'universitet') return { name: 'explore' };
      if (b === 'universitet' && c === 'stig' && d) return parts[4] ? { name: 'studyPath', id: d, section: parts[4] } : { name: 'studyPath', id: d };
      return c ? { name: 'track', system: b, track: c } : { name: 'system', id: b };
    case 'chapters':
      if (b && /^\d+$/.test(b) && c === 'talk') return { name: 'chapterTalk', chapter: Number(b) };
      if (b && /^\d+$/.test(b) && c === 'test') return { name: 'chapterTest', chapter: Number(b) };
      return { name: 'chapters' };
    case 'reward': return { name: 'reward' };
    case 'prov': return b ? { name: 'subjectTest', id: b } : { name: 'explore' };
    case 'lists': return b ? { name: 'list', id: b } : { name: 'lists' };
    case 'urara': return { name: 'urara' };
    default: return { name: 'home' };
  }
}

export function href(r: Route): string {
  const e = encodeURIComponent;
  switch (r.name) {
    case 'home': return '#/';
    case 'explore': return r.categoryId ? `#/explore/${e(r.categoryId)}` : '#/explore';
    case 'module': return `#/module/${e(r.id)}`;
    case 'catalogModule': return `#/catalog/${e(r.id)}`;
    case 'learn': case 'read': case 'converse': return `#/module/${e(r.id)}/${r.name}`;
    case 'review': return '#/review';
    case 'reviewSession': return `#/review/session/${r.mode}`;
    case 'personalLearn': return '#/review/personal';
    case 'tutorial': return '#/tutorial';
    case 'help': return '#/help';
    case 'textReview': return '#/review/text';
    case 'wordPractice': return '#/review/words';
    case 'missedDrill': return '#/review/missed';
    case 'lists': return '#/lists';
    case 'list': return `#/lists/${e(r.id)}`;
    case 'pairDrill': return `#/review/pair/${e(r.a)}/${e(r.b)}`;
    case 'system': return `#/courses/${r.id}`;
    case 'track': return `#/courses/${r.system}/${e(r.track)}`;
    case 'studyPath': return `#/courses/universitet/stig/${e(r.id)}${r.section ? `/${e(r.section)}` : ''}`;
    case 'course': return `#/courses/kurs/${e(r.id)}`;
    case 'chapterTalk': return `#/chapters/${r.chapter}/talk`;
    case 'chapterTest': return `#/chapters/${r.chapter}/test`;
    case 'subjectTest': return `#/prov/${e(r.id)}`;
    case 'quickRound': return '#/review/quick';
    case 'bonus': return '#/review/bonus';
    case 'dictionary': return r.tool ? `#/dictionary/tool/${r.tool}` : r.tab === 'saved' ? '#/dictionary/saved' : r.tab === 'missing' ? '#/dictionary/missing' : r.entryId ? `#/dictionary/${e(r.entryId)}` : '#/dictionary';
    default: return `#/${r.name}`;
  }
}

/**
 * 1.16 (etapp 2): the app's own record of the pages behind the current one, so that the back arrow returns to
 * where the learner came from (Hem → Universitet → tillbaka = Hem) instead of to a fixed page. Each history
 * entry carries its number (`idx`) in history.state; `trail[idx]` is the hash shown there and how it was reached.
 */
type Crumb = { hash: string; viaTab?: boolean };
const trail: Crumb[] = [];
let idx = 0;
const stateIdx = (): number | null => { const s = history.state as { idx?: unknown } | null; return s && typeof s.idx === 'number' ? s.idx : null; };
function syncTrail(): void {
  if (trail[idx]?.hash !== location.hash) markNavigation(location.hash.replace(/^#/, '') || '/');
  const i = stateIdx();
  if (i === null) {
    // A plain link (<a href="#/…">) or the first page: number the entry.
    idx = trail.length ? idx + 1 : 0;
    trail.length = idx;
    history.replaceState({ idx }, '');
  } else idx = i;
  trail[idx] = { ...trail[idx], hash: location.hash };
}
if (typeof window !== 'undefined') {
  syncTrail();
  window.addEventListener('popstate', syncTrail);
  window.addEventListener('hashchange', syncTrail);
}

export function navigate(r: Route, opts: { replace?: boolean; viaTab?: boolean } = {}) {
  const h = href(r);
  if (h !== location.hash) markNavigation(h.replace(/^#/, ''));
  if (opts.replace) { history.replaceState({ idx }, '', h); trail[idx] = { ...trail[idx], hash: h }; }
  else { idx += 1; trail.length = idx; trail[idx] = { hash: h, viaTab: opts.viaTab }; history.pushState({ idx }, '', h); }
  window.dispatchEvent(new HashChangeEvent('hashchange'));
  window.scrollTo(0, 0);
}

/**
 * 1.20.9: the rules for every way back in the app (ARCHITECTURE.md beslut 69). Produktägaren: the back arrow
 * sometimes went round in a loop (modulen → kategorin → modulen …), because a session was left by putting the
 * module page on top of it, and the module's back arrow then put the category on top of the module.
 *
 * 1. The back arrow (`goBack`) returns to the page the learner came from, when there is one and it is not an
 *    exercise session. Otherwise it goes to the page above in the hierarchy (`fallback`): back to it if it lies
 *    behind in the history, otherwise in place of the current page. It never puts a page on top, so the page
 *    that is left can never be reached again by going back, and two pages can never lead back to each other.
 * 2. The cross in a session, and every button that leaves a finished session (`leaveTo`), takes the session's
 *    place in the history: a session is never behind the learner, so neither the arrow nor the iPhone's own
 *    back gesture opens it again.
 */
export function goBack(fallback: Route): void {
  const here = trail[idx];
  const prev = idx > 0 ? trail[idx - 1] : undefined;
  if (prev && here && !here.viaTab && prev.hash !== here.hash && stateIdx() === idx && !isFocusRoute(parseHash(prev.hash))) history.back();
  else returnTo(fallback);
}

/** Leave a session (or any page that should not stay in the history) for `r`. */
export function leaveTo(r: Route): void {
  const prev = idx > 0 ? trail[idx - 1] : undefined;
  if (prev && stateIdx() === idx && !trail[idx]?.viaTab && prev.hash === href(r)) history.back();
  else navigate(r, { replace: true });
}

/** Go to `r`: back to it if it lies behind in the history (the nearest one), otherwise in place of this page. */
function returnTo(r: Route): void {
  const h = href(r);
  if (stateIdx() === idx && !trail[idx]?.viaTab) {
    for (let k = idx - 1; k >= 0; k -= 1) if (trail[k]?.hash === h) { history.go(k - idx); return; }
  }
  navigate(r, { replace: true });
}
/** Test hook. */
export function resetTrailForTests(): void { trail.length = 0; idx = 0; history.replaceState(null, ''); syncTrail(); }

function subscribe(cb: () => void) {
  window.addEventListener('hashchange', cb);
  return () => window.removeEventListener('hashchange', cb);
}

export function useRoute(): Route {
  const hash = useSyncExternalStore(subscribe, () => window.location.hash, () => '');
  return parseHash(hash);
}

/** Routes that hide the tab bar so the learner can focus. */
export function isFocusRoute(r: Route): boolean {
  return ['learn', 'read', 'converse', 'tutorial', 'reviewSession', 'textReview', 'personalLearn', 'wordPractice', 'pairDrill', 'missedDrill', 'placement', 'welcome', 'greeting', 'reward', 'chapterTalk', 'chapterTest', 'subjectTest', 'quickRound', 'bonus'].includes(r.name);
}
