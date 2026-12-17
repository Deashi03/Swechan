/**
 * Studiesvenska (R08-A07) → I undervisningen, T04 (etapp 5): instructions in assignments, the language of a
 * lecture, the seminar, group work, course literature, knowledge and skills, and an e-mail to the teacher.
 * Most words are abstract, so the pictures are small symbolic scenes in a study setting: sheets with grey lines
 * (a text), boards, books, calendars and speech or thought bubbles with icons (never words; digits only where
 * a number is the point), with a grey reference where a contrast helps. Verbs move (K10): the moving part
 * carries the meaning, the base state is the poster.
 */
import { C, all, arrow, circle, ellipse, g, line, moving, path, rect, star, waIn, waPulse, type Svg } from './kit';
import { type Build } from './figures';
import { T } from './people';
import { P, greyed, type Mood } from './blindFix';

// ── Basics ───────────────────────────────────────────────────────────
const HL = C.accent;
const RED = '#e8302c';
const BLUE = '#5aa7e8';
const HI = '#f6e08a';
const GOLD = '#f2c14e';
const LN = '#9aa3ad';
const f1 = (n: number) => n.toFixed(1);
const ground = line('M4 112 L116 112', C.grey2, 2);
const ok = (x: number, y: number, r = 8) => all(circle(x, y, r, C.green, C.ink, 1.2), path(`M${f1(x - r * 0.45)} ${y} L${f1(x - r * 0.1)} ${f1(y + r * 0.35)} L${f1(x + r * 0.5)} ${f1(y - r * 0.4)}`, 'none', C.white, r * 0.22));
const q = (x: number, y: number, sz = 14, col: string = C.navy) => T(x, y + sz * 0.36, '?', sz, col);
const ex = (x: number, y: number, sz = 14, col: string = RED) => T(x, y + sz * 0.36, '!', sz, col);

// ── Figures ──────────────────────────────────────────────────────────
type Pt = [number, number];
type Fig = Build & { mood?: Mood };
/** A figure (with mood face) whose arms are posed: `l`/`r` are canvas points (elbow …, hand), starting at the shoulder. */
const F = (b: Fig, l?: Pt[], r?: Pt[]): Svg => {
  const x = b.x ?? 60, s = 0.84 * (b.h ?? 1), y0 = 112 - 49 * s;
  const col = b.grey ? C.grey : (b.top ?? C.sky), sk = b.grey ? C.grey2 : C.skin;
  const limb = (side: 1 | -1, pts: Pt[]) => {
    const sh: Pt = [x + side * 12 * s, y0 - 37 * s];
    const d = 'M' + [sh, ...pts].map(([a, c]) => `${f1(a)} ${f1(c)}`).join(' L');
    const h = pts[pts.length - 1]!;
    return all(g(`translate(${f1(x)} ${f1(y0)}) scale(${f1(side * s)} ${f1(s)})`, path('M14.9 -45 L25 -45 L25 4 L14.2 4 L14.2 -20 L14.9 -30 Z', C.paper, null)), line(d, C.ink, 7.4 * s), line(d, col, 4.8 * s), circle(h[0], h[1], 3.1 * s, sk, C.ink, 1.1));
  };
  return all(P(b), r ? limb(1, r) : '', l ? limb(-1, l) : '');
};
const fig = (x: number, top: string, mood: Mood = 'smile', more: Partial<Fig> = {}, l?: Pt[], r?: Pt[]) => F({ x, top, mood, ...more }, l, r);
/** Head-and-shoulders seated figure facing us. */
const mini = (x: number, y: number, col: string, mood: 'smile' | 'frown' | 'flat' = 'smile', s = 1, long = false) => g(`translate(${x} ${y}) scale(${s})`, long ? path('M-8 -6 C-9 6 9 6 8 -6 Z', C.hair, null) : '', path('M-10 16 C-10 4 10 4 10 16 Z', col, C.ink, 1.4), circle(0, -6, 7.5, C.skin, C.ink, 1.4), path('M-7.5 -8 C-7.5 -16 7.5 -16 7.5 -8 C4 -11 -4 -11 -7.5 -8 Z', C.hair, null),
  circle(-2.6, -6, 1, C.ink, null), circle(2.6, -6, 1, C.ink, null),
  mood === 'smile' ? path('M-2.6 -2.6 Q0 -0.6 2.6 -2.6', 'none', C.ink, 1.1) : mood === 'flat' ? line('M-2.4 -2 L2.4 -2', C.ink, 1.1) : path('M-2.6 -1.4 Q0 -3.4 2.6 -1.4', 'none', C.ink, 1.1));
