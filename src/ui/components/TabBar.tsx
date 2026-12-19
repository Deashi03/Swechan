/**
 * The bottom menu. 1.5: Statistik is a tab of its own (U5), a sub-page outside the five marks no tab (U3), and
 * switching tabs slides the pages sideways like the pages of the iPhone home screen (1.4.4 punkt 4, see
 * `slideTo` in app/tabSlide.ts). Tapping the tab you are on goes to its first page, or scrolls to the top.
 */
import { useEffect, useRef, useState } from 'react';
import { href, type Route } from '../app/router';
import { slideTo, TABS, tabIndexOf } from '../app/tabSlide';
import { Icon } from './Icon';

export function TabBar({ current }: { current: Route }) {
  const route = tabIndexOf(current);
  // 1.17.2 (punkt 5): the tab lights up the moment the finger touches it, before the page slides over.
  const [pressed, setPressed] = useState<number | null>(null);
  useEffect(() => setPressed(null), [route]);
  const active = pressed ?? route;
  // 1.18.4: on a touch screen the slide starts when the finger lands (the row cannot be scrolled, so a touch is
  // always a choice); the click that follows is then ignored. Mouse and keyboard switch on the click.
  const downAt = useRef<number | null>(null);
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
              if (i !== route) setPressed(i);
              if (e.pointerType === 'touch' || e.pointerType === 'pen') { downAt.current = i; slideTo(current, i); }
            }}
            onPointerCancel={() => setPressed(null)}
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
