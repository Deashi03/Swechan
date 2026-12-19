/**
 * Work that must not land on a tap (1.20.4, prestanda i modulerna). `whenIdle` runs `fn` after the screen has
 * been drawn, in a quiet moment of the browser (at the latest after `timeout` ms), and returns a function that
 * cancels it. React runs the effects of a tap in the same task as the tap, so anything an effect does directly
 * delays the picture the learner is waiting for; an effect that only prepares the next step goes through here.
 */
type IdleWindow = { requestIdleCallback?: (cb: () => void, o?: { timeout: number }) => number; cancelIdleCallback?: (id: number) => void };

export function whenIdle(fn: () => void, timeout = 500): () => void {
  const w = (typeof window === 'undefined' ? {} : window) as IdleWindow;
  if (w.requestIdleCallback && w.cancelIdleCallback) {
    const id = w.requestIdleCallback(fn, { timeout });
    return () => w.cancelIdleCallback!(id);
  }
  // Safari before 18 has no idle callback: a timer runs after the frame the tap led to.
  const id = setTimeout(fn, Math.min(timeout, 60));
  return () => clearTimeout(id);
}

/** A promise form of `whenIdle`, for loops that do one piece of work per quiet moment. */
export const idle = (timeout = 500): Promise<void> => new Promise((resolve) => { whenIdle(resolve, timeout); });
