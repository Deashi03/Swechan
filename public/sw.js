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

/** Tell the open app that a newer version is downloaded; it shows "En ny version av Swechan är nedladdad". */
async function announce() {
  for (const c of await self.clients.matchAll({ type: 'window', includeUncontrolled: true })) c.postMessage({ type: 'swechan-update-ready' });
}

let replacedIndex = false;
self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(STATIC);
    const hit = await cache.match('./index.html');
    const old = hit ? await hit.text() : null;
    const res = await fetch('./index.html', { cache: 'no-store' });
    if (!res.ok) throw new Error('index.html missing');
    const html = await res.clone().text();
    if (old !== null && html !== old) { await precacheStart(html); replacedIndex = true; }
    await cache.addAll(['./manifest.webmanifest', './icon.svg']);
    await cache.put('./', res.clone());
    await cache.put('./index.html', res);
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  // Remove the old per-release caches (swechan-v1 … swechan-v57) once.
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(keys.filter((k) => !KEEP.includes(k)).map((k) => caches.delete(k)))).then(() => self.clients.claim())
      .then(() => (replacedIndex ? announce() : undefined)),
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

/** Fetch index.html past the browser's own cache (GitHub Pages lets it be reused for ten minutes). A new version's
 * start files are downloaded before its index.html replaces the cached one. */
async function refreshIndex() {
  const cache = await caches.open(STATIC);
  const res = await fetch('./index.html', { cache: 'no-store' });
  if (!res.ok) return res;
  const html = await res.clone().text();
  const hit = await cache.match('./index.html');
  const old = hit ? await hit.text() : null;
  if (html !== old) {
    await precacheStart(html);
    await cache.put('./index.html', res.clone());
    if (old !== null) await announce();
  }
  return res;
}

// 1.21.4: an app on the home screen can stay open for days without a navigation, so it asks here when it comes back
// to the foreground (src/lib/updateCheck.ts). `entry` is the script the app runs: if the downloaded index.html starts
// another one, the app is told again, also when the first message was missed or put away. Nothing is pruned here,
// since the open app still needs the files of its own version.
self.addEventListener('message', (event) => {
  const { type, entry } = event.data || {};
  if (type !== 'swechan-check-update' || !entry) return;
  event.waitUntil((async () => {
    await refreshIndex().catch(() => undefined);
    const hit = await (await caches.open(STATIC)).match('./index.html');
    if (hit && !(await hit.text()).includes(entry)) event.source?.postMessage({ type: 'swechan-update-ready' });
  })());
});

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
        const refresh = refreshIndex().then(async (res) => { if (res.ok) await prune(); return res; });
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
