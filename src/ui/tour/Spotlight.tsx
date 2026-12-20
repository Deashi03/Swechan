/**
 * 1.20.1: the spotlight and Jonathan's bubble, shared by the tour on the app's screens (TourOverlay.tsx) and the
 * pauses inside the tutorial module (CoachMarks below). The screen darkens except for a hole around the thing that
 * is shown (an SVG path with an even-odd hole, so taps in the hole reach the real element and taps on the dark part
 * reach nothing). The bubble stands above or below the hole and speaks Japanese; the Swedish line is shown only
 * while the introduction is being developed (config/intro.ts).
 */
import { useEffect, useLayoutEffect, useRef, useState, type ReactNode } from 'react';
import { createPortal } from 'react-dom';
import { introEveryStart, introSkipAllowed } from '../../config/intro';
import { endTour } from '../../tour/tourState';
import { navigate } from '../app/router';
import { fx } from '../../feedback/fx';
import type { CoachMark } from '../../tour/tutorial';
import { Avatar } from '../avatar/Avatar';
import type { AvatarName } from '../avatar/moments';
import { Ja } from '../components/Ja';

type Box = { x: number; y: number; w: number; h: number };
const PAD = 8;

function findTarget(selectors: readonly string[] | undefined): HTMLElement | null {
  for (const sel of selectors ?? []) {
    for (const el of Array.from(document.querySelectorAll<HTMLElement>(sel))) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) return el;
    }
  }
  return null;
}

/** The clauses of a Japanese sentence: each ends with its punctuation mark. Furigana markup has none inside. */
export const clauses = (ja: string): string[] => ja.split(/(?<=[。、：！？])/).filter(Boolean);

const sameBox = (a: Box | null, b: Box | null) =>
  a === b || (!!a && !!b && Math.abs(a.x - b.x) < 0.5 && Math.abs(a.y - b.y) < 0.5 && Math.abs(a.w - b.w) < 0.5 && Math.abs(a.h - b.h) < 0.5);

export type SpotlightProps = {
  id: string;
  target?: readonly string[];
  /** false: the target is not looked for yet (the step's screen is not shown). */
  ready?: boolean;
  /**
   * 'next': a button in the bubble (nothing in the spotlight can be tapped); 'tap': a tap on the spotlit element,
   * which does nothing else; 'pass': a tap on it, which also does what it always does.
   */
  advance: 'next' | 'tap' | 'pass';
  ja: string;
  sv: string;
  avatar: AvatarName;
  /** The mark stays unseen until its target is on the screen. */
  wait?: boolean;
  dots?: ReactNode;
  label: string;
  onAdvance: () => void;
};

/** 1.20.3: the Swedish line is behind a small switch while the introduction is developed, so the bubble looks as it will for Urara. */
const SV_KEY = 'swechan.intro.sv';
const svShown = () => { try { return localStorage.getItem(SV_KEY) === 'on'; } catch { return false; } };

