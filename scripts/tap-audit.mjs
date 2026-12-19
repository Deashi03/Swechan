/**
 * Tryck och svep (1.19.2): svarar varje knapp direkt, också när man trycker snabbt flera gånger?
 *
 *   npm run build && npm run e2e:taps [-- --throttle 4] [--gap 90] [--json out.json]
 *
 * Chromium med iPhone 13-emulering, riktiga pekhändelser (touch) och strypt processor. För varje tryck mäts
 * tiden från att fingret släpps tills sidan har ändrats (första DOM-ändringen) och hur länge webbläsaren var
 * upptagen innan den ritade nästa bild (Event Timing). Ett tryck på en aktiv knapp som inte ändrar någonting
 * räknas som missat. Skriptet går igenom flikarna, en modul (ordkort och övningar) med snabba tryck i följd,
 * bladen och svepet mellan sidorna i Universitet. Avslutar med kod 1 om ett tryck missas eller tar för lång tid.
 *
 * Mätning i emulator, inte på riktig iPhone: den hittar arbete som appen själv lägger på ett tryck, inte
 * egenheter i Safari.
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
const GAP = Number(arg('gap', '90'));
const JSON_OUT = arg('json', null);
/** Ljudets fördröjning i den låtsade telefonen (ms), som med trådlösa hörlurar. */
const AUDIO_LAG = Number(arg('audio-lag', '250'));
/** Gränser (med strypt processor): efter ett svar ska färgen synas och Fortsätt gå att trycka på inom LIMIT_MS,
 *  ett tryck ska ha ändrat sidan inom det dubbla, och inget tryck får missas. */
const LIMIT_MS = Number(arg('limit', '200'));
const PORT = 4183;
const BASE = `http://localhost:${PORT}/`;
const MODULE = arg('module', 'm.hemmet-vardag');

const server = spawn(process.execPath, ['node_modules/vite/bin/vite.js', 'preview', '--port', String(PORT), '--strictPort'], { stdio: 'pipe' });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes(String(PORT))) resolve(); });
  server.on('exit', (c) => reject(new Error(`preview exited ${c}`)));
  setTimeout(() => reject(new Error('preview timeout')), 20000);
});

const browser = await chromium.launch();
const context = await browser.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, locale: 'sv-SE', timezoneId: 'Europe/Stockholm' });
const page = await context.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));

