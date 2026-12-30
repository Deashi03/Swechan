/**
 * End-to-end acceptance test (spec §26) in Chromium with iPhone emulation.
 *
 *   npm run build && npm run e2e
 *
 * Uses the globally installed `playwright` package (not a project dependency).
 * Starts `vite preview`, simulates a new user over two days with Playwright's
 * fake clock, and asserts the main flow works and persists.
 */
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
import fs from 'node:fs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }
const { chromium, devices } = playwright;

const PORT = 4179;
const BASE = `http://localhost:${PORT}/`;
const SHOTS = process.env.E2E_SHOTS; // optional screenshot directory
const log = (...a) => console.log('•', ...a);
function assert(cond, msg) { if (!cond) throw new Error(`ASSERTION FAILED: ${msg}`); log('ok –', msg); }
/** Wait until a locator is visible (default 8 s). */
const visible = (loc, timeout = 8000) => loc.first().waitFor({ state: 'visible', timeout }).then(() => true, () => false);

const server = spawn(process.execPath, ['node_modules/vite/bin/vite.js', 'preview', '--port', String(PORT), '--strictPort'], { stdio: 'pipe' });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes(String(PORT))) resolve(); });
  server.on('exit', (c) => reject(new Error(`preview exited ${c}`)));
  setTimeout(() => reject(new Error('preview timeout')), 20000);
});

const browser = await chromium.launch();
/** 1.20: turns off the introduction at every start (config/intro.ts); no effect while it is released (1.20.15). */
const introOff = () => { try { localStorage.setItem('swechan.intro', 'off'); } catch { /* no storage */ } };
// 1.20.3: the introduction cannot be skipped in the app; the contexts that test other things open the parcel without it.
const tourOff = () => { try { localStorage.setItem('swechan.tour', 'off'); } catch { /* no storage */ } };
// Reduced motion: CSS animations off, so Playwright's stability checks don't wait for every shake and slide (1.0 has many).
const context = await browser.newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, reducedMotion: 'reduce', locale: 'sv-SE', timezoneId: 'Europe/Stockholm', acceptDownloads: true });
await context.addInitScript(introOff);
await context.grantPermissions(['clipboard-read', 'clipboard-write']);
const page = await context.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
page.on('console', (m) => { if (m.type() === 'error' && process.env.E2E_WHERE) console.log('console error at', page.url(), m.text().slice(0, 80)); });
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
await page.clock.install({ time: new Date('2026-11-02T09:00:00+01:00') });
const shot = async (name) => { if (SHOTS) await page.screenshot({ path: `${SHOTS}/${name}.png`, fullPage: false }); };
const click = (text, opts = {}) => page.getByRole('button', { name: text, exact: opts.exact ?? false }).first().click();

/** Answer step-1 / review exercises until `doneText` is visible. 1.0 UI: intro cards ("Nästa" / "Öva på
 * ordet"), choice questions (two wrong picks reveal the answer), "Jag vet inte" in the edge drawer, typed
 * answers with "Jag vet inte" next to "Kontrollera", drag-to-meaning, and the answer box with "Fortsätt". */
const answers = new Map();
async function runExercises(doneText, { dictCheckAt = -1, drawerCheck = false } = {}) {
  const btn = (name) => page.getByRole('button', { name, exact: true }).first();
  const tryClick = (loc) => loc.click({ timeout: 600 }).then(() => true, () => false);
  const settled = () => page.waitForFunction(() => document.querySelector('.answer-box') || document.querySelector('.option.wrong'), null, { timeout: 1500 }).catch(() => {});
  const isVis = (loc) => loc.isVisible().catch(() => false);
  // 1.0: a failed exercise comes back until it is answered right, so the runner remembers the answers it
  // was shown (keyed by the question without its options) and answers retries correctly.
  const keyOf = () => page.evaluate(() => {
    const ex = document.querySelector('.exercise');
    if (!ex) return '';
    const c = ex.cloneNode(true);
    c.querySelectorAll('.option, button, input, .answer-box, .retry-note').forEach((e) => e.remove());
    return c.textContent.replace(/\s+/g, ' ').trim();
  }).catch(() => '');
  const remember = async (key, typed) => {
    const text = await page.evaluate((typed) => {
      const box = document.querySelector('.answer-box');
      if (!box) return null;
      if (!typed) return document.querySelector('.option.correct')?.textContent ?? null;
      const framed = box.querySelector('.small[lang="sv"] strong');
      if (framed) return framed.textContent;
      const lemma = box.querySelector('.answer-lemma');
      if (!lemma) return null;
      const gender = lemma.querySelector('.muted')?.textContent ?? '';
      return lemma.textContent.slice(gender.length).trim();
    }, typed).catch(() => null);
    if (key && text) answers.set(key, text.trim());
  };
  const T0 = Date.now();
  const dbg = process.env.E2E_DEBUG ? (...a) => console.log('  ·', ((Date.now() - T0) / 1000).toFixed(1), ...a) : () => {};
  for (let i = 0; i < 500; i++) {
    if (await isVis(page.getByText(doneText).first())) return i;
    if (process.env.E2E_DEBUG) dbg(i, (await page.locator('.exercise h2, .ex-instruction-sv, h1, h2').first().innerText({ timeout: 300 }).catch(() => '?')).slice(0, 50), await page.locator('.frame-progress').getAttribute('aria-valuenow', { timeout: 300 }).catch(() => ''));
    const choice = page.locator('.option:not([disabled])');
    const fresh = await isVis(choice.first()) && !(await page.locator('.option.wrong, .option.correct').count());
    if (dictCheckAt >= 0 && i >= dictCheckAt && fresh) {
      dictCheckAt = -1;
      const before = await page.locator('main').innerText();
      await click('Meny', { exact: true });
      await click('Öppna ordboken');
      await page.getByRole('dialog').getByLabel('Sök i ordboken').fill('belägrade');
      await page.getByRole('dialog').getByRole('button', { name: /belägra/ }).first().click();
      assert(await visible(page.getByRole('dialog').getByText('Böjning')), 'dictionary sheet opens from the session menu and finds an inflected form');
      await page.getByRole('button', { name: 'Stäng' }).click();
      assert((await page.locator('main').innerText()) === before, 'exercise state is unchanged after closing the dictionary');
      continue;
    }
    if (drawerCheck && fresh) {
      drawerCheck = false;
      await click('Ledtråd och fler val');
      await page.getByRole('menuitem', { name: /Jag vet inte/ }).click();
      assert(await visible(page.locator('.answer-box.fail')), '"Jag vet inte" in the edge drawer shows the answer');
      await shot('03b-answer-box');
      await tryClick(btn('Fortsätt'));
      continue;
    }
    if (await isVis(btn('Nästa'))) { await tryClick(btn('Nästa')); continue; }
    if (await isVis(btn('Öva på ordet'))) { await tryClick(btn('Öva på ordet')); continue; }
    if (await isVis(page.locator('.match-grid'))) {
      const word = page.locator('.match-chip.word:not([disabled])').first();
      if (!(await isVis(word))) { await tryClick(btn('Fortsätt')); continue; }
      await tryClick(word);
      const meanings = page.locator('.match-chip.meaning:not([disabled])');
      const n = await meanings.count();
      for (let k = 0; k < n; k++) {
        await tryClick(word);
        await tryClick(meanings.nth(k));
        await page.waitForTimeout(80);
        if (!(await word.isVisible().catch(() => false)) || (await word.isDisabled().catch(() => true))) break;
      }
      continue;
    }
    if (await isVis(page.locator('.gender-list'))) {
      // en eller ett (1.1): a remembered article per word, otherwise "en"; the right one is then shown and remembered
      const rows = page.locator('.gender-row');
      const n = await rows.count();
      for (let k = 0; k < n; k++) {
        const btns = rows.nth(k).locator('.gender-btn');
        if (await btns.first().isDisabled().catch(() => true)) continue;
        const word = (await btns.first().getAttribute('aria-label') ?? '').replace(/^en /, '');
        const known = answers.get(`gender|${word}`) ?? 'en';
        await tryClick(rows.nth(k).getByRole('button', { name: `${known} ${word}`, exact: true }));
        await page.waitForTimeout(60);
        const right = await rows.nth(k).locator('.gender-btn.correct').first().innerText().catch(() => known);
        answers.set(`gender|${word}`, right.trim());
      }
      await page.waitForFunction(() => document.querySelector('.answer-box'), null, { timeout: 1500 }).catch(() => {});
      await tryClick(btn('Fortsätt'));
      continue;
    }
    if (await isVis(choice.first())) {
      const key = await keyOf();
      const known = answers.get(key);
      if (known) {
        const opt = choice.filter({ hasText: known }).first();
        if (await isVis(opt)) { await tryClick(opt); await settled(); await tryClick(btn('Fortsätt')); continue; }
      }
      await tryClick(choice.first());
      await settled();
      if (!(await page.locator('.answer-box').count()) && await isVis(choice.first())) await tryClick(choice.first());
      await page.waitForFunction(() => document.querySelector('.answer-box'), null, { timeout: 1500 }).catch(() => {});
      await remember(key, false);
      if (await isVis(btn('Fortsätt'))) await tryClick(btn('Fortsätt'));
      continue;
    }
    if (await isVis(page.getByLabel('Ditt svar'))) {
      // typed exercise: a remembered answer, otherwise one wrong attempt (hint shown), then "Jag vet inte"
      const key = await keyOf();
      const known = answers.get(key);
      await page.getByLabel('Ditt svar').fill(known ?? 'xyz').catch(() => {});
      await tryClick(btn('Kontrollera'));
      if (!known && await isVis(btn('Jag vet inte'))) await tryClick(btn('Jag vet inte'));
      await page.waitForTimeout(80);
      if (!known) await remember(key, true);
      await tryClick(btn('Fortsätt'));
      continue;
    }
    if (await isVis(btn('Fortsätt'))) { await tryClick(btn('Fortsätt')); continue; }
    await page.waitForTimeout(100);
  }
  throw new Error(`never reached "${doneText}"`);
}

