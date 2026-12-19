/**
 * Module timing (1.20.5): every tap of a whole module, from the home screen to "Modulen är klar!".
 *
 *   npm run build && npm run perf:module [-- --throttle 4] [--json out.json] [--module m.x] [--no-write]
 *
 * Chromium, iPhone 13 emulation with real touch taps and the CPU throttled (default 4×). For every tap
 * the script records, inside the page:
 *   - svar: the browser's own Event Timing for the tap (from the finger to the next painted frame),
 *   - klar: the time until the next thing to tap is there and a frame has been painted,
 *   - the long animation frames (> 50 ms) that happened before the page was quiet again, with the
 *     scripts that ran in them.
 * Animations are on (no reduced motion), so the numbers include what the learner sees.
 * Writes docs/perf-module.md unless --no-write. A measurement in an emulator, not on a real iPhone.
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
const WRITE = !process.argv.includes('--no-write') && !process.argv.includes('--skip-learn') && !arg('max-taps', null);
const VERBOSE = process.argv.includes('--verbose');
const MODULE = arg('module', null);
const QUIET_MS = Number(arg('quiet', '450'));
const DIST = arg('dist', null);
const PROFILE = arg('profile', null);
const TRACE = arg('trace', null);
/** --profile-step "<regex>": a CPU profile of only the taps whose label matches, written to --profile. */
const PROFILE_STEP = arg('profile-step', null) ? new RegExp(arg('profile-step', '')) : null;
const stepProfiles = [];
const MAX_TAPS = Number(arg('max-taps', '0'));
/** --skip-learn: step 1 is finished with the developer shortcut after --max-taps taps (default 12), to get to the reading quickly. Not for the report. */
const SKIP_LEARN = process.argv.includes('--skip-learn');
const PORT = 4183;
const BASE = `http://localhost:${PORT}/`;

const server = spawn(process.execPath, ['node_modules/vite/bin/vite.js', 'preview', '--port', String(PORT), '--strictPort', ...(DIST ? ['--outDir', DIST] : [])], { stdio: 'pipe' });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes(String(PORT))) resolve(); });
  server.on('exit', (c) => reject(new Error(`preview exited ${c}`)));
  setTimeout(() => reject(new Error('preview timeout')), 20000);
});

const browser = await chromium.launch();
const context = await browser.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, locale: 'sv-SE', timezoneId: 'Europe/Stockholm' });
await context.grantPermissions(['clipboard-read', 'clipboard-write']);
const page = await context.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));

await page.addInitScript(() => {
  const P = (window.__perf = { events: [], loaf: [], shifts: [] });
  const obs = (type, fn, extra = {}) => { try { new PerformanceObserver((l) => l.getEntries().forEach(fn)).observe({ type, buffered: true, ...extra }); } catch { /* not supported */ } };
  obs('event', (e) => { if (/^(pointerdown|pointerup|click|touchstart|touchend|keydown|input)$/.test(e.name)) P.events.push({ name: e.name, at: e.startTime, ms: e.duration, proc: e.processingEnd - e.processingStart, delay: e.processingStart - e.startTime }); }, { durationThreshold: 16 });
  obs('long-animation-frame', (e) => P.loaf.push({
    at: e.startTime, ms: e.duration, block: e.blockingDuration, render: e.renderStart ? e.startTime + e.duration - e.renderStart : 0, style: e.styleAndLayoutStart ? e.startTime + e.duration - e.styleAndLayoutStart : 0,
    scripts: (e.scripts ?? []).map((s) => ({ ms: Math.round(s.duration), inv: s.invoker, fn: s.sourceFunctionName, src: (s.sourceURL || '').split('/').pop(), pos: s.sourceCharPosition, layout: Math.round(s.forcedStyleAndLayoutDuration) })).filter((s) => s.ms >= 5),
  }));
  obs('layout-shift', (e) => { if (!e.hadRecentInput) P.shifts.push({ at: e.startTime, v: e.value }); });
  /** Arms a measurement: the clock starts at the next pointerdown; resolves when `cond` holds and a frame is painted. */
  window.__arm = (cond, timeout = 15000) => {
    const test = new Function(`return (${cond})`);
    window.__armed = new Promise((resolve) => {
      const down = (ev) => {
        window.removeEventListener('pointerdown', down, true);
        const t0 = ev.timeStamp;
        const tick = () => {
          let ok = false;
          try { ok = !!test(); } catch { ok = false; }
          if (ok) requestAnimationFrame(() => setTimeout(() => resolve({ t0, ms: performance.now() - t0 }), 0));
          else if (performance.now() - t0 > timeout) resolve({ t0, ms: performance.now() - t0, timeout: true });
          else setTimeout(tick, 4);
        };
        tick();
      };
      window.addEventListener('pointerdown', down, true);
    });
  };
  window.__since = (t0) => ({
    events: P.events.filter((e) => e.at >= t0 - 1),
    loaf: P.loaf.filter((e) => e.at + e.ms >= t0),
    shift: P.shifts.filter((e) => e.at >= t0).reduce((s, e) => s + e.v, 0),
  });
});
const cdp = await context.newCDPSession(page);

