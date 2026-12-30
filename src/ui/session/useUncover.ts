/**
 * 1.21.2: the answer box lies over the foot of the screen. When it would cover what the learner wrote or chose, the
 * middle scrolls just enough to lift that above the box; when nothing is covered, nothing moves. Measured again when
 * the sizes change, since the iPhone keyboard goes down a moment after the answer.
 */
import { useLayoutEffect, type RefObject } from 'react';
import { reduced } from '../../feedback/fx';

const ANSWERS = '.exercise .input, .option.correct, .option.wrong, .gender-row';

export function useUncover(box: RefObject<HTMLElement | null>) {
  useLayoutEffect(() => {
    const el = box.current;
    const frame = el?.closest<HTMLElement>('.frame');
    const body = frame?.querySelector<HTMLElement>('.frame-body');
    if (!el || !frame || !body || typeof ResizeObserver === 'undefined') return;
    const lift = () => {
      const marked = [...body.querySelectorAll(ANSWERS)].map((x) => x.getBoundingClientRect());
      if (!marked.length) return;
      const b = body.getBoundingClientRect();
      // The height, not the position, of the box: it is still gliding in.
      const edge = frame.getBoundingClientRect().bottom - el.offsetHeight;
      body.style.paddingBottom = `${Math.max(0, Math.round(b.bottom - edge)) + 16}px`;
      const top = Math.min(...marked.map((r) => r.top)) - b.top + body.scrollTop;
      const bottom = Math.max(...marked.map((r) => r.bottom)) - b.top + body.scrollTop;
      // If everything does not fit, the first of them stays visible (the box names them all).
      const to = Math.max(0, Math.min(bottom + 12 - (edge - b.top), top - 8));
      if (Math.abs(to - body.scrollTop) > 1) body.scrollTo?.({ top: to, behavior: reduced() ? 'auto' : 'smooth' });
    };
    body.dataset.answered = '';
    lift();
    const ro = new ResizeObserver(lift);
    for (const x of [body, el, ...body.children]) ro.observe(x);
    return () => { ro.disconnect(); delete body.dataset.answered; body.style.paddingBottom = ''; };
  }, [box]);
}