export function Spotlight({ id, target: selectors, ready = true, advance, ja, sv, avatar, wait, dots, label, onAdvance }: SpotlightProps) {
  const [box, setBox] = useState<Box | null>(null);
  const [showSv, setShowSv] = useState(svShown);
  const target = useRef<HTMLElement | null>(null);
  const go = useRef(onAdvance);
  go.current = onAdvance;

  // Follow the target: it can scroll, slide in with its tab or appear late (the drawer, the answer box).
  useLayoutEffect(() => {
    if (!selectors) return;
    let raf = 0;
    let scrolled = false;
    let last: Box | null = null;
    const tick = () => {
      const el = ready ? findTarget(selectors) : null;
      target.current = el;
      let next: Box | null = null;
      if (el) {
        const r = el.getBoundingClientRect();
        // 1.20.3: a target taller than most of the screen is left where it is (centring it only moved the page about).
        if (!scrolled && r.height < window.innerHeight * 0.6 && (r.top < 60 || r.bottom > window.innerHeight - 90)) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
        scrolled = true;
        // A target taller than the screen (a whole exercise) is lit only where it shows.
        const top = Math.max(r.top - PAD, 4);
        const bottom = Math.min(r.bottom + PAD, window.innerHeight - 4);
        next = { x: Math.max(r.left - PAD, 2), y: top, w: Math.min(r.width + PAD * 2, window.innerWidth - 4), h: Math.max(bottom - top, 28) };
      }
      if (!sameBox(next, last)) { last = next; setBox(next); }
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [selectors, ready, wait]);

  // A tap on the target moves on. 'tap' keeps the tap from doing anything else.
  useEffect(() => {
    if (advance === 'next' || !selectors) return;
    const onClick = (e: MouseEvent) => {
      const el = target.current;
      if (!el || !(e.target instanceof Node) || !el.contains(e.target)) return;
      if (advance === 'tap') { e.preventDefault(); e.stopPropagation(); fx.tap(); }
      go.current();
    };
    document.addEventListener('click', onClick, true);
    return () => document.removeEventListener('click', onClick, true);
  }, [advance, selectors]);

  // 1.20.6: no keyboard while a bubble is shown. A field that takes the focus (the writing exercises do when they
  // come) brought the keyboard up over the bubble; she taps the field herself when the bubble is gone.
  const unseen = !!wait && !!selectors && !box;
  useEffect(() => {
    if (unseen) return;
    const drop = () => {
      const el = document.activeElement;
      if (el instanceof HTMLElement && el.matches('input, textarea') && !el.closest('.tour')) el.blur();
    };
    drop();
    document.addEventListener('focusin', drop);
    return () => document.removeEventListener('focusin', drop);
  }, [unseen]);

  // The bubble's own height decides where it fits (measured after it is drawn; 200 until then).
  const bubble = useRef<HTMLDivElement>(null);
  const [bubbleH, setBubbleH] = useState(200);
  useLayoutEffect(() => {
    const h = bubble.current?.offsetHeight;
    if (h && Math.abs(h - bubbleH) > 1) setBubbleH(h);
  });

  if (unseen) return null;

  const vw = typeof window === 'undefined' ? 390 : window.innerWidth;
  const vh = typeof window === 'undefined' ? 844 : window.innerHeight;
  // The bubble goes where it fits without covering the target: under it, else over it. When neither fits (a
  // target that fills most of the screen) it lies at the edge farthest from the target's middle, and the light
  // stops where the bubble begins (1.20.3: the bubble never lies over what is lit).
  const gapBelow = box ? vh - (box.y + box.h) - 24 : 0;
  const gapAbove = box ? box.y - 24 : 0;
  const place: 'center' | 'below' | 'above' | 'bottom' | 'top' = !box ? 'center'
    : gapBelow >= bubbleH ? 'below' : gapAbove >= bubbleH ? 'above' : box.y + box.h / 2 < vh / 2 ? 'bottom' : 'top';
  let lit = box;
  if (box && place === 'top') { const y = Math.max(box.y, 16 + bubbleH + 12); lit = { ...box, y, h: box.y + box.h - y }; }
  if (box && place === 'bottom') lit = { ...box, h: Math.min(box.y + box.h, vh - 16 - bubbleH - 12) - box.y };
  if (lit && lit.h < 44) lit = box;
  const hole = lit ? `M${lit.x + 14} ${lit.y}h${lit.w - 28}a14 14 0 0 1 14 14v${lit.h - 28}a14 14 0 0 1 -14 14h${-(lit.w - 28)}a14 14 0 0 1 -14 -14v${-(lit.h - 28)}a14 14 0 0 1 14 -14z` : '';
  const bubbleStyle: React.CSSProperties = place === 'center' ? { top: '50%', transform: 'translateY(-50%)' }
    : place === 'below' ? { top: box!.y + box!.h + 12 }
    : place === 'above' ? { bottom: vh - box!.y + 12 }
    : place === 'bottom' ? { bottom: 16 } : { top: 16 };
  const dev = introEveryStart();
  // 1.20.3: every bubble has the same button, Fortsätt, and nothing skips the introduction. Where the step is a
  // tap on the lit thing, the button taps it for her.
  const onward = () => {
    fx.tap();
    const el = target.current;
    if (advance === 'pass' && el) el.click();
    else onAdvance();
  };

  // 1.20.6: drawn on the body, so that a screen that moves or stacks its own layers (the session frame with the
  // keyboard up) can neither move the bubble nor show through it.
  return createPortal(
    <div className="tour" role="dialog" aria-modal="true" aria-label={label} data-step={id}>
      <svg className="tour-dim" width={vw} height={vh} viewBox={`0 0 ${vw} ${vh}`} aria-hidden>
        <path d={`M0 0H${vw}V${vh}H0Z${hole}`} fillRule="evenodd" />
      </svg>
      {lit && <div className={`tour-ring ${advance === 'next' ? 'still' : ''}`} style={{ left: lit.x, top: lit.y, width: lit.w, height: lit.h }} />}
      {lit && advance === 'next' && <div className="tour-block" style={{ left: lit.x, top: lit.y, width: lit.w, height: lit.h }} />}
      {/* 1.20.3: no bubble until the step's screen is shown, so Fortsätt always acts on the right screen. */}
      {(ready || !selectors) && <div ref={bubble} className={`tour-bubble ${place === 'center' ? 'center' : place === 'below' || place === 'top' ? 'below' : 'above'}`} style={bubbleStyle}>
        <div className="row tour-body">
          <span className="tour-avatar"><Avatar name={avatar} size={52} always label="Jonathan visar dig" /></span>
          <div className="grow stack-sm tour-text">
            {/* 1.20.6: a line breaks between clauses (after 。、：), not in the middle of a word. */}
            <p className="tour-main ja" lang="ja">{clauses(ja).map((c, i) => <Ja key={i} className="tour-clause" text={c} />)}</p>
            {dev && showSv && <p className="tour-dev-sv xsmall muted" lang="sv">{sv}</p>}
          </div>
        </div>
        <div className="row tour-foot">
          <span className="tour-dots">{dots}</span>
          {dev && <button className="tour-sv-btn" aria-pressed={showSv} aria-label="Visa svenska (utvecklare)" onClick={() => { const on = !showSv; setShowSv(on); try { localStorage.setItem(SV_KEY, on ? 'on' : 'off'); } catch { /* private mode */ } }}>SV</button>}
          {/* 1.20.11: temporary, removed by TEMPORARY_SKIP_BUTTON in config/intro.ts. Ends the whole introduction. */}
          {introSkipAllowed() && <button className="btn ghost small" onClick={async () => { await endTour(true); navigate({ name: 'home' }, { replace: true }); }}>Skippa tutorial</button>}
          <button className="btn small" onClick={onward}>Fortsätt</button>
        </div>
      </div>}
    </div>,
    document.body,
  );
}

/**
 * The pauses of one screen of the tutorial module, one at a time. `seen` are the keys already shown; `onSeen` is
 * called when a mark is left.
 */
export function CoachMarks({ marks, seen, onSeen }: { marks: readonly CoachMark[]; seen: readonly string[]; onSeen: (key: string) => void }) {
  const mark = marks.find((m) => !seen.includes(m.key));
  if (!mark) return null;
  return (
    <Spotlight
      key={mark.key}
      id={mark.key}
      label="Så fungerar det"
      target={mark.target}
      advance={mark.advance}
      ja={mark.ja}
      sv={mark.sv}
      avatar={mark.avatar}
      wait={mark.wait}
      onAdvance={() => {
        if (mark.escape) window.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));
        onSeen(mark.key);
      }}
    />
  );
}
