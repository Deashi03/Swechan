/**
 * 1.21.1: the answer box must never hide what the learner wrote or chose (produktägaren 30 december). Opens
 * scripts/answerbox/ on the dev server in iPhone SE and iPhone 17 size and answers three exercises of every type.
 * After each message it fails if the learner's own answer cannot be read, either in the message or uncovered in the
 * exercise. ANSWERS_SHOTS=dir saves a screenshot of every message.
 */
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }
const { chromium } = playwright;

const PORT = 5198;
const SHOTS = process.env.ANSWERS_SHOTS;
const server = spawn(process.execPath, ['node_modules/vite/bin/vite.js', '--port', String(PORT), '--strictPort'], { stdio: ['ignore', 'pipe', 'pipe'] });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes('Local')) resolve(); });
  server.on('exit', (c) => reject(new Error(`vite exited ${c}`)));
  setTimeout(() => reject(new Error('vite timeout')), 30000);
});
const sizes = [{ name: 'iPhone SE', width: 375, height: 667, colorScheme: 'light' }, { name: 'iPhone 17 (mörkt läge)', width: 402, height: 874, colorScheme: 'dark' }];
const browser = await chromium.launch();
let failures = 0;
let checked = 0;
/** Is the middle of the element on the screen and not covered by anything else? */
const seen = (loc) => loc.evaluate((el) => {
  const r = el.getBoundingClientRect();
  const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
  return !!hit && (el.contains(hit) || hit.contains(el));
}).catch(() => false);

