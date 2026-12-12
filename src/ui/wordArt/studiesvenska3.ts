/**
 * Studiesvenska (R08-A07) → Resonera och argumentera, T03 (etapp 5): claiming and stating, sources,
 * questioning, aim and method, results, conclusions and evaluation. Nearly every word is abstract, so
 * the pictures are small symbolic scenes in a study setting: sheets with grey lines (a text), bar charts
 * (data), speech and thought bubbles with icons (never words), checks and crosses, and a grey reference
 * where a contrast helps. Verbs move (K10): the moving part carries the meaning, the base state is the poster.
 */
import { C, all, arrow, circle, ellipse, g, heart, line, moving, path, rect, star, waIn, waPulse, waSway, type Svg } from './kit';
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

/** A raised open palm (holding something off, "wait"), seen from the front; (x, y) = centre. */
const hold = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-4 6 L-4 -4 C-4 -6 -2 -6 -2 -4 L-2 -7 C-2 -9 0 -9 0 -7 L0 -8 C0 -10 2 -10 2 -8 L2 -6 C2 -8 4 -8 4 -6 L4 2 L6 -1 C7 -2 8.5 -1 7.6 0.6 L4 7 Z', C.skin, C.ink, 1.1));

// ── Things ───────────────────────────────────────────────────────────
/** A sheet with n text lines. */
const sheet = (x: number, y: number, w: number, h: number, n = 4, col: string = C.white, lc = LN) => all(rect(x, y, w, h, col, 2, C.ink, 1.4), ...Array.from({ length: n }, (_, i) => line(`M${x + 5} ${f1(y + 8 + i * ((h - 14) / Math.max(1, n - 1)))} L${x + w - 5} ${f1(y + 8 + i * ((h - 14) / Math.max(1, n - 1)))}`, lc, 1.4)));
/** A small bar chart with its axes; (x, y) is the corner of the axes. */
const bars = (x: number, y: number, s = 1, hs: number[] = [10, 16, 12], cols: string[] = [BLUE, C.orange, C.green]) => g(`translate(${x} ${y}) scale(${s})`, line('M-13 8 L13 8 M-13 8 L-13 -12', C.ink, 1.2), ...hs.map((h, i) => rect(-10 + i * 7, 8 - h, 5, h, cols[i % cols.length]!, 1, null)));
const board = (x: number, y: number, w: number, h: number, inner: Svg = '') => all(rect(x, y, w, h, '#2f5a46', 3, C.ink, 1.8), rect(x + 3, y + 3, w - 6, h - 6, '#3a6b54', 2, null), inner);
const cloud = (x: number, y: number, s = 1, col: string = C.grey2) => g(`translate(${x} ${y}) scale(${s})`, path('M-12 4 C-16 4 -16 -4 -10 -4 C-10 -10 -2 -12 2 -7 C5 -11 13 -9 12 -3 C17 -3 17 4 12 4 Z', col, C.ink, 1.2));
const rain = (x: number, y: number) => line(`M${x - 6} ${y} l-2 5 M${x} ${y} l-2 5 M${x + 6} ${y} l-2 5`, BLUE, 1.6);
const umbrella = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-10 0 C-10 -9 10 -9 10 0 C7 -2 4 -2 0 0 C-4 -2 -7 -2 -10 0 Z', C.red, C.ink, 1.2), path('M0 0 L0 9 C0 11 -3 11 -3 9', 'none', C.ink, 1.3));
const lamp = (x: number, lit: boolean) => all(path(`M${x - 12} 60 L${x + 12} 60 L${x + 7} 44 L${x - 7} 44 Z`, lit ? GOLD : C.grey2, C.ink, 1.4), line(`M${x} 60 L${x} 100`, C.ink, 2.4), rect(x - 10, 100, 20, 6, C.grey, 2, C.ink, 1.4), lit ? path(`M${x - 16} 70 L${x - 22} 78 M${x} 66 L${x} 76 M${x + 16} 70 L${x + 22} 78`, 'none', HL, 1.8) : '');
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
  // framgå: the answer lifts out of the table itself – from the marked row (3, 5, 8) a light rises and the clear rising arrow comes out of the page.
  'sv3.framgå': all(ground, rect(6, 58, 60, 50, C.white, 3, C.ink, 1.6), line('M6 70 L66 70 M6 82 L66 82 M6 94 L66 94 M26 58 L26 108 M46 58 L46 108', LN, 1.2), rect(7, 83, 58, 10, HI, 0, null),
    T(16, 80, '1', 9, LN), T(36, 80, '4', 9, LN), T(56, 80, '2', 9, LN), T(16, 92, '3', 10, C.navy), T(36, 92, '5', 10, C.navy), T(56, 92, '8', 10, C.navy), T(16, 104, '2', 9, LN), T(36, 104, '1', 9, LN), T(56, 104, '6', 9, LN),
    path('M10 84 L62 84 L112 48 L62 48 Z', 'rgba(246,224,138,0.45)', null),
    waIn('sv3-framga', -40, 40, rect(62, 8, 52, 40, C.white, 4, HL, 2.6), line('M70 40 L82 32 L92 34 L106 16', HL, 3.4), path('M106 14 L98 16 L104 22 Z', HL, HL, 1.4), path('M60 6 l-4 -3 M116 6 l3 -3 M116 50 l3 3', 'none', GOLD, 1.8))),
  // förhålla sig (manual track): one and the same new plan goes up on the stand between them (the timetable with the new star). Both turn to it, and each takes a stance towards it:
  // she opens her arms to it (heart), he holds it off with a raised palm and leans back (grey rain cloud). The thing is identical – the attitude to it is the point.
  'sv3.förhålla-sig': all(ground,
    line('M50 56 L44 112 M70 56 L76 112 M60 56 L60 112', '#a0673d', 2.4),
    waIn('sv3-forhalla-plan', 0, -24, rect(40, 22, 40, 34, C.white, 3, C.ink, 1.8),
      ...Array.from({ length: 9 }, (_, i) => rect(44 + (i % 3) * 11, 26 + Math.floor(i / 3) * 9, 9, 7, i === 4 ? HL : '#dfe5ec', 1.5, C.ink, 0.8)), star(78, 24, 7, GOLD)),
    line('M30 50 L40 44', HL, 1.8, '3 3'), line('M90 50 L80 44', HL, 1.8, '3 3'),
    moving('sv3-forhalla-a', '0%,20%{transform:translate(-6px,0)}50%,100%{transform:translate(0,0)}', { dur: 3.6 },
      fig(20, C.orange, 'love', { hairStyle: 'long', h: 0.7 }, [[10, 62], [6, 50]], [[32, 62], [38, 52]]),
      say(18, 20, 24, 20, 20, 44, heart(18, 21, 5.5, C.red))),
    moving('sv3-forhalla-b', '0%,20%{transform:translate(0,0) rotate(0)}50%,100%{transform:translate(5px,0) rotate(4deg)}', { dur: 3.6, spin: true },
      fig(100, C.sky, 'frown', { h: 0.7 }, [[90, 64], [82, 58]]), hold(80, 57),
      say(104, 20, 24, 20, 102, 44, all(cloud(104, 17, 0.6, C.grey2), rain(104, 24))))),
  // ta hänsyn till: planning the trip, she thinks of the rain – and puts the umbrella into the plan.
  'sv3.hänsyn.2': all(ground, rect(8, 82, 70, 6, C.tan, 2, C.ink, 1.6), line('M16 88 L16 112 M70 88 L70 112', C.brown, 3), sheet(14, 58, 40, 24, 0), line('M20 66 L34 66 M20 74 L34 74', LN, 1.4), umbrella(44, 66, 0.8), circle(44, 70, 10, 'none', HL, 2),
    fig(96, C.purple, 'calm', { hairStyle: 'long' }, [[80, 70], [60, 76]]), think(84, 22, 40, 26, -1, all(cloud(84, 18, 0.9), rain(84, 26))), arrow(70, 32, 52, 54, HL, 2)),
  // syfta till: she heads up the path towards the flag on the top – that is what she is aiming for.
  'sv3.syfta': all(ground, path('M2 112 L62 24 L118 112 Z', '#cfe3c4', C.ink, 1.8), path('M54 36 L62 24 L70 36 L66 34 L62 38 L58 34 Z', C.white, null),
    line('M62 24 L62 6', C.ink, 2), path('M62 6 L80 10 L62 15 Z', HL, C.ink, 1.2), line('M14 106 C40 100 66 92 46 80 C30 70 70 64 56 50 C50 44 60 36 61 30', C.brown, 1.8, '4 3'),
    waIn('sv3-syfta', -16, 16, g('translate(0 -30) ', fig(44, C.orange, 'smile', { hairStyle: 'long', h: 0.4 }))), arrow(64, 70, 66, 46, HL, 2.6), circle(62, 14, 20, 'none', HL, 1.6)),
  // tillvägagångssätt: how you go about it – the recipe card shows the steps in order (crack the egg, whisk, fry); she is on step 2 and follows it.
  'sv3.tillvägagångssätt': all(ground, rect(6, 6, 50, 104, C.white, 4, C.ink, 1.8), line('M6 40 L56 40 M6 74 L56 74', LN, 1.2),
    ...[23, 57, 91].map((y, i) => all(circle(16, y - 10, 6, HL, C.ink, 1.1), T(16, y - 6.5, String(i + 1), 9, C.white))),
    ellipse(38, 22, 7, 9, '#fbf3e4', C.ink, 1.3), line('M32 20 L36 23 L40 19 L44 22', C.ink, 1.2), path('M40 33 C40 37 36 37 36 35', 'none', '#f2c14e', 2),
    path('M26 56 C26 68 50 68 50 56 Z', C.white, C.ink, 1.4), ellipse(38, 56, 12, 2.6, GOLD, C.ink, 1), line('M44 44 L38 56', C.ink, 1.4), ellipse(45, 43, 2.6, 4, 'none', C.ink, 1.2),
    ellipse(36, 92, 12, 4, C.dark, C.ink, 1.3), ellipse(36, 91, 7, 2.4, GOLD, null), line('M48 92 L54 90', C.ink, 3),
    rect(8, 42, 46, 30, 'none', 3, HL, 2.6), arrow(58, 57, 70, 57, HL, 2.6),
    fig(94, C.purple, 'calm', { hairStyle: 'long', h: 0.86 }, [[82, 86], [86, 94]], [[110, 80], [100, 86]]), path('M80 92 C80 104 106 104 106 92 Z', C.white, C.ink, 1.6), ellipse(93, 92, 13, 3, GOLD, C.ink, 1.1),
    waSway('sv3-tillv', 14, g('translate(0 0)', line('M100 86 L96 72', C.ink, 1.6), ellipse(96, 70, 3, 5, 'none', C.ink, 1.3)))),
  // resultat: many answer sheets go in – what comes out is the chart with the finding.
  'sv3.resultat': all(greyed(sheet(6, 22, 20, 26, 3), sheet(12, 30, 20, 26, 3), sheet(18, 38, 20, 26, 3)), arrow(42, 52, 54, 52, HL, 2.6), rect(58, 22, 56, 58, C.white, 3, C.ink, 1.8), bars(86, 54, 1.4, [8, 12, 26], [C.grey2, C.grey2, GOLD]), star(102, 30, 6, GOLD), sheet(22, 84, 76, 24, 2, C.white)),
  // framträda: three frames – in the fog there is almost nothing, then a shape, and in the last frame the house and the tree stand out clearly.
  'sv3.framträda': all(...[0, 1, 2].map((i) => {
    const x = 4 + i * 39, scene = all(line(`M${x + 2} 86 L${x + 32} 86`, C.grey2, 2), rect(x + 6, 62, 14, 22, C.tan, 1, C.ink, 1.3), path(`M${x + 3} 63 L${x + 13} 52 L${x + 23} 63 Z`, C.red, C.ink, 1.3), rect(x + 11, 74, 5, 10, C.brown, 1, null), rect(x + 26, 72, 3, 12, C.brown, 1, null), circle(x + 27.5, 66, 6, C.green, C.ink, 1.2));
    const fog = (o: number) => line(`M${x + 4} 58 q6 -3 12 0 q6 3 12 0 M${x + 2} 70 q6 -3 12 0 q6 3 12 0 M${x + 6} 80 q6 -3 12 0 q6 3 12 0`, `rgba(201,206,212,${o})`, 5);
    return all(rect(x, 34, 34, 60, i === 2 ? C.white : '#eceef0', 4, i === 2 ? HL : C.grey, i === 2 ? 2.6 : 1.4),
      i === 0 ? all(`<g opacity="0.12">${scene}</g>`, fog(1)) : i === 1 ? all(`<g opacity="0.45">${scene}</g>`, fog(0.6)) : moving('sv3-framtrada', '0%{opacity:.1}60%,100%{opacity:1}', { dur: 3 }, scene));
  }), arrow(38, 104, 116, 104, HL, 2.6)),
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
  // giltig: the reasoning on the sheet holds all the way (dot → dot → star) and gets the red seal stamped on it; the grey sheet beside it has a gap and gets none.
  'sv3.giltig.2': all(greyed(rect(4, 34, 34, 50, C.white, 2, C.ink, 1.4), circle(12, 46, 3, C.grey, null), line('M15 46 L22 46', C.ink, 1.4), circle(30, 58, 3, C.grey, null), line('M27 62 L24 66', C.ink, 1.4, '2 3'), star(21, 74, 5, C.grey2)), no(21, 94, 6),
    rect(44, 30, 64, 80, C.white, 3, C.ink, 1.8), circle(56, 44, 4.5, BLUE, C.ink, 1.2), arrow(62, 44, 80, 44, C.ink, 2), circle(86, 44, 4.5, BLUE, C.ink, 1.2), arrow(86, 50, 76, 62, C.ink, 2), star(70, 68, 7, GOLD),
    circle(90, 92, 12, 'rgba(232,48,44,0.08)', RED, 2.6), path('M84 92 L88.5 97 L97 87', 'none', RED, 2.6),
    moving('sv3-giltig', '0%,20%{transform:translateY(-26px)}45%{transform:translateY(0)}60%,100%{transform:translateY(-6px)}', { dur: 2.8 }, rect(80, 4, 20, 8, C.brown, 3, C.ink, 1.4), rect(86, 10, 8, 10, C.brown, 1, C.ink, 1.2), rect(80, 20, 20, 7, RED, 1.5, C.ink, 1.3)),
    path('M74 80 l-4 -3 M106 80 l4 -3', 'none', HL, 1.6)),
};
