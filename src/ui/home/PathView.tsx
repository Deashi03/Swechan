/**
 * 1.7 (etapp 4): the path; on the home screen (11c) Vardagssvenska only, see below. Vardagssvenska runs on the left and Universitetsord on the right;
 * since the systems take turns, the path zigzags between the sides. Completed modules lie below (green check),
 * the recommended module is in the middle with Urara beside it, and the coming modules lie above. About twenty
 * steps are drawn at a time. Tapping a coming module opens its sheet (ModuleSheet).
 * 11c: with `only` (the home screen) the path shows one system, straight up the middle: Vardagssvenska. On a
 * university day Urara waits at the next Vardagssvenska module; the blue card above leads to the university paths.
 */
import { startTransition, useEffect, useLayoutEffect, useMemo, useRef, useState, type CSSProperties } from 'react';
import { createPortal } from 'react-dom';
import { useTabActive } from '../app/tabActive';
import { HOP, HOP_STAMP, hopScene, reduced } from '../../feedback/fx';
import { getContent } from '../../content/repository';
import { navigate } from '../app/router';
import type { SystemId, TrackPath } from '../../content/tracks';
import type { PathStep } from '../../modules/pathWindow';
import { Avatar } from '../avatar/Avatar';
import type { AvatarName } from '../avatar/moments';
import { Art } from '../art/LazyArt';
import { Icon } from '../components/Icon';
import { mixedClasses } from './MixedPanel';
import { ModuleMenu, type MenuTarget } from './ModuleMenu';

const ROW = 112;
/** Extra room around the recommended module: its label lies below it. */
const CUR_ABOVE = 16;
const CUR_BELOW = 64;
const PAD_TOP = 92;
const PAD_BOTTOM = 110;
/** 1.17 (del 2): the narrow stigar side by side in Universitet. */
const COMPACT = { row: 78, above: 8, below: 46, top: 40, bottom: 90 };
/** 1.17 (del 2, punkt 1): only the steps within this distance (px) of the visible part are drawn. */
const BUFFER = 2600;
/** 1.18.6: no "Nästa modul" button this long (ms) after a stig is shown. */
const JUMP_QUIET = 450;
/** 1.18.6: the longest way (px) the "Nästa modul" button glides; a longer way is shortened to this first. */
const GLIDE_MAX = 3000;
/** jsdom and hidden panels have no height: assume a phone's panel. */
const FALLBACK_VIEW = 520;
const SIDE_X = { vardag: 28, universitet: 72 } as const;

/** The module Urara stands at is drawn larger, with its label below. */
const big = (s: PathStep) => s.state === 'current' || !!s.next;

/** 1.17.1: the stig is drawn again only when the visible part has moved this far (px), not on every frame. */
const STEP = 700;

type View = { top: number; bottom: number };
/** The visible part, in the canvas's coordinates: of the panel's own scroller, or (`page`) of the screen. */
function readView(canvas: HTMLElement | null, el: HTMLElement | null, page: boolean): View | null {
  if (!canvas) return null;
  if (page) {
    const top = -canvas.getBoundingClientRect().top;
    return { top, bottom: top + (window.innerHeight || FALLBACK_VIEW) };
  }
  if (!el || !el.clientHeight) return null;
  const top = el.scrollTop - canvas.offsetTop;
  return { top, bottom: top + el.clientHeight };
}

/** 1.17.1 (S2): the room below Urara's module in a narrow stig whose next module is number `nextIndex` from the
 *  start, so that the columns of Universitet can line their next modules up. */
export function compactRoomBelow(nextIndex: number): number {
  return COMPACT.bottom + nextIndex * COMPACT.row + (nextIndex > 0 ? COMPACT.below : 0);
}

const TEST_STATE_SV = { locked: 'öppnas när kapitlets moduler är klara', open: 'öppet', failed: 'betyg F, görs om', passed: 'godkänt' } as const;

