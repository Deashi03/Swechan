/**
 * 1.4.3: the word card never scrolls (produktägarens önskemål 11 december). Opens scripts/wordcards/ on the dev
 * server in iPhone SE and iPhone 17 size and goes through every page of every checked word card, in both the
 * normal and the compact variant. Fails if `.frame-body` can scroll on any page. WORDCARDS_SHOTS=dir saves the
 * failing pages as screenshots.
 */
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(`${process.env.NODE_PATH ?? '/opt/node22/lib/node_modules'}/playwright`); }
const { chromium } = playwright;

const PORT = 5199;
const SHOTS = process.env.WORDCARDS_SHOTS;
const server = spawn('npx', ['vite', '--port', String(PORT), '--strictPort'], { stdio: ['ignore', 'pipe', 'pipe'] });
await new Promise((resolve, reject) => {
  server.stdout.on('data', (d) => { if (String(d).includes('Local')) resolve(); });
  server.on('exit', (c) => reject(new Error(`vite exited ${c}`)));
  setTimeout(() => reject(new Error('vite timeout')), 30000);
});
const sizes = [{ name: 'iPhone SE', width: 375, height: 667 }, { name: 'iPhone 17', width: 402, height: 874 }];
const browser = await chromium.launch();
let failures = 0;
let checked = 0;
try {
  for (const size of sizes) {
    const page = await browser.newPage({ viewport: { width: size.width, height: size.height }, hasTouch: true, isMobile: true, reducedMotion: 'reduce', locale: 'sv-SE' });
    page.on('pageerror', (e) => { console.error('page error', String(e)); failures++; });
    await page.goto(`http://localhost:${PORT}/scripts/wordcards/index.html`);
    await page.waitForFunction(() => window.__wordcards, null, { timeout: 60000 });
    const ids = await page.evaluate(() => window.__wordcards.ids);
    for (const compact of [false, true]) {
      for (const id of ids) {
        await page.evaluate(([id, compact]) => { window.__done = null; window.__wordcards.show(id, compact); }, [id, compact]);
        await page.waitForSelector('.intro-part');
        for (let p = 0; p < 20; p++) {
          // Pictures and fonts arrive after the first layout and the card re-fits itself: allow it 600 ms.
          const measure = () => page.evaluate(() => {
            const b = document.querySelector('.frame-body');
            return { over: b.scrollHeight - b.clientHeight, label: document.querySelector('.intro-part-label')?.textContent };
          });
          let r = await measure();
          for (let w = 0; w < 6 && r.over > 1; w++) { await page.waitForTimeout(100); r = await measure(); }
          checked++;
          if (r.over > 1) {
            failures++;
            console.log(`✗ ${size.name} ${compact ? 'compact ' : ''}${id} – "${r.label}" scrolls ${r.over}px`);
            if (SHOTS) await page.screenshot({ path: `${SHOTS}/${size.width}-${compact ? 'c-' : ''}${id}-${p}.png` });
          }
          const btn = page.locator('.frame-foot .btn.block');
          const text = await btn.innerText();
          await btn.click();
          if (text.includes('Öva på ordet')) break;
        }
      }
    }
    console.log(`• ${size.name}: ${ids.length} words × 2 variants`);
    await page.close();
  }
} finally {
  await browser.close();
  server.kill();
}
console.log(`${checked} pages checked, ${failures} scroll`);
process.exit(failures ? 1 : 0);