// 1.6: the study day of the fake clock (November 2026). `toDay` moves the clock and reloads the page.
let day = 2;
/** 1.17 (del 2): the daily greeting comes on the first open of a new day; `greet` lets it show (once in the run). */
async function toDay(d, { greet = false } = {}) {
  day = d;
  if (!greet) await page.evaluate((iso) => localStorage.setItem('swechan.greeted', iso), `2026-11-${String(d).padStart(2, '0')}`);
  await page.clock.setSystemTime(new Date(`2026-11-${String(d).padStart(2, '0')}T08:30:00+01:00`));
  await page.reload();
}
/** 1.17 (del 2): the home screen's cards. */
// 1.17.2: nothing painted in Kurser is taller than 4 000 px (iOS Safari leaves such surfaces blank and flickers).
async function tallSurfaces(where) {
  const tall = await page.evaluate(() => [...document.querySelectorAll('main *, .screen *')].filter((el) => {
    const r = el.getBoundingClientRect();
    if (r.height <= 4000) return false;
    const cs = getComputedStyle(el);
    const paints = el instanceof SVGSVGElement || cs.backgroundImage !== 'none' || (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && cs.backgroundColor !== 'transparent' && !el.classList.contains('path-panel')) || cs.overflow !== 'visible' || cs.filter !== 'none';
    return paints;
  }).map((el) => `${el.tagName.toLowerCase()}.${[...el.classList].join('.')} ${Math.round(el.getBoundingClientRect().height)}`));
  assert(tall.length === 0, `1.17.2: nothing painted in ${where} is taller than 4 000 px (${tall.slice(0, 4).join(', ') || 'none'})`);
}
// 1.17.1: Kurser shows the stigar first; the topics and Min kö are one tap away.
/** 1.18.1: on the stigar the search is a tool in the band at the top. */
const openSearch = async () => {
  const input = page.getByLabel('Global sökning');
  if (!(await input.isVisible().catch(() => false))) await page.getByRole('button', { name: 'Sök moduler, ämnen och ord' }).click();
  await input.waitFor();
};
const toTopics = () => page.getByRole('button', { name: 'Ämnen och Min kö' }).click();
const homeReady = () => page.getByRole('heading', { name: 'Dagens repetition' }).waitFor();
// 1.18 (del 1): one card for the day – the part is the card's button when it is next, otherwise its row.
const startReview = () => page.locator('.day-card [data-part="review"]').first().click();
const startModule = () => page.locator('.day-card [data-part="module"]').first().click();
const isoDay = () => `2026-11-${String(day).padStart(2, '0')}`;

/**
 * Steps 1 and 2 of a module, and the optional conversation. 1.6 (etapp 2): a module with more than ten new
 * words is learned in day parts; after a part the next one waits until tomorrow. `onPart` runs after each
 * part but the last (default: check the wait, then go to the next day and continue the module).
 */
async function doModule(moduleTitleRe, { checks = false, promptIncludes = null, onPart = null } = {}) {
  // Step 1
  // Home's primary button goes straight into the next step; from a module page, start step 1.
  const startBtn = page.getByRole('button', { name: /Börja: Lär dig orden|Fortsätt: Lär dig orden/ });
  if (await startBtn.isVisible().catch(() => false)) await startBtn.click();
  for (let part = 1; ; part++) {
    const n = await runExercises('Bra jobbat!', { dictCheckAt: checks && part === 1 ? 8 : -1, drawerCheck: checks && part === 1 });
    log(`step 1, part ${part} finished after ${n} interactions`);
    const later = page.getByRole('button', { name: 'Klart för i dag – nästa del i morgon' });
    if (!(await later.isVisible().catch(() => false))) break;
    await later.click();
    assert(await visible(page.getByText(/nästa del i morgon/).first()), `the next part of ${moduleTitleRe} waits until tomorrow`);
    assert(await page.getByRole('button', { name: /Fortsätt: Lär dig orden/ }).isDisabled(), 'step 1 cannot continue the same day');
    const moduleUrl = page.url();
    if (onPart) await onPart(part);
    else await toDay(day + 1);
    await page.goto(moduleUrl);
    await click(/Fortsätt: Lär dig orden/);
  }
  await click('Vidare till läsningen');
  // Step 2
  await page.getByRole('heading', { level: 1 }).first().waitFor();
  if (checks) {
    await shot('03-reading');
    await page.locator('.word-link.target').last().click();
    const y = await page.evaluate(() => window.scrollY);
    assert(await visible(page.getByRole('dialog')), 'tapping a word in the text opens the dictionary sheet');
    await shot('04-reading-lookup');
    await page.getByRole('button', { name: 'Stäng' }).click();
    const y2 = await page.evaluate(() => window.scrollY);
    assert(y > 0 && Math.abs(y2 - y) < 5, `reading position is preserved after closing the sheet (${y} → ${y2})`);
  }
  await click('Jag har läst texten');
  await answerQuestions('Klar med läsningen');
  // 1.6: steps 1 and 2 complete the module; the conversation is an optional link
  assert(await visible(page.getByRole('heading', { name: 'Modulen är klar!' })), `module counts after reading (${moduleTitleRe})`);
  await click('Prata om orden (frivilligt)');
  await click('Kopiera samtalsprompt');
  const clip = await page.evaluate(() => navigator.clipboard.readText());
  if (checks) {
    assert(clip.includes('Du är min svenska samtalspartner') && clip.includes('- städa – 掃除（そうじ）する'), 'conversation prompt copied with target words');
    await shot('05-converse');
  }
  if (promptIncludes) assert(clip.includes(promptIncludes), `conversation prompt contains "${promptIncludes}"`);
  await click('Jag har genomfört samtalet');
  assert(await visible(page.getByText('Samtalet är klart!')), `conversation done (${moduleTitleRe})`);
  await click('Till startsidan');
}

