/* Swechan service worker – offline support and fast word pictures.
 *
 * Strategy (kvalitetsplanen A3, 2026-11-19):
 *  - Navigations (1.16): cached index.html at once, refreshed in the background together with the files it
 *    starts with; the first visit and an empty cache use the network.
 *  - Hashed build assets (assets/*): cache first in a cache that survives releases. A file name
 *    contains its content hash, so an unchanged chunk is never downloaded again. After each
 *    successful navigation, entries that are in neither the current nor the previous release's
 *    asset-list.json are removed (written by the build, see vite.config.ts).
 *  - Other same-origin files (animation scenes, photos, icons, manifest): stale-while-revalidate –
 *    served instantly from the cache and refreshed in the background.
 * The worker no longer changes per release, so the cache is never emptied by an update.
 * User data lives in IndexedDB and is never touched by the service worker. */
const ASSETS = 'swechan-assets';
const STATIC = 'swechan-static';
const KEEP = [ASSETS, STATIC];
const scopePath = new URL(self.registration.scope).pathname;
const isAsset = (url) => url.pathname.startsWith(scopePath + 'assets/');

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(STATIC).then((c) => c.addAll(['./', './index.html', './manifest.webmanifest', './icon.svg'])).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (event) => {
  // Remove the old per-release caches (swechan-v1 … swechan-v57) once.
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => !KEEP.includes(k)).map((k) => caches.delete(k)))).then(() => self.clients.claim()),
  );
});

/** The files index.html starts with (script, modulepreload, stylesheet): fetch those not yet cached. */
async function precacheStart(html) {
  const cache = await caches.open(ASSETS);
  const files = [...new Set([...html.matchAll(/(?:src|href)="\.\/(assets\/[^"]+)"/g)].map((m) => m[1]))];
  await Promise.all(files.map(async (f) => {
    const url = new URL(f, self.registration.scope).href;
    if (await cache.match(url)) return;
    const res = await fetch(url);
    if (!res.ok) throw new Error('start file missing: ' + f);
    await cache.put(url, res);
  }));
}

let pruned = false;
async function prune() {
  if (pruned) return;
  pruned = true;
  try {
    const res = await fetch('./asset-list.json', { cache: 'no-store' });
    if (!res.ok) return;
    const current = await res.json();
    const meta = await caches.open(STATIC);
    // 1.5 (buggrapporten 5): keep this release's files and the files of the release before it (the list stored
    // as "current" until now). An app still running the previous code can then load its lazy parts after an
    // update. Until 1.4.3 the list from two releases back was kept instead of the previous one.
    const lastRes = await meta.match('./__asset-list-current');
    const last = lastRes ? await lastRes.json() : [];
    const keep = new Set([...current, ...last].map((f) => scopePath + f));
    const cache = await caches.open(ASSETS);
    for (const req of await cache.keys()) if (!keep.has(new URL(req.url).pathname)) await cache.delete(req);
    if (JSON.stringify(last) !== JSON.stringify(current)) {
      await meta.put('./__asset-list-previous', new Response(JSON.stringify(last)));
      await meta.put('./__asset-list-current', new Response(JSON.stringify(current)));
    }
  } catch {
    pruned = false; // try again on the next navigation
  }
}

self.addEventListener('fetch', (event) => {
  const req = event.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  if (req.mode === 'navigate') {
    // 1.16: the app opens from the cache at once and is refreshed in the background (until 1.15 every start
    // waited for the network). The new version's start files are downloaded before its index.html replaces
    // the cached one, so the next start is just as fast; the open app is told that a new version is ready.
    event.respondWith(
      caches.open(STATIC).then((cache) => cache.match('./index.html').then((hit) => {
        const refresh = fetch(req).then(async (res) => {
          if (!res.ok) return res;
          const html = await res.clone().text();
          const old = hit ? await hit.clone().text() : null;
          if (html !== old) {
            await precacheStart(html);
            await cache.put('./index.html', res.clone());
            if (old !== null) for (const c of await self.clients.matchAll({ type: 'window' })) c.postMessage({ type: 'swechan-update-ready' });
          }
          await prune();
          return res;
        });
        if (hit) { event.waitUntil(refresh.catch(() => undefined)); return hit.clone(); }
        return refresh;
      })),
    );
    return;
  }
  if (url.pathname.endsWith('/asset-list.json')) return; // always from the network
  if (isAsset(url)) {
    event.respondWith(
      caches.open(ASSETS).then((cache) => cache.match(req).then((hit) => hit || fetch(req).then((res) => {
        if (res.ok) cache.put(req, res.clone());
        return res;
      }))),
    );
    return;
  }
  event.respondWith(
    caches.open(STATIC).then((cache) => cache.match(req).then((hit) => {
      const update = fetch(req).then((res) => { if (res.ok) cache.put(req, res.clone()); return res; });
      if (hit) { event.waitUntil(update.catch(() => undefined)); return hit; }
      return update;
    })),
  );
});
