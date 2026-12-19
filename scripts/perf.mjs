/**
 * Responsiveness measurement for the exercise flow (1.0).
 *
 *   npm run build && npm run perf
 *
 * Chromium with iPhone 13 emulation and 6× CPU throttling (roughly an older phone). Answers ~40 steps of
 * "Lär dig orden" and measures, inside the page, the time from a tap until the next frame after the DOM
 * changed: answer → feedback, "Fortsätt" → next question and "Nästa" on word cards. Long tasks (> 50 ms)
 * are counted. Writes docs/perf.md. Uses the globally installed `playwright` package.
 */
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import fs from 'node:fs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }
const { chromium, devices } = playwright;

const PORT = 4180;
const BASE = `http://localhost:${PORT}/`;
const THROTTLE = 6;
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
  new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__long.push(e.duration); }).observe({ type: 'longtask', buffered: true });
  /** Click the first element matching `sel` and resolve with ms until the frame after the first DOM change. */
  window.__tap = (sel) => new Promise((resolve) => {
    const el = document.querySelector(sel);
    if (!el) return resolve(-1);
    const t0 = performance.now();
    const mo = new MutationObserver(() => {
      mo.disconnect();
      requestAnimationFrame(() => setTimeout(() => resolve(performance.now() - t0), 0));
    });
    mo.observe(document.body, { subtree: true, childList: true, attributes: true, characterData: true });
    el.click();
    setTimeout(() => { mo.disconnect(); resolve(performance.now() - t0); }, 3000);
  });
});
const cdp = await context.newCDPSession(page);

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

const times = { answer: [], continue: [], next: [] };
try {
  await page.goto(BASE);
  await skipFirstStart(page);
  await page.getByText('DAGENS PASS', { exact: true }).waitFor();
  await page.evaluate((m) => { location.hash = `#/module/${encodeURIComponent(m)}`; }, MODULE);
  await page.getByRole('button', { name: /Starta: Lär dig orden/ }).click();
  await page.getByRole('button', { name: 'Nästa', exact: true }).first().waitFor();
  await page.waitForTimeout(1500);
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: THROTTLE });
  await page.evaluate(() => { window.__long = []; });
  const vis = (sel) => page.locator(sel).first().isVisible().catch(() => false);
  for (let step = 0; step < 200 && times.answer.length < 30; step++) {
    await page.waitForTimeout(400);
    if (await vis('.answer-box .btn.block')) { times.continue.push(await page.evaluate(() => window.__tap('.answer-box .btn.block'))); continue; }
    if (await vis('.frame-foot .btn.block, .frame-foot-inline .btn.block')) {
      const label = await page.locator('.frame-foot .btn.block, .frame-foot-inline .btn.block').first().innerText();
      if (/Nästa|Öva på ordet/.test(label)) { times.next.push(await page.evaluate(() => window.__tap('.frame-foot .btn.block, .frame-foot-inline .btn.block'))); continue; }
    }
    if (await vis('.option:not([disabled])')) { times.answer.push(await page.evaluate(() => window.__tap('.option:not([disabled])'))); continue; }
    if (await vis('.match-chip.word:not([disabled])')) {
      // Try the meanings in turn until the pair is accepted (a wrong pair only shakes).
      const meanings = page.locator('.match-chip.meaning:not([disabled])');
      const n = await meanings.count();
      const before = await page.locator('.match-chip.word[disabled]').count();
      for (let k = 0; k < n; k++) {
        await page.locator('.match-chip.word:not([disabled])').first().click();
        await meanings.nth(k).click();
        await page.waitForTimeout(150);
        if ((await page.locator('.match-chip.word[disabled]').count()) > before) break;
      }
      continue;
    }
    if (await vis('input[aria-label="Ditt svar"]')) {
      await page.getByLabel('Ditt svar').fill('xyz');
      times.answer.push(await page.evaluate(() => { const f = document.querySelector('input[aria-label="Ditt svar"]').form; const b = document.querySelector(`button[form="${f?.id}"]`) ? `button[form="${f.id}"]` : 'button[type=submit]'; return window.__tap(b); }));
      continue;
    }
    const nb = page.getByRole('button', { name: /^(Nästa|Öva på ordet|Fortsätt)$/ }).first();
    if (await nb.isVisible().catch(() => false)) await nb.click();
  }
  const long = await page.evaluate(() => window.__long);
  const stat = (a) => {
    const s = a.filter((x) => x >= 0).sort((x, y) => x - y);
    if (!s.length) return { n: 0, median: 0, p95: 0, max: 0 };
    const q = (p) => Math.round(s[Math.min(s.length - 1, Math.floor(p * s.length))]);
    return { n: s.length, median: q(0.5), p95: q(0.95), max: Math.round(s[s.length - 1]) };
  };
  const rows = Object.entries({ 'Svar → återkoppling': times.answer, 'Fortsätt → nästa fråga': times.continue, 'Nästa på ordkortet': times.next }).map(([k, v]) => ({ k, ...stat(v) }));
  const date = new Date().toISOString().slice(0, 10);
  const md = `# Prestanda i övningsflödet

Mätt ${date} med \`npm run build && npm run perf\` (scripts/perf.mjs): Chromium med iPhone 13-emulering och
${THROTTLE}× strypt processor, ungefär en äldre telefon. Tiden räknas i sidan från tryck till bildrutan efter
att gränssnittet ändrats. Det är en mätning i emulator, inte på en riktig iPhone.

| Steg | Antal | Median (ms) | 95:e percentil (ms) | Längst (ms) |
|---|---:|---:|---:|---:|
${rows.map((r) => `| ${r.k} | ${r.n} | ${r.median} | ${r.p95} | ${r.max} |`).join('\n')}

Långa uppgifter (> 50 ms) under passet: ${long.length} st, längst ${Math.round(Math.max(0, ...long))} ms.

Mål (rapporten från japanska appen): återkoppling och nästa fråga inom 100 ms i median på en äldre telefon.
`;
  fs.mkdirSync('docs', { recursive: true });
  fs.writeFileSync('docs/perf.md', md);
  console.log(md);
} catch (e) {
  console.error(e);
  process.exitCode = 1;
} finally {
  await browser.close();
  server.kill('SIGKILL');
  process.exit(process.exitCode ?? 0);
}
