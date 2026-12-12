/**
 * Studiesvenska (R08-A07) → Resonera och argumentera, T03 (etapp 5): claiming and stating, sources,
 * questioning, aim and method, results, conclusions and evaluation. Nearly every word is abstract, so
 * the pictures are small symbolic scenes in a study setting: sheets with grey lines (a text), bar charts
 * (data), speech and thought bubbles with icons (never words), checks and crosses, and a grey reference
 * where a contrast helps. Verbs move (K10): the moving part carries the meaning, the base state is the poster.
 */
import { C, all, arrow, circle, ellipse, g, line, moving, path, rect, star, waIn, waPulse, waSway, type Svg } from './kit';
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
const no = (x: number, y: number, r = 8) => all(circle(x, y, r, RED, C.ink, 1.2), line(`M${f1(x - r * 0.4)} ${f1(y - r * 0.4)} L${f1(x + r * 0.4)} ${f1(y + r * 0.4)} M${f1(x + r * 0.4)} ${f1(y - r * 0.4)} L${f1(x - r * 0.4)} ${f1(y + r * 0.4)}`, C.white, r * 0.22));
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
const bookC = (x: number, y: number, s = 1, col: string = BLUE) => g(`translate(${x} ${y}) scale(${s})`, rect(-10, -13, 20, 26, col, 2, C.ink, 1.3), line('M-6 -13 L-6 13', 'rgba(0,0,0,0.25)', 1.4), rect(-3, -8, 10, 5, 'rgba(255,255,255,0.75)', 1, null));
const magnifier = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, line('M6 6 L14 14', C.brown, 3.4), circle(0, 0, 8, 'rgba(220,240,252,0.6)', C.ink, 2));
const bulb = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, circle(0, -3, 8, HI, C.ink, 1.4), rect(-4, 4, 8, 6, C.grey2, 1, C.ink, 1.2), path('M-6 -15 L-8 -18 M0 -16 L0 -20 M6 -15 L8 -18', 'none', HL, 1.6));
const board = (x: number, y: number, w: number, h: number, inner: Svg = '') => all(rect(x, y, w, h, '#2f5a46', 3, C.ink, 1.8), rect(x + 3, y + 3, w - 6, h - 6, '#3a6b54', 2, null), inner);
const cloud = (x: number, y: number, s = 1, col: string = C.grey2) => g(`translate(${x} ${y}) scale(${s})`, path('M-12 4 C-16 4 -16 -4 -10 -4 C-10 -10 -2 -12 2 -7 C5 -11 13 -9 12 -3 C17 -3 17 4 12 4 Z', col, C.ink, 1.2));
const rain = (x: number, y: number) => line(`M${x - 6} ${y} l-2 5 M${x} ${y} l-2 5 M${x + 6} ${y} l-2 5`, BLUE, 1.6);
const umbrella = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-10 0 C-10 -9 10 -9 10 0 C7 -2 4 -2 0 0 C-4 -2 -7 -2 -10 0 Z', C.red, C.ink, 1.2), path('M0 0 L0 9 C0 11 -3 11 -3 9', 'none', C.ink, 1.3));
const lamp = (x: number, lit: boolean) => all(path(`M${x - 12} 60 L${x + 12} 60 L${x + 7} 44 L${x - 7} 44 Z`, lit ? GOLD : C.grey2, C.ink, 1.4), line(`M${x} 60 L${x} 100`, C.ink, 2.4), rect(x - 10, 100, 20, 6, C.grey, 2, C.ink, 1.4), lit ? path(`M${x - 16} 70 L${x - 22} 78 M${x} 66 L${x} 76 M${x + 16} 70 L${x + 22} 78`, 'none', HL, 1.8) : '');
const target = (x: number, y: number, r = 16) => all(circle(x, y, r, C.white, C.ink, 1.6), circle(x, y, r * 0.66, RED, C.ink, 1.2), circle(x, y, r * 0.33, C.white, C.ink, 1.2), circle(x, y, r * 0.12, RED, null));
const stepBox = (x: number, y: number, n: string, inner: Svg) => all(rect(x - 15, y - 15, 30, 30, C.white, 4, C.ink, 1.6), circle(x - 13, y - 13, 6, HL, C.ink, 1.1), T(x - 13, y - 10, n, 8, C.white), inner);
const roof = (x: number, y: number, w: number, col: string = C.red) => path(`M${x - w / 2} ${y} L${x} ${y - 16} L${x + w / 2} ${y} Z`, col, C.ink, 1.6);
const pie = (x: number, y: number, r: number, frac: number, col: string, rest: string = C.grey2) => {
  const a = -Math.PI / 2 + frac * 2 * Math.PI, ex2 = x + r * Math.cos(a), ey = y + r * Math.sin(a);
  return all(circle(x, y, r, rest, C.ink, 1.4), path(`M${x} ${y} L${x} ${y - r} A${r} ${r} 0 ${frac > 0.5 ? 1 : 0} 1 ${f1(ex2)} ${f1(ey)} Z`, col, C.ink, 1.4));
};