await page.addInitScript((lag) => {
  // A phone with wireless headphones: the sound is heard `lag` s after it is played (fx.ts reads this as --lag).
  try { Object.defineProperty(AudioContext.prototype, 'outputLatency', { get: () => lag }); } catch { /* no audio */ }
  const describe = (el) => {
    if (!(el instanceof Element)) return '?';
    const b = el.closest('button, a, [role="button"], [role="menuitem"], label, input, summary') ?? el;
    const cls = typeof b.className === 'string' && b.className ? `.${b.className.trim().split(/\s+/).slice(0, 2).join('.')}` : '';
    const text = (b.getAttribute('aria-label') ?? b.textContent ?? '').replace(/\s+/g, ' ').trim().slice(0, 28);
    return `${b.tagName.toLowerCase()}${cls}${text ? ` "${text}"` : ''}`;
  };
  const control = (el) => (el instanceof Element ? el.closest('button, a[href], [role="button"], [role="menuitem"], label, summary') : null);
  window.__taps = [];
  window.__phase = '';
  let open = null;
  const mo = new MutationObserver(() => {
    if (open && open.changed === null) open.changed = Math.round(performance.now() - open.t0);
  });
  const start = () => mo.observe(document.documentElement, { subtree: true, childList: true, attributes: true, characterData: true });
  if (document.documentElement) start(); else document.addEventListener('readystatechange', start, { once: true });
  // A control may act when the finger lands (a tab lights up, a chip is selected): a change between landing
  // and lifting counts as an answer at once.
  window.addEventListener('pointerdown', (e) => {
    const c = control(e.target);
    open = { phase: window.__phase, what: describe(e.target), control: !!c, disabled: !!c && (c.disabled === true || c.getAttribute('aria-disabled') === 'true'), t0: performance.now(), at: 0, changed: null, early: false, up: false, hash: location.hash, paint: null };
    window.__taps.push(open);
  }, { capture: true, passive: true });
  // After an answer: when the option has its colour, and when Fortsätt can be tapped where it will stand.
  const watchAnswer = (rec, option) => {
    const before = getComputedStyle(option).borderTopColor;
    const t0 = performance.now();
    const tick = () => {
      const now = performance.now() - t0;
      if (open !== rec) return; // the next tap has come: what follows is its answer
      if (rec.colour == null && option.isConnected && getComputedStyle(option).borderTopColor !== before) rec.colour = Math.round(now);
      const b = document.querySelector('.answer-box .btn.block');
      if (b && rec.ready == null) {
        const r = b.getBoundingClientRect();
        const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
        // "where it will stand": the box is laid out at its final place and only a transform moves it.
        const final = b.closest('.answer-box').getAnimations().length === 0;
        if (hit && b.contains(hit) && r.bottom <= innerHeight + 1) rec.tappable ??= Math.round(now);
        if (final && rec.tappable != null) rec.ready = Math.round(now);
      }
      if (now < 1500 && (rec.ready == null || rec.colour == null)) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };
  window.addEventListener('pointerup', (e) => {
    const opt = e.target instanceof Element ? e.target.closest('.option:not(:disabled)') : null;
    if (opt && open && !open.up) watchAnswer(open, opt);
    if (!open || open.up) return;
    open.up = true;
    open.early = open.changed !== null;
    open.t0 = performance.now();
    open.at = Math.round(e.timeStamp);
    if (open.early) open.changed = 0; else open.changed = null;
  }, { capture: true, passive: true });
  // The route can change without a DOM change in the same task (a hidden pane is shown): count it too.
  window.addEventListener('hashchange', () => { if (open && open.changed === null) open.changed = Math.round(performance.now() - open.t0); });
  // How long the browser was busy from the tap until it painted (Event Timing).
  try {
    new PerformanceObserver((l) => {
      for (const e of l.getEntries()) {
        if (e.name !== 'pointerup' && e.name !== 'click') continue;
        const t = window.__taps.findLast((x) => Math.abs(x.at - Math.round(e.startTime)) <= 2 || (e.name === 'click' && x.at <= e.startTime + 2 && e.startTime - x.at < 30));
        if (t) t.paint = Math.max(t.paint ?? 0, Math.round(e.duration));
      }
    }).observe({ type: 'event', durationThreshold: 16, buffered: true });
  } catch { /* no Event Timing */ }
  // What the browser did in the frames after a tap (script by function, style and layout).
  window.__frames = [];
  try {
    new PerformanceObserver((l) => {
      for (const e of l.getEntries()) window.__frames.push({ at: Math.round(e.startTime), ms: Math.round(e.duration), render: Math.round(e.startTime + e.duration - e.renderStart), layout: Math.round(e.startTime + e.duration - e.styleAndLayoutStart),
        scripts: e.scripts.map((x) => ({ ms: Math.round(x.duration), forced: Math.round(x.forcedStyleAndLayoutDuration), what: `${x.invoker} ${x.sourceFunctionName || ''} ${(x.sourceURL || '').split('/').pop()}` })).filter((x) => x.ms >= 5) });
    }).observe({ type: 'long-animation-frame', buffered: true });
  } catch { /* no LoAF */ }
}, AUDIO_LAG / 1000);

const cdp = await context.newCDPSession(page);
await cdp.send('Emulation.setCPUThrottlingRate', { rate: THROTTLE });
const phase = (name) => page.evaluate((n) => { window.__phase = n; }, name);
const log = (...a) => console.log('•', ...a);
const failures = [];
const check = (ok, msg) => { if (ok) log('ok –', msg); else { failures.push(msg); console.log('✗', msg); } };

/** A real touch tap in the middle of the first visible match. Returns false if there is none. */
async function tap(sel, scroll = false) {
  if (scroll) await page.locator(sel).first().scrollIntoViewIfNeeded({ timeout: 2000 }).catch(() => {});
  const box = await page.locator(sel).evaluateAll((els) => {
    for (const el of els) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0 && !el.disabled && r.top >= 0 && r.bottom <= innerHeight + 1) return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    }
    return null;
  }).catch(() => null);
  if (!box) return false;
  await page.touchscreen.tap(box.x, box.y);
  return true;
}
const hash = () => page.evaluate(() => location.hash);
const wait = (ms) => page.waitForTimeout(ms);

