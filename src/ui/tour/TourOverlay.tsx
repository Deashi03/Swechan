/**
 * 1.19 (julklappen, B5 A): the guided tour on the real screens. The screen darkens except for a hole around the
 * thing that is shown (an SVG path with an even-odd hole, so taps in the hole reach the real element and taps on
 * the dark part reach nothing). Jonathan stands in a speech bubble above or below the hole. The steps are data
 * (tour/steps.ts) and the place in the tour is saved (tour/tourState.ts).
 */
import { useEffect, useLayoutEffect, useRef, useState, useSyncExternalStore } from 'react';
import { fx } from '../../feedback/fx';
import { TOUR_STEPS, tourText, type TourStep } from '../../tour/steps';
import { isChristmasEve } from '../../config/gift';
import { now } from '../../lib/clock';
import { endTour, getTour, nextTourStep, subscribeTour } from '../../tour/tourState';
import { isFocusRoute, navigate, type Route } from '../app/router';
import { Avatar } from '../avatar/Avatar';
import { Ja } from '../components/Ja';

type Box = { x: number; y: number; w: number; h: number };
const PAD = 8;

function findTarget(step: TourStep): HTMLElement | null {
  for (const sel of step.target ?? []) {
    for (const el of Array.from(document.querySelectorAll<HTMLElement>(sel))) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) return el;
    }
  }
  return null;
}

const sameBox = (a: Box | null, b: Box | null) =>
  a === b || (!!a && !!b && Math.abs(a.x - b.x) < 0.5 && Math.abs(a.y - b.y) < 0.5 && Math.abs(a.w - b.w) < 0.5 && Math.abs(a.h - b.h) < 0.5);

export function TourOverlay({ route }: { route: Route }) {
  const tour = useSyncExternalStore(subscribeTour, getTour);
  if (!tour.active || isFocusRoute(route)) return null;
  const step = TOUR_STEPS[tour.step];
  if (!step) return null;
  return <TourStepView key={step.id} step={step} index={tour.step} route={route} again={!!tour.again} />;
}

function TourStepView({ step, index, route, again }: { step: TourStep; index: number; route: Route; again: boolean }) {
  const text = tourText(step, { again, christmas: isChristmasEve(now()) });
  const [box, setBox] = useState<Box | null>(null);
  const [lost, setLost] = useState(false);
  const target = useRef<HTMLElement | null>(null);
  const onRoute = route.name === step.route.name;

  // The tap before (a tab, a menu) usually brings us to the step's screen. If it did not, go there.
  useEffect(() => {
    if (onRoute) return;
    const t = setTimeout(() => navigate(step.route), 700);
    return () => clearTimeout(t);
  }, [onRoute, step.route]);

  // Follow the target: it can scroll, slide in with its tab or appear late (the drawer, the dictionary).
  useLayoutEffect(() => {
    if (!step.target) return;
    let raf = 0;
    let scrolled = false;
    let last: Box | null = null;
    const started = performance.now();
    const tick = () => {
      const el = onRoute ? findTarget(step) : null;
      target.current = el;
      let next: Box | null = null;
      if (el) {
        const r = el.getBoundingClientRect();
        if (!scrolled && (r.top < 60 || r.bottom > window.innerHeight - 90)) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
        scrolled = true;
        next = { x: r.left - PAD, y: r.top - PAD, w: r.width + PAD * 2, h: r.height + PAD * 2 };
      }
      if (!sameBox(next, last)) { last = next; setBox(next); }
      if (!el && performance.now() - started > 2500) setLost(true);
      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [step, onRoute]);

  // A tap on the target moves the tour on. 'tap' keeps the tap from doing anything else.
  useEffect(() => {
    if (step.advance === 'next' || !step.target) return;
    const onClick = (e: MouseEvent) => {
      const el = target.current;
      if (!el || !(e.target instanceof Node) || !el.contains(e.target)) return;
      if (step.advance === 'tap') { e.preventDefault(); e.stopPropagation(); fx.tap(); }
      void nextTourStep();
    };
    document.addEventListener('click', onClick, true);
    return () => document.removeEventListener('click', onClick, true);
  }, [step]);

  const next = () => {
    fx.tap();
    // The menu rows are shown in the drawer: close it before the tab bar is shown.
    if (step.id === 'menu-rows') document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));
    void nextTourStep();
  };
  const showNext = step.advance === 'next' || lost || (!!step.target && !box && !onRoute);

  const vw = typeof window === 'undefined' ? 390 : window.innerWidth;
  const vh = typeof window === 'undefined' ? 844 : window.innerHeight;
  const hole = box ? `M${box.x + 14} ${box.y}h${box.w - 28}a14 14 0 0 1 14 14v${box.h - 28}a14 14 0 0 1 -14 14h${-(box.w - 28)}a14 14 0 0 1 -14 -14v${-(box.h - 28)}a14 14 0 0 1 14 -14z` : '';
  const below = box ? box.y + box.h / 2 < vh / 2 : false;
  const bubbleStyle: React.CSSProperties = !box ? { top: '50%', transform: 'translateY(-50%)' }
    : below ? { top: Math.min(box.y + box.h + 12, vh - 240) } : { bottom: Math.min(vh - box.y + 12, vh - 240) };

  return (
    <div className="tour" role="dialog" aria-modal="true" aria-label="Rundtur i Swechan" data-step={step.id}>
      <svg className="tour-dim" width={vw} height={vh} viewBox={`0 0 ${vw} ${vh}`} aria-hidden>
        <path d={`M0 0H${vw}V${vh}H0Z${hole}`} fillRule="evenodd" />
      </svg>
      {box && <div className={`tour-ring ${step.advance === 'next' ? 'still' : ''}`} style={{ left: box.x, top: box.y, width: box.w, height: box.h }} />}
      {box && step.advance === 'next' && <div className="tour-block" style={{ left: box.x, top: box.y, width: box.w, height: box.h }} />}
      <div className={`tour-bubble ${box ? (below ? 'below' : 'above') : 'center'}`} style={bubbleStyle}>
        <div className="row" style={{ gap: 10, alignItems: 'flex-end' }}>
          <span className="tour-avatar"><Avatar name={step.avatar} size={76} always label="Jonathan visar dig runt" /></span>
          <div className="grow stack-sm tour-text">
            <p className="tour-sv" lang="sv">{text.sv}</p>
            <Ja as="p" className="tour-ja small muted" text={text.ja} />
          </div>
        </div>
        <div className="row tour-foot">
          <span className="tour-dots" aria-label={`Steg ${index + 1} av ${TOUR_STEPS.length}`}>
            {TOUR_STEPS.map((s, i) => <span key={s.id} className={i === index ? 'on' : i < index ? 'done' : ''} />)}
          </span>
          <button className="btn ghost small" onClick={() => void endTour(true)}>Hoppa över</button>
          {showNext && <button className="btn small" onClick={next}>{step.nextLabel ?? 'Nästa'}</button>}
        </div>
      </div>
    </div>
  );
}
