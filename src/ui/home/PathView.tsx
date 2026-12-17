/**
 * 1.7 (etapp 4): the path; on the home screen (11c) Vardagssvenska only, see below. Vardagssvenska runs on the left and Universitetsord on the right;
 * since the systems take turns, the path zigzags between the sides. Completed modules lie below (green check),
 * the recommended module is in the middle with Urara beside it, and the coming modules lie above. About twenty
 * steps are drawn at a time. Tapping a coming module opens its sheet (ModuleSheet).
 * 11c: with `only` (the home screen) the path shows one system, straight up the middle: Vardagssvenska. On a
 * university day Urara waits at the next Vardagssvenska module; the blue card above leads to the university paths.
 */
import { useEffect, useLayoutEffect, useMemo, useRef, useState, type CSSProperties } from 'react';
import { HOP, hopScene, reduced } from '../../feedback/fx';
import { getContent } from '../../content/repository';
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
const BUFFER = 700;
/** jsdom and hidden panels have no height: assume a phone's panel. */
const FALLBACK_VIEW = 520;
const SIDE_X = { vardag: 28, universitet: 72 } as const;

/** The module Urara stands at is drawn larger, with its label below. */
const big = (s: PathStep) => s.state === 'current' || !!s.next;

/** The visible part of the scroller, in the canvas's coordinates (the canvas starts at the top of the scroller). */
function readView(el: HTMLElement): { top: number; bottom: number } {
  const canvas = el.querySelector<HTMLElement>('.path-canvas');
  const off = canvas ? canvas.offsetTop : 0;
  const h = el.clientHeight || FALLBACK_VIEW;
  return { top: el.scrollTop - off, bottom: el.scrollTop - off + h };
}

export const inDaysSv = (n: number) => (n <= 1 ? 'I morgon' : `Om ${n} dagar`);

