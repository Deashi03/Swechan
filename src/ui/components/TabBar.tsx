/**
 * The bottom menu: Hem, Kurser, Repetition and Ordbok. A sub-page keeps its tab marked (Statistik and
 * Inställningar belong to Hem), and switching tabs slides the pages sideways like the pages of the iPhone home
 * screen (`slideTo` in app/tabSlide.ts). Tapping the tab you are on goes to its first page, or scrolls to the top.
 */
import { useEffect, useRef, useState } from 'react';
import { href, type Route } from '../app/router';
import { slideTo, TABS, tabIndexOf } from '../app/tabSlide';
import { Icon } from './Icon';

/** 1.18.9: how far (px) a finger may move and still be a tap. */
const TAP_SLOP = 12;

export function TabBar({ current }: { current: Route }) {
  const route = tabIndexOf(current);
  // 1.17.2 (punkt 5): the tab lights up the moment the finger touches it, before the page slides over.
  const [pressed, setPressed] = useState<number | null>(null);
  useEffect(() => setPressed(null), [route]);
  const active = pressed ?? route;
  // 1.18.4: on a touch screen the slide starts at once, without waiting for the click; the click that follows is
  // then ignored. Mouse and keyboard switch on the click.
  // 1.18.9 (produktägaren: man hamnade ibland på Repetition när man svepte mellan ämnena): a touch switches when
  // the finger lifts without having moved, never when it lands, so a swipe that starts over the tab bar is not a tap.
  const downAt = useRef<number | null>(null);
  const touch = useRef<{ i: number; x: number; y: number } | null>(null);
  return (
    <div className="tabbar">
      <nav aria-label="Huvudnavigering">
        {TABS.map((t, i) => (
          <a
            key={t.label}
            href={href(t.route)}
            aria-current={i === active ? 'page' : undefined}
            onPointerDown={(e) => {
              if (e.button !== 0) return;
              if (e.pointerType === 'touch' || e.pointerType === 'pen') { touch.current = { i, x: e.clientX, y: e.clientY }; downAt.current = i; }
              if (i !== route) setPressed(i);
            }}
            onPointerMove={(e) => {
              const d = touch.current;
              if (d && Math.hypot(e.clientX - d.x, e.clientY - d.y) > TAP_SLOP) { touch.current = null; setPressed(null); }
            }}
            onPointerUp={() => {
              const d = touch.current;
              touch.current = null;
              if (d && d.i === i) slideTo(current, i);
            }}
            onPointerCancel={() => { touch.current = null; setPressed(null); }}
            onClick={(e) => {
              if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
              e.preventDefault();
              if (downAt.current === i) { downAt.current = null; return; }
              downAt.current = null;
              slideTo(current, i);
            }}
          >
            <span className="tab-ic" aria-hidden><Icon name={t.icon} /></span>
            {t.label}
          </a>
        ))}
      </nav>
    </div>
  );
}
