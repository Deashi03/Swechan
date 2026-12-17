import { useEffect, useRef, type ReactNode } from 'react';
import { Icon } from './Icon';

/**
 * 1.17.2 (produktägaren, punkt 4): a menu that slides out from the top left corner, where Urara's face is.
 * Rendered on top of the current screen without unmounting it. Swipe it to the left, tap outside it or press
 * Escape to close it.
 */
export function SideDrawer({ title, onClose, children }: { title: string; onClose: () => void; children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null);
  const drag = useRef<{ x: number; y: number; dx: number; on: boolean } | null>(null);
  const onDown = (e: React.PointerEvent) => { drag.current = { x: e.clientX, y: e.clientY, dx: 0, on: false }; };
  const onMove = (e: React.PointerEvent) => {
    const d = drag.current;
    if (!d || !ref.current) return;
    const dx = Math.min(0, e.clientX - d.x);
    if (!d.on && Math.abs(dx) > 12 && Math.abs(dx) > Math.abs(e.clientY - d.y)) d.on = true;
    if (!d.on) return;
    d.dx = dx;
    ref.current.style.transition = 'none';
    ref.current.style.transform = `translateX(${dx}px)`;
  };
  const onUp = () => {
    const d = drag.current;
    drag.current = null;
    if (!d || !d.on || !ref.current) return;
    ref.current.style.transition = 'transform 0.2s ease-out';
    if (d.dx < -70) { ref.current.style.transform = 'translateX(-105%)'; setTimeout(onClose, 180); }
    else ref.current.style.transform = '';
  };
  useEffect(() => {
    const prevFocus = document.activeElement as HTMLElement | null;
    ref.current?.focus({ preventScroll: true });
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose(); };
    document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('keydown', onKey); prevFocus?.focus?.({ preventScroll: true }); };
  }, [onClose]);
  return (
    <>
      <div className="drawer-backdrop" onClick={onClose} />
      <div className="drawer" role="dialog" aria-modal="true" aria-label={title} ref={ref} tabIndex={-1}
        onPointerDown={onDown} onPointerMove={onMove} onPointerUp={onUp} onPointerCancel={onUp}>
        <div className="drawer-head">
          <strong className="grow">{title}</strong>
          <button className="icon-btn" onClick={onClose} aria-label="Stäng"><Icon name="close" /></button>
        </div>
        <div className="drawer-body">{children}</div>
      </div>
    </>
  );
}