export const inDaysSv = (n: number) => (n <= 1 ? 'I morgon' : `Om ${n} dagar`);

export function PathView({ path, steps, newWordsOf, urara, only, plain, tone, title, above, below, hop, compact, page = false, alignBelow, autoScroll = true, pager = false, shown = true }: {
  path: TrackPath; steps: PathStep[]; newWordsOf: (moduleId: string) => number; urara?: { name: AvatarName; play: boolean; label: string }; only?: SystemId;
  /** 1.16 (etapp 3): a stig that is a plain list of modules (a university stig, Grundsvenska): straight, no days. */
  plain?: boolean;
  /** 1.16: the stig's colour class (vardag, universitet, grund, stem, humaniora, samhalle). */
  tone?: string;
  /** 1.16: the label at the top of the panel (default: the system's name). */
  title?: string;
  /** 1.16: rows above the first and below the last step ("Visa fler"). */
  above?: React.ReactNode; below?: React.ReactNode;
  /** 1.16 (etapp 5, förslag 2A): the module that was just finished – Urara hops from it to her place, once. */
  hop?: { from: string; onStart?: () => void; onLand?: () => void };
  /** 1.17 (del 2, D3): a narrow stig (a column in Universitet): small nodes, the label only under Urara's module. */
  compact?: boolean;
  /** 1.17.1 (S1): the stig is part of the page and the page scrolls it – one finger, one scroll. */
  page?: boolean;
  /** 1.17.1 (S2): room below Urara's module (px), so that columns side by side line their next modules up. */
  alignBelow?: number;
  /** Scroll so that Urara's module is in the middle when the stig opens (default). */
  autoScroll?: boolean;
  /** 1.18.10: a page of a sideways pager (Universitet): the stig scrolls in its own box, the height of the screen,
   *  and has the "Nästa modul" button like a page-long stig. */
  pager?: boolean;
  /** 1.18.10: the pager page that is on the screen (only it shows "Nästa modul"). */
  shown?: boolean;
}) {
  const repo = getContent();
  const scroller = useRef<HTMLDivElement>(null);
  const [menu, setMenu] = useState<MenuTarget | null>(null);
  const straight = !!only || !!plain;
  const n = steps.length;
  // Bottom to top: the oldest completed module is lowest. The gap is larger next to the recommended module.
  const { pts, height } = useMemo(() => {
    const g = compact ? COMPACT : { row: ROW, above: CUR_ABOVE, below: CUR_BELOW, top: PAD_TOP, bottom: PAD_BOTTOM };
    const ys: number[] = [];
    let y = g.top;
    for (let i = n - 1; i >= 0; i--) {
      ys[i] = y;
      const below = steps[i - 1];
      if (below) y += g.row + (big(steps[i]!) ? g.below : big(below) ? g.above : 0);
    }
    const cur = steps.findIndex((s) => s.state === 'current' || s.next);
    const extra = alignBelow !== undefined && cur >= 0 ? Math.max(0, alignBelow - (y + g.bottom - ys[cur]!)) : 0;
    return { pts: steps.map((s, i) => ({ x: straight || !s.systemId ? 50 : SIDE_X[s.systemId], y: ys[i]! })), height: y + g.bottom + extra };
  }, [steps, n, straight, compact, alignBelow]);
  // Where Urara stands: today's module, or (11c, one system) the next module of the system on the other system's day.
  const current = steps.findIndex((s) => s.state === 'current' || s.next);

  // 1.17 (del 2, punkt 1): the whole stig can be scrolled, from the first module to the last. Only the steps
  // near the visible part are drawn, so a stig with a thousand modules is as light as one with twenty.
  // 1.17.1: drawn again only when the visible part has moved STEP px, never on every frame of a scroll.
  const canvasRef = useRef<HTMLDivElement>(null);
  const around = (y: number): View => ({ top: y - FALLBACK_VIEW / 2, bottom: y + FALLBACK_VIEW / 2 });
  const [view, setView] = useState<View>(() => around(current >= 0 ? pts[current]!.y : 0));
  const drawn = useRef<View>(view);
  drawn.current = view;
  const frame = useRef(0);
  const sync = (force = false, urgent = true) => {
    const v = readView(canvasRef.current, scroller.current, page);
    if (!v) return;
    // 1.17.2: as a transition, so that React never holds up a frame of the scroll. 1.18.4: but when the screen
    // comes within 1 200 px of the edge of what is drawn (a fast flick on an iPhone), at once – an empty stretch
    // of stig is worse than one slower frame.
    const near = urgent && (v.top < drawn.current.top - BUFFER + 900 || v.bottom > drawn.current.bottom + BUFFER - 900);
    const apply = () => setView((old) => (!force && !near && Math.abs(old.top - v.top) < STEP ? old : v));
    if (near) apply(); else startTransition(apply);
  };
  // 1.18.1 (produktägaren: inget viktigt får bli oåtkomligt när man scrollar i en stig): on a page-long stig a
  // round button above the tab bar leads back to Urara's module when it is off the screen. Set only when it
  // changes, so a scroll does not render the stig again. In a portal, so a swiped page does not carry it along.
  const [jump, setJump] = useState<'up' | 'down' | null>(null);
  const curY = useRef<number | null>(null);
  curY.current = current >= 0 ? pts[current]!.y : null;
  // 1.18.6: the button stays away while a stig is being opened and moved to Urara, so it never flashes up for
  // a frame after a swipe or a tab change.
  const quietUntil = useRef(0);
  const checkJump = () => {
    if (!(page || pager) || performance.now() < quietUntil.current) return;
    const v = readView(canvasRef.current, scroller.current, page);
    const cy = curY.current;
    // A pager page ends above the tab bar, so Urara's module is off its box sooner than off the screen.
    const [upM, downM] = pager ? [30, 50] : [140, 160];
    const next = !v || cy === null ? null : cy < v.top + upM ? 'up' : cy > v.bottom - downM ? 'down' : null;
    setJump((o) => (o === next ? o : next));
  };
  const onScroll = () => {
    if (frame.current) return;
    frame.current = requestAnimationFrame(() => { frame.current = 0; sync(); checkJump(); });
  };
  // 1.18.3: a stig in a hidden tab neither listens to the window nor scrolls it.
  const active = useTabActive();
  const pendingScroll = useRef<number | null>(null);
  useEffect(() => {
    if (!page || !active) return () => cancelAnimationFrame(frame.current);
    quietUntil.current = performance.now() + JUMP_QUIET;
    const recheck = window.setTimeout(checkJump, JUMP_QUIET + 20);
    if (pendingScroll.current !== null) {
      const y = pendingScroll.current;
      pendingScroll.current = null;
      // 1.18.4: inside a tab slide the stig is at Urara before the browser takes its picture, so it does not jump
      // after the slide. Otherwise in the next frame (the iOS layer bug, 1.17.2).
      if (document.documentElement.dataset.tabSlide || document.documentElement.dataset.paneSlide) scrollToY(y); else requestAnimationFrame(() => scrollToY(y));
    }
    sync(false, false);
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    return () => { clearTimeout(recheck); setJump(null); window.removeEventListener('scroll', onScroll); window.removeEventListener('resize', onScroll); cancelAnimationFrame(frame.current); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [page, active]);
  // 1.18.10: a pager page scrolls to Urara when its tab is first shown, and checks "Nästa modul" when it is shown.
  useEffect(() => {
    if (!pager || !active) return;
    if (pendingScroll.current !== null) { const y = pendingScroll.current; pendingScroll.current = null; requestAnimationFrame(() => { scrollToY(y); sync(true); }); }
    if (!shown) { setJump(null); return; }
    quietUntil.current = 0;
    checkJump();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [pager, active, shown]);
  // The recommended module starts in the middle of the panel or the screen (no animation: instant scroll).
  const currentId = current >= 0 ? steps[current]!.moduleId : undefined;
  const scrollToY = (y: number) => {
    if (page) {
      const canvas = canvasRef.current;
      if (!canvas) return;
      const top = canvas.getBoundingClientRect().top + window.scrollY;
      window.scrollTo(0, Math.max(0, top + y - (window.innerHeight || FALLBACK_VIEW) / 2));
    } else {
      const el = scroller.current;
      if (el) el.scrollTop = Math.max(0, (canvasRef.current?.offsetTop ?? 0) + y - (el.clientHeight || FALLBACK_VIEW) / 2 - 20);
    }
  };
  /**
   * 1.18.6 (produktägaren: "Nästa modul" ska scrolla ner fort och mjukt, inte teleportera): a short glide to Urara's
   * module, fast at first and gently braking, like a tap on the iPhone's status bar. A stig can be tens of
   * thousands of pixels long, so a long way is first shortened to the last GLIDE_MAX px, which then glide. A touch
   * or the wheel stops the glide.
   */
  const glide = useRef(0);
  const glideToY = (y: number) => {
    const canvas = canvasRef.current;
    const el = scroller.current;
    if (!canvas || (!page && !(pager && el))) { scrollToY(y); return; }
    // 1.18.10: a pager page glides its own box; a page-long stig glides the window.
    const h = page ? window.innerHeight || FALLBACK_VIEW : el!.clientHeight || FALLBACK_VIEW;
    const max = page ? document.documentElement.scrollHeight - h : el!.scrollHeight - h;
    const to = Math.min(max, Math.max(0, page ? canvas.getBoundingClientRect().top + window.scrollY + y - h / 2 : canvas.offsetTop + y - h / 2));
    const scrollTo = (v: number) => { if (page) window.scrollTo(0, v); else el!.scrollTop = v; };
    let from = page ? window.scrollY : el!.scrollTop;
    if (reduced() || Math.abs(to - from) < 2) { scrollTo(to); return; }
    if (Math.abs(to - from) > GLIDE_MAX) { from = to - Math.sign(to - from) * GLIDE_MAX; scrollTo(from); }
    const dist = to - from;
    const ms = Math.min(600, 280 + Math.abs(dist) / 10);
    const t0 = performance.now();
    cancelAnimationFrame(glide.current);
    const stop = () => { cancelAnimationFrame(glide.current); glide.current = 0; off(); };
    const off = () => { window.removeEventListener('touchstart', stop); window.removeEventListener('wheel', stop); };
    window.addEventListener('touchstart', stop, { passive: true, once: true });
    window.addEventListener('wheel', stop, { passive: true, once: true });
    const stepFrame = (now: number) => {
      const k = Math.min(1, (now - t0) / ms);
      // ease-out quint: quick start, long soft stop
      scrollTo(from + dist * (1 - Math.pow(1 - k, 5)));
      if (k < 1) glide.current = requestAnimationFrame(stepFrame); else { glide.current = 0; off(); }
    };
    glide.current = requestAnimationFrame(stepFrame);
  };
  useEffect(() => () => cancelAnimationFrame(glide.current), []);
  useLayoutEffect(() => {
    if (current < 0) return;
    const y = pts[current]!.y;
    if (!autoScroll) { const v = readView(canvasRef.current, scroller.current, page); setView(v ?? around(y)); return; }
    // Draw around Urara's module, and scroll there in the next frame (1.17.2): a window.scrollTo in the same task
    // as the layout change can leave layers blank in iOS Safari (WebKit 310087).
    setView(around(y));
    if (!page) {
      // 1.18.10: a pager page in a hidden tab has no height yet; it scrolls to Urara when the tab is shown.
      if (pager && !active) { pendingScroll.current = y; return; }
      scrollToY(y); return;
    }
    if (!active) { pendingScroll.current = y; return; }
    const f = requestAnimationFrame(() => scrollToY(y));
    return () => cancelAnimationFrame(f);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentId]);

  // 1.16 (etapp 5): the hop scene. Check on the finished module, the road fills up to the next one, Urara
  // crouches, hops in an arc and lands; the next module wakes. Tap anywhere on the stig to skip. Plays once.
  const hopFrom = hop ? steps.findIndex((s) => s.moduleId === hop.from && s.state === 'done') : -1;
  const canHop = hopFrom >= 0 && current > hopFrom;
  const [hopping, setHopping] = useState<{ dx: number; dy: number; lag: number } | null>(null);
  const hopKey = canHop ? `${hop!.from}>${currentId}` : '';
  useEffect(() => {
    // 1.18.3: a stig built ahead in a hidden tab keeps the hop for when it is shown.
    if (!hopKey || !hop || !active) return;
    hop.onStart?.();
    if (reduced()) { hop.onLand?.(); return; }
    const a = pts[hopFrom]!, b = pts[current]!;
    // Show both modules: the finished one near the bottom of the panel.
    scrollToY((a.y + b.y) / 2 + 20);
    sync(true);
    const width = canvasRef.current?.clientWidth ?? 0;
    // 1.18 (A1): the stamp first, then the hop (all hop times are HOP_STAMP later).
    const lag = hopScene() + HOP_STAMP * 1000;
    setHopping({ dx: ((a.x - b.x) / 100) * width, dy: a.y - b.y, lag });
    const land = setTimeout(() => hop.onLand?.(), HOP.land * 1000 + lag);
    const end = setTimeout(() => setHopping(null), HOP.end * 1000 + lag + 80);
    return () => { clearTimeout(land); clearTimeout(end); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [hopKey, active]);

  const curve = (from: number, to: number) => {
    let d = '';
    for (let i = from; i <= to; i++) {
      const p = pts[i]!;
      if (i === from) { d += `M ${p.x} ${p.y}`; continue; }
      const q = pts[i - 1]!;
      const my = (p.y + q.y) / 2;
      d += ` C ${q.x} ${my} ${p.x} ${my} ${p.x} ${p.y}`;
    }
    return d;
  };
  // The drawn part: indices lo..hi (index 0 is the lowest step). Urara's module and the hop are always drawn.
  let lo = n, hi = -1;
  const buffer = BUFFER;
  for (let i = 0; i < n; i++) {
    const y = pts[i]!.y;
    if (y >= view.top - buffer && y <= view.bottom + buffer) { if (i < lo) lo = i; if (i > hi) hi = i; }
  }
  if (hi < 0) { lo = Math.max(0, current - 4); hi = Math.min(n - 1, Math.max(current, 0) + 8); }
  if (hopping) { lo = Math.min(lo, hopFrom); hi = Math.max(hi, current); }
  lo = Math.max(0, lo - 1); hi = Math.min(n - 1, hi + 1);
  const whole = hi > lo ? curve(lo, hi) : '';
  const walkedTo = Math.min(hi, hopping ? hopFrom : current);
  const walked = current > 0 && walkedTo > lo ? curve(lo, walkedTo) : '';
  const hopRoad = hopping ? curve(hopFrom, current) : '';
  const roadTop = n ? Math.max(0, Math.floor(Math.min(pts[hi]?.y ?? 0, hopping ? pts[current]!.y : Infinity) - 80)) : 0;
  const roadH = n ? Math.max(1, Math.min(height, Math.ceil(Math.max(pts[lo]?.y ?? 0, hopping ? pts[hopFrom]!.y : 0) + 80)) - roadTop) : 1;
  const aheadFrom = Math.max(lo, current);
  const ahead = current >= 0 && current < n - 1 && hi > aheadFrom ? curve(aheadFrom, hi) : '';

  return (
    <section
      className={`path-panel${tone ? ` tone-${tone}` : ''}${hopping ? ' hopping' : ''}${compact ? ' compact' : ''}${page ? ' page' : ''}`} aria-label={compact && title ? `Stigen ${title}` : 'Stigen'}
      style={hopping ? ({ '--hop-dx': `${hopping.dx}px`, '--hop-dy': `${hopping.dy}px`, '--hop-lag': `${hopping.lag}ms`, '--stamp-lag': `${hopping.lag - HOP_STAMP * 1000}ms` } as CSSProperties) : undefined}
      onPointerDownCapture={hopping ? () => setHopping(null) : undefined}
    >
      {(page || pager) && active && shown && jump && current >= 0 && createPortal(
        <div className="stig-jump">
          <button type="button" className="stig-jump-btn primary" onClick={() => glideToY(pts[current]!.y)} aria-label="Till nästa modul"><Icon name={jump} size={18} /><span>Nästa modul</span></button>
        </div>, document.body,
      )}
      <div className="path-scroll" ref={scroller} onScroll={page ? undefined : onScroll}>
        <div className={`path-sides${straight ? ' single' : ''}`} aria-hidden>
          {plain && title && !compact && <span className={`path-side ${tone ?? ''}`}>{title}</span>}
          {!plain && (!only || only === 'vardag') && <span className="path-side vardag">{path.systems.find((s) => s.id === 'vardag')?.titleSv ?? 'Vardagssvenska'}</span>}
          {!plain && (!only || only === 'universitet') && <span className="path-side universitet">{path.systems.find((s) => s.id === 'universitet')?.titleSv ?? 'Universitetsord'}</span>}
        </div>
        {above}
        <div className="path-canvas" ref={canvasRef} style={{ height }}>
          {/* 1.17.1: the road is drawn only around the drawn steps, so no layer is tens of thousands of pixels tall
              (iOS Safari can leave such a layer blank). */}
          <svg className="path-road" viewBox={`0 ${roadTop} 100 ${roadH}`} preserveAspectRatio="none" width="100%" height={roadH} style={{ top: roadTop, height: roadH, bottom: 'auto' }} aria-hidden>
            {whole && <path d={whole} className="road" vectorEffect="non-scaling-stroke" />}
            {walked && <path d={walked} className="walked" vectorEffect="non-scaling-stroke" />}
            {ahead && <path d={ahead} className="ahead" vectorEffect="non-scaling-stroke" />}
            {hopRoad && <path d={hopRoad} className="walked hop-fill" pathLength={1} vectorEffect="non-scaling-stroke" />}
          </svg>
          <ol className="path-steps">
            {steps.map((s, i) => {
              if (i < lo || i > hi) return null;
              if (s.test) {
                const tp = pts[i]!;
                const tLeft = straight ? i % 2 === 1 : tp.x > 50;
                return (
                  <li key={s.moduleId} className={`path-step path-test ${s.test.state} ${s.systemId ?? 'other'}`} style={{ top: tp.y, left: `${tp.x}%` }}>
                    <button className="path-node test-node" aria-label={`Kapitelprov: ${s.test.titleSv}, ${TEST_STATE_SV[s.test.state]}${s.test.grade ? `, betyg ${s.test.grade}` : ''}`} onClick={() => navigate({ name: 'subjectTest', id: s.test!.chapterId })}>
                      {s.test.state === 'passed' && s.test.grade ? <span className="test-grade">{s.test.grade}</span> : <Icon name={s.test.state === 'locked' ? 'lock' : s.test.state === 'failed' ? 'review' : 'star'} size={compact ? 16 : 20} />}
                    </button>
                    {!compact && <span className={`path-label ${tLeft ? 'left' : 'right'}`} aria-hidden>
                      {s.test.state === 'failed' && <span className="path-rec">Gör om provet</span>}
                      <strong>Kapitelprov</strong>
                      <span className="path-sub"><span className="path-sub-text">{s.test.titleSv}</span></span>
                    </span>}
                  </li>
                );
              }
              const m = repo.getModule(s.moduleId);
              if (!m) return null;
              const place = path.placeOf(s.moduleId);
              const p = pts[i]!;
              const isCur = s.state === 'current';
              const isBig = big(s);
              // One system: the labels take turns between the sides of the straight path.
              const labelLeft = straight ? i % 2 === 1 : p.x > 50;
              // 1.18 (U1): the word count is on the circle, so the line under the title keeps only the day or "Klar".
              const meta2 = s.state === 'done' ? 'Klar' : isBig ? `${newWordsOf(s.moduleId)} nya ord` : s.inDays === undefined ? '' : inDaysSv(s.inDays);
              const mixed = path.isMixed(s.moduleId);
              const when = (s.inDays ?? 1) <= 1 ? 'i morgon' : `om ${s.inDays} dagar`;
              const stateSv = s.state === 'done' ? 'klar' : isCur ? 'rekommenderad i dag' : s.inDays === undefined ? (s.next ? 'nästa på stigen' : 'kommande') : s.next ? `nästa på stigen, ${when}` : when;
              return (
                <li key={s.moduleId} className={`path-step ${s.state}${s.next ? ' next' : ''} ${s.systemId ?? 'other'}${hopping && i === hopFrom ? ' hop-from' : ''}${hopping && i === current ? ' hop-to' : ''}`} style={{ top: p.y, left: `${p.x}%` }}>
                  {isBig && !compact && (
                    <span className={`path-urara ${!straight && labelLeft ? 'left' : 'right'}`} aria-hidden>
                      <span className="hop-body"><Avatar key={hopping ? 'hop' : 'rest'} name={hopping ? 'urara-jubel' : urara?.name ?? 'urara'} size={58} play={hopping ? true : urara?.play ?? false} always label={urara?.label ?? 'Urara'} /></span>
                    </span>
                  )}
                  <button
                    className={`path-node${mixed ? ` mixed ${mixedClasses(path, s.moduleId)}` : ''}`}
                    aria-label={`${m.titleSv}, ${place?.systemTitle ?? 'modul'}${mixed ? ', blandmodul' : ''}, ${stateSv}`}
                    aria-current={isCur ? 'step' : undefined}
                    onClick={(e) => {
                      const r = e.currentTarget.getBoundingClientRect();
                      setMenu({ moduleId: s.moduleId, state: s.state, inDays: s.state === 'upcoming' ? s.inDays : undefined, anchor: { x: r.left + r.width / 2, y: r.top + r.height / 2, r: r.height / 2 } });
                    }}
                  >
                    <Art id={m.id} size={compact ? (isBig ? 40 : 30) : isBig ? 54 : 40} />
                    {s.state === 'done' && <span className="path-check" aria-hidden><Icon name="check" size={14} /></span>}
                    {/* 1.18 (del 1, U1): the number of words as a small badge on the circle. */}
                    {s.state !== 'done' && !compact && !isBig && newWordsOf(s.moduleId) > 0 && <span className="path-words" aria-hidden>{newWordsOf(s.moduleId)} ord</span>}
                  </button>
                  {(!compact || isBig) && <span className={`path-label ${isBig ? 'below' : labelLeft ? 'left' : 'right'}`} aria-hidden>
                    {isCur && <span className="path-rec">Rekommenderad i dag</span>}
                    {s.next && <span className="path-rec">Nästa på stigen</span>}
                    <strong>{!compact && <span className="path-dot" title={place?.trackTitle} />}{m.titleSv}</strong>
                    {!compact && meta2 && <span className="path-sub"><span className="path-sub-text">{meta2}</span></span>}
                  </span>}
                </li>
              );
            })}
          </ol>
        </div>
        {below}
      </div>
      {menu && <ModuleMenu target={menu} path={path} newWords={newWordsOf(menu.moduleId)} tone={tone} onClose={() => setMenu(null)} />}
    </section>
  );
}
