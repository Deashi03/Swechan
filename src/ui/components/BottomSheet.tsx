import { useEffect, useRef, type ReactNode } from 'react';
import { createPortal } from 'react-dom';
import { Icon } from './Icon';

/**
 * Modal bottom sheet. Rendered on top of the current screen WITHOUT
 * unmounting it, so an exercise or reading position underneath is preserved.
 * 1.5: drag the top of the sheet down to close it, as on iPhone.
 * 1.20.9: in a portal on <body>, so that no scroll container around it can clip it or put it under the tab bar.
 */
export function BottomSheet({ title, onClose, children, headerExtra }: { title: string; onClose: () => void; children: ReactNode; headerExtra?: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null);
  const drag = useRef<{ y: number; dy: number } | null>(null);
  const onDown = (e: React.PointerEvent) => {
    if ((e.target as HTMLElement).closest('button')) return;
    drag.current = { y: e.clientY, dy: 0 };
    (e.currentTarget as HTMLElement).setPointerCapture?.(e.pointerId);
  };
  const onMove = (e: React.PointerEvent) => {
    const d = drag.current;
    if (!d || !ref.current) return;
    d.dy = Math.max(0, e.clientY - d.y);
    ref.current.style.transition = 'none';
    ref.current.style.transform = `translateY(${d.dy}px)`;
  };
  const onUp = () => {
    const d = drag.current;
    drag.current = null;
    if (!d || !ref.current) return;
    ref.current.style.transition = 'transform 0.2s ease-out';
    if (d.dy > 80) { ref.current.style.transform = 'translateY(100%)'; setTimeout(onClose, 160); }
    else ref.current.style.transform = '';
  };
  useEffect(() => {
    const prevFocus = document.activeElement as HTMLElement | null;
    const scrollY = window.scrollY;
    ref.current?.focus();
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose(); };
    document.addEventListener('keydown', onKey);
    return () => {
      document.removeEventListener('keydown', onKey);
      prevFocus?.focus?.({ preventScroll: true });
      window.scrollTo(0, scrollY);
    };
  }, [onClose]);
  return createPortal(
    <>
      <div className="sheet-backdrop" onClick={onClose} />
      <div className="sheet" role="dialog" aria-modal="true" aria-label={title} ref={ref} tabIndex={-1}>
        <div className="sheet-drag" onPointerDown={onDown} onPointerMove={onMove} onPointerUp={onUp} onPointerCancel={onUp}>
        <div className="sheet-grip" />
        <div className="sheet-head">
          <strong className="grow">{title}</strong>
          {headerExtra}
          <button className="icon-btn" onClick={onClose} aria-label="Stäng"><Icon name="close" /></button>
        </div>
        </div>
        <div className="sheet-body">{children}</div>
      </div>
    </>,
    document.body,
  );
}