const steps = [];
const vis = (loc) => loc.first().isVisible().catch(() => false);
const btn = (name) => page.getByRole('button', { name, exact: true }).first();

/** Tap `loc` (a real touch), wait for `cond` (JS source evaluated in the page), then for the page to be quiet. */
async function tap(label, loc, cond, { quiet = QUIET_MS, timeout = 3000 } = {}) {
  await page.evaluate((c) => window.__arm(c), cond);
  const prof = PROFILE_STEP?.test(label);
  if (prof) await cdp.send('Profiler.start');
  try { await loc.first().tap({ timeout }); } catch (e) { steps.push({ label, error: String(e).split('\n')[0] }); return null; }
  const r = await page.evaluate(() => window.__armed);
  await page.waitForTimeout(quiet);
  if (prof) stepProfiles.push((await cdp.send('Profiler.stop')).profile);
  const s = await page.evaluate((t0) => window.__since(t0), r.t0);
  const inp = Math.max(0, ...s.events.filter((e) => e.at < r.t0 + 300).map((e) => e.ms));
  const step = { label, ready: Math.round(r.ms), inp: Math.round(inp), timeout: !!r.timeout, loaf: s.loaf.map((l) => ({ ...l, at: Math.round(l.at - r.t0), ms: Math.round(l.ms), block: Math.round(l.block), render: Math.round(l.render), style: Math.round(l.style) })), shift: Math.round(s.shift * 1000) / 1000 };
  steps.push(step);
  if (VERBOSE) console.log(`${label.padEnd(44)} svar ${String(step.inp).padStart(4)}  klar ${String(step.ready).padStart(5)}  långa rutor ${step.loaf.map((l) => `${l.ms}@${l.at}`).join(' ') || '–'}${step.timeout ? '  TIMEOUT' : ''}`);
  return step;
}

const NEXT_THING = "!document.querySelector('.answer-box') && !!document.querySelector('.frame-body .intro-card, .frame-body .exercise, .frame-body .match-grid, .frame-body .gender-list, .summary, .session-summary, h1')";
const ANSWERED = "!!document.querySelector('.answer-box, .option.wrong, .option.correct')";

/** 1.19: the first screen is the Christmas present in December (config/gift.ts), the welcome screen otherwise. */
async function skipFirstStart(p) {
  const parcel = p.getByRole('button', { name: 'Öppna paketet' });
  const skip = p.getByRole('button', { name: 'Hoppa över' });
  await Promise.race([parcel.waitFor({ timeout: 60000 }), skip.waitFor({ timeout: 60000 })]);
  if (await parcel.isVisible().catch(() => false)) {
    await parcel.click();
    await p.getByRole('button', { name: /Öppna din julklapp/ }).click();
    await p.locator('.tour').waitFor();
  }
  await skip.click();
}

