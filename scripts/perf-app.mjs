/**
 * Whole-app timing (1.2): how long the systems the learner waits for take.
 *
 *   npm run build && npm run perf:app [-- --throttle 4] [--json out.json]
 *
 * Chromium, iPhone 13 emulation, CPU throttled (default 4×, roughly an older iPhone) and a fast-4G-like
 * network for the cold start. Every step is measured inside the page from the tap until a condition is
 * true and one frame has been painted (not just until the first DOM change). Long tasks are attributed
 * to the step they happened in. Writes docs/perf-app.md unless --no-write.
 */
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import fs from 'node:fs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }
const { chromium, devices } = playwright;

const arg = (name, dflt) => { const i = process.argv.indexOf(`--${name}`); return i > 0 ? process.argv[i + 1] : dflt; };
const THROTTLE = Number(arg('throttle', '4'));
const JSON_OUT = arg('json', null);
const WRITE = !process.argv.includes('--no-write');
const PORT = 4181;
const BASE = `http://localhost:${PORT}/`;
const MODULE = 'm.hemmet-vardag';

const server = spawn(process.execPath, ['node_modules/vite/bin/vite.js', 'preview', '--port', String(PORT), '--strictPort'], { stdio: 'pipe' });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes(String(PORT))) resolve(); });
  server.on('exit', (c) => reject(new Error(`preview exited ${c}`)));
  setTimeout(() => reject(new Error('preview timeout')), 20000);
});

const browser = await chromium.launch();
const context = await browser.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, locale: 'sv-SE', timezoneId: 'Europe/Stockholm' });
await context.addInitScript(() => { try { localStorage.setItem('swechan.intro', 'off'); localStorage.setItem('swechan.tour', 'off'); } catch { /* no storage */ } }); // 1.20: config/intro.ts
const page = await context.newPage();
await page.addInitScript(() => {
  window.__long = [];
  new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__long.push({ at: e.startTime, ms: e.duration }); }).observe({ type: 'longtask', buffered: true });
  const visible = (sel) => [...document.querySelectorAll(sel)].some((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; });
  window.__visible = visible;
  /**
   * Run `act` (a selector to click, a hash to navigate to, or null) and resolve when `cond` (JS source of a
   * predicate) is true, plus one painted frame. Returns { ms, longest, longCount }.
   */
  window.__until = (act, cond, timeout = 15000) => new Promise((resolve) => {
    const test = new Function('visible', `return (${cond})`);
    const t0 = performance.now();
    if (act?.startsWith('#')) location.hash = act.slice(1) ? act : '#/';
    else if (act) {
      const el = [...document.querySelectorAll(act.split('@@')[0])].find((e) => !act.includes('@@') || e.textContent.trim() === act.split('@@')[1]);
      if (!el) return resolve({ ms: -1, error: `no ${act}` });
      el.click();
    }
    const tick = () => {
      let ok = false;
      try { ok = !!test(visible); } catch { ok = false; }
      const now = performance.now();
      if (ok) {
        requestAnimationFrame(() => setTimeout(() => {
          const end = performance.now();
          const long = window.__long.filter((l) => l.at >= t0 && l.at <= end);
          resolve({ ms: Math.round(end - t0), longest: Math.round(Math.max(0, ...long.map((l) => l.ms))), longCount: long.length });
        }, 0));
      } else if (now - t0 > timeout) resolve({ ms: Math.round(now - t0), timeout: true });
      else setTimeout(tick, 4);
    };
    tick();
  });
});
const cdp = await context.newCDPSession(page);
const throttle = (rate) => cdp.send('Emulation.setCPUThrottlingRate', { rate });

const results = [];
async function step(name, act, cond, opts = {}) {
  await page.waitForTimeout(opts.settle ?? 600);
  const r = await page.evaluate(([a, c, t]) => window.__until(a, c, t), [act, cond, opts.timeout ?? 15000]);
  results.push({ name, ...r });
  console.log(`${name.padEnd(48)} ${String(r.ms).padStart(6)} ms${r.longest ? `  (längsta uppgift ${r.longest} ms, ${r.longCount} st)` : ''}${r.timeout ? '  TIMEOUT' : ''}${r.error ? `  ${r.error}` : ''}`);
  return r;
}

const HOME = "visible('main') && !!document.querySelector('.day-parts')";
const DICT = "visible('input[aria-label=\"Sök i ordboken\"]') && (document.querySelectorAll('main .list-item').length > 0 || !!document.querySelector('main .discover-tile'))";
const tab = (label) => `.tabbar a@@${label}`;

