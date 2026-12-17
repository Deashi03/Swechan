/**
 * The bottom menu. 1.5: Statistik is a tab of its own (U5), a sub-page outside the five marks no tab (U3), and
 * switching tabs slides the pages sideways like the pages of the iPhone home screen (1.4.4 punkt 4, see
 * `slideTo` in app/tabSlide.ts). Tapping the tab you are on goes to its first page, or scrolls to the top.
 */
import { useEffect, useState } from 'react';
import { href, type Route } from '../app/router';
import { slideTo, TABS, tabIndexOf } from '../app/tabSlide';
import { Icon } from './Icon';

export function TabBar({ current }: { current: Route }) {
  const route = tabIndexOf(current);
  // 1.17.2 (punkt 5): the tab lights up the moment the finger touches it, before the page slides over.
  const [pressed, setPressed] = useState<number | null>(null);
  useEffect(() => setPressed(null), [route]);
  const active = pressed ?? route;
  return (
    <div className="tabbar">
      <nav aria-label="Huvudnavigering">
        {TABS.map((t, i) => (
          <a
            key={t.label}
            href={href(t.route)}
            aria-current={i === active ? 'page' : undefined}
            onPointerDown={(e) => { if (e.button === 0 && i !== route) setPressed(i); }}
            onPointerCancel={() => setPressed(null)}
            onClick={(e) => {
              if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
              e.preventDefault();
              slideTo(current, i);
            }}
          >
            <Icon name={t.icon} />
            {t.label}
          </a>
        ))}
      </nav>
    </div>
  );
}