/** Step 1: word cards and exercises until the summary. Remembers the right answers for the retries. */
const answers = new Map();
async function learn() {
  const keyOf = () => page.evaluate(() => {
    const ex = document.querySelector('.exercise');
    if (!ex) return '';
    const c = ex.cloneNode(true);
    c.querySelectorAll('.option, button, input, .answer-box, .retry-note').forEach((e) => e.remove());
    return c.textContent.replace(/\s+/g, ' ').trim();
  }).catch(() => '');
  for (let i = 0; i < 400; i++) {
    if (await vis(page.getByText('Bra jobbat!'))) return;
    if (SKIP_LEARN && steps.length >= (MAX_TAPS || 12)) {
      await page.getByRole('button', { name: 'Meny', exact: true }).tap();
      await page.getByRole('button', { name: 'Hoppa över steget (utvecklare)' }).tap();
      await page.getByText('Bra jobbat!').waitFor();
      return;
    }
    if (MAX_TAPS && steps.length >= MAX_TAPS) throw new Error(`stopped after ${MAX_TAPS} taps (--max-taps)`);
    const tip = page.locator('.first-tip button, .tip button').first();
    if (await vis(tip)) { await tip.tap().catch(() => {}); continue; }
    if (await vis(btn('Nästa'))) { await tap('Ordkort: Nästa', btn('Nästa'), "true"); continue; }
    if (await vis(btn('Öva på ordet'))) { await tap('Ordkort: Öva på ordet', btn('Öva på ordet'), "!!document.querySelector('.frame-body .exercise, .frame-body .match-grid, .frame-body .gender-list, .frame-body .intro-card')"); continue; }
    if (await vis(btn('Fortsätt')) && await vis(page.locator('.answer-box'))) { await tap('Svarsruta: Fortsätt', page.locator('.answer-box .btn.block'), NEXT_THING); continue; }
    if (await vis(page.locator('.match-grid'))) {
      const word = page.locator('.match-chip.word:not([disabled])').first();
      if (!(await vis(word))) { if (await vis(btn('Fortsätt'))) await tap('Para ihop: Fortsätt', btn('Fortsätt'), NEXT_THING); else await page.waitForTimeout(100); continue; }
      const meanings = page.locator('.match-chip.meaning:not([disabled])');
      const n = await meanings.count();
      for (let k = 0; k < n; k++) {
        await tap('Para ihop: ord', word, "!!document.querySelector('.match-chip.selected, .match-chip.picked, .match-chip[aria-pressed=\"true\"]') || true");
        await tap('Para ihop: betydelse', meanings.nth(k), "true", { quiet: 350, timeout: 700 });
        if (!(await word.isVisible().catch(() => false)) || (await word.isDisabled().catch(() => true))) break;
      }
      continue;
    }
    if (await vis(page.locator('.gender-list'))) {
      const rows = page.locator('.gender-row');
      const n = await rows.count();
      for (let k = 0; k < n; k++) {
        const b = rows.nth(k).locator('.gender-btn');
        if (await b.first().isDisabled().catch(() => true)) continue;
        const word = (await b.first().getAttribute('aria-label') ?? '').replace(/^en /, '');
        const known = answers.get(`gender|${word}`) ?? 'en';
        await tap('En eller ett: val', rows.nth(k).getByRole('button', { name: `${known} ${word}`, exact: true }), "true", { quiet: 250 });
        const right = await rows.nth(k).locator('.gender-btn.correct').first().innerText({ timeout: 500 }).catch(() => known);
        answers.set(`gender|${word}`, right.trim());
      }
      await page.waitForFunction(() => document.querySelector('.answer-box'), null, { timeout: 1500 }).catch(() => {});
      continue;
    }
    const choice = page.locator('.option:not([disabled])');
    if (await vis(choice)) {
      const key = await keyOf();
      const known = answers.get(key);
      const picture = await page.locator('.option .word-image').count() > 0;
      const opt = known && await vis(choice.filter({ hasText: known })) ? choice.filter({ hasText: known }) : choice;
      await tap(picture ? 'Bildval: svar' : 'Flerval: svar', opt, ANSWERED);
      const right = await page.evaluate(() => document.querySelector('.option.correct')?.textContent ?? null).catch(() => null);
      if (right && key) answers.set(key, right.trim());
      continue;
    }
    if (await vis(page.getByLabel('Ditt svar'))) {
      const key = await keyOf();
      const known = answers.get(key);
      await page.getByLabel('Ditt svar').fill(known ?? 'xyz').catch(() => {});
      await tap('Skriv: Kontrollera', btn('Kontrollera'), "true");
      if (!known && await vis(btn('Jag vet inte'))) await tap('Skriv: Jag vet inte', btn('Jag vet inte'), "!!document.querySelector('.answer-box')");
      if (!known) {
        const text = await page.evaluate(() => {
          const box = document.querySelector('.answer-box');
          const framed = box?.querySelector('.small[lang="sv"] strong');
          if (framed) return framed.textContent;
          const lemma = box?.querySelector('.answer-lemma');
          if (!lemma) return null;
          const gender = lemma.querySelector('.muted')?.textContent ?? '';
          return lemma.textContent.slice(gender.length).trim();
        }).catch(() => null);
        if (key && text) answers.set(key, text.trim());
      }
      continue;
    }
    if (await vis(btn('Fortsätt'))) { await tap('Fortsätt', btn('Fortsätt'), NEXT_THING); continue; }
    if (await vis(btn('Hoppa över'))) { await tap('Hoppa över', btn('Hoppa över'), "true"); continue; }
    await page.waitForTimeout(100);
  }
  throw new Error('step 1 never finished');
}

