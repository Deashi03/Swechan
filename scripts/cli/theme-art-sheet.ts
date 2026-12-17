/**
 * 1.17 (del 2, punkt 2): contact sheet of the theme pictures borrowed from the word cards, for the modules
 * without a theme picture of their own: `npm run art:theme [out.html]`. Prints how many modules got one.
 */
import fs from 'node:fs';
import { artFor } from '../../src/ui/art/Art';
import { lemmaOf, pickThemeWord } from '../../src/ui/art/themeWord';
import { loadMotif, renderWordArt } from '../../src/ui/wordArt/render';
import { args, loadAll } from './_shared';

const out = args()[0] ?? 'theme-art-sheet.html';
const { repo } = loadAll();
const without = repo.modules.filter((m) => !artFor(m.id));
const picks = without.map((m) => ({ m, t: pickThemeWord(m.titleSv, m.words) }));
await Promise.all(picks.filter((p) => p.t).map((p) => loadMotif(p.t!.motif)));
const cells = picks.map(({ m, t }) => `<figure>${t ? renderWordArt(t.motif) ?? '' : '<div class="none">ingen</div>'}<figcaption><b>${m.titleSv}</b><br>${t ? lemmaOf(t.senseId) : '–'}</figcaption></figure>`);
fs.writeFileSync(out, `<!doctype html><meta charset="utf-8"><style>
body{margin:0;padding:16px;background:#e9ecef;font-family:system-ui,sans-serif;color:#14213d;width:1000px}
.g{display:grid;grid-template-columns:repeat(8,1fr);gap:8px}figure{margin:0;background:#fff;border-radius:12px;padding:6px;text-align:center}
svg{width:96px;height:96px;border-radius:50%}figcaption{font-size:11px;margin-top:2px}.none{width:96px;height:96px;margin:auto;border-radius:50%;background:#ccc}</style><div class="g">${cells.join('')}</div>`);
const got = picks.filter((p) => p.t).length;
console.log(`${repo.modules.length} moduler, ${without.length} utan temabild, ${got} får en bild från ett ord, ${without.length - got} utan.`);
