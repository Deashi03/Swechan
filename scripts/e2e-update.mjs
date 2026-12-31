/**
 * 1.21.4: an open app finds a new version when it comes back to the foreground (public/sw.js, src/lib/updateCheck.ts).
 *   npm run build && npm run e2e:update            the same build, with a changed start script as "the new version"
 *   node scripts/e2e-update.mjs <old dist> <dist>  a real older build that is replaced by this one
 */
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }

const [oldDir = 'dist', newDir] = process.argv.slice(2);
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webmanifest': 'application/manifest+json', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2' };
let released = false;
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname); if (p === '/') p = '/index.html';
  const f = path.join(released && newDir ? newDir : oldDir, path.normalize(p));
  if (!fs.existsSync(f) || !fs.statSync(f).isFile()) { res.writeHead(404); res.end(); return; }
  let body = fs.readFileSync(f);
  if (released && !newDir && p === '/index.html') body = String(body).replace(/(src="\.\/assets\/[^"]+\.js)"/, '$1?ny"');
  // the same cache time as GitHub Pages
  res.writeHead(200, { 'content-type': TYPES[path.extname(f)] ?? 'application/octet-stream', 'cache-control': 'max-age=600' }); res.end(body);
});
await new Promise((r) => server.listen(0, r));
const BASE = `http://localhost:${server.address().port}/`;
const browser = await pw.chromium.launch();
const fail = (m) => { console.error(`FEL: ${m}`); process.exitCode = 1; };
try {
  const page = await (await browser.newContext({ ...pw.devices['iPhone 13'] })).newPage();
  const entry = () => page.locator('script[type="module"][src*="assets/"]').first().getAttribute('src');
  const bar = page.getByText('En ny version av Swechan är nedladdad.');
  await page.goto(BASE);
  await page.evaluate(() => navigator.serviceWorker.ready.then(() => undefined));
  await page.getByText('Hoppa över').click();
  await page.getByRole('button', { name: 'Ordbok' }).or(page.getByRole('link', { name: 'Ordbok' })).first().waitFor();
  await page.waitForTimeout(1500); // the welcome screen is marked as seen
  await page.reload(); // from the cache, as every later start
  await page.waitForTimeout(3000);
  const before = await entry();
  if (await bar.isVisible()) fail('rutan syns utan ny version');
  released = true;
  await page.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
  await bar.waitFor({ timeout: 20000 }).catch(() => fail('appen fick inte veta att det finns en ny version'));
  if (await bar.isVisible()) {
    await Promise.all([page.waitForEvent('load'), page.getByRole('button', { name: 'Uppdatera' }).click()]);
    const after = await entry();
    if (after === before) fail(`appen kör fortfarande ${before}`); else console.log(`OK: ${before} → ${after}`);
  }
} finally { await browser.close(); server.close(); }