try {
  if (SKIP_LEARN) await page.addInitScript(() => { try { localStorage.setItem('swechan.dev', '1'); } catch { /* ignore */ } });
  await page.goto(BASE);
  await skipFirstStart(page);
  await page.locator('.day-parts').waitFor({ timeout: 60000 });
  await page.waitForTimeout(4000); // the start's own background work (prefetch) is not what is measured here
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: THROTTLE });
  if (TRACE) await browser.startTracing(page, { categories: ['devtools.timeline', 'disabled-by-default-devtools.timeline', 'blink.user_timing'] });
  if (PROFILE) { await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 500 }); if (!PROFILE_STEP) await cdp.send('Profiler.start'); }

  if (MODULE) {
    await page.evaluate((id) => { location.hash = `#/module/${encodeURIComponent(id)}`; }, MODULE);
    await page.getByRole('button', { name: /Börja: Lär dig orden/ }).waitFor();
    await page.waitForTimeout(1500);
    await tap('Modulsidan: Börja', page.getByRole('button', { name: /Börja: Lär dig orden/ }), "!!document.querySelector('.frame-body .intro-card, .frame-body .exercise')");
  } else {
    await tap('Hem: dagens modul', page.locator('.day-card [data-part="module"]'), "!!document.querySelector('.frame-body .intro-card, .frame-body .exercise') || !!document.querySelector('button[aria-label$=\": Lär dig orden\"]')");
    const start = page.getByRole('button', { name: /Börja: Lär dig orden/ });
    if (await vis(start)) await tap('Modulsidan: Börja', start, "!!document.querySelector('.frame-body .intro-card, .frame-body .exercise')");
  }
  await learn();
  await page.waitForTimeout(1500);
  await tap('Sammanfattning: Vidare till läsningen', btn('Vidare till läsningen'), "!!document.querySelector('main h1') && !document.querySelector('.frame')", { quiet: 900 });
  const link = page.locator('.word-link.target').first();
  if (await vis(link)) {
    await tap('Läsning: tryck på ett ord', link, "!!document.querySelector('[role=dialog]')");
    await tap('Läsning: stäng ordboken', page.getByRole('button', { name: 'Stäng' }), "!document.querySelector('[role=dialog]')");
  }
  await tap('Läsning: Jag har läst texten', page.getByRole('button', { name: /Jag har läst texten/ }), "!!document.querySelector('.option')");
  for (let i = 0; i < 60; i++) {
    if (await vis(btn('Klar med läsningen'))) break;
    const opt = page.locator('.option:not([disabled])');
    if (await vis(opt)) { await tap('Läsfråga: svar', opt, "true", { quiet: 300 }); continue; }
    if (await vis(btn('Fortsätt'))) { await tap('Läsfråga: Fortsätt', btn('Fortsätt'), "true", { quiet: 300 }); continue; }
    await page.waitForTimeout(100);
  }
  await tap('Läsning: Klar med läsningen', btn('Klar med läsningen'), "/Modulen är klar/.test(document.body.innerText) || location.hash.includes('reward')", { quiet: 1200 });
  if (await vis(btn('Till stigen'))) await tap('Modulen klar: Till stigen', btn('Till stigen'), "!!document.querySelector('.path-step, .path-node, .stig, .path-view') || location.hash.includes('explore') || location.hash.includes('track')", { quiet: 2500 });
  if (await vis(page.locator('.tabbar a').filter({ hasText: 'Hem' }))) await tap('Stigen: fliken Hem', page.locator('.tabbar a').filter({ hasText: 'Hem' }), "!!document.querySelector('.day-parts') && !document.querySelector('.tab-pane[data-pane=\"home\"][hidden]')", { quiet: 1500 });
} finally {
  if (TRACE) { try { fs.writeFileSync(TRACE, await browser.stopTracing()); } catch { /* the page is gone */ } }
  if (PROFILE && PROFILE_STEP) fs.writeFileSync(PROFILE, JSON.stringify(stepProfiles));
  else if (PROFILE) { try { const { profile } = await cdp.send('Profiler.stop'); fs.writeFileSync(PROFILE, JSON.stringify(profile)); } catch { /* the page is gone */ } }
  await browser.close();
  server.kill();
  const groups = new Map();
  for (const s of steps) {
    if (s.error) continue;
    const g = groups.get(s.label) ?? { label: s.label, n: 0, inp: [], ready: [], loaf: [], shift: 0 };
    g.n++; g.inp.push(s.inp); g.ready.push(s.ready); g.loaf.push(Math.max(0, ...s.loaf.map((l) => l.ms))); g.shift = Math.max(g.shift, s.shift);
    groups.set(s.label, g);
  }
  const med = (a) => [...a].sort((x, y) => x - y)[Math.floor(a.length / 2)] ?? 0;
  const rows = [...groups.values()].map((g) => ({ label: g.label, n: g.n, inpMed: med(g.inp), inpMax: Math.max(...g.inp), readyMed: med(g.ready), readyMax: Math.max(...g.ready), loafMax: Math.max(...g.loaf), loafCount: g.loaf.filter((x) => x > 0).length }));
  const all = steps.filter((s) => !s.error);
  const totals = { taps: all.length, slow: all.filter((s) => s.inp > 100).length, longFrames: all.reduce((n, s) => n + s.loaf.length, 0), worstFrame: Math.max(0, ...all.flatMap((s) => s.loaf.map((l) => l.ms))), worstInp: Math.max(0, ...all.map((s) => s.inp)) };
  const summary = { throttle: THROTTLE, date: new Date().toISOString().slice(0, 10), totals, rows, steps, errors };
  console.log(`\n${'Tryck'.padEnd(40)} antal  svar med/max   klar med/max  längsta ruta (antal)`);
  for (const r of rows) console.log(`${r.label.padEnd(40)} ${String(r.n).padStart(5)}  ${String(r.inpMed).padStart(5)}/${String(r.inpMax).padEnd(5)}  ${String(r.readyMed).padStart(5)}/${String(r.readyMax).padEnd(5)}  ${String(r.loafMax).padStart(5)} (${r.loafCount})`);
  console.log(`\n${totals.taps} tryck, ${totals.slow} med svar över 100 ms, ${totals.longFrames} långa bildrutor, längsta ${totals.worstFrame} ms, sämsta svar ${totals.worstInp} ms.`);
  const bad = steps.filter((s) => s.error);
  if (bad.length) console.log('Missade tryck:', bad.map((s) => `${s.label}: ${s.error}`).join('; '));
  if (errors.length) console.log('Fel i sidan:', errors.slice(0, 5));
  if (JSON_OUT) fs.writeFileSync(JSON_OUT, JSON.stringify(summary, null, 2));
  if (WRITE) {
    const table = rows.map((r) => `| ${r.label} | ${r.n} | ${r.inpMed} | ${r.inpMax} | ${r.readyMed} | ${r.readyMax} | ${r.loafMax || ''} |`).join('\n');
    fs.writeFileSync('docs/perf-module.md', `# Prestanda i en modul\n\nMätt ${summary.date} med \`npm run build && npm run perf:module\` (scripts/perf-module.mjs): Chromium med iPhone 13-emulering, riktiga tryck och ${THROTTLE}× strypt processor, från hemskärmen genom hela modulen till "Modulen är klar!". Animationerna är på. Mätning i emulator, inte på riktig iPhone.\n\n- **Svar** är webbläsarens eget mått från tryck till nästa ritade bildruta (ms).\n- **Klar** är tiden tills nästa sak att trycka på finns och en bildruta har ritats (ms).\n- **Längsta ruta** är den längsta bildrutan över 50 ms innan sidan blev lugn igen (ms); tom betyder ingen.\n\n| Tryck | Antal | Svar, median | Svar, max | Klar, median | Klar, max | Längsta ruta |\n|---|---:|---:|---:|---:|---:|---:|\n${table}\n\n${totals.taps} tryck: ${totals.slow} med svar över 100 ms, ${totals.longFrames} långa bildrutor, längsta ${totals.worstFrame} ms, sämsta svar ${totals.worstInp} ms.\n`);
  }
}
