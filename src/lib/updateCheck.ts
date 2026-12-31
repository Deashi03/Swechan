/**
 * 1.21.4: look for a new version while the app is open. Until 1.21.3 only a cold start fetched a new index.html;
 * coming back to the app just looked for a new service worker, which does not change per release, so an app on the
 * home screen could run an old version for days. The service worker (public/sw.js) does the work and answers with
 * `swechan-update-ready`, which App.tsx shows as "En ny version av Swechan är nedladdad".
 */
export const CHECK_GAP_MS = 60_000;
export const CHECK_EVERY_MS = 30 * 60_000;

/** The start script this page runs, as written in index.html. */
export const runningEntry = (doc: Document = document): string | null =>
  doc.querySelector('script[type="module"][src*="assets/"]')?.getAttribute('src') ?? null;

export function watchForUpdates(reg: Pick<ServiceWorkerRegistration, 'update' | 'active'>, now: () => number = Date.now): () => void {
  let last = -Infinity;
  const check = () => {
    if (document.visibilityState !== 'visible' || now() - last < CHECK_GAP_MS) return;
    last = now();
    reg.update().catch(() => {});
    const entry = runningEntry();
    if (entry) reg.active?.postMessage({ type: 'swechan-check-update', entry });
  };
  document.addEventListener('visibilitychange', check);
  // soon after the start (the message of the start itself may come before the app listens), then every half hour
  const first = window.setTimeout(check, 10_000);
  const timer = window.setInterval(check, CHECK_EVERY_MS);
  return () => { document.removeEventListener('visibilitychange', check); clearTimeout(first); clearInterval(timer); };
}