/** 1.21.2: is the whole element on the screen, above the answer box? */
const above = (loc) => loc.evaluate((el) => {
  const r = el.getBoundingClientRect(), b = document.querySelector('.answer-box').getBoundingClientRect(), f = document.querySelector('.frame-body').getBoundingClientRect();
  return r.top >= f.top - 1 && r.bottom <= b.top + 1;
}).catch(() => false);
/** 1.21.2: the lowest contrast of the texts in the answer box's panels against what is behind them. */
const contrast = (page) => page.evaluate(() => {
  const ctx = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  const paint = (colors) => { ctx.clearRect(0, 0, 1, 1); for (const c of colors) { ctx.fillStyle = c; ctx.fillRect(0, 0, 1, 1); } return [...ctx.getImageData(0, 0, 1, 1).data].slice(0, 3); };
  const lum = (rgb) => { const [r, g, b] = rgb.map((v) => { const x = v / 255; return x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  let least = 21;
  for (const el of document.querySelectorAll('.answer-yours *, .answer-example [lang]')) {
    if (![...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) continue;
    const behind = [];
    for (let p = el; p; p = p.parentElement) behind.unshift(getComputedStyle(p).backgroundColor);
    const a = lum(paint(behind)), b = lum(paint([...behind, getComputedStyle(el).color]));
    least = Math.min(least, (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05));
  }
  return least;
});

try {
  await Promise.all(sizes.map(async (size) => {
    const page = await browser.newPage({ viewport: { width: size.width, height: size.height }, deviceScaleFactor: SHOTS ? 2 : 1, hasTouch: true, isMobile: true, reducedMotion: 'reduce', colorScheme: size.colorScheme, locale: 'sv-SE' });
    page.on('pageerror', (e) => { console.error('page error', String(e)); failures++; });
    // No voice in the test browser: a reading ends at once, so that the listening options appear.
    await page.addInitScript(() => { if (window.speechSynthesis) window.speechSynthesis.speak = (u) => setTimeout(() => u.onend?.(new Event('end')), 10); });
    await page.goto(`http://localhost:${PORT}/scripts/answerbox/index.html`);
    await page.waitForFunction(() => window.__answers, null, { timeout: 60000 });
    const list = await page.evaluate(() => window.__answers.list);
    const counts = {};
    for (let i = 0; i < list.length; i++) {
      const ex = list[i];
      counts[ex.type] = (counts[ex.type] ?? 0) + 1;
      const check = async (what, ok) => {
        checked++;
        if (SHOTS) await page.screenshot({ path: `${SHOTS}/${size.width}-${ex.type}-${counts[ex.type]}-${what.replace(/\W+/g, '-')}.png` });
        if (!ok) { failures++; console.log(`✗ ${size.name} ${ex.type} ${ex.senseId} – ${what}`); }
      };
      const show = async () => { const n = await page.evaluate((i) => window.__answers.show(i), i); await page.waitForSelector(`[data-shown="${n}"] .exercise`); };
      const yours = page.locator('.answer-yours');
      await show();
      if (ex.accepted) {
        const ja = ex.answerLang === 'ja';
        const right = ex.accepted[0];
        const wrong = ja ? ['まちがい', 'ちがうことば'] : [`${right}x`, `q${right}`];
        const field = page.getByLabel('Ditt svar');
        const write = async (t) => { await field.fill(t); await page.getByRole('button', { name: 'Kontrollera' }).click(); };
        const message = page.locator('.retry-note > strong');
        await write(wrong[0]);
        await field.fill(wrong[1]);
        await check('first miss', await seen(message) && await seen(field));
        // The same with the iPhone keyboard up (260 px): the frame then only fills the visible part.
        const keyboard = (px) => page.evaluate((px) => {
          Object.defineProperty(window.visualViewport, 'height', { configurable: true, get: () => window.innerHeight - px });
          window.visualViewport.dispatchEvent(new Event('resize'));
        }, px);
        await show();
        await keyboard(260);
        await field.focus();
        await write(wrong[0]);
        await check('first miss with keyboard', await seen(message) && await seen(field));
        await keyboard(0);
        await show();
        await write(wrong[0]);
        await field.fill(wrong[1]);
        await page.getByRole('button', { name: 'Kontrollera' }).click();
        await page.waitForSelector('.answer-box.fail');
        const text = await yours.innerText();
        await check('second miss', wrong.every((w) => text.includes(w)) && await seen(yours) && await above(field));
        await check(`contrast ${(await contrast(page)).toFixed(1)}`, await contrast(page) >= 3);
        await show();
        await write(wrong[0]);
        await write(right);
        await page.waitForSelector('.answer-box.ok');
        await check('right on second try', (await yours.innerText()).includes(wrong[0]) && await seen(yours) && await above(field));
        await show();
        await keyboard(260);
        await field.focus();
        await write(right);
        await page.waitForSelector('.answer-box.ok');
        await keyboard(0);
        await page.waitForTimeout(80);
        await check('right at once, keyboard goes down', await above(field));
      } else if (ex.options) {
        await page.waitForSelector('.options:not(.options-hidden)');
        const wrong = ex.options.map((_, n) => n).filter((n) => n !== ex.correctIndex);
        const pick = (n) => page.locator('.option').nth(n).click();
        await pick(wrong[0]);
        if (wrong.length > 1) {
          await page.waitForSelector('.retry-note');
          await check('first miss', await seen(page.locator('.option').nth(wrong[0])));
          await pick(wrong[1]);
        }
        const boxed = page.locator('.answer-box');
        if (await boxed.count()) await check('last miss', await yours.locator('> div', { hasText: 'valde' }).count() === Math.min(2, wrong.length) && await seen(yours));
        else await check('first miss of two', await seen(page.locator('.option').nth(wrong[0])));
        await show();
        await page.waitForSelector('.options:not(.options-hidden)');
        await pick(ex.correctIndex);
        await page.waitForSelector('.answer-box.ok');
        await check('right at once', await above(page.locator('.option').nth(ex.correctIndex)));
      } else if (ex.type === 'gender_choice') {
        const rows = page.locator('.gender-row');
        for (let n = 0; n < ex.words.length; n++) await rows.nth(n).getByRole('button', { name: ex.words[n].gender === 'en' ? /^ett / : /^en / }).click();
        await page.waitForSelector('.answer-box');
        // On a small phone the box covers the last row, so the box itself says what was chosen.
        const text = await page.locator('.answer-box').innerText();
        await check('all wrong', ex.words.every((w) => text.includes(`${w.gender} ${w.label} (du valde ${w.gender === 'en' ? 'ett' : 'en'})`)));
      } else {
        for (const w of ex.words) {
          await page.locator('.match-chip.word', { hasText: w.label }).first().click();
          await page.locator(`[data-meaning="${w.senseId}"]`).click();
        }
        await check('all pairs', await page.locator('.answer-box.ok').count() === 1);
      }
    }
    console.log(`• ${size.name}: ${Object.entries(counts).map(([t, n]) => `${t} ${n}`).join(', ')}`);
    await page.close();
  }));
} finally {
  await browser.close();
  server.kill();
}
console.log(`${checked} messages checked, ${failures} failed`);
process.exit(failures ? 1 : 0);