export const STUDIESVENSKA3: Record<string, string> = {
  // konstatera: she looks at the chart on the board and calmly states what she sees – the check comes in.
  'sv3.konstatera': all(ground, board(56, 46, 58, 42, bars(84, 66, 1.3, [8, 14, 22], [C.white, C.white, GOLD])), fig(28, C.green, 'calm', { hairStyle: 'long' }, undefined, [[44, 56], [56, 62]]),
    waIn('sv3-konstatera', -10, 0, say(80, 18, 40, 28, 38, 22, all(bars(74, 20, 0.7, [6, 10, 15], [C.grey2, C.grey2, GOLD]), ok(92, 18, 6))))),
  // framhålla: from a row of grey sheets, he lifts one golden sheet with a star up high so that everyone sees it.
  'sv3.framhålla': all(ground, greyed(sheet(10, 78, 22, 28, 3), sheet(36, 78, 22, 28, 3)), fig(88, C.navy, 'smile', {}, [[72, 40], [66, 22]]), mini(18, 46, C.sky, 'smile', 0.8), mini(40, 46, C.orange, 'smile', 0.8, true),
    waIn('sv3-framhalla', 0, 30, rect(52, 4, 24, 30, HI, 2, C.ink, 1.6), star(64, 19, 7, GOLD), path('M48 10 L44 6 M80 10 L84 6 M48 24 L43 24 M80 24 L85 24', 'none', HL, 1.6))),
  // betona: the teacher points to one line on the board and says it with weight – the double underline and "!" flash.
  'sv3.betona.2': all(ground, board(8, 12, 64, 50, all(line('M16 24 L62 24 M16 34 L54 34 M16 54 L58 54', 'rgba(255,255,255,0.45)', 2), line('M16 44 L62 44', C.white, 2.6))), waPulse('sv3-betona', line('M14 48 L64 48 M14 51.5 L64 51.5', HL, 2), ex(66, 40, 16, HI)),
    fig(96, C.purple, 'calm', { hairStyle: 'long' }, [[82, 52], [70, 46]]), say(100, 10, 22, 16, 98, 22, ex(100, 10, 12)), greyed(mini(40, 96, C.sky, 'flat', 0.8))),
  // framgå: she reads the table – the meaning rises out of it, like a bulb in her thoughts.
  'sv3.framgå': all(ground, rect(10, 70, 56, 6, C.tan, 2, C.ink, 1.6), line('M18 76 L18 112 M58 76 L58 112', C.brown, 3), sheet(16, 46, 38, 24, 0), line('M16 54 L54 54 M16 62 L54 62 M29 46 L29 70 M42 46 L42 70', C.ink, 1), rect(42, 62, 12, 8, HI, 0, null),
    fig(88, C.orange, 'calm', {}, [[74, 60], [62, 64]]), waIn('sv3-framga', -20, 30, arrow(36, 44, 44, 30, HL, 2), think(54, 14, 30, 22, -1, bulb(54, 16, 0.7)))),
  // förhålla sig: two people and the same text – one simply accepts it, the other turns the magnifier on it.
  'sv3.förhålla-sig': all(ground, sheet(46, 66, 28, 36, 4), say(42, 10, 22, 16, 28, 20, ok(42, 10, 6)), greyed(fig(20, C.sky, 'smile')), fig(100, C.green, 'calm', { hairStyle: 'long' }, [[90, 60], [82, 70]]),
    waSway('sv3-forhalla-sig', 12, magnifier(76, 74, 1)), say(78, 10, 22, 16, 92, 20, q(78, 10, 13))),
  // ta hänsyn till: planning the trip, she thinks of the rain – and puts the umbrella into the plan.
  'sv3.hänsyn.2': all(ground, rect(8, 82, 70, 6, C.tan, 2, C.ink, 1.6), line('M16 88 L16 112 M70 88 L70 112', C.brown, 3), sheet(14, 58, 40, 24, 0), line('M20 66 L34 66 M20 74 L34 74', LN, 1.4), umbrella(44, 66, 0.8), circle(44, 70, 10, 'none', HL, 2),
    fig(96, C.purple, 'calm', { hairStyle: 'long' }, [[80, 70], [60, 76]]), think(84, 22, 40, 26, -1, all(cloud(84, 18, 0.9), rain(84, 26))), arrow(70, 32, 52, 54, HL, 2)),
  // syfta till: the study (a sheet) sends its arrow at the target – what it wants to reach.
  'sv3.syfta': all(ground, sheet(8, 50, 30, 38, 4), bars(23, 74, 0.6), target(96, 56, 20), waIn('sv3-syfta', -50, 0, arrow(42, 60, 86, 57, HL, 3)), path('M40 50 l-4 -4 M40 70 l-4 4', 'none', C.grey, 1.4)),
  // tillvägagångssätt: how it was done, step by step – questions, people, chart.
  'sv3.tillvägagångssätt': all(stepBox(22, 40, '1', sheet(14, 30, 16, 20, 3)), stepBox(60, 40, '2', all(mini(54, 44, C.sky, 'smile', 0.45), mini(66, 44, C.orange, 'smile', 0.45, true))), stepBox(98, 40, '3', bars(100, 42, 0.6)),
    arrow(38, 40, 44, 40, HL, 2), arrow(76, 40, 82, 40, HL, 2), path('M22 62 C40 82 80 82 98 62', 'none', C.grey, 1.6, ), arrow(92, 70, 98, 62, C.grey, 1.6), mini(60, 100, C.green, 'smile', 0.8)),
  // resultat: many answer sheets go in – what comes out is the chart with the finding.
  'sv3.resultat': all(greyed(sheet(6, 22, 20, 26, 3), sheet(12, 30, 20, 26, 3), sheet(18, 38, 20, 26, 3)), arrow(42, 52, 54, 52, HL, 2.6), rect(58, 22, 56, 58, C.white, 3, C.ink, 1.8), bars(86, 54, 1.4, [8, 12, 26], [C.grey2, C.grey2, GOLD]), star(102, 30, 6, GOLD), sheet(22, 84, 76, 24, 2, C.white)),
  // framträda: among scattered grey dots, a clear rising line slowly appears.
  'sv3.framträda': all(line('M14 104 L110 104 M14 104 L14 10', C.ink, 1.6), ...[[24, 92], [30, 84], [38, 88], [46, 74], [52, 80], [60, 66], [66, 70], [74, 56], [80, 62], [88, 44], [94, 50], [102, 34], [34, 66], [70, 92], [56, 40]].map(([x, y]) => circle(x!, y!, 2.6, C.grey, null)),
    moving('sv3-framtrada', '0%{opacity:.1}60%,100%{opacity:1}', { dur: 3 }, line('M20 94 L106 30', HL, 3.4), circle(106, 30, 4, HL, null))),
  // visa sig: the question mark on the card fades away, and the answer shows itself.
  'sv3.visa-sig': all(ground, fig(26, C.green, 'shock', {}, undefined, [[42, 56], [50, 66]]), moving('sv3-visa-sig-q', '0%,30%{opacity:1}55%,100%{opacity:.2}', { dur: 3.2 }, think(50, 10, 26, 14, 1, q(50, 10, 12, C.grey))), rect(56, 34, 54, 64, C.white, 4, C.ink, 1.8),
    moving('sv3-visa-sig-a', '0%,30%{opacity:0}55%,100%{opacity:1}', { dur: 3.2 }, bars(84, 70, 1.3, [6, 10, 24], [C.grey2, C.grey2, GOLD]), ok(98, 44, 7))),
  // framstå som: she stands on the small stage; in the eyes of the audience she looks sure and strong (the star in their thoughts).
  'sv3.framstå': all(rect(30, 96, 60, 16, C.tan, 2, C.ink, 1.6), path('M38 8 L82 8 L96 96 L24 96 Z', 'rgba(246,224,138,0.35)', null), g('translate(0 -16)', fig(60, C.red, 'smile', { hairStyle: 'long' })), mini(12, 100, C.sky, 'smile', 0.7), mini(108, 100, C.green, 'smile', 0.7, true),
    waPulse('sv3-framsta', think(16, 64, 22, 18, -1, star(16, 64, 6, GOLD)), think(104, 64, 22, 18, 1, star(104, 64, 6, GOLD)))),
  // nödvändig: with the plug in, the lamp works; without it (grey) nothing works at all.
  'sv3.nödvändig': all(ground, greyed(lamp(26, false), path('M26 104 C36 108 40 98 46 100', 'none', C.ink, 1.6), rect(46, 97, 8, 6, C.grey, 1, C.ink, 1)), no(26, 22, 7),
    lamp(86, true), path('M86 104 C96 108 100 96 108 96', 'none', C.ink, 1.6), rect(106, 90, 10, 12, C.white, 2, C.ink, 1.4), rect(108, 93, 6, 6, GOLD, 1, C.ink, 1), circle(111, 96, 7, 'none', HL, 2), ok(86, 22, 7)),
  // brist: the magnifier finds the weak point in the report – a hole where something is missing.
  'sv3.brist.2': all(rect(16, 10, 64, 92, C.white, 3, C.ink, 1.8), line('M24 22 L72 22 M24 30 L66 30 M24 78 L72 78 M24 86 L60 86', LN, 1.6), bars(46, 54, 1.2, [10, 16, 12]),
    path('M58 40 l6 6 l-4 3 l7 7', 'none', RED, 2), circle(88, 54, 18, 'rgba(220,240,252,0.5)', C.ink, 2.4), line('M101 67 L112 80', C.brown, 4.4), path('M80 46 l6 6 l-4 3 l7 7', 'none', RED, 2.6), ex(104, 28, 16)),
  // betydande: a large share of the circle – not a small slice like the grey one.
  'sv3.betydande': all(greyed(pie(28, 62, 18, 0.08, C.grey)), pie(82, 60, 30, 0.42, HL), mini(82, 104, C.green, 'smile', 0.6), mini(28, 104, C.grey, 'flat', 0.6)),
  // väsentlig: the keystone at the top of the arch – the piece that the whole thing rests on.
  'sv3.väsentlig': all(ground, ...[[16, 104], [16, 90], [18, 76], [22, 62], [30, 50], [41, 41], [79, 41], [90, 50], [98, 62], [102, 76], [104, 90], [104, 104]].map(([x, y]) => rect(x! - 8, y! - 7, 16, 14, C.beige, 2, C.ink, 1.4)), waIn('sv3-vasentlig', 0, -14, path('M50 30 L70 30 L66 47 L54 47 Z', GOLD, C.ink, 1.8)), star(60, 16, 6, GOLD), path('M46 18 L40 12 M74 18 L80 12', 'none', HL, 1.8)),
  // giltig: the conclusion (roof) rests on pillars of data and sources – it holds; the grey one on a single stick does not.
  'sv3.giltig.2': all(ground, greyed(roof(24, 58, 34), line('M24 58 L24 112', C.brown, 2), path('M18 70 L30 82', 'none', C.ink, 1.2)), no(24, 30, 7),
    roof(82, 46, 56, C.green), rect(58, 46, 12, 66, C.white, 2, C.ink, 1.6), rect(76, 46, 12, 66, C.white, 2, C.ink, 1.6), rect(94, 46, 12, 66, C.white, 2, C.ink, 1.6), bars(64, 76, 0.36), bookC(82, 78, 0.4), sheet(96, 70, 8, 12, 2), ok(82, 16, 8)),
};