/** 1.19: the first screen is the Christmas present in December (config/gift.ts), the welcome screen otherwise. */
async function skipFirstStart(p) {
  const parcel = p.getByRole('button', { name: 'Öppna paketet' });
  const skip = p.getByRole('button', { name: 'Hoppa över' });
  await Promise.race([parcel.waitFor({ timeout: 60000 }), skip.waitFor({ timeout: 60000 })]);
  if (await parcel.isVisible().catch(() => false)) {
    await parcel.click();
    await p.getByRole('button', { name: /Öppna din julklapp/ }).click();
    return;
  }
  await skip.click();
}

try {
  // 1. Cold start: network like fast 4G (cache empty), then CPU throttled.
  await cdp.send('Network.enable');
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 60, downloadThroughput: (9 * 1024 * 1024) / 8, uploadThroughput: (2 * 1024 * 1024) / 8 });
  await throttle(THROTTLE);
  const t0 = Date.now();
  await page.goto(BASE);
  await Promise.race([page.getByRole('button', { name: 'Hoppa över' }).waitFor({ timeout: 60000 }), page.getByRole('button', { name: 'Öppna paketet' }).waitFor({ timeout: 60000 })]);
  results.push({ name: 'Kallstart: första skärmen (tom cache, 4G)', ms: Date.now() - t0 });
  console.log(`Kallstart första skärmen: ${Date.now() - t0} ms`);
  const bytes = await page.evaluate(() => performance.getEntriesByType('resource').reduce((s, e) => s + (e.transferSize || 0), 0));
  results.push({ name: 'Kallstart: överförda byte', ms: Math.round(bytes / 1024), unit: 'kB' });
  await skipFirstStart(page);
  await page.locator('.day-parts').waitFor({ timeout: 60000 });
  results.push({ name: 'Kallstart: hemskärmen klar', ms: Date.now() - t0 });
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });

  // 2. Warm start (service worker / HTTP cache).
  await page.waitForTimeout(3000);
  const t1 = Date.now();
  await page.reload();
  await page.locator('.day-parts').waitFor({ timeout: 60000 });
  results.push({ name: 'Varm start: hemskärmen klar', ms: Date.now() - t1 });
  console.log(`Varm start: ${Date.now() - t1} ms`);

  // 3. Tabs and the dictionary.
  if (!process.argv.includes('--skip-dict')) {
  await step('Hem → Ordbok (första gången)', tab('Ordbok'), DICT);
  await step('Ordbok → Hem', tab('Hem'), HOME);
  await step('Hem → Ordbok (andra gången)', tab('Ordbok'), DICT);
  for (const [i, s] of ['k', 'kö', 'kök'].entries()) {
    await page.waitForTimeout(400);
    const r = await page.evaluate(([text]) => {
      const input = document.querySelector('input[aria-label="Sök i ordboken"]');
      const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
      const p = window.__until(null, `document.querySelector('input[aria-label="Sök i ordboken"]').value === ${JSON.stringify(text)} && document.querySelectorAll('main .list-item').length > 0 && document.querySelectorAll('main .list-item').length < 200`);
      setter.call(input, text); input.dispatchEvent(new Event('input', { bubbles: true }));
      return p;
    }, [s]);
    results.push({ name: `Ordbok: skriv bokstav ${i + 1} ("${s}")`, ...r });
    console.log(`Ordbok skriv "${s}": ${r.ms} ms`);
  }
  await step('Ordbok: öppna ordpost (ordet syns)', 'main .list-item', "visible('main article h1')");
  await step('Ordpost → tillbaka till sökningen', 'main button[aria-label=\"Tillbaka\"]', DICT);
  await step('Ordbok: öppna ordpost igen (hela)', 'main .list-item', "visible('main') && document.body.innerText.includes('Böjning')");
  await step('Ordpost → tillbaka till sökningen', 'main button[aria-label="Tillbaka"]', DICT);
  await step('Ordbok → Kurser', tab('Kurser'), "document.querySelectorAll('main a, main button').length > 5 && location.hash.startsWith('#/explore')");
  await step('Kurser → Repetition', tab('Repetition'), "location.hash === '#/review' && visible('main h1')");
  await step('Repetition → Hem', tab('Hem'), HOME);
  await step('Hem → Statistik', '#/stats', "location.hash === '#/stats' && !!document.querySelector('main h1')");
  await step('Statistik → Inställningar', '#/settings', "location.hash === '#/settings' && visible('main h1')");
  await step('Inställningar → Hem', '#/', HOME);
  }

  // 4. A module and the exercise flow with pictures.
  await step('Öppna modul', `#/module/${encodeURIComponent(MODULE)}`, "!!document.querySelector('button[aria-label$=\": Lär dig orden\"]')");
  await step('Starta Lär dig orden → första ordkortet med bild', 'button[aria-label$=": Lär dig orden"]', "visible('.word-image svg, .word-image img')");
  const imgTimes = [];
  for (let k = 0; k < 40 && imgTimes.length < 8; k++) {
    await page.waitForTimeout(500);
    const label = await page.locator('.frame-foot .btn.block, .frame-foot-inline .btn.block').first().innerText({ timeout: 300 }).catch(() => '');
    if (/^Nästa$/.test(label.trim())) { await page.locator('.frame-foot .btn.block, .frame-foot-inline .btn.block').first().click(); continue; }
    if (/Öva på ordet/.test(label)) {
      // the next word card comes after the exercise; answer it and time the next card's picture
      await page.locator('.frame-foot .btn.block, .frame-foot-inline .btn.block').first().click();
      continue;
    }
    if (await page.locator('.option:not([disabled])').first().isVisible().catch(() => false)) { await page.locator('.option:not([disabled])').first().click(); continue; }
    if (await page.locator('.answer-box .btn.block').first().isVisible().catch(() => false)) {
      const r = await page.evaluate(() => {
        const p = window.__until('.answer-box .btn.block', "!document.querySelector('.answer-box') && (visible('.word-image svg, .word-image img') || visible('.option') || visible('.match-grid') || visible('.gender-list') || visible('input'))");
        return p;
      });
      imgTimes.push(r.ms);
      results.push({ name: 'Fortsätt → nästa fråga/ordkort med bild', ...r });
      continue;
    }
    if (await page.locator('.match-chip.word:not([disabled])').first().isVisible().catch(() => false)) { await page.locator('.match-chip.word:not([disabled])').first().click(); await page.locator('.match-chip.meaning:not([disabled])').first().click(); continue; }
    if (await page.getByRole('button', { name: 'Jag vet inte' }).isVisible().catch(() => false)) { await page.getByRole('button', { name: 'Jag vet inte' }).click(); continue; }
    if (await page.locator('.gender-row .gender-btn:not([disabled])').first().isVisible().catch(() => false)) { await page.locator('.gender-row .gender-btn:not([disabled])').first().click(); continue; }
    if (await page.getByRole('button', { name: 'Fortsätt', exact: true }).isVisible().catch(() => false)) { await page.getByRole('button', { name: 'Fortsätt', exact: true }).click(); continue; }
  }
  console.log(`Fortsätt → nästa: ${imgTimes.join(', ')} ms`);

  // 5. The dictionary sheet from inside a session.
  await step('Passmeny → Öppna ordboken', 'button[aria-label="Meny"]', "visible('.frame-menu')");
  await step('… Öppna ordboken (blad)', '.frame-menu-item@@Öppna ordboken', "visible('[role=dialog] input[aria-label=\"Sök i ordboken\"]')");
  await step('… Stäng ordboksbladet', '[role=dialog] button[aria-label="Stäng"]', "!document.querySelector('[role=dialog] input[aria-label=\"Sök i ordboken\"]')");
  await step('Lämna passet (kryss) → modulsidan', 'button[aria-label="Pausa och gå tillbaka"]', "location.hash.indexOf('/learn') < 0 && !!document.querySelector('button[aria-label$=\": Lär dig orden\"]')", { timeout: 8000 });
} finally {
  const long = await page.evaluate(() => window.__long.map((l) => l.ms)).catch(() => []);
  await browser.close();
  server.kill();
  const summary = { throttle: THROTTLE, date: new Date().toISOString().slice(0, 10), results, longTasks: { count: long.length, longest: Math.round(Math.max(0, ...long)) } };
  if (JSON_OUT) fs.writeFileSync(JSON_OUT, JSON.stringify(summary, null, 2));
  if (WRITE) {
    const rows = results.map((r) => `| ${r.name} | ${r.ms}${r.unit ? ` ${r.unit}` : ''}${r.timeout ? ' (avbrutet)' : ''} | ${r.longest ?? ''} |`).join('\n');
    fs.writeFileSync('docs/perf-app.md', `# Prestanda i hela appen\n\nMätt ${summary.date} med \`npm run build && npm run perf:app\` (scripts/perf-app.mjs): Chromium med iPhone 13-emulering och ${THROTTLE}× strypt processor. Kallstarten mäts med tom cache och ett nät som snabb 4G. Varje steg mäts från tryck till att resultatet syns och en bildruta har ritats. Mätning i emulator, inte på riktig iPhone.\n\n| Steg | Tid (ms) | Längsta blockerande uppgift (ms) |\n|---|---:|---:|\n${rows}\n\nLånga uppgifter (> 50 ms) totalt: ${summary.longTasks.count}, längst ${summary.longTasks.longest} ms.\n`);
  }
}
