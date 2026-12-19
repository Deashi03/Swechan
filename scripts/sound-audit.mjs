/**
 * Ljud (1.19.2): kommer varje ljud direkt efter trycket?
 *
 *   npm run build && npm run e2e:sound [-- --throttle 4] [--json out.json]
 *
 * Chromium med iPhone 13-emulering, riktiga pekhändelser och strypt processor. Skriptet lyssnar på ljudmotorn
 * (varje ljudkälla som startas) och på uppläsningen (en låtsad svensk röst, eftersom Chromium saknar en), och
 * mäter för varje tryck: hur långt efter trycket det första ljudet är beställt, om ljudmotorn var igång då, och
 * hur långt efter trycket uppläsningen beställs. Det går igenom en modul, första trycket efter en lång paus
 * (ljudutgången har somnat) och första trycket efter att appen har legat i bakgrunden.
 *
 * Mätning i emulator: den visar när appen beställer ljudet, inte hur lång tid telefonens högtalare eller
 * röst sedan tar på sig.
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
/** Gränser (med strypt processor): ljudet ska vara beställt inom LIMIT_MS efter trycket, med motorn igång. */
const LIMIT_MS = Number(arg('limit', '60'));
const IDLE_S = Number(arg('idle', '75'));
const PORT = 4187;
const BASE = `http://localhost:${PORT}/`;
const MODULE = arg('module', 'm.hemmet-vardag');

const server = spawn(process.execPath, ['node_modules/vite/bin/vite.js', 'preview', '--port', String(PORT), '--strictPort'], { stdio: 'pipe' });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes(String(PORT))) resolve(); });
  server.on('exit', (c) => reject(new Error(`preview exited ${c}`)));
  setTimeout(() => reject(new Error('preview timeout')), 20000);
});

const browser = await chromium.launch({ args: ['--autoplay-policy=document-user-activation-required'] });
const context = await browser.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, locale: 'sv-SE', timezoneId: 'Europe/Stockholm' });
const page = await context.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));

await page.addInitScript(() => {
  const describe = (el) => {
    if (!(el instanceof Element)) return '?';
    const b = el.closest('button, a, [role="button"], [role="menuitem"], label, input, summary') ?? el;
    const cls = typeof b.className === 'string' && b.className ? `.${b.className.trim().split(/\s+/).slice(0, 2).join('.')}` : '';
    const text = (b.getAttribute('aria-label') ?? b.textContent ?? '').replace(/\s+/g, ' ').trim().slice(0, 28);
    return `${b.tagName.toLowerCase()}${cls}${text ? ` "${text}"` : ''}`;
  };
  window.__phase = '';
  window.__taps = [];
  window.__loose = []; // sounds and readings that no tap started (timers, the end of a reading)
  let open = null;
  window.addEventListener('pointerup', (e) => {
    open = { phase: window.__phase, what: describe(e.target), t0: performance.now(), sound: null, state: null, sounds: 0, speak: null, cancel: null };
    window.__taps.push(open);
  }, { capture: true, passive: true });
  const fresh = () => (open && performance.now() - open.t0 < 400 ? open : null);

  // Every sound source that is started. The silent ones that keep the output awake are left out.
  const start = AudioScheduledSourceNode.prototype.start;
  AudioScheduledSourceNode.prototype.start = function (when, ...rest) {
    const ctx = this.context;
    const silent = this instanceof AudioBufferSourceNode && (this.loop || (this.buffer && this.buffer.length <= 1));
    if (!silent && !(ctx instanceof OfflineAudioContext)) {
      const now = performance.now();
      const ahead = Math.max(0, ((when ?? 0) - ctx.currentTime) * 1000);
      const t = fresh();
      if (t) { t.sounds++; const d = Math.round(now - t.t0 + ahead); if (t.sound === null || d < t.sound) { t.sound = d; t.state = ctx.state; } }
      else window.__loose.push({ phase: window.__phase, kind: 'ljud', state: ctx.state });
    }
    return start.call(this, when, ...rest);
  };
  window.__engines = 0;
  const Real = window.AudioContext;
  window.AudioContext = class extends Real { constructor(...a) { super(...a); window.__engines++; } };

  // A Swedish voice that starts after 40 ms and reads 14 letters a second.
  const voice = { name: 'Alva (test)', lang: 'sv-SE', localService: true, default: false, voiceURI: 'test' };
  let current = null, timers = [];
  const synth = {
    speaking: false, pending: false, paused: false, onvoiceschanged: null,
    getVoices: () => [voice],
    addEventListener() {}, removeEventListener() {},
    speak(u) {
      const t = fresh();
      if (u.text.trim()) {
        if (t && t.speak === null) t.speak = Math.round(performance.now() - t.t0);
        else if (!t) window.__loose.push({ phase: window.__phase, kind: 'uppläsning' });
        window.__spoken = (window.__spoken ?? 0) + 1;
      }
      current = u; synth.pending = true;
      timers.push(setTimeout(() => { if (current !== u) return; synth.pending = false; synth.speaking = true; u.onstart?.({}); }, 40));
      timers.push(setTimeout(() => { if (current !== u) return; synth.speaking = false; current = null; window.__lastEnd = performance.now(); u.onend?.({}); }, 40 + Math.max(120, u.text.length * 70)));
    },
    cancel() {
      const t = fresh();
      if (t && t.cancel === null && (synth.speaking || synth.pending)) t.cancel = Math.round(performance.now() - t.t0);
      timers.forEach(clearTimeout); timers = [];
      const u = current; current = null;
      // The voice needs a moment to fall silent, as on a phone.
      setTimeout(() => { if (!current) { synth.speaking = false; synth.pending = false; } }, 25);
      u?.onerror?.({ error: 'interrupted' });
    },
    pause() {}, resume() {},
  };
  Object.defineProperty(window, 'speechSynthesis', { value: synth, configurable: true });
  window.SpeechSynthesisUtterance = class { constructor(text) { this.text = text; this.rate = 1; this.volume = 1; this.lang = ''; this.voice = null; this.onstart = null; this.onend = null; this.onerror = null; } };

  // The listening question: when the options show, counted from the end of the reading.
  window.__listen = [];
  const mo = new MutationObserver(() => {
    const o = document.querySelector('.options');
    if (!o) { mo.seen = null; return; }
    const hidden = o.classList.contains('options-hidden');
    if (hidden) mo.seen = o;
    else if (mo.seen === o) { mo.seen = null; window.__listen.push(Math.round(performance.now() - (window.__lastEnd ?? performance.now()))); }
  });
  const go = () => mo.observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ['class'] });
  if (document.documentElement) go(); else document.addEventListener('readystatechange', go, { once: true });
});