export function PathView({ path, steps, newWordsOf, urara, only, plain, tone, title, above, below, hop, compact, fill }: {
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
  /** 1.17 (del 2): the stig fills the screen (a whole stig on its own page). */
  fill?: boolean;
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
    return { pts: steps.map((s, i) => ({ x: straight || !s.systemId ? 50 : SIDE_X[s.systemId], y: ys[i]! })), height: y + g.bottom };
  }, [steps, n, straight, compact]);
  // Where Urara stands: today's module, or (11c, one system) the next module of the system on the other system's day.
  const current = steps.findIndex((s) => s.state === 'current' || s.next);

  // 1.17 (del 2, punkt 1): the whole stig can be scrolled, from the first module to the last. Only the steps
  // near the visible part are drawn, so a stig with a thousand modules is as light as one with twenty.
  const around = (y: number) => ({ top: y - FALLBACK_VIEW / 2, bottom: y + FALLBACK_VIEW / 2 });
  const [view, setView] = useState<{ top: number; bottom: number }>(() => around(current >= 0 ? pts[current]!.y : 0));
  const frame = useRef(0);
  const onScroll = () => {
    if (frame.current) return;
    frame.current = requestAnimationFrame(() => { frame.current = 0; const el = scroller.current; if (el && el.clientHeight) setView(readView(el)); });
  };
  useEffect(() => () => cancelAnimationFrame(frame.current), []);
  // The recommended module starts in the middle of the panel (no animation: instant scroll).
  const currentId = current >= 0 ? steps[current]!.moduleId : undefined;
  useLayoutEffect(() => {
    const el = scroller.current;
    if (!el || current < 0) return;
    el.scrollTop = Math.max(0, pts[current]!.y - (el.clientHeight || FALLBACK_VIEW) / 2 - 20);
    setView(el.clientHeight ? readView(el) : around(pts[current]!.y));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentId]);


  // 1.16 (etapp 5): the hop scene. Check on the finished module, the road fills up to the next one, Urara
  // crouches, hops in an arc and lands; the next module wakes. Tap anywhere on the stig to skip. Plays once.
  const hopFrom = hop ? steps.findIndex((s) => s.moduleId === hop.from && s.state === 'done') : -1;
  const canHop = hopFrom >= 0 && current > hopFrom;
  const [hopping, setHopping] = useState<{ dx: number; dy: number; lag: number } | null>(null);
  const hopKey = canHop ? `${hop!.from}>${currentId}` : '';
  useEffect(() => {
    if (!hopKey || !hop) return;
    hop.onStart?.();
    if (reduced()) { hop.onLand?.(); return; }
    const el = scroller.current;
    const a = pts[hopFrom]!, b = pts[current]!;
    // Show both modules: the finished one near the bottom of the panel.
    if (el) el.scrollTop = Math.max(0, (a.y + b.y) / 2 - el.clientHeight / 2);
    const width = el?.querySelector('.path-canvas')?.clientWidth ?? 0;
    const lag = hopScene();
    setHopping({ dx: ((a.x - b.x) / 100) * width, dy: a.y - b.y, lag });
    const land = setTimeout(() => hop.onLand?.(), HOP.land * 1000 + lag);
    const end = setTimeout(() => setHopping(null), HOP.end * 1000 + lag + 80);
    return () => { clearTimeout(land); clearTimeout(end); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [hopKey]);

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
  for (let i = 0; i < n; i++) {
    const y = pts[i]!.y;
    if (y >= view.top - BUFFER && y <= view.bottom + BUFFER) { if (i < lo) lo = i; if (i > hi) hi = i; }
  }
  if (hi < 0) { lo = Math.max(0, current - 4); hi = Math.min(n - 1, Math.max(current, 0) + 8); }
  if (hopping) { lo = Math.min(lo, hopFrom); hi = Math.max(hi, current); }
  lo = Math.max(0, lo - 1); hi = Math.min(n - 1, hi + 1);
  const whole = hi > lo ? curve(lo, hi) : '';
  const walkedTo = Math.min(hi, hopping ? hopFrom : current);
  const walked = current > 0 && walkedTo > lo ? curve(lo, walkedTo) : '';
  const hopRoad = hopping ? curve(hopFrom, current) : '';
  const aheadFrom = Math.max(lo, current);
  const ahead = current >= 0 && current < n - 1 && hi > aheadFrom ? curve(aheadFrom, hi) : '';

  return (
    <section
      className={`path-panel${tone ? ` tone-${tone}` : ''}${hopping ? ' hopping' : ''}${compact ? ' compact' : ''}${fill ? ' fill' : ''}`} aria-label={compact && title ? `Stigen ${title}` : 'Stigen'}
      style={hopping ? ({ '--hop-dx': `${hopping.dx}px`, '--hop-dy': `${hopping.dy}px`, '--hop-lag': `${hopping.lag}ms` } as CSSProperties) : undefined}
      onPointerDownCapture={hopping ? () => setHopping(null) : undefined}
    >
      <div className="path-scroll" ref={scroller} onScroll={onScroll}>
        <div className={`path-sides${straight ? ' single' : ''}`} aria-hidden>
          {plain && title && !compact && <span className={`path-side ${tone ?? ''}`}>{title}</span>}
          {!plain && (!only || only === 'vardag') && <span className="path-side vardag">{path.systems.find((s) => s.id === 'vardag')?.titleSv ?? 'Vardagssvenska'}</span>}
          {!plain && (!only || only === 'universitet') && <span className="path-side universitet">{path.systems.find((s) => s.id === 'universitet')?.titleSv ?? 'Universitetsord'}</span>}
        </div>
        {above}
        <div className="path-canvas" style={{ height }}>
          <svg className="path-road" viewBox={`0 0 100 ${height}`} preserveAspectRatio="none" width="100%" height={height} aria-hidden>
            {whole && <path d={whole} className="road" vectorEffect="non-scaling-stroke" />}
            {walked && <path d={walked} className="walked" vectorEffect="non-scaling-stroke" />}
            {ahead && <path d={ahead} className="ahead" vectorEffect="non-scaling-stroke" />}
            {hopRoad && <path d={hopRoad} className="walked hop-fill" pathLength={1} vectorEffect="non-scaling-stroke" />}
          </svg>
          <ol className="path-steps">
            {steps.map((s, i) => {
              if (i < lo || i > hi) return null;
              const m = repo.getModule(s.moduleId);
              if (!m) return null;
              const place = path.placeOf(s.moduleId);
              const p = pts[i]!;
              const isCur = s.state === 'current';
              const isBig = big(s);
              // One system: the labels take turns between the sides of the straight path.
              const labelLeft = straight ? i % 2 === 1 : p.x > 50;
              const meta = s.state === 'done' ? 'Klar' : isCur || s.inDays === undefined ? `${newWordsOf(s.moduleId)} nya ord` : inDaysSv(s.inDays);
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
                  </button>
                  {(!compact || isBig) && <span className={`path-label ${isBig ? 'below' : labelLeft ? 'left' : 'right'}`} aria-hidden>
                    {isCur && <span className="path-rec">Rekommenderad i dag</span>}
                    {s.next && <span className="path-rec">Nästa på stigen</span>}
                    <strong>{m.titleSv}</strong>
                    {!compact && <span><span className="path-dot" />{place?.trackTitle ?? ''}{place?.trackTitle ? ' · ' : ''}{meta}</span>}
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