/** Answers the comprehension questions (whatever is first) until `doneLabel` shows, then clicks it. */
async function answerQuestions(doneLabel) {
  for (let i = 0; i < 60; i++) {
    if (await page.getByRole('button', { name: doneLabel }).isVisible().catch(() => false)) break;
    const opt = page.locator('.option:not([disabled])').first();
    if (await opt.isVisible().catch(() => false)) { await opt.click({ timeout: 1500 }).catch(() => {}); continue; }
    const cont = page.getByRole('button', { name: 'Fortsätt', exact: true });
    if (await cont.isVisible().catch(() => false)) { await cont.click({ timeout: 1500 }).catch(() => {}); continue; }
    await page.waitForTimeout(100);
  }
  await click(doneLabel);
}

/** Walks the introduction as she would: Fortsätt in every bubble, and the tutorial module's exercises. */
async function walkIntro(p4, done) {
    const seen4 = [];
    const typed = new Map();
    const vis = (l) => l.first().isVisible().catch(() => false);
    const b4 = (name) => p4.getByRole('button', { name, exact: true });
    const tap = (l) => l.first().click({ timeout: 1500 }).catch(() => {});
    for (let i = 0; i < 700; i++) {
      if (await done(seen4)) break;
      await p4.waitForTimeout(200);
      const tour = p4.locator('.tour[data-step]');
      if (await tour.count()) {
        const id = await tour.first().getAttribute('data-step');
        if (seen4.at(-1) !== id) seen4.push(id);
        if (await done(seen4)) break;
        const next = p4.locator('.tour-bubble .btn:not(.ghost)');
        if (await next.count()) { await tap(next); continue; }
        const ring = await p4.locator('.tour-ring').boundingBox({ timeout: 300 }).catch(() => null);
        if (ring) await p4.mouse.click(ring.x + ring.width / 2, ring.y + ring.height * 0.7);
        continue;
      }
      let went = false;
      for (const label of ['Börja: Lär dig orden', 'Nästa', 'Öva på ordet', 'Vidare', 'Vidare till läsningen', 'Jag har läst texten – till frågorna', 'Klar med läsningen']) {
        if (await vis(b4(label))) { await tap(b4(label)); went = true; break; }
      }
      if (went) continue;
      if (await vis(p4.locator('.match-grid'))) {
        const word = p4.locator('.match-chip.word:not([disabled])').first();
        if (!(await vis(word))) { await tap(b4('Fortsätt')); continue; }
        const meanings = p4.locator('.match-chip.meaning:not([disabled])');
        const n = await meanings.count();
        for (let k = 0; k < n; k++) { await tap(word); await tap(meanings.nth(k)); await p4.waitForTimeout(80); if (!(await word.isVisible().catch(() => false)) || (await word.isDisabled().catch(() => true))) break; }
        continue;
      }
      if (await vis(p4.getByLabel('Ditt svar')) && !(await p4.locator('.answer-box').count())) {
        const key = (await p4.locator('.exercise').innerText()).slice(0, 80);
        const known = typed.get(key);
        await p4.getByLabel('Ditt svar').fill(known ?? 'xyz').catch(() => {});
        await tap(b4('Kontrollera'));
        if (!known && await vis(b4('Jag vet inte'))) await tap(b4('Jag vet inte'));
        await p4.waitForTimeout(300);
        if (!known) { const lemma = await p4.locator('.answer-lemma').first().innerText().catch(() => ''); if (lemma) typed.set(key, lemma.trim()); }
        continue;
      }
      const opt = p4.locator('.option:not([disabled])');
      if (await vis(opt) && !(await p4.locator('.answer-box, .feedback').count())) { await tap(opt); continue; }
      if (await vis(b4('Fortsätt'))) await tap(b4('Fortsätt'));
    }
    return seen4;
}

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
  // 1–2: first launch, placement test (skip-able) ------------------------
  await page.goto(BASE);
  await page.getByText('Välkommen till Swechan, Urara!').waitFor();
  await shot('01-welcome');
  await click('Gör ett kort nivåtest');
  await click('Börja testet');
  for (let i = 0; i < 15; i++) await click('Vet inte', { exact: true });
  assert(await visible(page.getByText('inte en officiell eller validerad CEFR-bedömning')), 'placement result shown with honest disclaimer');
  await click('Till Swechan');

  // Skipping onboarding must also work (regression: 0.1 bounced back to welcome)
  {
    const c2 = await context.browser().newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1 });
    await c2.addInitScript(introOff);
    await c2.addInitScript(tourOff);
    const p2 = await c2.newPage();
    await p2.goto(BASE);
    await skipFirstStart(p2);
    assert(await visible(p2.getByRole('heading', { name: 'Dagens repetition' })), '"Hoppa över" on the welcome screen leads to the home screen');
    await p2.context().close();
  }

  // 1.20.15: the introduction is released – the parcel at the first start on Christmas Eve, in Japanese, and never
  // again by itself. If the app is closed in the middle, the next start goes on from the same step.
  {
    const c4 = await context.browser().newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, reducedMotion: 'reduce', locale: 'sv-SE', timezoneId: 'Europe/Stockholm' });
    const p4 = await c4.newPage();
    await p4.clock.install({ time: new Date('2026-12-24T15:30:00+01:00') });
    const restart = async () => { await p4.goto(BASE); await p4.reload(); };
    await p4.goto(BASE);
    await p4.getByRole('button', { name: 'Öppna paketet' }).click();
    await p4.getByRole('button', { name: /Öppna din julklapp/ }).click();
    await p4.locator('.tour[data-step="hello"]').waitFor();
    assert((await p4.locator('.tour-main[lang="ja"]').count()) === 1, '1.20: the bubble speaks Japanese');
    assert((await p4.locator('.tour-bubble button').count()) === 1 && (await p4.locator('.tour-bubble button').innerText()) === 'Fortsätt', "1.20.15: the bubble's only button is Fortsätt (no Skippa tutorial, no SV switch)");
    await restart();
    await p4.locator('.tour[data-step="hello"]').waitFor();
    assert((await p4.getByRole('button', { name: 'Öppna paketet' }).count()) === 0, '1.20.15: an interrupted introduction goes on at the next start, without the parcel');
    // The overview (act 1), the whole tutorial module with its pauses (act 2), and on to act 3.
    const seen4 = await walkIntro(p4, (seen) => seen.at(-1) === 'today');
    assert(seen4.slice(0, 6).join(',') === 'hello,day,tabs,face,tutorial,module-steps', `1.20: the overview is four steps, then the tutorial module (${seen4.slice(0, 6).join(', ')})`);
    for (const k of ['card-speak', 'choice', 'answer', 'match', 'frame-menu-items', 'typed', 'letter-word', 'questions', 'talk']) assert(seen4.includes(k), `1.20.1: the tutorial module pauses at ${k}`);
    assert(seen4.at(-1) === 'today', `1.20.1: after the module the tour goes on with the rest of the app (${seen4.at(-1)})`);
    const cards4 = await p4.evaluate(() => new Promise((res) => { const r = indexedDB.open('swechan'); r.onsuccess = () => { const q = r.result.transaction('cards').objectStore('cards').getAll(); q.onsuccess = () => res(q.result.map((c) => c.senseId).sort()); }; }));
    assert(cards4.join(',') === 's.god-jul.1,s.jag-älskar-dig.1,s.välkommen-hem.1', `1.20.1: the three words of the tutorial module are review cards (${cards4.join(', ')})`);
    // 1.20.3: nothing skips the rest; it is walked to its end, the first module.
    const rest4 = await walkIntro(p4, async (seen) => seen.includes('start') && !(await p4.locator('.tour[data-step]').count()));
    assert(rest4.at(-1) === 'start', `1.20.3: the rest of the introduction is walked with Fortsätt to its last step (${rest4.at(-1)})`);
    // The end of the tour is saved (meta 'tour'); then a new start shows neither the parcel nor a bubble.
    const savedTour = () => p4.evaluate(() => new Promise((res) => { const r = indexedDB.open('swechan'); r.onsuccess = () => { const q = r.result.transaction('meta').objectStore('meta').get('tour'); q.onsuccess = () => { r.result.close(); res(q.result?.value ?? null); }; }; }));
    let ended4 = await savedTour();
    for (let i = 0; i < 20 && ended4?.active !== false; i++) { await p4.waitForTimeout(100); ended4 = await savedTour(); }
    assert(ended4?.active === false && !!ended4.doneAt, `1.20.15: the end of the introduction is saved (${p4.url()}, ${JSON.stringify(ended4)})`);
    await restart();
    await p4.getByRole('heading', { name: 'Dagens repetition' }).waitFor();
    await p4.waitForTimeout(1500);
    const again4 = await p4.locator('.tour[data-step]').evaluateAll((els) => els.map((e) => e.getAttribute('data-step')));
    const parcel4 = await p4.getByRole('button', { name: 'Öppna paketet' }).count();
    assert(again4.length === 0 && parcel4 === 0, `1.20.15: the introduction is not shown again after it has ended (steps: ${again4.join(',')}; parcels: ${parcel4}; ${JSON.stringify(await savedTour())})`);
    // 1.20.2: the help page shows one part again – station 6 is three steps and then ends.
    await p4.goto(`${BASE}#/help`);
    await p4.getByRole('button', { name: /^Repetition/ }).click();
    const seen5 = [];
    for (let i = 0; i < 12; i++) {
      await p4.waitForTimeout(900);
      const tour = p4.locator('.tour[data-step]');
      if (!(await tour.count())) break;
      seen5.push(await tour.first().getAttribute('data-step'));
      const next = p4.locator('.tour-bubble .btn:not(.ghost)');
      if (await next.count()) { await next.first().click({ timeout: 1500 }).catch(() => {}); continue; }
      const ring = await p4.locator('.tour-ring').boundingBox({ timeout: 300 }).catch(() => null);
      if (ring) await p4.mouse.click(ring.x + ring.width / 2, ring.y + ring.height * 0.7);
    }
    assert([...new Set(seen5)].join(',') === 'review-tab,review,review-more', `1.20.2: Hjälp shows one station again and stops (${[...new Set(seen5)].join(', ')})`);
    await c4.close();
  }

  // 1.19 (julklappen): on Christmas Eve the first start is a present, then the guided tour to the first module.
  {
    const c3 = await context.browser().newContext({ ...devices['iPhone 13'], deviceScaleFactor: 1, locale: 'sv-SE', timezoneId: 'Europe/Stockholm' });
    await c3.addInitScript(introOff);
    const p3 = await c3.newPage();
    await p3.clock.install({ time: new Date('2026-12-24T15:30:00+01:00') });
    await p3.goto(BASE);
    await p3.getByRole('button', { name: 'Öppna paketet' }).click();
    assert((await p3.getByText('Gör ett kort nivåtest').count()) === 0, '1.19: no placement test at the first start');
    await p3.clock.runFor(1500);
    await p3.getByRole('button', { name: /Öppna din julklapp/ }).click();
    const seen = await walkIntro(p3, async (seen) => seen.includes('start') && !(await p3.locator('.tour[data-step]').count()));
    assert(seen.includes('tutorial') && seen.includes('subjects-swipe') && seen.includes('menu-rows') && seen.includes('dict') && seen.includes('backup') && seen.at(-1) === 'start', `1.19: the tour goes through every stop (${seen.join(', ')})`);
    await p3.clock.runFor(1500);
    assert(/#\/module\/.+\/learn/.test(p3.url()), `1.19: the tour ends in the first module (${p3.url()})`);
    await c3.close();
  }

  // 3–4: home with streak + two tasks ------------------------------------
  await homeReady();
  assert(await visible(page.getByText('Börjar när du har lärt dig dina första ord')), 'day 1: no review material → review counts as done');
  assert(await visible(page.getByLabel(/streak: 0 dagar/i)), 'streak starts at 0');
  await shot('02-home-day1');
  // 1.17 (del 2, punkt 9): the home screen is the day's routine – no stig; Urara's face opens her menu.
  assert((await page.getByRole('region', { name: 'Stigen' }).count()) === 0, '1.17: the home screen has no stig');
  assert(await visible(page.locator('.day-card [data-part="module"]').getByText('Börja')), '1.18: the day\'s card has one "Börja", for the module on day 1');
  assert((await page.locator('.day-card .today-go').count()) === 1, '1.18: exactly one button on the day\'s card');
  // 1.18.8 (val 9): Urara's face opens her own page instead of a drawer.
  await page.getByRole('button', { name: /^Uraras sida/ }).click();
  assert(await visible(page.getByRole('list', { name: 'Uraras meny' }).getByRole('link', { name: /Inställningar/ })), '1.18.8: Urara\'s page has Statistik, Kapitel och pokaler, Inställningar');
  assert(await visible(page.getByRole('list', { name: 'Dina siffror' })), '1.18.8: Urara\'s page shows the numbers');
  await shot('02a-urara-page');
  await page.getByRole('button', { name: 'Tillbaka' }).click();
  await homeReady();
  // 1.7 (etapp 4), 1.17: the stig is in Kurser – the recommended module, and a coming module's menu
  await page.getByRole('navigation', { name: 'Huvudnavigering' }).getByRole('link', { name: 'Kurser' }).click();
  {
    const pathRegion = page.getByRole('region', { name: 'Stigen' });
    assert(await visible(pathRegion.getByRole('button', { name: /Vardagssvenska, rekommenderad i dag$/ })), 'Kurser: the stig shows the recommended module in Vardagssvenska');
    assert((await pathRegion.getByRole('button', { name: /, (Grundsvenska|Universitet)/ }).count()) === 0, 'the Vardagssvenska stig has no university modules');
    await pathRegion.getByRole('button', { name: /Vardagssvenska, kommande$/ }).first().click();
    const sheet = page.getByRole('dialog');
    assert(await visible(sheet.getByText('Förhandsord')), 'a coming module opens its sheet with fore-words');
    assert(await visible(sheet.getByRole('button', { name: 'Lägg i Min kö' })), 'the sheet offers Min kö');
    await shot('02b-module-sheet');
    await sheet.getByRole('button', { name: 'Stäng' }).click();
    // 1.17 (punkt 1), 1.17.1 (S1): the page scrolls the whole stig – there is no scroller inside the page.
    assert(await page.locator('.path-panel.page .path-scroll').first().evaluate((el) => getComputedStyle(el).overflowY === 'visible'), '1.17.1: the stig has no scroller of its own');
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(250);
    const lastTitle = await page.evaluate(() => document.querySelector('.path-step:last-child .path-label strong')?.textContent ?? '');
    assert((await page.locator('.path-canvas').first().evaluate((el) => parseInt(el.style.height, 10))) > 20000 && lastTitle.length > 0, `1.17: the Vardagssvenska stig scrolls to its far end (${lastTitle})`);
    // A finger on the stig scrolls the page, all the way down to the first module.
    const box = await page.locator('.path-canvas').first().boundingBox();
    await page.mouse.move(195, Math.max(200, Math.min(600, (box?.y ?? 300) + 100)));
    const before = await page.evaluate(() => window.scrollY);
    await page.mouse.wheel(0, 1500);
    await page.waitForTimeout(250);
    assert((await page.evaluate(() => window.scrollY)) > before + 1000, '1.17.1: scrolling on the stig moves the page');
    await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
    await page.waitForTimeout(250);
    const firstSeen = await page.evaluate(() => { const el = document.querySelector('.path-step:first-child'); const r = el?.getBoundingClientRect(); return !!r && r.bottom > 0 && r.top < window.innerHeight; });
    assert(firstSeen, '1.17.1: the bottom of the page shows the first module of the stig');
    await tallSurfaces('Kurser');
    // 1.17.2: the stig is drawn again seldom – count the changes to the page while scrolling 4 000 px.
    const changes = await page.evaluate(async () => {
      window.scrollTo(0, Math.floor(document.documentElement.scrollHeight / 2));
      await new Promise((r) => setTimeout(r, 300));
      let n = 0;
      const mo = new MutationObserver((l) => { for (const m of l) n += m.addedNodes.length + m.removedNodes.length; });
      mo.observe(document.querySelector('.path-canvas'), { childList: true, subtree: true });
      for (let i = 0; i < 100; i++) { window.scrollBy(0, -40); await new Promise((r) => requestAnimationFrame(() => r(0))); }
      await new Promise((r) => setTimeout(r, 300));
      mo.disconnect();
      return n;
    });
    log(`stig scroll: ${changes} nodes added or removed per 4 000 px (${Math.round(changes / 4)} per 1 000 px)`);
    // 1.18.4: 120 → 160. The old figure (about 90) was low because the stig fell behind a fast scroll and left
    // empty stretches (produktägarens skärmbilder 2026-12-18); it now always draws what comes on screen. The
    // frame time below is the real check of the cost, and it is unchanged (median 16 ms).
    assert(changes / 4 < 160, `1.17.2: scrolling 1 000 px changes few nodes on the stig (${Math.round(changes / 4)})`);
    // 1.17.1: smooth scrolling. With the CPU slowed down four times, a frame takes under 20 ms (median).
    const cdp = await context.newCDPSession(page);
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    await page.evaluate(() => window.scrollTo(0, Math.floor(document.documentElement.scrollHeight / 2)));
    await page.waitForTimeout(300);
    const frames = await page.evaluate(() => new Promise((done) => {
      const ts = []; let n = 0;
      const tick = (t) => { ts.push(t); window.scrollBy(0, n++ % 120 < 60 ? -40 : 40); if (ts.length < 120) requestAnimationFrame(tick); else done(ts.slice(1).map((x, i) => x - ts[i]).sort((a, b) => a - b)); };
      requestAnimationFrame(tick);
    }));
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 1 });
    await cdp.detach();
    const fMedian = frames[Math.floor(frames.length / 2)];
    log(`stig scroll at 4x CPU throttle (ms/frame): median ${fMedian.toFixed(1)}, p90 ${frames[Math.floor(frames.length * 0.9)].toFixed(1)}`);
    assert(fMedian < 20, `1.17.1: scrolling the stig is smooth (median ${fMedian.toFixed(1)} ms per frame at 4x CPU throttle)`);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(250);
    await shot('02c-kurser-stig-top');
  }
  await page.getByRole('navigation', { name: 'Huvudnavigering' }).getByRole('link', { name: 'Hem' }).click();
  await homeReady();

  // 5–15: day 1 – the first part of module A (1.6: at most ten new words a day) --------------------
  await startModule();
  // 1.10: the first module is a ten-word module (Vardag 1) and fits in one day; the day checks below run
  // after the first day part of a longer module, or after the whole ten-word module
  let partDone = false;
  const dayOneAndTwo = async () => {
      // 18–19: a day part counts for the day
      await page.goto(BASE);
      assert(await visible(page.getByText('Dagen är klar')), 'day 1 is complete after the first part of the module');
      assert(await visible(page.getByLabel(/Streak: 1 dag$/)), 'streak is 1 after day 1');
      await shot('06-home-day1-done');
      // 21: persists after closing the app
      await page.reload();
      await homeReady();
      assert(await visible(page.getByLabel(/Streak: 1 dag$/)), 'progress survives reload');
      // 20: next day – review the first part's words, then the rest of the module
      await toDay(3, { greet: true });
      // 1.17 (del 2): the first open of a new day greets with Jonathan's welcome
      assert(await visible(page.getByRole('heading', { name: /, Urara!$/ })), '1.17: the daily greeting is the first screen of a new day');
      await shot('06b-greeting');
      await click('Till dagens pass');
      await homeReady();
      assert(await visible(page.locator('.day-part').filter({ hasText: 'att repetera' }).getByText(/^\d+ ord$/)), 'day 2: review of yesterday\'s words (1.3: what is due, one card per word)');
      await shot('07-home-day2');
      await startReview();
      await runExercises('Dagens repetition är klar!');
      await shot('08-review-done');
      await click('Till startsidan');
      // 1.5 (Q3): the review alone completes the day.
      assert(await visible(page.getByText('Dagen är klar')), 'day 2 is complete after the review alone');
      assert(await visible(page.getByLabel(/Streak: 2 dagar/)), 'streak is 2 after day 2');
      // 1.6 (etapp 3): no earlier text yet, so no text review
      if (partDone) assert(!(await page.locator('.day-card').getByText(/Dagens text/).isVisible().catch(() => false)), 'no text review before a text has been read');
  };
  await doModule('Hemmet', { checks: true, onPart: async () => { partDone = true; await dayOneAndTwo(); } });
  if (!partDone) {
    await page.goto(BASE);
    await dayOneAndTwo();
  }
  assert(await visible(page.getByLabel(/Streak: 2 dagar/)), 'finishing the module does not count the day twice');

  // 1.6 (etapp 1): after a Vardagssvenska module the recommended module is in Universitetsord
  await toDay(4);
  assert(await visible(page.locator('.day-card').getByText(/^Grundsvenska ·/)), 'day 3: the recommended module is in Grundsvenska, under its own name (1.19)');
  await shot('07b-home-university-day');
  // 1.17 (del 2): in Kurser the Vardagssvenska stig waits at its next module; the blue card leads to the university stigar
  await page.goto(`${BASE}#/explore`);
  assert(await visible(page.getByRole('region', { name: 'Stigen' }).getByRole('button', { name: /Vardagssvenska, nästa på stigen$/ })), 'day 3: the Vardagssvenska stig waits at its next module');
  await page.locator('button.system-bar.universitet').click();
  assert(await visible(page.getByRole('tablist', { name: 'Universitetets stigar' })), '1.18.1: the Universitet button opens the university pages in place');
  // 1.18.10 (produktägaren: bygg om svepet): the university pages are the browser's own sideways scroller with scroll
  // snap; each page scrolls its stig in its own box, and "Nästa modul" leads back to Urara.
  {
    const pager = page.locator('.uni-pager');
    await page.locator('#uni-page').getByRole('region', { name: 'Stigen' }).waitFor();
    await page.waitForTimeout(800);
    assert((await page.locator('.uni-pager > .uni-page').count()) === 3, '1.18.10: the three university pages are drawn side by side');
    const fits = await page.evaluate(() => document.documentElement.scrollHeight - window.innerHeight);
    assert(fits <= 120, `1.18.10: the pager fits the screen, the window hardly scrolls (${fits} px)`);
    const box = await pager.boundingBox();
    let jumpShown = false;
    for (let i = 0; i < 3 && !jumpShown; i++) {
      await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
      await page.mouse.wheel(0, -8000);
      await page.waitForTimeout(600);
      jumpShown = await visible(page.getByRole('button', { name: 'Till nästa modul' }), 3000);
    }
    assert(await visible(page.locator('button.system-bar.vardag')) && await visible(page.getByRole('button', { name: 'Sök moduler, ämnen och ord' })), '1.18.1: the stig buttons and the tools stay at the top while scrolling');
    assert(jumpShown, '1.18.1: "Nästa modul" appears when Urara is off the screen');
    await page.getByRole('button', { name: 'Till nästa modul' }).click();
    await page.waitForTimeout(900);
    const uniStig = page.locator('#uni-page.tone-stem').getByRole('region', { name: 'Stigen' });
    assert(await visible(uniStig.getByRole('button', { name: /nästa på stigen$/ })), '1.17.2: STEM is one stig with its next module');
    assert(!(await page.getByRole('button', { name: 'Till nästa modul' }).isVisible().catch(() => false)), '1.18.10: "Nästa modul" goes away when Urara is back');
    assert((await page.locator('.stig-columns').count()) === 0, '1.17.2: no columns inside STEM');
    await shot('07c-university-stig');
    await tallSurfaces('Universitet');
    await page.getByRole('tab', { name: /Samhälle/ }).click();
    await page.waitForTimeout(900);
    assert((await page.locator('#uni-page.tone-samhalle').count()) === 1, '1.17.2: the Samhälle tab shows its page');
    assert(await pager.evaluate((el) => Math.abs(el.scrollLeft - 2 * el.clientWidth) < 2), '1.18.10: the dot scrolls the pager to Samhälle');
    assert(await visible(page.locator('#uni-page.tone-samhalle').getByRole('region', { name: 'Stigen' }).getByRole('button', { name: /nästa på stigen$/ })), '1.17.2: Samhälle is one stig with its next module');
    await shot('07d-university-samhalle');
    // A sideways swipe (here the wheel) snaps to the neighbouring page, which is already drawn.
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.mouse.wheel(-200, 0);
    await page.waitForTimeout(900);
    assert((await page.locator('#uni-page.tone-humaniora').count()) === 1, '1.18.1: swiping right from Samhälle shows Humaniora');
    assert(await pager.evaluate((el) => Math.abs(el.scrollLeft - el.clientWidth) < 2), '1.18.10: the swipe snaps to a whole page');
    await page.getByRole('button', { name: /^Grundsvenska: / }).click();
    assert(await visible(page.getByRole('region', { name: 'Stigen' }).getByRole('button', { name: /, Grundsvenska, (nästa på stigen|rekommenderad i dag)$/ })), '1.16: Grundsvenska is drawn as a stig of its own');
    await page.getByRole('region', { name: 'Stigen' }).getByRole('button', { name: /(nästa på stigen|rekommenderad i dag)$/ }).click();
    const menu = page.getByRole('dialog');
    assert(await visible(menu.getByRole('button', { name: 'Mer om modulen' })), '1.16: a module on a stig opens the module menu');
    await menu.getByRole('button', { name: 'Mer om modulen' }).click();
    await page.getByRole('button', { name: 'Tillbaka' }).click();
    await page.getByRole('heading', { name: 'Kurser', level: 1 }).waitFor();
    await page.getByRole('button', { name: /^Vardagssvenska, / }).click();
    assert(await visible(page.getByRole('region', { name: 'Stigen' }).getByRole('button', { name: /Vardagssvenska, nästa på stigen$/ })), '1.16: the Vardagssvenska card draws its stig again');
  }
  await page.goto(BASE);
  await homeReady();
  await startReview();
  await runExercises('Dagens repetition är klar!');
  await click('Till startsidan');
  // 1.6 (etapp 3): the text review comes after the word review
  // 1.18.8 (val 1): the text questions are in the Repetition tab, not on the home screen.
  assert(!(await page.locator('.day-card').getByText(/Dagens text/).isVisible().catch(() => false)), '1.18.8: no text row on the home screen');
  await page.getByRole('navigation', { name: 'Huvudnavigering' }).getByRole('link', { name: 'Repetition' }).click();
  await page.getByRole('link', { name: 'Dagens textfrågor' }).click();
  await page.getByRole('heading', { level: 1 }).first().waitFor();
  await shot('08a-text-review');
  await click(/Jag har läst texten/);
  await answerQuestions('Klar med textrepetitionen');
  assert(await visible(page.getByText('Textrepetitionen är klar!')), 'the text review is done after three questions');
  await click('Till startsidan');
  await page.getByRole('navigation', { name: 'Huvudnavigering' }).getByRole('link', { name: 'Repetition' }).click();
  assert(await visible(page.getByRole('link', { name: 'Dagens textfrågor' }).getByText(/3 av 3 frågor/)), '1.18.8: the Repetition tab shows the day\'s text questions as done');
  await page.goto(BASE);
  await homeReady();
  await startModule();
  await doModule('Ordklasser');

  // 1.17 (D2): Statistik opens from Urara's menu; switching tabs glides without errors.
  await page.goto(BASE);
  await homeReady();
  await page.getByRole('button', { name: /^Uraras sida/ }).click();
  await page.getByRole('list', { name: 'Uraras meny' }).getByRole('link', { name: /Statistik/ }).click();
  assert(await visible(page.getByRole('heading', { name: 'Statistik' })), 'Statistik tab opens');
  await shot('08b-stats');

  // Explore + dictionary tabs -------------------------------------------------
  await page.getByRole('link', { name: 'Kurser' }).click();
  await openSearch();
  await page.getByLabel('Global sökning').fill('分子');
  assert(await visible(page.getByText('molekyl', { exact: true })), 'global search finds Swedish word from Japanese kanji');
  await page.getByRole('link', { name: 'Ordbok' }).click();
  await page.getByLabel('Sök i ordboken').fill('molekylerna');
  assert(await visible(page.getByRole('button', { name: /molekyl/ }).first()), 'dictionary finds lemma from inflected form');
  await shot('09-dictionary');

  // 1.17 del 3 (punkt 11–12): the picture on the word card, "Välj ord", Mina listor and "Öva på listan" ------------
  await page.getByRole('button', { name: /molekyl/ }).first().click();
  assert(await visible(page.getByTestId('entry-picture')), '1.17: the dictionary word card shows the picture of the word');
  await shot('09a-entry-picture');
  // 1.18 del 3 (P8): an own note on the word, from its buttons.
  await click('Anteckning', { exact: true });
  await page.getByLabel('Din anteckning om ordet').fill('Liten del av ett ämne');
  await click('Spara anteckningen');
  assert(await visible(page.getByText('Liten del av ett ämne')), '1.18: the note is shown on the word');
  await page.goto(`${BASE}#/dictionary`);
  await page.getByLabel('Sök i ordboken').fill('');
  // 1.18 del 3 (U10): the dictionary opens on the search, with the A–Ö list behind a button.
  assert(await visible(page.getByRole('button', { name: /Bläddra A–Ö/ })), '1.18: the A–Ö list is behind a button');
  assert(await visible(page.getByText('Senast uppslagna')), '1.18: the recent lookups are on the dictionary start');
  await shot('09a2-dictionary-start');
  await click('Välj ord');
  for (const w of ['molekyl', 'atom']) {
    await page.getByLabel('Sök i ordboken').fill(w);
    await page.getByRole('list', { name: 'Sökresultat' }).getByRole('button', { name: new RegExp(`^${w}`) }).first().click();
  }
  assert(await visible(page.getByText('2 ord valda')), '1.17: two words are chosen in the dictionary');
  await shot('09b-select');
  await click('Spara som lista');
  await page.getByLabel('Listans namn').fill('Kemi');
  await click('Spara i Mina listor');
  assert(await visible(page.getByRole('list', { name: 'Orden i listan' })), '1.17: the saved list opens with its words');
  await shot('09c-list');
  await click('Öva på listan');
  assert(await visible(page.getByRole('button', { name: 'Pausa' }), 15000), '1.17: "Öva på listan" starts a session');
  await shot('09d-list-practice');
  await click('Pausa');
  await page.goto(BASE);
  await homeReady();
  await page.getByRole('button', { name: /^Uraras sida/ }).click();
  await page.getByRole('list', { name: 'Uraras meny' }).getByRole('link', { name: /Mina listor/ }).click();
  assert(await visible(page.getByRole('list', { name: 'Mina listor' }).getByText('Kemi')), '1.17: Mina listor in Urara\'s menu has the list');
  assert(await visible(page.getByText('Fortsätt öva')), '1.17: the paused round can be continued');

  // 1.21: a word that is missing is written down, and a word is learned at once from the plus of a search hit --------
  await page.goto(`${BASE}#/dictionary`);
  await page.getByLabel('Sök i ordboken').fill('qqqxyz');
  await page.getByRole('button', { name: /Skriv upp ”qqqxyz”/ }).click();
  await page.goto(`${BASE}#/dictionary/missing`);
  assert((await page.getByLabel('Ord som saknas i ordboken').inputValue()) === 'qqqxyz', '1.21: the missing word is written down');
  assert(await visible(page.getByRole('button', { name: 'Kopiera och radera' })), '1.21: the missing words can be copied and cleared');
  await shot('09e-missing-words');
  await page.goto(`${BASE}#/dictionary`);
  await page.getByLabel('Sök i ordboken').fill('atom');
  await page.getByRole('list', { name: 'Sökresultat' }).getByRole('button', { name: 'Lär dig atom', exact: true }).click();
  assert(await visible(page.getByRole('list', { name: 'Betydelser av atom' })), '1.21: the plus of a hit shows the meanings of the word');
  await shot('09f-learn-now-sheet');
  await click('Lär dig ordet nu');
  assert(await visible(page.getByRole('button', { name: 'Pausa' }), 15000), '1.21: "Lär dig ordet nu" starts the practice at once');
  await shot('09g-learn-now');
  await click('Pausa');
  assert(await visible(page.getByText('Fortsätt öva')), '1.21: leaving the round goes back to the dictionary');
  await page.goto(`${BASE}#/lists`);
  assert(await visible(page.getByRole('list', { name: 'Mina listor' }).getByText('Ord jag vill kunna')), '1.21: the standing list is in Mina listor');
  await page.goto(`${BASE}#/lists/list.wanted`);
  assert(await visible(page.getByRole('list', { name: 'Orden i listan' }).getByText('atom', { exact: true })), '1.21: the word learned now is in Ord jag vill kunna');
  await shot('09h-wanted-list');
  // leave the dictionary as the later steps expect it: no search text
  await page.goto(`${BASE}#/dictionary`);
  await page.getByLabel('Sök i ordboken').fill('');

  // Etapp 11: the university view, choosing a focus, and a module outside the order ----------------
  await page.goto(`${BASE}#/courses/universitet`);
  assert(await visible(page.getByRole('tablist', { name: 'Universitetets stigar' })), 'Universitet shows its paths as pages');
  await page.getByRole('button', { name: /^Fokus: / }).click();
  await page.getByRole('radio', { name: /Humaniora/ }).click();
  await click('Spara');
  assert(await visible(page.locator('.uni-dot-star').first()), 'the focus path is marked');
  await page.goto(`${BASE}#/courses/universitet/stig/stem`);
  assert(await visible(page.getByRole('tab', { name: /STEM/, selected: true })) && (await page.getByRole('list', { name: 'Kurser' }).count()) === 0, '1.17.2: a path opens its one stig, without courses');
  await page.goto(`${BASE}#/module/m.kvantmekanikens-grundideer`);
  assert(await visible(page.getByText('Utanför ordningen').first()), 'a module far ahead says it is outside the order');
  assert(await visible(page.getByText('Rekommenderad före denna').first()), 'and lists the modules recommended before it');
  await shot('10-outside-order');

  // 1.19: the same rule as in Kurser (1.17.2) on the other long pages: nothing painted is taller than 4 000 px.
  for (const [hash, where] of [['#/stats', 'Statistik'], ['#/lists', 'Mina listor'], ['#/settings', 'Inställningar']]) {
    await page.goto(`${BASE}${hash}`);
    await page.waitForTimeout(400);
    await tallSurfaces(where);
  }
  await page.goto(`${BASE}#/dictionary`);
  const browseAll = page.getByRole('button', { name: /Bläddra A–Ö/ });
  if (await visible(browseAll)) await browseAll.click();
  await page.getByRole('list', { name: 'Orden A–Ö', exact: true }).waitFor({ timeout: 15000 });
  await tallSurfaces('Ordbok A–Ö');

  // 22: export -----------------------------------------------------------------
  await page.goto(`${BASE}#/settings`);
  const [dl] = await Promise.all([page.waitForEvent('download'), click('Spara säkerhetskopia')]);
  const file = await dl.path();
  const backup = JSON.parse(fs.readFileSync(file, 'utf8'));
  assert(backup.format === 'swechan-backup' && backup.backupVersion === 7 && Array.isArray(backup.data.rewards) && backup.data.wordLists?.length === 2 && backup.data.wordLists.some((l) => l.id === 'list.wanted') && backup.data.cards.length >= 15 && backup.data.dailySessions.length >= 3 && backup.data.textReviews.length >= 1, `export contains progress and the text review (cards ${backup.data.cards.length}, days ${backup.data.dailySessions.length}, text reviews ${backup.data.textReviews.length}; 1.10: a ten-word module, 11c: and a five-word module in Grundsvenska; 1.11: rewards)`);

  // 1.18 del 5 (Ö10, Ö6): the backup is shown before anything is replaced, and the study data can be exported.
  await page.locator('input[type="file"][accept*="json"]').setInputFiles(file);
  const preview = page.getByRole('region', { name: 'Säkerhetskopians innehåll' });
  assert(await visible(preview.getByText(`${backup.data.cards.length} ord i repetitionen`)), '1.18: the import shows what the backup holds first');
  await shot('22b-backup-preview');
  await preview.getByRole('button', { name: 'Avbryt' }).click();
  const [sd] = await Promise.all([page.waitForEvent('download'), click(/Exportera studiedata/)]);
  const study = JSON.parse(fs.readFileSync(await sd.path(), 'utf8'));
  assert(study.format === 'swechan-studiedata-1' && study.answers > 0 && study.perWord.length > 0, `1.18: the study data has answers per word (${study.answers})`);
  assert(await visible(page.getByText('Semesterläge').first()), '1.18: vacation mode is in Settings');

  // 0.4 phase F: the catalog menu ------------
  await toDay(day + 1);
  await page.goto(`${BASE}#/explore`);
  await toTopics();
  await page.getByRole('link', { name: /Vardag & hem/ }).first().click();
  await page.getByRole('link', { name: /Mat & måltider/ }).first().click();
  await page.getByRole('link', { name: /Matlagningens verb/ }).first().click();
  assert(await visible(page.getByRole('link', { name: /Skära och hacka/ })), 'catalog menu shows the published module in its topic group');
  assert((await page.locator('main a.list-item').count()) <= 8, 'topic group menu has at most 8 choices');
  // From 0.66 every catalog entry is published (Naturupplevelser & reseliv, R08-A06, was the last planned area). The
  // planned-entry view is covered by Explore.test.tsx with a filtered mapping; here the former example is startable.
  await page.goto(`${BASE}#/explore`);
  await toTopics();
  await page.getByRole('link', { name: /Kultur & fritid/ }).first().click();
  await page.getByRole('link', { name: /Naturupplevelser & reseliv/ }).first().click();
  await page.getByRole('link', { name: /Friluftsliv/ }).first().click();
  await page.getByRole('link', { name: /^Vandringsutrustning/ }).first().click();
  await page.getByRole('button', { name: /Börja: Lär dig orden/ }).waitFor({ timeout: 15000 });
  assert(!(await page.getByText('Planerad').first().isVisible().catch(() => false)), 'the last catalog area is published, not planned');
  await page.goto(`${BASE}#/explore`);
  await toTopics();
  await page.getByRole('link', { name: /Vardag & hem/ }).first().click();
  await page.getByRole('link', { name: /Mat & måltider/ }).first().click();
  await page.getByRole('link', { name: /Råvaror & skafferi/ }).first().click();
  await page.getByRole('link', { name: /Vanliga grönsaker/ }).first().click();
  await shot('10-module-gronsaker');
  await page.getByRole('button', { name: /Börja: Lär dig orden/ }).waitFor({ timeout: 15000 }); // CI is slower than local runs
  assert(await visible(page.getByText(/Vardagssvenska · /)), 'the module page shows its system and track');
  await doModule('Vanliga grönsaker', { promptIncludes: '- potatis – じゃがいも' });
  await page.goto(`${BASE}#/explore`);
  await openSearch();
  await page.getByLabel('Global sökning').fill('Skära och hacka');
  await page.getByRole('link', { name: /Skära och hacka/ }).first().click();
  assert(await visible(page.getByRole('button', { name: /Börja: Lär dig orden/ })), 'another module is found by search and can be started');
  await toDay(day + 1);
  await page.goto(BASE);
  await startReview();
  await runExercises('Dagens repetition är klar!');
  await page.goto(`${BASE}#/settings`);
  const [dl2] = await Promise.all([page.waitForEvent('download'), click('Spara säkerhetskopia')]);
  const backup2 = JSON.parse(fs.readFileSync(await dl2.path(), 'utf8'));
  const newCards = backup2.data.cards.filter((c) => ['s.potatis.1', 's.morot.1', 's.lök.1'].includes(c.senseId));
  assert(newCards.length >= 3, `words from the new module became review cards (${newCards.length})`);
  assert(backup2.data.reviewEvents.some((e) => e.date === isoDay()), 'the last day\'s review completed with events');

  // Kvalitetsplanen A3: time from "next" to a visible picture in a module whose words come from many
  // picture chunks (Matematik & naturvetenskap). Budget: median under 150 ms once the session has
  // preloaded its pictures.
  await page.goto(`${BASE}#/module/${encodeURIComponent('m.arbete-och-energi')}`);
  await click(/Börja: Lär dig orden|Fortsätt: Lär dig orden/);
  await page.getByRole('button', { name: 'Nästa', exact: true }).first().waitFor();
  await page.waitForTimeout(2500); // the learner reads the first card; preloading runs meanwhile
  const timings = [];
  for (let i = 0; i < 6; i++) {
    // 1.0: every intro is followed by its question; time "Öva på ordet"/"Nästa" → the next screen.
    const next = page.getByRole('button', { name: /^(Nästa|Öva på ordet)$/ }).first();
    if (!(await next.isVisible().catch(() => false))) break;
    await page.evaluate(() => { document.querySelectorAll('main *').forEach((e) => e.setAttribute('data-old', '1')); window.__t0 = performance.now(); });
    await next.click();
    const h = await page.waitForFunction(() => {
      // 1.4.3: a new part of the same word card may have no buttons of its own; its section is always new.
      const fresh = document.querySelector('main button:not([data-old]), main .intro-part:not([data-old])');
      if (!fresh) return false;
      const img = document.querySelector('main .word-image:not([data-old])');
      return !img || !img.classList.contains('loading') ? performance.now() - window.__t0 : false;
    }, null, { timeout: 8000 });
    timings.push(Math.round(await h.jsonValue()));
    await page.waitForTimeout(600);
  }
  timings.sort((a, b) => a - b);
  const median = timings[Math.floor(timings.length / 2)];
  log(`next card → picture (ms): ${timings.join(', ')}; median ${median}`);
  assert(timings.length >= 3 && median < 150, `a card's picture is visible within 150 ms of "next" (median ${median} ms)`);

  // 1.18 del 4 (R4): the quick round on learned words, from Repetition.
  await page.goto(`${BASE}#/review`);
  await page.getByRole('button', { name: /Snabbrunda på 60 sekunder/ }).click();
  await click('Börja', { exact: true });
  assert(await visible(page.getByText(/^\d+ s$/)), '1.18: the quick round counts down');
  assert(await visible(page.locator('.option, .gender-btn, .match-grid').first()), '1.18: the quick round shows a question');
  await shot('10-quick-round');
  await page.goto(BASE);

  const relevantErrors = errors.filter((e) => !/favicon|speechSynthesis/i.test(e));
  assert(relevantErrors.length === 0, `no console/page errors (${relevantErrors.join(' | ')})`);
  console.log('\nE2E ACCEPTANCE FLOW PASSED');
} catch (e) {
  await shot('zz-failure').catch(() => {});
  console.error(e);
  console.error('page errors:', errors);
  // 1.20.4: what the screen showed when the flow stopped (CI keeps no screenshots), so a failure that only
  // happens there can be read from the log.
  console.error('at:', page.url());
  console.error('screen:', await page.evaluate(() => document.body.innerText.replace(/\s+/g, ' ').slice(0, 900)).catch((x) => `unreadable (${x})`));
  console.error('day:', await page.evaluate(() => new Date().toISOString()).catch(() => '?'));
  process.exitCode = 1;
} finally {
  await browser.close();
  server.kill('SIGKILL');
  process.exit(process.exitCode ?? 0);
}
