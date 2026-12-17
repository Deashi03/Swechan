/**
 * Fler val (1.0, efter japanska appen 0.15): val man sällan gör – Ledtråd, "Jag vet inte", "Jag kan redan det
 * här ordet", "Fel uttal?" – ska inte ligga intill knappen man trycker på hela tiden.
 *
 * 1.5 (produktägarens önskemål 11 december, 1.4.4 punkt 3): fliken vid högerkanten låg över kortet. Nu är det en
 * rund ⋯-knapp nere till vänster, i höjd med huvudknappen, som öppnar ett blad nerifrån med samma val. Knappen
 * öppnar bara bladet, så ett felslag gör ingenting av sig självt. Namnet EdgeDrawer är kvar för anroparnas skull.
 */
import { useState, type ReactNode } from 'react';
import { fx } from '../../feedback/fx';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { FrameMore } from './SessionFrame';

export type DrawerItem = { key: string; title: string; note?: string; icon?: 'check' | 'close' | 'search' | 'hide' | 'flag' | 'speaker'; tone?: 'good' | 'bad' | 'neutral'; onSelect: () => void };

export function EdgeDrawer({ items, label = 'Fler val', children }: { items: DrawerItem[]; label?: string; children?: ReactNode }) {
  const [open, setOpen] = useState(false);
  if (!items.length) return null;
  return (
    <>
      <FrameMore>
        <button type="button" className="more-btn" aria-haspopup="dialog" aria-expanded={open} aria-label={label} onClick={() => { fx.tap(); setOpen(true); }}>
          <Icon name="dots" size={24} />
        </button>
      </FrameMore>
      {open && (
        <BottomSheet title={label} onClose={() => setOpen(false)}>
          <div className="more-list" role="menu">
            {items.map((it, i) => (
              <button key={it.key} type="button" role="menuitem" className="edge-choice" style={{ '--i': i } as React.CSSProperties} onClick={() => { setOpen(false); it.onSelect(); }}>
                <span className={`edge-choice-icon ${it.tone ?? 'neutral'}`}><Icon name={it.icon ?? 'chevron'} size={18} /></span>
                <span><strong>{it.title}</strong>{it.note && <small>{it.note}</small>}</span>
              </button>
            ))}
            {children}
          </div>
        </BottomSheet>
      )}
    </>
  );
}