async function skipFirstStart() {
  const parcel = page.getByRole('button', { name: 'Öppna paketet' });
  const skip = page.getByRole('button', { name: 'Hoppa över' });
  await Promise.race([parcel.waitFor({ timeout: 60000 }), skip.waitFor({ timeout: 60000 })]);
  if (await parcel.isVisible().catch(() => false)) {
    await parcel.click();
    await page.getByRole('button', { name: /Öppna din julklapp/ }).click();
    await page.locator('.tour').waitFor();
  }
  await skip.click();
}

/** A swipe with a finger: touch down, a few moves, touch up. */
async function swipe(x0, y0, x1, y1, ms = 120) {
  const steps = 8;
  const pt = (x, y) => [{ x, y, id: 1, radiusX: 4, radiusY: 4, force: 1 }];
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: pt(x0, y0) });
  for (let i = 1; i <= steps; i++) {
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: pt(x0 + ((x1 - x0) * i) / steps, y0 + ((y1 - y0) * i) / steps) });
    await wait(ms / steps);
  }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
}

try {
  await page.goto(BASE);
  await skipFirstStart();
  await page.locator('.day-parts').waitFor({ timeout: 60000 });
  await wait(6000); // the tabs are built ahead while the app is left alone

  // 1. The tabs, one tap each and then quickly back and forth.
  await phase('flikar');
  const tabs = ['Kurser', 'Repetition', 'Ordbok', 'Hem'];
  const want = { Kurser: '#/explore', Repetition: '#/review', Ordbok: '#/dictionary', Hem: '#/' };
  for (const t of tabs) {
    await tap(`.tabbar a:has-text("${t}")`);
    await wait(500);
    const h = await hash();
    check(h === want[t] || (t === 'Hem' && (h === '' || h === '#/')) || h.startsWith(want[t]), `fliken ${t} öppnas med ett tryck (${h || '#/'})`);
  }
  await phase('flikar snabbt');
  for (const t of ['Kurser', 'Ordbok', 'Repetition', 'Kurser', 'Hem', 'Ordbok']) { await tap(`.tabbar a:has-text("${t}")`); await wait(GAP); }
  await wait(700);
  check((await hash()).startsWith('#/dictionary'), 'sex snabba flikbyten slutar på den sista fliken (Ordbok)');
  await tap('.tabbar a:has-text("Hem")');
  await wait(600);

  // 2. A module: word cards and exercises, tapped as fast as the buttons appear.
  await phase('modul');
  await page.evaluate((m) => { location.hash = `#/module/${encodeURIComponent(m)}`; }, MODULE);
  await page.locator('button[aria-label$=": Lär dig orden"]').waitFor({ timeout: 20000 });
  await wait(800);
  await tap('button[aria-label$=": Lär dig orden"]', true);
  await page.locator('.frame').waitFor({ timeout: 20000 });
  await wait(600);
  const sig = () => page.evaluate(() => {
    const f = document.querySelector('.frame');
    if (!f) return 'none';
    const foot = f.querySelector('.frame-foot')?.textContent ?? '';
    const body = f.querySelector('.frame-body');
    return `${body?.querySelector('.intro-part, .exercise')?.textContent?.slice(0, 80) ?? ''}|${foot.slice(0, 40)}|${f.querySelectorAll('.option.wrong, .option.correct, .match-chip.gone').length}`;
  });
  // Dra ord till betydelse: the first word with each meaning in turn (a wrong pair is not an error).
  let turn = 0;
  const matchPair = async () => {
    if (!(await tap('.match-chip.word:not([disabled])'))) return false;
    await wait(GAP);
    const n = await page.locator('.match-chip.meaning:not([disabled])').count();
    return n > 0 && tap(`.match-chip.meaning:not([disabled]) >> nth=${turn++ % n}`);
  };
  let taps = 0, stuck = 0;
  for (let k = 0; k < 140 && stuck < 12; k++) {
    if (await page.locator('.summary, .session-summary').first().isVisible().catch(() => false)) break;
    const before = await sig();
    const did =
      (await tap('.frame-foot .answer-box .btn.block')) ||
      (await tap('.frame-foot > .btn.block')) ||
      (await tap('.frame-body .option:not([disabled])')) ||
      (await matchPair()) ||
      (await tap('.gender-btn:not([disabled])')) ||
      (await tap('.typed-actions .btn.ghost:has-text("Jag vet inte")')) ||
      (await tap('.frame-foot .btn'));
    if (!did) { stuck++; await wait(200); continue; }
    taps++;
    await wait(GAP);
    if ((await sig()) === before) { await wait(300); if ((await sig()) === before) stuck++; else stuck = 0; } else stuck = 0;
  }
  log(`modulen: ${taps} tryck i följd med ${GAP} ms mellan`);

  // 3. The sheets and menus of the session.
  await phase('blad');
  if (await tap('.more-btn')) {
    await wait(500);
    check(await page.locator('.sheet').isVisible().catch(() => false), '⋯ öppnar bladet med ett tryck');
    await tap('.sheet .icon-btn[aria-label="Stäng"]');
    await wait(400);
    check(!(await page.locator('.sheet').isVisible().catch(() => false)), 'Stäng stänger bladet med ett tryck');
  }
  if (await tap('.frame-top .icon-btn[aria-label="Meny"]')) {
    await wait(400);
    check(await page.locator('.frame-menu').isVisible().catch(() => false), 'passets meny öppnas med ett tryck');
    await tap('.frame-menu .btn.block');
    await wait(300);
  }
  await tap('.frame-top .icon-btn');
  await wait(1200);

  // 4. The swipe between the pages of Universitet.
  await phase('svep');
  await page.evaluate(() => { location.hash = '#/explore'; });
  await wait(1200);
  const pager = page.locator('.uni-pager').first();
  if (!(await pager.isVisible().catch(() => false))) {
    // The stig buttons: the third one is Universitet.
    await tap('.system-bar:has-text("Universitet"), .stig-tab:has-text("Universitet"), button:has-text("Universitet")');
    await wait(1500);
  }
  if (await pager.isVisible().catch(() => false)) {
    const b = await pager.boundingBox();
    const pos = () => pager.evaluate((el) => Math.round(el.scrollLeft / el.clientWidth));
    const p0 = await pos();
    const y = Math.min(b.y + b.height / 2, 500);
    await swipe(b.x + b.width * 0.85, y, b.x + b.width * 0.15, y);
    await wait(700);
    const p1 = await pos();
    check(p1 === p0 + 1, `ett svep byter sida i Universitet (${p0} → ${p1})`);
    await swipe(b.x + b.width * 0.85, y, b.x + b.width * 0.15, y);
    await wait(150);
    await swipe(b.x + b.width * 0.15, y, b.x + b.width * 0.85, y);
    await wait(700);
    const p2 = await pos();
    check(p2 === p1, `svep fram och direkt tillbaka hamnar på samma sida (${p1} → ${p2})`);
  } else log('Universitet visades inte: svepet mättes inte');
} finally {
  const taps = await page.evaluate(() => window.__taps).catch(() => []);
  const frames = await page.evaluate(() => window.__frames).catch(() => []);
  await browser.close();
  server.kill();
  const live = taps.filter((t) => t.control && !t.disabled);
  const missed = live.filter((t) => t.changed === null);
  // A tap that opens a whole page (a tab, a stig) may take twice as long as an answer before the page has changed.
  const slow = live.filter((t) => t.changed !== null && t.changed > LIMIT_MS * 2);
  const by = {};
  for (const t of live) (by[t.phase] ??= []).push(t);
  console.log(`\nTryck på aktiva knappar: ${live.length} (processor strypt ${THROTTLE}×)`);
  for (const [p, list] of Object.entries(by)) {
    const ms = list.filter((t) => t.changed !== null).map((t) => t.changed).sort((a, b) => a - b);
    const paint = list.map((t) => t.paint ?? 0).sort((a, b) => a - b);
    const q = (a, f) => (a.length ? a[Math.min(a.length - 1, Math.floor(a.length * f))] : 0);
    console.log(`  ${p.padEnd(16)} ${String(list.length).padStart(3)} tryck · sidan ändrad efter median ${q(ms, 0.5)} ms, sämst ${q(ms, 1)} ms · upptagen till nästa bild: median ${q(paint, 0.5)} ms, sämst ${q(paint, 1)} ms`);
  }
  const answers = taps.filter((t) => t.tappable != null || t.colour != null);
  if (answers.length) {
    const col = answers.map((t) => t.colour ?? 9999).sort((a, b) => a - b), tp = answers.filter((t) => t.tappable != null).map((t) => t.tappable).sort((a, b) => a - b);
    console.log(`\nSvar (${answers.length} st, ljudet ${AUDIO_LAG} ms efter): färgen syns efter median ${col[col.length >> 1]} ms, sämst ${col[col.length - 1]} ms · Fortsätt går att trycka på efter median ${tp[tp.length >> 1] ?? '–'} ms, sämst ${tp[tp.length - 1] ?? '–'} ms`);
    for (const t of answers) {
      if ((t.colour ?? 9999) > LIMIT_MS) failures.push(`svarets färg kom efter ${t.colour ?? '>1500'} ms: ${t.what}`);
      if (t.tappable != null && t.tappable > LIMIT_MS) failures.push(`Fortsätt gick att trycka på först efter ${t.tappable} ms: ${t.what}`);
    }
  }
  const worst = [...live].sort((a, b) => (b.paint ?? 0) - (a.paint ?? 0)).slice(0, 12);
  console.log('\nLängst upptagen efter ett tryck:');
  for (const t of worst) {
    console.log(`  ${String(t.paint ?? 0).padStart(5)} ms  ${t.phase}: ${t.what} ${t.hash}`);
    if (process.argv.includes('--frames')) for (const f of frames.filter((f) => f.at + f.ms > t.at && f.at < t.at + (t.paint ?? 0))) console.log(`          bild ${f.ms} ms (stil och layout ${f.layout} ms)${f.scripts.map((x) => `\n            ${x.ms} ms ${x.what}${x.forced ? ` (tvingad layout ${x.forced} ms)` : ''}`).join('')}`);
  }
  if (missed.length) { console.log('\nTryck utan verkan:'); for (const t of missed) console.log(`  ${t.phase}: ${t.what} ${t.hash}`); }
  if (slow.length) { console.log(`\nTryck som tog över ${LIMIT_MS * 2} ms:`); for (const t of slow) console.log(`  ${t.changed} ms  ${t.phase}: ${t.what}`); }
  if (errors.length) console.log('\nFel i sidan:', errors.slice(0, 5));
  if (JSON_OUT) fs.writeFileSync(JSON_OUT, JSON.stringify({ throttle: THROTTLE, gap: GAP, taps, failures }, null, 2));
  for (const t of missed) failures.push(`tryck utan verkan: ${t.phase}: ${t.what}`);
  for (const t of slow) failures.push(`tryck över ${LIMIT_MS * 2} ms: ${t.phase}: ${t.what} (${t.changed} ms)`);
  if (failures.length) { console.log(`\n${failures.length} fel`); process.exitCode = 1; } else console.log('\nAlla tryck svarade direkt.');
}
