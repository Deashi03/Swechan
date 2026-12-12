/**
 * 1.5 (U3): the common top row of sub-pages – a back arrow on the left, the title in the middle, room for one
 * action on the right – at the same height as the exercise frame's top row. Replaces "‹ Hem" and "‹ Tillbaka".
 */
import type { ReactNode } from 'react';
import { Icon } from './Icon';

export function PageHeader({ title, onBack, backLabel = 'Tillbaka', right }: { title: ReactNode; onBack: () => void; backLabel?: string; right?: ReactNode }) {
  return (
    <header className="page-top">
      <button type="button" className="icon-btn" onClick={onBack} aria-label={backLabel}><Icon name="back" /></button>
      <div className="page-top-title">{title}</div>
      {right ?? <span className="icon-btn-space" aria-hidden />}
    </header>
  );
}