const cdp = await context.newCDPSession(page);
await cdp.send('Emulation.setCPUThrottlingRate', { rate: THROTTLE });
const phase = (name) => page.evaluate((n) => { window.__phase = n; }, name);
const log = (...a) => console.log('•', ...a);
const wait = (ms) => page.waitForTimeout(ms);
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
/** The app goes to the background and comes back, as when the phone is locked. */
async function background(ms) {
  const set = (state) => page.evaluate((s) => {
    Object.defineProperty(document, 'visibilityState', { value: s, configurable: true });
    Object.defineProperty(document, 'hidden', { value: s === 'hidden', configurable: true });
    document.dispatchEvent(new Event('visibilitychange'));
  }, state);
  await set('hidden'); await wait(ms); await set('visible');
}

try {
  await page.goto(BASE);
  await skipFirstStart();
  await page.locator('.day-parts').waitFor({ timeout: 60000 });
  await wait(4000);

  // 1. Dagens ord on the home screen: a tap sound and the word read aloud.
  await phase('hem');
  await tap('.wotd-inner', true); await wait(900);
  await tap('.wotd-inner'); await wait(600);

  // 2. The first tap after a long pause: the sound output has gone to sleep.
  await phase(`efter ${IDLE_S} s paus`);
  log(`väntar ${IDLE_S} s utan tryck …`);
  await wait(IDLE_S * 1000);
  await tap('.wotd-inner'); await wait(900);
  await tap('.wotd-inner'); await wait(600);

  // 3. The first tap after the app has been in the background.
  await phase('efter bakgrunden');
  await background(1500);
  await wait(1500);
  await tap('.wotd-inner'); await wait(900);
  await tap('.wotd-inner'); await wait(600);

  // 4. A module: word cards (the word is read when the card shows), answers, pairs.
  await phase('modul');
  await page.evaluate((m) => { location.hash = `#/module/${encodeURIComponent(m)}`; }, MODULE);
  await page.locator('button[aria-label$=": Lär dig orden"]').waitFor({ timeout: 20000 });
  await wait(800);
  await tap('button[aria-label$=": Lär dig orden"]', true);
  await page.locator('.frame').waitFor({ timeout: 20000 });
  await wait(700);
  let turn = 0;
  const matchPair = async () => {
    if (!(await tap('.match-chip.word:not([disabled])'))) return false;
    await wait(150);
    const n = await page.locator('.match-chip.meaning:not([disabled])').count();
    return n > 0 && tap(`.match-chip.meaning:not([disabled]) >> nth=${turn++ % n}`);
  };
  let idle = 0;
  for (let k = 0; k < 150 && idle < 30; k++) {
    if (await page.locator('.summary, .session-summary').first().isVisible().catch(() => false)) break;
    const did =
      (await tap('.frame-foot .answer-box .btn.block')) ||
      (await tap('.frame-foot > .btn.block')) ||
      (await tap('.frame-body .options:not(.options-hidden) .option:not([disabled])')) ||
      (await matchPair()) ||
      (await tap('.gender-btn:not([disabled])')) ||
      (await tap('.typed-actions .btn.ghost:has-text("Jag vet inte")')) ||
      (await tap('.frame-foot .btn'));
    if (did) idle = 0; else idle++;
    await wait(did ? 260 : 200);
  }
  await phase('högtalare');
  if (await tap('.icon-btn[aria-label^="Lyssna"]')) { await wait(250); await tap('.icon-btn[aria-label^="Lyssna"]'); await wait(120); await tap('.icon-btn[aria-label^="Lyssna"]'); await wait(900); }
} finally {
  const data = await page.evaluate(() => ({ taps: window.__taps, loose: window.__loose, listen: window.__listen, engines: window.__engines, spoken: window.__spoken ?? 0 })).catch(() => ({ taps: [], loose: [], listen: [], engines: 0, spoken: 0 }));
  await browser.close();
  server.kill();
  const failures = [];
  const q = (a, f) => (a.length ? a[Math.min(a.length - 1, Math.floor(a.length * f))] : '–');
  console.log(`\nLjud efter tryck (processor strypt ${THROTTLE}×, ${data.engines} ljudmotorer byggda, ${data.spoken} uppläsningar)`);
  const by = {};
  for (const t of data.taps) (by[t.phase] ??= []).push(t);
  for (const [p, list] of Object.entries(by)) {
    const s = list.filter((t) => t.sound !== null);
    const ms = s.map((t) => t.sound).sort((a, b) => a - b);
    const asleep = s.filter((t) => t.state !== 'running');
    const sp = list.filter((t) => t.speak !== null).map((t) => t.speak).sort((a, b) => a - b);
    console.log(`  ${p.padEnd(18)} ${String(list.length).padStart(3)} tryck · ljud på ${s.length}: beställt efter median ${q(ms, 0.5)} ms, sämst ${q(ms, 1)} ms${asleep.length ? ` · MOTORN SOV vid ${asleep.length}` : ''} · uppläsning på ${sp.length}: efter median ${q(sp, 0.5)} ms, sämst ${q(sp, 1)} ms`);
    for (const t of asleep) failures.push(`ljudmotorn var inte igång när ljudet beställdes (${t.state}): ${p}: ${t.what}`);
    for (const t of s) if (t.sound > LIMIT_MS) failures.push(`ljudet beställdes ${t.sound} ms efter trycket: ${p}: ${t.what}`);
  }
  if (data.listen.length) console.log(`\nLyssna-frågor: svarsalternativen visas ${data.listen.join(', ')} ms efter att uppläsningen är slut`);
  const worst = data.taps.filter((t) => t.sound !== null).sort((a, b) => b.sound - a.sound).slice(0, 8);
  console.log('\nSenast beställda ljud:');
  for (const t of worst) console.log(`  ${String(t.sound).padStart(5)} ms  ${t.phase}: ${t.what}`);
  const late = data.taps.filter((t) => t.speak !== null).sort((a, b) => b.speak - a.speak).slice(0, 8);
  console.log('\nSenast beställda uppläsningar:');
  for (const t of late) console.log(`  ${String(t.speak).padStart(5)} ms  ${t.phase}: ${t.what}${t.cancel !== null ? ' (avbröt en pågående)' : ''}`);
  if (errors.length) console.log('\nFel i sidan:', errors.slice(0, 5));
  if (JSON_OUT) fs.writeFileSync(JSON_OUT, JSON.stringify({ throttle: THROTTLE, ...data, failures }, null, 2));
  if (failures.length) { console.log(`\n${failures.length} fel`); for (const f of failures.slice(0, 20)) console.log('  ✗', f); process.exitCode = 1; } else console.log('\nAlla ljud beställdes direkt.');
}