/** Speech bubble centred on (cx, cy) whose tail points to (tx, ty). */
const say = (cx: number, cy: number, w: number, h: number, tx: number, ty: number, inner: Svg = '', fill: string = C.white) => {
  const L = cx - w / 2, R = cx + w / 2, Tp = cy - h / 2, B = cy + h / 2;
  let a: number[], b: number[];
  if (tx < L || tx > R) { const e = tx < L ? L : R, by = Math.max(Tp + 6, Math.min(B - 6, ty)); a = [e, by - 4.5]; b = [e, by + 4.5]; }
  else { const e = ty > cy ? B : Tp, bx = Math.max(L + 7, Math.min(R - 7, tx)); a = [bx - 5, e]; b = [bx + 5, e]; }
  return all(path(`M${a[0]} ${a[1]} L${tx} ${ty} L${b[0]} ${b[1]} Z`, fill, C.ink, 1.5), rect(L, Tp, w, h, fill, 6, C.ink, 1.5), path(`M${a[0]} ${a[1]} L${tx} ${ty} L${b[0]} ${b[1]} Z`, fill, null), inner);
};
/** Thought bubble whose small circles go down-left (side 1) or down-right (side −1). */
const think = (cx: number, cy: number, w: number, h: number, side: 1 | -1, inner: Svg = '') => all(ellipse(cx, cy, w / 2, h / 2, C.white, C.ink, 1.5), circle(cx - side * (w / 4), cy + h / 2 + 4, 2.6, C.white, C.ink, 1.1), circle(cx - side * (w / 4 + 5), cy + h / 2 + 10, 1.8, C.white, C.ink, 1), inner);

// ── Things ───────────────────────────────────────────────────────────
/** A sheet with n text lines. */
const sheet = (x: number, y: number, w: number, h: number, n = 4, col: string = C.white, lc = LN) => all(rect(x, y, w, h, col, 2, C.ink, 1.4), ...Array.from({ length: n }, (_, i) => line(`M${x + 5} ${f1(y + 8 + i * ((h - 14) / Math.max(1, n - 1)))} L${x + w - 5} ${f1(y + 8 + i * ((h - 14) / Math.max(1, n - 1)))}`, lc, 1.4)));
/** A small bar chart with its axes; (x, y) is the corner of the axes. */
const bars = (x: number, y: number, s = 1, hs: number[] = [10, 16, 12], cols: string[] = [BLUE, C.orange, C.green]) => g(`translate(${x} ${y}) scale(${s})`, line('M-13 8 L13 8 M-13 8 L-13 -12', C.ink, 1.2), ...hs.map((h, i) => rect(-10 + i * 7, 8 - h, 5, h, cols[i % cols.length]!, 1, null)));
const board = (x: number, y: number, w: number, h: number, inner: Svg = '') => all(rect(x, y, w, h, '#2f5a46', 3, C.ink, 1.8), rect(x + 3, y + 3, w - 6, h - 6, '#3a6b54', 2, null), inner);
const tableTop = (y = 84) => all(rect(8, y, 104, 7, C.tan, 2, C.ink, 1.8), line(`M16 ${y + 7} L16 112 M104 ${y + 7} L104 112`, C.brown, 3));
const magnifier = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, line('M6 6 L14 14', C.brown, 3.4), circle(0, 0, 8, 'rgba(220,240,252,0.6)', C.ink, 2));
const bulb = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, circle(0, -3, 8, HI, C.ink, 1.4), rect(-4, 4, 8, 6, C.grey2, 1, C.ink, 1.2), path('M-6 -15 L-8 -18 M0 -16 L0 -20 M6 -15 L8 -18', 'none', HL, 1.6));
/** A standing book seen from the side (spine), with a small emblem. */
const spine = (x: number, y: number, h: number, col: string, emblem: Svg = '') => all(rect(x, y - h, 11, h, col, 1.5, C.ink, 1.3), line(`M${x + 2} ${y - h + 5} L${x + 9} ${y - h + 5} M${x + 2} ${y - 5} L${x + 9} ${y - 5}`, 'rgba(255,255,255,0.6)', 1.2), emblem);
/** A small globe: the shared topic of the books. */
const tiny = (x: number, y: number, r = 3.4) => all(circle(x, y, r, '#bfe3f5', C.ink, 0.9), path(`M${f1(x - r * 0.6)} ${f1(y - r * 0.2)} q${f1(r * 0.5)} ${f1(-r * 0.5)} ${f1(r * 0.9)} 0 q${f1(r * 0.2)} ${f1(r * 0.6)} ${f1(-r * 0.4)} ${f1(r * 0.8)} Z`, C.green, null));
/** A book seen from the front with a number on the cover. */
const bookN = (x: number, y: number, col: string, n: string, thick = 0) => all(rect(x - 14 + thick, y - 20 + thick * 0.4, 28, 40, C.white, 2, C.ink, 1.2), rect(x - 14, y - 20, 28, 40, col, 2, C.ink, 1.6), line(`M${x - 9} ${y - 20} L${x - 9} ${y + 20}`, 'rgba(0,0,0,0.25)', 1.6), rect(x - 5, y - 12, 15, 9, 'rgba(255,255,255,0.8)', 1, null), T(x + 3, y + 13, n, 14, C.white));
/** Circle, triangle and square in a row: a message. */
const shapes = (x: number, y: number) => all(circle(x - 11, y, 4, BLUE, C.ink, 1.1), path(`M${x - 4} ${y + 4} L${x} ${y - 4} L${x + 4} ${y + 4} Z`, GOLD, C.ink, 1.1), rect(x + 7, y - 4, 8, 8, C.green, 1, C.ink, 1.1));
const SOFT2 = '#fde3d6';

