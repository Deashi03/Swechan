/**
 * Utdragbar meny vid högerkanten (1.0, efter japanska appen 0.15). Val man sällan gör –
 * Ledtråd, "Jag vet inte", "Jag kan redan det här ordet" – ska inte ligga intill knappen man
 * trycker på hela tiden. En liten flik sticker ut vid kanten; ett tryck drar ut menyn, ett tryck
 * utanför eller på fliken igen skjuter in den.
 */
import { useEffect, useState, type ReactNode } from 'react';
import { fx } from '../../feedback/fx';
import { Icon } from '../components/Icon';

export type DrawerItem = { key: string; title: string; note?: string; icon?: 'check' | 'close' | 'search'; tone?: 'good' | 'bad' | 'neutral'; onSelect: () => void };

export function EdgeDrawer({ items, label = 'Fler val', children }: { items: DrawerItem[]; label?: string; children?: ReactNode }) {
  const [open, setOpen] = useState(false);
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') { e.stopPropagation(); setOpen(false); } };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [open]);
  if (!items.length) return null;
  return (
    <>
      <div className={`edge-scrim${open ? ' open' : ''}`} onClick={() => setOpen(false)} aria-hidden="true" />
      <div className={`edge-drawer${open ? ' open' : ''}`}>
        <button type="button" className="edge-tab" aria-expanded={open} aria-controls="edge-menu" aria-label={open ? 'Stäng menyn' : label} onClick={() => { fx.tap(); setOpen((o) => !o); }}>
          <Icon name="back" size={18} />
        </button>
        <div className="edge-panel" id="edge-menu" role="menu" inert={!open}>
          {items.map((it, i) => (
            <button key={it.key} type="button" role="menuitem" className="edge-choice" style={{ '--i': i } as React.CSSProperties} onClick={() => { setOpen(false); it.onSelect(); }}>
              {it.icon && <span className={`edge-choice-icon ${it.tone ?? 'neutral'}`}><Icon name={it.icon} size={18} /></span>}
              <span><strong>{it.title}</strong>{it.note && <small>{it.note}</small>}</span>
            </button>
          ))}
          {children}
        </div>
      </div>
    </>
  );
}
