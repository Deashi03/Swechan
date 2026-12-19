/**
 * 1.19: the app's own confirmation sheet, in place of the browser's confirm(). `askConfirm` resolves true when
 * the learner presses the confirming button and false on "Avbryt", the backdrop or Escape.
 */
import { useEffect, useRef, useState } from 'react';

type Ask = { message: string; confirmLabel: string; danger: boolean; done: (ok: boolean) => void };
let show: ((a: Ask) => void) | null = null;

export function askConfirm(message: string, opts: { confirmLabel?: string; danger?: boolean } = {}): Promise<boolean> {
  return new Promise((resolve) => {
    // Without a mounted host (isolated tests) the question is answered with the browser's own dialog.
    if (!show) { resolve(typeof confirm === 'function' ? confirm(message) : false); return; }
    show({ message, confirmLabel: opts.confirmLabel ?? 'OK', danger: opts.danger ?? false, done: resolve });
  });
}

export function ConfirmHost() {
  const [ask, setAsk] = useState<Ask | null>(null);
  const ok = useRef<HTMLButtonElement>(null);
  useEffect(() => { show = setAsk; return () => { show = null; }; }, []);
  useEffect(() => {
    if (!ask) return;
    const prev = document.activeElement as HTMLElement | null;
    ok.current?.focus();
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') { ask.done(false); setAsk(null); } };
    document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('keydown', onKey); prev?.focus?.({ preventScroll: true }); };
  }, [ask]);
  if (!ask) return null;
  const answer = (v: boolean) => { ask.done(v); setAsk(null); };
  return (
    <>
      <div className="sheet-backdrop confirm-backdrop" onClick={() => answer(false)} />
      <div className="sheet confirm-sheet" role="alertdialog" aria-modal="true" aria-describedby="confirm-text">
        <div className="sheet-body stack-sm">
          <p id="confirm-text" style={{ margin: 0 }}>{ask.message}</p>
          <button ref={ok} className={`btn block${ask.danger ? ' danger' : ''}`} onClick={() => answer(true)}>{ask.confirmLabel}</button>
          <button className="btn ghost block" onClick={() => answer(false)}>Avbryt</button>
        </div>
      </div>
    </>
  );
}