export const STUDIESVENSKA4: Record<string, string> = {
  // uppgift: the task sheet – numbered things to do, each with a box to tick; the first one is done.
  'sv4.uppgift': all(rect(24, 10, 56, 84, C.white, 3, C.ink, 1.8), ...[0, 1, 2].map((i) => all(circle(34, 28 + i * 22, 5.5, i === 0 ? HL : C.navy, null), T(34, 31.5 + i * 22, String(i + 1), 9, C.white), line(`M44 ${26 + i * 22} L64 ${26 + i * 22} M44 ${32 + i * 22} L58 ${32 + i * 22}`, LN, 1.6), rect(66, 23 + i * 22, 9, 9, C.white, 1.5, C.ink, 1.3))),
    path('M67.5 27.5 L70 30.5 L75 23.5', 'none', C.green, 2.4), g('translate(94 70) rotate(30)', rect(-3, -22, 6, 34, GOLD, 1, C.ink, 1.3), path('M-3 12 L0 19 L3 12 Z', C.beige, C.ink, 1.1), rect(-3, -26, 6, 5, C.pink, 1, C.ink, 1.1)), mini(98, 104, C.orange, 'smile', 0.75)),
  // exemplifiera: the general idea (a grey fruit outline) gets concrete examples – an apple and a banana come in.
  'sv4.exemplifiera': all(ground, board(44, 8, 70, 64, all(circle(79, 24, 10, 'none', C.white, 1.6, ), path('M79 14 q2 -4 5 -4', 'none', C.white, 1.4))),
    waIn('sv4-exemplifiera', 0, -16, arrow(72, 34, 60, 46, HI, 2), arrow(86, 34, 98, 46, HI, 2), circle(58, 56, 8, RED, C.ink, 1.3), path('M58 48 q2 -4 6 -4', 'none', C.green, 2), path('M92 50 C96 62 106 62 110 52 C104 56 98 56 92 50 Z', GOLD, C.ink, 1.3)),
    fig(22, C.purple, 'smile', { hairStyle: 'long' }, undefined, [[38, 46], [46, 38]])),
  // omfång: how big the text is – a measuring bracket along a tall stack of pages, next to a thin grey one.
  'sv4.omfång': all(ground, greyed(sheet(8, 92, 26, 20, 2)), ...[0, 1, 2, 3, 4, 5].map((i) => rect(46 - i * 1.2, 92 - i * 12, 34, 20, C.white, 2, C.ink, 1.4)), sheet(40, 32, 34, 20, 2),
    line('M90 30 L90 112 M86 30 L94 30 M86 112 L94 112', HL, 2.4), ...[44, 58, 72, 86, 100].map((y) => line(`M90 ${y} L95 ${y}`, HL, 1.6)), arrow(102, 60, 102, 34, HL, 2), arrow(102, 84, 102, 108, HL, 2)),
  // övergripande: one large arch spans all the small parts below it – not just one of them (grey).
  'sv4.övergripande': all(ground, ...[[24, BLUE], [48, C.orange], [72, C.green], [96, C.purple]].map(([x, c]) => rect((x as number) - 9, 80, 18, 18, c as string, 2, C.ink, 1.4)), line('M24 98 L24 112 M48 98 L48 112 M72 98 L72 112 M96 98 L96 112', C.grey2, 1.4),
    path('M10 74 C14 22 106 22 110 74', 'none', GOLD, 5), path('M10 74 C14 22 106 22 110 74', 'none', C.ink, 1), ...[24, 48, 72, 96].map((x) => line(`M${x} ${x === 24 || x === 96 ? 52 : 40} L${x} 78`, GOLD, 1.6, '3 3')), star(60, 22, 7, GOLD), greyed(path('M14 66 C16 56 32 56 34 66', 'none', C.grey, 3))),
  // återkomma till: three topics on the board; the arrow comes back from the last to the first one, which lights up again.
  'sv4.återkomma.3': all(ground, board(6, 30, 84, 40, all(...[0, 1, 2].map((i) => all(rect(14 + i * 26, 40, 20, 20, C.white, 3, C.ink, 1.2), T(24 + i * 26, 54, String(i + 1), 11, C.navy))))), waPulse('sv4-aterkomma-1', rect(12, 38, 24, 24, 'none', 4, HI, 2.4)),
    waIn('sv4-aterkomma', 30, 0, path('M76 36 C72 12 30 12 26 34', 'none', HL, 3), path('M21 28 L26 37 L31 28', 'none', HL, 3)),
    fig(104, C.purple, 'smile', { hairStyle: 'long' }, [[96, 68], [88, 62]])),
  // inlägg: around the seminar table one person has the word – her short contribution in the bubble; the others listen.
  'sv4.inlägg.2': all(tableTop(84), greyed(mini(22, 72, C.sky, 'flat', 0.9), mini(98, 72, C.green, 'flat', 0.9, true)), mini(60, 70, C.orange, 'smile', 1, true), sheet(50, 78, 20, 6, 0),
    line('M71 76 L80 58', C.ink, 4.4), line('M71 76 L80 58', C.orange, 2.8), circle(80, 56, 3.2, C.skin, C.ink, 1.1), waPulse('sv4-inlagg', say(46, 26, 38, 26, 56, 52, all(bulb(38, 30, 0.7), arrow(46, 26, 58, 26, HL, 1.8))))),
  // organisation: the work gets an organisation – one person at the top, lines down to three people, each with their own task (text, chart, book); the boxes come into place.
  'sv4.organisation.2': all(rect(42, 4, 36, 32, SOFT2, 4, HL, 2.4), mini(60, 20, C.navy, 'smile', 0.85),
    line('M60 36 L60 46 M20 46 L100 46 M20 46 L20 54 M60 46 L60 54 M100 46 L100 54', HL, 2.6),
    waIn('sv4-organisation', 0, -16, ...[[20, C.sky], [60, C.orange], [100, C.green]].map(([x, c], i) => all(rect((x as number) - 17, 54, 34, 30, C.white, 4, C.ink, 1.6), mini(x as number, 70, c as string, 'smile', 0.7, i === 1),
      i === 0 ? sheet(12, 90, 16, 20, 3) : i === 1 ? bars(60, 100, 0.6) : g('translate(100 100) scale(0.6)', rect(-10, -13, 20, 26, BLUE, 2, C.ink, 2)))))),
  // litteratur (om ett ämne): the course list and the shelf of books and articles that all deal with the same topic (the globe).
  'sv4.litteratur.2': all(line('M6 96 L80 96', C.brown, 3), spine(8, 96, 44, BLUE, tiny(13.5, 66)), spine(20, 96, 50, C.red, tiny(25.5, 62)), spine(32, 96, 40, C.green, tiny(37.5, 70)), spine(44, 96, 48, C.navy, tiny(49.5, 64)),
    g('translate(58 50) rotate(8)', rect(0, 0, 18, 26, C.white, 1.5, C.ink, 1.2), tiny(9, 7), line('M3 14 L15 14 M3 18 L15 18 M3 22 L12 22', LN, 1.1)), greyed(spine(66, 96, 30, C.orange)),
    rect(84, 30, 30, 40, C.white, 2, C.ink, 1.6), ...[0, 1, 2, 3].map((i) => all(tiny(90, 38 + i * 8, 2.4), line(`M95 ${38 + i * 8} L110 ${38 + i * 8}`, LN, 1.4))), mini(98, 100, C.sky, 'smile', 0.8)),
  // skumma: the eye races down the page in a zigzag and only stops at the few marked words.
  'sv4.skumma.2': all(rect(14, 6, 64, 104, C.white, 3, C.ink, 1.8), ...Array.from({ length: 11 }, (_, i) => line(`M20 ${16 + i * 8.6} L72 ${16 + i * 8.6}`, LN, 1.4)), rect(30, 29, 16, 6, HI, 1, null), rect(48, 72, 18, 6, HI, 1, null),
    line('M24 14 L68 24 L24 40 L68 56 L24 72 L68 88 L24 104', HL, 1.4, '3 3'),
    moving('sv4-skumma', '0%{transform:translate(0,0)}15%{transform:translate(44px,10px)}30%{transform:translate(0,26px)}45%{transform:translate(44px,42px)}60%{transform:translate(0,58px)}75%{transform:translate(44px,74px)}90%,100%{transform:translate(0,90px)}', { dur: 1.8 }, ellipse(24, 14, 6, 4, C.white, C.ink, 1.3), circle(24, 14, 2, C.ink, null)),
    path('M86 30 L106 30 M90 40 L112 40 M86 50 L104 50', 'none', C.grey, 1.6), mini(98, 96, C.green, 'smile', 0.9)),
  // upplaga: the same book again – the old grey edition 1 and the new edition 2, a little thicker.
  'sv4.upplaga.2': all(ground, greyed(bookN(32, 70, C.navy, '1')), arrow(52, 70, 68, 70, HL, 2.6), bookN(88, 68, C.navy, '2', 3), star(104, 40, 6, GOLD), path('M74 44 l-4 -4 M76 54 l-5 0', 'none', HL, 1.4)),
  // förståelse: she says three shapes in a row; in the orange listener's head the same shapes arrive in the right order (understood, tick); the grey listener only gets a jumble.
  'sv4.förståelse.2': all(ground, fig(16, C.purple, 'smile', { hairStyle: 'long', h: 0.7 }), say(32, 16, 44, 20, 20, 36, shapes(32, 16)),
    greyed(fig(60, C.sky, 'frown', { h: 0.6 }), think(62, 40, 30, 18, 1, all(rect(51, 37, 6, 6, C.green, 1, C.ink, 1), q(63, 40, 11, C.ink), circle(72, 41, 3, BLUE, C.ink, 1)))),
    fig(100, C.orange, 'smile', { h: 0.7 }), think(96, 16, 40, 22, -1, waIn('sv4-forstaelse', -50, 0, shapes(96, 16))), ok(112, 30, 6)),
  // praktik: the plan (grey card) says walk round the lawn on the paved path; in practice people take the worn short cut across the grass – she walks it.
  'sv4.praktik.2': all(rect(4, 6, 112, 106, '#cfe3c4', 6, null), line('M16 112 L16 24 L96 24', '#b9bfc6', 12), line('M16 112 L16 24 L96 24', C.white, 1, '4 6'),
    rect(94, 8, 22, 26, C.tan, 2, C.ink, 1.4), rect(100, 18, 8, 16, C.brown, 1, C.ink, 1),
    line('M22 108 C40 84 70 52 98 34', '#b88f5c', 9), ...[[30, 98], [38, 90], [70, 58], [78, 50], [86, 43]].map(([x, y]) => ellipse(x!, y!, 1.6, 2.6, '#7a5a35', null)),
    line('M30 100 C44 82 70 54 94 38', HL, 2, '5 4'),
    waIn('sv4-praktik', -20, 24, g('translate(0 -42)', fig(61, C.green, 'smile', { h: 0.36 }))),
    greyed(rect(74, 74, 38, 32, C.white, 2, C.ink, 1.4), line('M80 100 L80 80 L106 80', C.ink, 2.4, '3 2'), path('M104 77 L109 80 L104 83 Z', C.ink, null))),
  // hantera: the tangled problem goes into her hands and comes out as a straight, calm line.
  'sv4.hantera': all(ground, fig(60, C.purple, 'calm', { hairStyle: 'long' }, [[44, 56], [42, 68]], [[76, 56], [78, 68]]),
    path('M6 70 C12 56 24 84 28 66 C32 52 16 58 22 74 C26 84 34 70 40 68', 'none', RED, 2.4), ex(16, 48, 14),
    waIn('sv4-hantera', -18, 0, line('M80 68 L114 68', C.green, 3), ok(104, 52, 7))),
  // delmoment: the long work is cut into four parts; the first is done, she is working on the second.
  'sv4.delmoment': all(ground, rect(8, 70, 104, 16, C.white, 4, C.ink, 1.8), rect(10, 72, 24, 12, C.green, 2, null), rect(36, 72, 24, 12, HI, 2, null), rect(62, 72, 24, 12, C.grey2, 2, null), rect(88, 72, 22, 12, C.grey2, 2, null),
    line('M35 70 L35 86 M61 70 L61 86 M87 70 L87 86', C.ink, 1.6), ok(22, 60, 6), waPulse('sv4-delmoment', path('M36 66 L36 62 L60 62 L60 66', 'none', HL, 2.2)), mini(48, 44, C.orange, 'smile', 0.9, true), line('M8 100 L112 100', C.grey2, 1.4, '4 4'), arrow(14, 100, 108, 100, C.grey, 1.6)),
  // artikel: a page from a research article – title, two columns of text, a short summary box and a chart.
  'sv4.artikel': all(rect(18, 6, 84, 108, C.white, 3, C.ink, 1.8), line('M28 18 L92 18', C.ink, 3.4), line('M36 26 L84 26', LN, 1.6), rect(26, 32, 68, 14, '#eef3f7', 2, null), line('M30 37 L90 37 M30 42 L80 42', C.navy, 1.2),
    ...Array.from({ length: 7 }, (_, i) => line(`M26 ${54 + i * 7} L56 ${54 + i * 7}`, LN, 1.4)), rect(62, 52, 32, 26, C.white, 1, C.ink, 1), bars(78, 66, 0.9), ...Array.from({ length: 3 }, (_, i) => line(`M62 ${86 + i * 7} L94 ${86 + i * 7}`, LN, 1.4))),
  // översiktlig: the whole thing at a glance – a few big clear blocks; on the grey page the many small details.
  'sv4.översiktlig': all(greyed(rect(6, 20, 40, 60, C.white, 2, C.ink, 1.2), ...Array.from({ length: 12 }, (_, i) => line(`M10 ${25 + i * 4.5} L42 ${25 + i * 4.5}`, C.grey, 1)), magnifier(36, 76, 0.8)),
    rect(54, 10, 60, 84, C.white, 3, C.ink, 1.8), rect(60, 18, 48, 18, BLUE, 3, C.ink, 1.2), rect(60, 42, 22, 22, C.orange, 3, C.ink, 1.2), rect(86, 42, 22, 22, C.green, 3, C.ink, 1.2), rect(60, 70, 48, 16, C.purple, 3, C.ink, 1.2),
    path('M50 8 L50 4 L118 4 L118 8', 'none', HL, 2), mini(84, 104, C.sky, 'smile', 0.6)),
  // förlängning: the deadline flag moves from this week to the next – more time to hand in.
  'sv4.förlängning': all(rect(6, 16, 108, 76, C.white, 4, C.ink, 1.8), rect(6, 16, 108, 14, C.red, 4, C.ink, 1.8), ...Array.from({ length: 14 }, (_, i) => rect(10 + (i % 7) * 14.6, 36 + Math.floor(i / 7) * 26, 12, 20, '#f3f1ec', 2, C.grey2, 1)),
    greyed(line('M74 38 L74 54', C.ink, 1.4), path('M74 38 L84 42 L74 46 Z', C.grey, null)), waIn('sv4-forlangning', 0, -26, line('M74 64 L74 80', C.ink, 1.6), path('M74 64 L86 68 L74 72 Z', RED, C.ink, 1)),
    path('M86 46 C100 50 100 60 88 64', 'none', HL, 2.4), path('M92 60 L87 64.5 L93 67', 'none', HL, 2.4), sheet(20, 96, 26, 18, 2), mini(98, 106, C.green, 'smile', 0.6)),
};
