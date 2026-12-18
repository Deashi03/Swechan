/**
 * 1.18 (del 4, A7): from the circle to the word card. Starting a module from the stig, the module's picture in
 * the circle grows into the first word picture of the pass (a shared-element view transition). Without view
 * transitions, or with fewer animations, the page changes as before.
 */
import { flushSync } from 'react-dom';
import { reduced } from '../../feedback/fx';

type VT = { finished: Promise<void>; ready: Promise<void>; updateCallbackDone?: Promise<void> };
type DocVT = Document & { startViewTransition?: (cb: () => void | Promise<void>) => VT };

/** Waits until the new page shows its first word picture, at most `maxMs`. */
function pictureShown(maxMs = 350): Promise<void> {
  const start = performance.now();
  return new Promise((resolve) => {
    const check = () => {
      if (document.querySelector('.intro-picture') || performance.now() - start > maxMs) resolve();
      else setTimeout(check, 16);
    };
    setTimeout(check, 0);
  });
}

export function morphFromCircle(from: HTMLElement | null, go: () => void): void {
  const doc = document as DocVT;
  if (!from || !doc.startViewTransition || reduced()) { go(); return; }
  const html = document.documentElement;
  from.style.setProperty('view-transition-name', 'module-art');
  html.dataset.artMorph = '';
  const done = () => { delete html.dataset.artMorph; from.style.removeProperty('view-transition-name'); };
  try {
    const vt = doc.startViewTransition(async () => { from.style.removeProperty('view-transition-name'); flushSync(go); await pictureShown(); });
    vt.ready.catch(() => {});
    vt.updateCallbackDone?.catch(() => {});
    vt.finished.catch(() => {}).finally(done);
  } catch {
    done();
    go();
  }
}
