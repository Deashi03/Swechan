/**
 * Kompissvenska (R02-A07) → Studentliv, T06 and T07 (etapp 7): the student union and the first weeks, the
 * corridor, fika and lunch boxes, exam study, the student dinner, the exchange student, student housing,
 * money, the lab, cakes, parties and the day after. Most words are concrete things of student life, drawn
 * as small clear scenes; feelings and states are faces and postures. Verbs move (K10): the moving part
 * carries the meaning, the base state is the poster. No text that gives the word away.
 */
import { C, all, arrow, circle, ellipse, g, line, moving, path, rect, star, waBob, waGrow, waIn, waPulse, waShake, waSway, type Svg } from './kit';
import { type Build } from './figures';
import { T } from './people';
import { P, greyed, type Mood } from './blindFix';
import { bed, block, win } from './homeKit';

// ── Basics ───────────────────────────────────────────────────────────
const HL = C.accent;
const RED = '#e8302c';
const BLUE = '#5aa7e8';
const HI = '#f6e08a';
const GOLD = '#f2c14e';
const LN = '#9aa3ad';
const OVG = '#3f9a5a';
const f1 = (n: number) => n.toFixed(1);
const ground = line('M4 112 L116 112', C.grey2, 2);

// ── Figures ──────────────────────────────────────────────────────────
type Pt = [number, number];
type Fig = Build & { mood?: Mood; bg?: string };
/** A figure (with mood face) whose arms are posed: `l`/`r` are canvas points (elbow …, hand), starting at the shoulder. */
const F = (b: Fig, l?: Pt[], r?: Pt[]): Svg => {
  const x = b.x ?? 60, s = 0.84 * (b.h ?? 1), y0 = 112 - 49 * s;
  const col = b.grey ? C.grey : (b.top ?? C.sky), sk = b.grey ? C.grey2 : C.skin;
  const limb = (side: 1 | -1, pts: Pt[]) => {
    const sh: Pt = [x + side * 12 * s, y0 - 37 * s];
    const d = 'M' + [sh, ...pts].map(([a, c]) => `${f1(a)} ${f1(c)}`).join(' L');
    const h = pts[pts.length - 1]!;
    return all(g(`translate(${f1(x)} ${f1(y0)}) scale(${f1(side * s)} ${f1(s)})`, path('M14.9 -45 L25 -45 L25 4 L14.2 4 L14.2 -20 L14.9 -30 Z', b.bg ?? C.paper, null)), line(d, C.ink, 7.4 * s), line(d, col, 4.8 * s), circle(h[0], h[1], 3.1 * s, sk, C.ink, 1.1));
  };
  return all(P(b), r ? limb(1, r) : '', l ? limb(-1, l) : '');
};
const fig = (x: number, top: string, mood: Mood = 'smile', more: Partial<Fig> = {}, l?: Pt[], r?: Pt[]) => F({ x, top, mood, ...more }, l, r);
/** Canvas point of a figure-local point (figure at x, height factor h). */
const at = (x: number, h: number, lx: number, ly: number): Pt => { const s = 0.84 * h; return [x + lx * s, 112 - 49 * s + ly * s]; };
/** Small round cloth patches on the legs of a figure in an overall. */
const patches = (x: number, h: number, n: number) => all(...Array.from({ length: n }, (_, i) => {
  const [px, py] = at(x, h, i % 2 ? 6.5 : -6.5, 12 + Math.floor(i / 2) * 9);
  return circle(px, py, 3.2 * h, [GOLD, RED, BLUE, C.white, C.purple, C.orange][i % 6]!, C.ink, 0.8);
}));
/** A student in a one-colour overall; `n` patches on the legs. */
const ov = (x: number, col: string, n = 0, mood: Mood = 'smile', more: Partial<Fig> = {}, l?: Pt[], r?: Pt[]) => all(F({ x, top: col, bottom: col, mood, ...more }, l, r), patches(x, more.h ?? 1, n));
/** Head-and-shoulders figure facing us. */
const mini = (x: number, y: number, col: string, mood: 'smile' | 'frown' | 'flat' | 'laugh' = 'smile', s = 1, long = false) => g(`translate(${x} ${y}) scale(${s})`, long ? path('M-8 -6 C-9 6 9 6 8 -6 Z', C.hair, null) : '', path('M-10 16 C-10 4 10 4 10 16 Z', col, C.ink, 1.4), circle(0, -6, 7.5, C.skin, C.ink, 1.4), path('M-7.5 -8 C-7.5 -16 7.5 -16 7.5 -8 C4 -11 -4 -11 -7.5 -8 Z', C.hair, null),
  mood === 'laugh' ? path('M-4.4 -7 Q-2.6 -9 -0.8 -7 M0.8 -7 Q2.6 -9 4.4 -7', 'none', C.ink, 1) : all(circle(-2.6, -6, 1, C.ink, null), circle(2.6, -6, 1, C.ink, null)),
  mood === 'smile' ? path('M-2.6 -2.6 Q0 -0.6 2.6 -2.6', 'none', C.ink, 1.1) : mood === 'laugh' ? path('M-3 -3 Q0 2 3 -3 Z', '#c84a4a', C.ink, 0.9) : mood === 'flat' ? line('M-2.4 -2 L2.4 -2', C.ink, 1.1) : path('M-2.6 -1.4 Q0 -3.4 2.6 -1.4', 'none', C.ink, 1.1));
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
const q = (x: number, y: number, sz = 14, col: string = C.navy) => T(x, y + sz * 0.36, '?', sz, col);
const ok = (x: number, y: number, r = 8) => all(circle(x, y, r, C.green, C.ink, 1.2), path(`M${f1(x - r * 0.45)} ${y} L${f1(x - r * 0.1)} ${f1(y + r * 0.35)} L${f1(x + r * 0.5)} ${f1(y - r * 0.4)}`, 'none', C.white, r * 0.22));

// ── Things ───────────────────────────────────────────────────────────
const sheet = (x: number, y: number, w: number, h: number, n = 4, col: string = C.white, lc = LN) => all(rect(x, y, w, h, col, 2, C.ink, 1.4), ...Array.from({ length: n }, (_, i) => line(`M${x + 4} ${f1(y + 6 + i * ((h - 12) / Math.max(1, n - 1)))} L${x + w - 4} ${f1(y + 6 + i * ((h - 12) / Math.max(1, n - 1)))}`, lc, 1.3)));
const mug = (x: number, y: number, col: string = C.white, steam = true) => g(`translate(${x} ${y})`, path('M-6 -6 L6 -6 L5 6 C5 8 -5 8 -5 6 Z', col, C.ink, 1.4), path('M6 -3 C11 -3 11 4 5 4', 'none', C.ink, 1.4), steam ? line('M-2 -10 C-4 -13 0 -15 -2 -18 M3 -10 C1 -13 5 -15 3 -18', C.grey2, 1.3) : '');
const bun = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, ellipse(0, 0, 9, 6, '#d99a55', C.ink, 1.3), path('M-6 -1 C-3 -5 3 -5 5 -1 C2 -3 -2 -3 -4 0', 'none', '#8a5a2b', 1.4), circle(-2, -3, 0.8, C.white, null), circle(2, -2, 0.8, C.white, null), circle(4, -4, 0.8, C.white, null));
const beer = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, rect(-5, -10, 10, 16, GOLD, 1.5, C.ink, 1.3), path('M-5.5 -10 C-6 -14 6 -14 5.5 -10 Z', C.white, C.ink, 1.1), path('M5 -6 C10 -6 10 2 5 2', 'none', C.ink, 1.3));
const wine = (x: number, y: number, col: string = '#a3243b', s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-5 -14 L5 -14 C5 -6 2 -4 0 -4 C-2 -4 -5 -6 -5 -14 Z', 'rgba(220,240,252,0.7)', C.ink, 1.1), path('M-4.6 -10 L4.6 -10 C4 -6 2 -5 0 -5 C-2 -5 -4 -6 -4.6 -10 Z', col, null), line('M0 -4 L0 4 M-4 4 L4 4', C.ink, 1.2));
const shot = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-3.5 -8 L3.5 -8 L2.5 2 L-2.5 2 Z', 'rgba(220,240,252,0.8)', C.ink, 1.1), path('M-3 -5 L3 -5 L2.4 1.4 L-2.4 1.4 Z', '#f3e7b0', null));
const book = (x: number, y: number, col: string, s = 1) => g(`translate(${x} ${y}) scale(${s})`, rect(-10, -13, 20, 26, col, 2, C.ink, 1.4), line('M-6 -13 L-6 13', 'rgba(0,0,0,0.25)', 1.4), rect(-3, -8, 10, 5, 'rgba(255,255,255,0.8)', 1, null));
const music = (x: number, y: number, s = 1, col: string = C.navy) => g(`translate(${x} ${y}) scale(${s})`, path('M0 6 L0 -10 L8 -12 L8 4', 'none', col, 2), ellipse(-2.5, 6, 3.4, 2.6, col, null), ellipse(5.5, 4, 3.4, 2.6, col, null));
const ball = (x: number, y: number, r = 6) => all(circle(x, y, r, C.white, C.ink, 1.3), path(`M${x} ${f1(y - r * 0.4)} L${f1(x + r * 0.38)} ${f1(y - r * 0.1)} L${f1(x + r * 0.24)} ${f1(y + r * 0.34)} L${f1(x - r * 0.24)} ${f1(y + r * 0.34)} L${f1(x - r * 0.38)} ${f1(y - r * 0.1)} Z`, C.ink, null));
const clap = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, rect(-10, -4, 20, 14, C.dark, 1.5, C.ink, 1.3), path('M-10 -4 L-9 -10 L11 -10 L10 -4 Z', C.white, C.ink, 1.2), line('M-5 -10 L-6 -4 M1 -10 L0 -4 M7 -10 L6 -4', C.ink, 1.6));
const flagJp = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, rect(-9, -6, 18, 12, C.white, 1, C.ink, 1.2), circle(0, 0, 3.6, RED, null));
/** A tall university building with columns. */
const uni = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-28 -36 L0 -50 L28 -36 Z', C.beige, C.ink, 1.6), rect(-26, -36, 52, 6, C.beige, 1, C.ink, 1.4), ...[-18, -6, 6, 18].map((cx) => rect(cx - 3, -30, 6, 26, C.white, 1, C.ink, 1.2)), rect(-28, -4, 56, 5, C.beige, 1, C.ink, 1.4));
/** A calendar sheet with `n` days; the days in `hl` are coloured. */
const cal = (x: number, y: number, w: number, h: number, hl: number[] = [], col: string = HL, cols = 7, rows = 2) => all(rect(x, y, w, h, C.white, 3, C.ink, 1.5), rect(x, y, w, 9, C.red, 3, C.ink, 1.5),
  ...Array.from({ length: cols * rows }, (_, i) => { const cw = (w - 6) / cols, ch = (h - 15) / rows; return rect(x + 3 + (i % cols) * cw + 0.6, y + 12 + Math.floor(i / cols) * ch + 0.6, cw - 1.2, ch - 1.2, hl.includes(i) ? col : '#f3f1ec', 1, null); }));
const board = (x: number, y: number, w: number, h: number) => all(rect(x, y, w, h, '#2f5a46', 3, C.ink, 1.8), rect(x + 3, y + 3, w - 6, h - 6, '#3a6b54', 2, null), line(`M${x + 8} ${y + 10} L${x + w - 14} ${y + 10} M${x + 8} ${y + 17} L${x + w - 24} ${y + 17}`, 'rgba(255,255,255,0.7)', 1.4));

export const KOMPISC: Record<string, string> = {
  // ── k33 Nollning och kår ──
  // nollning: the first week – a calendar with the first days marked, and a row of new students in the same green overall following an older student with a flag.
  'kmc.nollning': all(ground, cal(70, 6, 44, 30, [0, 1, 2, 3, 4], C.green), line('M32 70 L32 30', C.brown, 2.2), path('M32 30 L48 34 L32 38 Z', GOLD, C.ink, 1.2),
    ov(16, RED, 6, 'laugh', { h: 0.8 }, undefined, [[28, 62], [32, 56]]),
    waIn('kmc-nollning', -14, 0, ov(44, OVG, 0, 'smile', { h: 0.62 }), ov(66, OVG, 0, 'smile', { h: 0.62, hairStyle: 'long' }), ov(88, OVG, 0, 'smile', { h: 0.62 }), ov(108, OVG, 0, 'shock', { h: 0.62, hairStyle: 'long' }))),
  // nolla (ny student): a new student in a brand-new overall without a single patch, map in hand, unsure; behind her the grey older students with full overalls.
  'kmc.nolla.3': all(ground, greyed(ov(18, RED, 6, 'smile', { h: 0.8 }), ov(102, RED, 6, 'smile', { h: 0.8 })),
    ov(60, OVG, 0, 'shock', { hairStyle: 'long' }, [[44, 56], [46, 46]], [[76, 56], [74, 46]]), g('translate(60 44)', rect(-15, -9, 30, 18, '#f3ecd2', 1, C.ink, 1.3), line('M-15 -3 L15 -3 M-5 -9 L-5 9 M5 -9 L5 9', '#c8bd96', 0.8), path('M-10 6 C-4 0 2 4 10 -6', 'none', HL, 1.4)), q(84, 14, 16)),
  // fadder: an older student (overall full of patches) has a hand on the shoulder of the new one and shows the way with an open hand.
  'kmc.fadder': all(ground, path('M96 112 L96 64 M90 64 L116 64 L116 76 L90 76 Z', C.ink, null), rect(88, 60, 28, 14, C.white, 2, C.ink, 1.3), arrow(92, 67, 112, 67, HL, 2.2), line('M100 74 L100 112', C.brown, 3),
    ov(30, RED, 6, 'smile', {}, [[24, 50], [44, 44]], [[56, 48], [72, 44]]), ov(56, OVG, 0, 'smile', { h: 0.82, hairStyle: 'long' })),
  // kår: one big union under one emblem speaks for all the students – the crowd below, the speaker at the university.
  'kmc.kår': all(ground, g('translate(86 74)', path('M-28 -36 L0 -50 L28 -36 Z', C.beige, C.ink, 1.6), rect(-26, -36, 52, 6, C.beige, 1, C.ink, 1.4), ...[-18, -6, 6, 18].map((cx) => rect(cx - 3, -30, 6, 26, C.white, 1, C.ink, 1.2)), rect(-28, -4, 56, 5, C.beige, 1, C.ink, 1.4)),
    g('translate(30 30)', path('M0 -18 L16 -12 C16 4 9 13 0 18 C-9 13 -16 4 -16 -12 Z', BLUE, C.ink, 1.8), star(0, -1, 8, GOLD)),
    ...[8, 22, 36, 50].map((x, i) => mini(x, 96, [C.orange, C.green, C.purple, C.sky][i]!, 'smile', 0.8, i % 2 === 1)), mini(16, 76, C.red, 'smile', 0.8), mini(42, 76, C.navy, 'smile', 0.8, true),
    line('M30 50 L30 66', C.grey, 1.4, '3 3'), waPulse('kmc-kar', say(84, 96, 28, 16, 62, 90, all(line('M76 92 L92 92 M76 97 L88 97 M76 102 L90 102', LN, 1.4)))), arrow(58, 86, 70, 80, HL, 2)),
  // kårhus: the students' own house – a flag with the union emblem, a sign with coffee and a beer glass, students going in.
  'kmc.kårhus': all(ground, rect(20, 44, 80, 68, '#c9775a', 2, C.ink, 2), path('M16 46 L60 22 L104 46 Z', C.dark, C.ink, 1.8), line('M60 22 L60 4', C.ink, 1.6), path('M60 4 L76 8 L60 12 Z', BLUE, C.ink, 1.1),
    ...[34, 86].map((x) => all(rect(x - 8, 54, 16, 14, '#fff3b0', 1, C.ink, 1.2), line(`M${x} 54 L${x} 68`, C.ink, 0.8))), rect(48, 50, 24, 18, C.white, 2, C.ink, 1.4), mug(56, 60, C.white, false), beer(66, 61, 0.7),
    rect(50, 80, 20, 32, C.brown, 1, C.ink, 1.4), circle(66, 96, 1.4, C.gold, null), mini(30, 98, C.green, 'smile', 0.8), mini(92, 98, C.orange, 'smile', 0.8, true)),
  // overall (studentoverall): the overall itself, top tied round the waist, both legs full of colourful patches.
  'kmc.overall.2': all(path('M40 30 L80 30 L84 106 L64 106 L60 56 L56 106 L36 106 Z', RED, C.ink, 2), path('M40 30 C30 34 22 48 26 60 L34 58 C32 48 36 40 42 38 Z M80 30 C90 34 98 48 94 60 L86 58 C88 48 84 40 78 38 Z', RED, C.ink, 1.8),
    path('M38 30 C50 24 70 24 82 30 C70 34 50 34 38 30 Z', '#b52a2a', C.ink, 1.6), path('M56 30 L60 22 L64 30', 'none', C.ink, 1.2),
    ...[[44, 50, GOLD], [46, 66, BLUE], [42, 82, C.white], [48, 96, C.purple], [74, 48, C.green], [74, 64, C.orange], [78, 80, GOLD], [72, 94, BLUE], [86, 68, C.white]].map(([x, y, c]) => all(circle(x as number, y as number, 5, c as string, C.ink, 1.1), circle(x as number, y as number, 2.6, 'none', C.ink, 0.6)))),
  // tygmärke: a round embroidered cloth patch is sewn onto the fabric; needle and thread go in and out.
  'kmc.tygmärke': all(rect(4, 8, 112, 104, RED, 6, C.ink, 2), line('M4 40 L116 40 M4 76 L116 76', '#c23a3a', 1, '2 4'),
    circle(56, 62, 30, GOLD, C.ink, 2), circle(56, 62, 26, 'none', C.white, 2, ), circle(56, 62, 22, BLUE, null), star(56, 62, 14, C.white),
    ...Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * Math.PI * 2; return line(`M${f1(56 + Math.cos(a) * 28)} ${f1(62 + Math.sin(a) * 28)} L${f1(56 + Math.cos(a) * 32)} ${f1(62 + Math.sin(a) * 32)}`, C.ink, 1.4); }),
    waSway('kmc-tygmarke', 8, g('translate(94 34)', line('M-6 4 C10 -6 14 -18 6 -26', '#2a2a8a', 1.4), line('M-10 8 L18 -18', C.silver, 2.4), circle(16, -16, 1.2, C.paper, null)))),
  // spex: a student play on a little stage – a "Napoleon" with paper hat and wooden sword; the audience laughs and asks for the scene again with raised arms.
  'kmc.spex': all(rect(4, 6, 112, 70, '#5a2a3a', 2, C.ink, 2), path('M4 6 C14 30 18 50 16 76 L4 76 Z M116 6 C106 30 102 50 104 76 L116 76 Z', '#b0303a', C.ink, 1.6), rect(4, 70, 112, 8, C.brown, 1, C.ink, 1.6),
    g('translate(0 -36)', fig(60, C.navy, 'laugh', { h: 0.72, bg: '#5a2a3a' }, [[44, 76], [36, 70]], [[74, 74], [86, 62]]), path('M47 45 C50 33 70 33 73 45 C66 42 54 42 47 45 Z', C.ink, C.ink, 1), line('M86 62 L100 46', C.tan, 2.4), circle(60, 98, 2, GOLD, null)),
    ...[14, 34, 54, 74, 94].map((x, i) => mini(x + 6, 102, [C.orange, C.green, C.purple, C.sky, C.pink][i]!, 'laugh', 0.85, i % 2 === 0)),
    waBob('kmc-spex', 4, line('M30 96 L24 82 M70 96 L76 82', C.ink, 3.6), circle(24, 81, 2.4, C.skin, C.ink, 1), circle(76, 81, 2.4, C.skin, C.ink, 1))),
  // studentförening: the notice board with the student groups – football, film and Japan – and two students choosing one.
  'kmc.studentförening': all(ground, rect(8, 8, 104, 58, '#c99a6a', 3, C.ink, 2),
    ...[[28, C.white, ball(28, 32, 9)], [60, '#e3f0fa', clap(60, 34, 1.1)], [92, '#fdeaea', flagJp(92, 32, 1.2)]].map(([x, col, inner]) => all(rect((x as number) - 14, 16, 28, 40, col as string, 2, C.ink, 1.3), circle(x as number, 18, 2, RED, C.ink, 0.8), inner as Svg, ...[0, 1, 2].map((i) => mini((x as number) - 8 + i * 8, 50, [C.orange, C.green, C.sky][i]!, 'smile', 0.32)))),
    fig(40, C.orange, 'smile', { h: 0.62, hairStyle: 'long' }), fig(78, C.green, 'smile', { h: 0.62 }, undefined, [[86, 86], [92, 70]])),
  // ── k34 Korridor och studentrum ──
  // korridor (studentboende): a long hall seen from above in section – six small rooms with a bed each along both sides, one big shared kitchen at the end.
  'kmc.korridor.2': all(rect(6, 10, 108, 100, '#efe6d6', 3, C.ink, 2), rect(6, 50, 80, 20, '#d8cdb8', 0, C.ink, 1.2),
    ...[0, 1, 2, 3].map((i) => all(rect(6 + i * 20, 10, 20, 40, C.white, 0, C.ink, 1.4), rect(9 + i * 20, 14, 8, 16, C.sky, 1, C.ink, 0.9), rect(9 + i * 20, 14, 8, 4, C.white, 1, C.ink, 0.8), rect(18 + i * 20, 38, 6, 8, C.tan, 1, C.ink, 0.8), line(`M${10 + i * 20} 50 L${20 + i * 20} 50`, '#d8cdb8', 2.4),
      rect(6 + i * 20, 70, 20, 40, C.white, 0, C.ink, 1.4), rect(9 + i * 20, 90, 8, 16, C.pink, 1, C.ink, 0.9), rect(9 + i * 20, 102, 8, 4, C.white, 1, C.ink, 0.8), rect(18 + i * 20, 74, 6, 8, C.tan, 1, C.ink, 0.8), line(`M${10 + i * 20} 70 L${20 + i * 20} 70`, '#d8cdb8', 2.4))),
    rect(86, 10, 28, 100, '#fdf3dc', 0, C.ink, 1.8), line('M86 52 L86 68', '#fdf3dc', 2.6), rect(90, 14, 20, 10, C.grey2, 1, C.ink, 1.1), circle(95, 19, 2.4, C.dark, null), circle(105, 19, 2.4, C.dark, null), rect(92, 46, 18, 28, C.tan, 2, C.ink, 1.2), ...[0, 1, 2].map((i) => circle(96 + (i % 2) * 10, 42 + i * 16, 2.6, C.brown, C.ink, 0.8)), rect(98, 84, 12, 22, C.white, 1, C.ink, 1.1),
    mini(46, 60, C.orange, 'smile', 0.6), mini(70, 60, C.green, 'smile', 0.6, true)),
  // studentrum: one small room – a bed, a desk with a laptop and books, a window; the student reads at the desk.
  'kmc.studentrum': all(rect(4, 8, 112, 104, '#f2e9da', 4, C.ink, 2), path('M4 86 L116 86 L116 112 L4 112 Z', '#d9c3a0', C.ink, 1.6), win(86, 34, 30, 28), bed(36, 96, 0.9, BLUE),
    rect(70, 70, 42, 4, C.tan, 1, C.ink, 1.4), line('M74 74 L74 100 M108 74 L108 100', C.brown, 2.4), rect(92, 60, 14, 10, C.dark, 1.5, C.ink, 1.2), path('M90 70 L108 70', 'none', C.ink, 1.6), ...[[72, RED], [76, C.green], [80, GOLD]].map(([x, c]) => rect(x as number, 56, 4, 14, c as string, 1, C.ink, 0.9)),
    mini(84, 62, C.purple, 'smile', 0.75, true), rect(14, 20, 20, 14, C.white, 1, C.ink, 1.1), flagJp(24, 27, 0.8)),
  // studentbostad: a block of homes just for students – students with backpacks and boxes on their way in; a grey ordinary family can't.
  'kmc.studentbostad': all(ground, block(54, 104, 72, 5, '#e6d3b3', 4), rect(48, 86, 12, 18, C.brown, 1, C.ink, 1.2), g('translate(54 8)', path('M-12 0 L0 -6 L12 0 L0 6 Z', C.ink, C.ink, 1), line('M8 2 L8 8', C.ink, 1.2), circle(8, 9, 1.4, GOLD, null)), rect(36, 8, 36, 2, 'none', 0, null),
    fig(100, C.orange, 'smile', { h: 0.62 }, undefined, [[106, 92], [108, 86]]), rect(103, 80, 12, 10, C.tan, 1, C.ink, 1.1), path('M93 74 L91 90 L97 90 Z', C.navy, C.ink, 1), fig(14, C.green, 'smile', { h: 0.62, hairStyle: 'long' }), path('M7 74 L5 90 L11 90 Z', RED, C.ink, 1)),
  // gemensamt kök: one kitchen, three people – each cooks on their own part of the long stove, each has an own cupboard with a colour.
  'kmc.gemensamt-kök': all(rect(4, 8, 112, 104, '#f2ede2', 4, C.ink, 2), ...[0, 1, 2, 3].map((i) => rect(10 + i * 26, 12, 22, 18, [RED, BLUE, C.green, GOLD][i]!, 2, C.ink, 1.3)), ...[0, 1, 2, 3].map((i) => circle(17 + i * 26, 21, 1.4, C.white, null)),
    rect(6, 78, 108, 34, C.white, 1, C.ink, 1.6), rect(6, 74, 108, 6, C.grey2, 1, C.ink, 1.4), rect(42, 84, 36, 24, C.dark, 2, C.ink, 1.4), rect(46, 90, 28, 14, '#5a5560', 1, null), line('M46 87 L74 87', C.silver, 1.6), ...[16, 30, 90, 104].map((x) => line(`M${x} 84 L${x} 108`, C.grey2, 1)), ...[22, 98].map((x) => line(`M${x - 3} 88 L${x + 3} 88`, C.ink, 1.6)), ...[24, 60, 96].map((x) => all(ellipse(x, 72, 10, 3, C.dark, C.ink, 1.2), path(`M${x - 9} 72 L${x - 8} 64 L${x + 8} 64 L${x + 9} 72 Z`, C.silver, C.ink, 1.2))),
    mini(24, 46, RED, 'smile', 0.8), mini(60, 46, BLUE, 'smile', 0.8, true), mini(96, 46, C.green, 'smile', 0.8)),
  // korridorsfest: the hall of the corridor at night – doors open on both sides, people dance in the middle, music and balloons.
  'kmc.korridorsfest': all(rect(4, 8, 112, 104, '#463e5e', 4, C.ink, 2), path('M30 40 L90 40 L116 112 L4 112 Z', '#6a5f86', null), line('M30 40 L4 112 M90 40 L116 112', C.ink, 1.4), rect(30, 14, 60, 26, '#5a5076', 0, C.ink, 1.4),
    ...[[12, 50], [22, 46]].map(([x, y]) => rect(x!, y!, 8, 30, '#fff3b0', 0, C.ink, 1)), ...[[100, 50], [90, 46]].map(([x, y]) => rect(x!, y!, 8, 30, '#fff3b0', 0, C.ink, 1)),
    g('translate(0 0)', fig(40, C.orange, 'laugh', { h: 0.62, bg: '#6a5f86' }, [[30, 74], [28, 62]], [[50, 74], [54, 62]]), fig(80, C.green, 'laugh', { h: 0.62, hairStyle: 'long', bg: '#6a5f86' }, [[70, 76], [66, 66]], [[90, 76], [94, 64]])),
    fig(60, C.pink, 'smile', { h: 0.55, bg: '#6a5f86' }),
    waBob('kmc-fest', 4, music(40, 26, 0.9, GOLD), music(80, 22, 0.9, C.pink)), ...[[16, 24, RED], [104, 22, BLUE]].map(([x, y, c]) => all(line(`M${x} ${(y as number) + 10} L${(x as number) + 2} ${(y as number) + 24}`, C.white, 0.8), ellipse(x as number, y as number, 6, 8, c as string, C.ink, 1.2)))),
  // arg lapp: a note on the fridge – an angry face and many exclamation marks, pointing at the dirty dishes left in the sink below.
  'kmc.arg-lapp': all(rect(10, 6, 56, 106, C.white, 4, C.ink, 2), line('M10 44 L66 44', C.ink, 1.6), rect(56, 22, 4, 12, C.grey, 1, C.ink, 1), rect(56, 54, 4, 16, C.grey, 1, C.ink, 1),
    waShake('kmc-arg-lapp', g('translate(38 70) rotate(-4)', rect(-20, -16, 40, 34, '#fff59a', 1, C.ink, 1.4), circle(0, -26, 3, RED, C.ink, 1), circle(-10, -6, 7, C.white, C.ink, 1.2), line('M-14 -10 L-11 -8 M-6 -10 L-9 -8', C.ink, 1.2), path('M-13 -1 Q-10 -4 -7 -1', 'none', C.ink, 1.2), T(9, 0, '!!!', 14, RED), line('M-15 8 L15 8 M-15 13 L9 13', LN, 1.4))),
    rect(70, 70, 46, 42, C.grey2, 1, C.ink, 1.6), rect(74, 66, 38, 8, C.silver, 2, C.ink, 1.4), ...[[80, 64], [90, 60], [100, 63]].map(([x, y]) => ellipse(x!, y!, 9, 3, C.white, C.ink, 1.2)), path('M84 56 L92 46 L96 50 L88 60 Z', C.white, C.ink, 1.1), ...[[82, 60], [96, 58], [104, 62]].map(([x, y]) => circle(x!, y!, 1.6, '#8a6a3a', null)), line('M108 54 L112 50 M110 58 L115 56', C.grey, 1.2)),
  // kylskåpshylla: an open fridge with four shelves, each with a name tag in its own colour; one shelf (the student's own, yellow) is pulled out a little.
  'kmc.kylskåpshylla': all(rect(20, 6, 74, 106, C.white, 4, C.ink, 2), rect(26, 12, 62, 94, '#e8f4fa', 2, C.ink, 1.2), path('M94 8 L114 16 L114 104 L94 110 Z', '#f3f6f8', C.ink, 1.6),
    ...[0, 1, 2, 3].map((i) => all(line(`M26 ${34 + i * 22} L88 ${34 + i * 22}`, C.ink, 1.6), rect(28, 26 + i * 22, 12, 6, [RED, BLUE, GOLD, C.green][i]!, 1, C.ink, 0.8))),
    rect(46, 22, 8, 12, C.white, 1, C.ink, 1), ellipse(66, 30, 7, 4, C.orange, C.ink, 1), rect(48, 46, 10, 10, '#f2d8a0', 1, C.ink, 1), rect(72, 64, 8, 14, BLUE, 1, C.ink, 1),
    waIn('kmc-kylskapshylla', -10, 0, g('translate(6 0)', rect(24, 76, 66, 4, HI, 1, C.ink, 1.4), rect(28, 70, 12, 6, GOLD, 1, C.ink, 0.8), circle(50, 72, 4, C.red, C.ink, 1), rect(60, 64, 8, 12, C.white, 1, C.ink, 1), ellipse(78, 73, 6, 3, '#f2c14e', C.ink, 1))),
    mini(108, 100, C.purple, 'smile', 0.6, true)),
  // ── k35 Fika och lunchlåda ──
  // micra: the lunch box turns round on the glass plate inside the microwave, the light is on and the steam rises.
  'kmc.micra': all(rect(8, 28, 104, 70, C.silver, 6, C.ink, 2), rect(14, 34, 68, 58, '#fff1b8', 3, C.ink, 1.6), rect(86, 34, 20, 58, C.grey2, 2, C.ink, 1.4), rect(90, 40, 12, 7, C.dark, 1, C.ink, 1), T(96, 46, '4:00', 5.5, '#7cf07c'), ...[0, 1, 2, 3, 4, 5].map((i) => circle(92 + (i % 2) * 8, 56 + Math.floor(i / 2) * 7, 2, C.white, C.ink, 0.8)), circle(96, 84, 3, C.dark, null),
    ellipse(48, 84, 26, 5, 'rgba(220,240,252,0.8)', C.ink, 1.2), moving('kmc-micra', '0%{transform:scaleX(1)}25%{transform:scaleX(.35)}50%{transform:scaleX(-1)}75%{transform:scaleX(-.35)}100%{transform:scaleX(1)}', { dur: 2.4, spin: true }, rect(32, 66, 32, 16, C.white, 3, C.ink, 1.4), rect(33, 72, 13, 9, C.orange, 1, null), rect(48, 72, 15, 9, '#e8d6a0', 1, null)),
    waPulse('kmc-micra-anga', line('M40 60 C37 54 43 50 40 44 M48 60 C45 54 51 50 48 44 M56 60 C53 54 59 50 56 44', C.grey, 1.6)), line('M14 104 L106 104', C.grey2, 2)),
  // fikarum: the room for breaks at work – a round table with cups and buns, the coffee machine and the fridge, two people talking.
  'kmc.fikarum': all(rect(4, 8, 112, 104, '#f4ece0', 4, C.ink, 2), path('M4 86 L116 86 L116 112 L4 112 Z', '#d9c3a0', C.ink, 1.4), win(60, 28, 26, 22), rect(92, 30, 20, 56, C.white, 2, C.ink, 1.4), line('M92 52 L112 52', C.ink, 1.2), rect(108, 36, 2, 10, C.grey, 1, null), rect(108, 58, 2, 14, C.grey, 1, null),
    rect(10, 56, 24, 30, C.tan, 1, C.ink, 1.4), rect(12, 40, 18, 16, C.dark, 2, C.ink, 1.2), rect(15, 48, 10, 8, 'rgba(220,240,252,0.8)', 1, C.ink, 0.8), rect(16, 52, 8, 4, '#6b3e1f', 0, null),
    ellipse(62, 82, 26, 6, C.tan, C.ink, 1.6), line('M62 88 L62 108 M52 108 L72 108', C.brown, 3), mug(52, 74, C.white, true), mug(72, 74, RED, true), bun(62, 77, 0.6),
    mini(38, 76, C.orange, 'smile', 0.85, true), mini(86, 76, C.navy, 'smile', 0.85)),
  // fikapaus: the work stops – the laptop is closed, the clock says three, and the two colleagues sit with coffee and a cinnamon bun.
  'kmc.fikapaus': all(ground, circle(96, 24, 15, C.white, C.ink, 1.8), line('M96 24 L96 13 M96 24 L105 24', C.ink, 2), circle(96, 24, 1.6, C.ink, null),
    rect(6, 82, 108, 6, C.tan, 2, C.ink, 1.6), line('M14 88 L14 112 M106 88 L106 112', C.brown, 3), path('M14 82 L40 82 L38 78 L16 78 Z', C.dark, C.ink, 1.2), greyed(sheet(18, 60, 18, 18, 3)),
    mini(42, 68, C.green, 'smile', 0.95, true), mini(84, 68, C.orange, 'smile', 0.95), mug(54, 74, C.white, true), mug(72, 74, C.sky, true), bun(63, 79, 0.7),
    waBob('kmc-fikapaus', 2, path('M30 30 C34 24 40 24 42 30 M48 26 C52 20 58 20 60 26', 'none', C.grey, 1.4))),
  // kaffekassa: a box with a slot next to the coffee pot – coins drop into it, one for each cup.
  'kmc.kaffekassa': all(ground, rect(64, 60, 44, 52, C.tan, 2, C.ink, 1.8), rect(78, 58, 16, 4, C.ink, 1, null), rect(70, 74, 32, 22, C.white, 2, C.ink, 1.2), mug(86, 86, C.white, false),
    waIn('kmc-kaffekassa', 0, -26, circle(86, 50, 5, C.gold, C.ink, 1.2), circle(86, 50, 2.6, 'none', '#b88a20', 1)),
    rect(14, 66, 32, 46, C.dark, 3, C.ink, 1.6), rect(18, 52, 24, 16, C.dark, 2, C.ink, 1.4), path('M20 84 L40 84 L38 104 L22 104 Z', 'rgba(220,240,252,0.7)', C.ink, 1.2), rect(23, 92, 14, 11, '#6b3e1f', 0, null), mug(56, 104, RED, true),
    ...[[106, 106], [112, 108], [72, 108]].map(([x, y]) => all(circle(x!, y!, 3.4, C.gold, C.ink, 0.9)))),
  // ── k36 Tentaplugg ──
  // tentaplugg: late at night behind a wall of books – the lamp is on, cups everywhere, and the exam day is circled on the calendar.
  'kmc.tentaplugg': all(rect(4, 8, 112, 104, '#3b4366', 4, C.ink, 2), circle(98, 26, 8, '#f4ecb0', null), circle(102, 23, 7, '#3b4366', null), cal(8, 14, 40, 28, [11], RED),
    circle(43, 33, 5, 'none', RED, 1.6), rect(6, 88, 108, 6, C.tan, 1, C.ink, 1.6), line('M14 94 L14 112 M106 94 L106 112', C.brown, 3),
    mini(60, 64, C.orange, 'frown', 1.1), path('M50 54 l-3 -4 M60 50 l0 -5 M70 54 l3 -4', 'none', C.ink, 1.2),
    ...[[18, 84, RED], [18, 76, BLUE], [20, 68, C.green], [96, 84, GOLD], [98, 76, C.purple], [96, 68, RED], [98, 60, BLUE]].map(([x, y, c]) => rect((x as number) - 12, y as number, 24, 8, c as string, 1, C.ink, 1.1)),
    sheet(44, 76, 32, 12, 2), mug(36, 82, C.white, false), mug(86, 52, C.white, false), line('M108 88 L100 70 L92 66', C.grey, 2), path('M86 62 L98 62 L94 70 L90 70 Z', HI, C.ink, 1.1)),
  // tentavecka: the whole week in the calendar is exam after exam – a paper and a pencil on every day, Monday to Friday.
  'kmc.tentavecka': all(ground, rect(6, 14, 108, 62, C.white, 4, C.ink, 1.8), rect(6, 14, 108, 12, RED, 4, C.ink, 1.8),
    ...[0, 1, 2, 3, 4].map((i) => all(rect(10 + i * 21, 30, 18, 42, '#fbf3e2', 2, C.ink, 1), sheet(13 + i * 21, 38, 12, 16, 3), line(`M${22 + i * 21} 62 L${28 + i * 21} 52`, GOLD, 2.4), circle(19 + i * 21, 66, 2, i < 2 ? C.green : C.grey2, null))),
    mini(30, 100, C.sky, 'frown', 0.8), mini(60, 100, C.purple, 'frown', 0.8, true), mini(90, 100, C.green, 'flat', 0.8)),
  // pluggkompis: two friends at one table with one book between them – one explains (light bulb), the other gets it.
  'kmc.pluggkompis': all(ground, rect(10, 82, 100, 6, C.tan, 2, C.ink, 1.6), line('M18 88 L18 112 M102 88 L102 112', C.brown, 3),
    mini(34, 68, C.orange, 'smile', 1.1, true), mini(86, 68, C.green, 'smile', 1.1), path('M48 82 L60 76 L72 82 L72 84 L60 79 L48 84 Z', C.white, C.ink, 1.3), line('M60 76 L60 82', C.ink, 1),
    line('M44 80 L52 76', C.ink, 4.4), line('M44 80 L52 76', C.orange, 2.8), say(34, 26, 30, 22, 36, 50, all(circle(34, 25, 6, HI, C.ink, 1.1), rect(31, 31, 6, 3, C.grey2, 1, C.ink, 0.8))),
    think(88, 26, 28, 20, -1, ok(88, 26, 6)), mug(102, 78, RED, false)),
  // skippa: the day's list – the lecture in the middle is crossed out, and the hop goes over it straight to the next thing (coffee in the sun).
  'kmc.skippa': all(rect(10, 10, 60, 96, C.white, 3, C.ink, 1.8), ...[0, 1, 2].map((i) => rect(16, 18 + i * 30, 48, 22, '#f3f1ec', 2, C.ink, 1)),
    book(28, 29, BLUE, 0.6), line('M38 25 L58 25 M38 32 L54 32', LN, 1.4), greyed(rect(20, 51, 16, 12, '#2f5a46', 1, C.ink, 1), line('M38 55 L58 55 M38 62 L54 62', LN, 1.4)), line('M18 50 L62 68 M62 50 L18 68', RED, 2.6),
    mug(28, 92, C.white, true), circle(50, 88, 6, C.yellow, C.ink, 1.1), line('M38 96 L58 96', LN, 1.4),
    path('M70 30 C100 34 100 86 70 90', 'none', HL, 2.6, ), path('M74 85 L69 90 L76 94', 'none', HL, 2.6),
    moving('kmc-skippa', '0%{transform:translate(0,0)}50%{transform:translate(22px,30px)}100%{transform:translate(0,60px)}', { dur: 2.2 }, mini(80, 26, C.orange, 'smile', 0.7))),
  // hinna ikapp: the others' work is already at the line; her bar grows until it reaches the line too, and the pile of papers shrinks.
  'kmc.hinna-ikapp': all(ground, line('M88 14 L88 72', HL, 2, '4 3'), greyed(rect(10, 18, 78, 14, C.grey, 3, C.ink, 1.2), mini(98, 25, C.grey, 'smile', 0.6)),
    rect(10, 44, 78, 14, C.white, 3, C.ink, 1.2), moving('kmc-hinna-ikapp', '0%{transform:scaleX(.4)}70%,100%{transform:scaleX(1)}', { dur: 3 }, rect(10, 44, 78, 14, C.green, 3, C.ink, 1.2)), ok(100, 51, 7),
    fig(36, C.purple, 'smile', { h: 0.5, hairStyle: 'long' }, [[26, 92], [24, 84]], [[46, 92], [48, 84]]), ...[0, 1, 2].map((i) => sheet(64 + i * 2, 98 - i * 4, 22, 14, 2))),
  // läsa (studera): with books under her arm she walks into the university; above it the subject she studies (a chart and coins: economics).
  'kmc.läsa.2': all(ground, g('translate(80 112) scale(1.3)', path('M-28 -36 L0 -50 L28 -36 Z', C.beige, C.ink, 1.4), rect(-26, -36, 52, 6, C.beige, 1, C.ink, 1.2), ...[-18, -6, 6, 18].map((cx) => rect(cx - 3, -30, 6, 26, C.white, 1, C.ink, 1)), rect(-28, -4, 56, 4, C.beige, 1, C.ink, 1.2)),
    rect(4, 8, 40, 34, C.white, 3, C.ink, 1.4), line('M10 36 L10 14 M10 36 L40 36', C.ink, 1.2), path('M12 32 L20 26 L28 28 L38 16', 'none', C.green, 2), circle(30, 24, 0, 'none', null), circle(22, 16, 4, C.gold, C.ink, 0.9), line('M44 26 L62 40', C.grey, 1.4, '3 3'),
    waIn('kmc-lasa', -26, 0, fig(34, C.orange, 'smile', { h: 0.62, hairStyle: 'long' }, undefined, [[40, 92], [44, 86]]), book(44, 86, BLUE, 0.5), book(47, 84, RED, 0.5))),
  // klara sig: alone on a narrow log over the stream, she wobbles but stays up and gets across – no hand needed.
  'kmc.klara.2': all(rect(4, 86, 112, 26, '#9fd0f0', 3, null), line('M10 96 q6 -3 12 0 M44 102 q6 -3 12 0 M84 96 q6 -3 12 0', C.white, 1.4), rect(4, 80, 18, 32, '#a9c98e', 2, C.ink, 1.4), rect(98, 80, 18, 32, '#a9c98e', 2, C.ink, 1.4),
    rect(16, 78, 88, 6, C.brown, 3, C.ink, 1.4),
    waSway('kmc-klara', 6, g('translate(0 -34)', fig(60, C.green, 'smile', { h: 0.62 }, [[48, 76], [38, 70]], [[72, 76], [82, 70]]))), ok(100, 24, 8)),
  // ── k37 Sittning och fest ──
  // sittning: the long table seen from the end – candles, plates and glasses, songbooks open, people in fine clothes on both sides, one stands with a glass.
  'kmc.sittning': all(rect(4, 8, 112, 104, '#4a3a5a', 4, C.ink, 2), path('M44 44 L76 44 L112 112 L8 112 Z', C.white, C.ink, 1.6),
    ...[[50, 52], [70, 52], [44, 68], [76, 68], [36, 88], [84, 88]].map(([x, y]) => ellipse(x!, y!, 6 + (y! - 44) * 0.1, 2.4 + (y! - 44) * 0.05, '#f3f1ec', C.ink, 1)),
    ...[[60, 50], [60, 70], [60, 96]].map(([x, y], i) => all(rect(x! - 1.5 - i * 0.4, y! - 10 - i * 3, 3 + i * 0.8, 10 + i * 3, C.white, 1, C.ink, 0.8), path(`M${x} ${y! - 16 - i * 3} q2 3 0 5 q-2 -2 0 -5 Z`, GOLD, null))),
    ...[[30, 52, C.navy], [24, 72, C.dark], [16, 96, C.navy]].map(([x, y, c], i) => mini(x as number, y as number, c as string, 'smile', 0.7 + i * 0.15)),
    ...[[90, 52, '#a3243b'], [96, 72, C.navy], [104, 96, '#2f6b4a']].map(([x, y, c], i) => mini(x as number, y as number, c as string, 'laugh', 0.7 + i * 0.15, true)),
    path('M50 82 L60 78 L70 82 L70 86 L60 82 L50 86 Z', RED, C.ink, 1), wine(46, 104, '#a3243b', 0.8), wine(74, 104, '#a3243b', 0.8),
    waBob('kmc-sittning', 2, music(24, 26, 0.8, GOLD), music(96, 26, 0.8, GOLD))),
  // snapsvisa: four friends hold up small glasses and sing together from the songbook before they drink – notes in the air.
  'kmc.snapsvisa': all(ground, rect(6, 88, 108, 6, C.tan, 2, C.ink, 1.6), line('M14 94 L14 112 M106 94 L106 112', C.brown, 3),
    ...[[22, C.navy, false], [48, '#a3243b', true], [74, C.green, false], [100, C.purple, true]].map(([x, c, l]) => mini(x as number, 74, c as string, 'laugh', 1, l as boolean)),
    ...[22, 48, 74, 100].map((x) => all(line(`M${x + 8} 86 L${x + 12} 66`, C.ink, 4), line(`M${x + 8} 86 L${x + 12} 66`, C.skin, 2.6), shot(x + 12, 64, 0.9))),
    path('M50 86 L60 82 L70 86 L70 88 L60 84 L50 88 Z', RED, C.ink, 1),
    waBob('kmc-snapsvisa', 4, music(22, 30, 1, C.navy), music(54, 22, 1, C.navy), music(86, 30, 1, C.navy))),
  // bordsherre: at the fine dinner table he sits next to her, turns to her, talks and raises his glass to her; the others at the table are grey.
  'kmc.bordsherre': all(rect(4, 84, 112, 28, C.white, 2, C.ink, 1.6), greyed(mini(14, 72, C.dark, 'smile', 0.9), mini(106, 72, C.dark, 'smile', 0.9, true)),
    mini(44, 70, C.navy, 'smile', 1.2), mini(76, 70, '#a3243b', 'laugh', 1.2, true), line('M52 86 L60 68', C.ink, 4.4), line('M52 86 L60 68', C.navy, 2.8), wine(60, 70, '#f3e7b0', 0.8), wine(84, 84, '#f3e7b0', 0.8),
    say(58, 26, 30, 18, 50, 52, all(circle(50, 26, 2.2, C.navy, null), circle(58, 26, 2.2, C.navy, null), circle(66, 26, 2.2, C.navy, null))),
    ellipse(44, 96, 10, 3, '#f3f1ec', C.ink, 1), ellipse(76, 96, 10, 3, '#f3f1ec', C.ink, 1)),
  // ── k38 Utbytesstudent och kursare ──
  // kursare: in the lecture hall two students sit side by side with the same course book (same cover); the rest of the hall is grey.
  'kmc.kursare': all(rect(4, 8, 112, 104, '#efe7da', 4, C.ink, 2), board(28, 14, 64, 26), greyed(...[16, 40, 80, 104].map((x) => mini(x, 62, C.grey, 'smile', 0.8))),
    rect(6, 72, 108, 8, C.tan, 1, C.ink, 1.4), rect(6, 102, 108, 8, C.tan, 1, C.ink, 1.4), greyed(mini(20, 92, C.grey, 'smile', 0.9), mini(100, 92, C.grey, 'smile', 0.9)),
    mini(46, 90, C.orange, 'smile', 1, true), mini(74, 90, C.green, 'smile', 1), book(44, 104, C.purple, 0.55), book(76, 104, C.purple, 0.55), star(44, 102, 3, GOLD), star(76, 102, 3, GOLD),
    path('M52 80 Q60 74 68 80', 'none', HL, 1.6)),
  // terminsstart: the calendar turns to the end of August and the new term begins – students with bags and a suitcase stream into the university.
  'kmc.terminsstart': all(ground, uni(84, 104, 1.05), rect(6, 8, 36, 30, C.white, 3, C.ink, 1.4), rect(6, 8, 36, 9, RED, 3, C.ink, 1.4), T(24, 33, '8', 14, C.ink), circle(34, 24, 0, 'none', null),
    waIn('kmc-terminsstart', -24, 0, fig(22, C.orange, 'smile', { h: 0.55 }, undefined, [[28, 96], [32, 92]]), rect(30, 92, 10, 16, C.navy, 2, C.ink, 1.1), line('M35 92 L35 88', C.ink, 1.4),
      fig(46, C.green, 'smile', { h: 0.55, hairStyle: 'long' }), path('M38 70 L36 86 L42 86 Z', C.purple, C.ink, 1)),
    path('M50 44 c4 -3 8 0 10 -4 M100 30 c3 -2 6 0 8 -3', 'none', C.orange, 2)),
  // studentkort: the student card in the phone – photo, name lines and the student cap; next to it a price tag that is cut in half.
  'kmc.studentkort': all(g('translate(4 0)', rect(26, 8, 48, 96, C.dark, 7, C.ink, 2), rect(30, 16, 40, 78, '#eaf3fa', 2, null), circle(50, 98, 2.4, C.grey, null),
    rect(32, 26, 36, 50, C.white, 3, C.ink, 1.2), rect(32, 26, 36, 9, BLUE, 3, null), path('M44 31 L50 28 L56 31 L50 34 Z', C.ink, null), rect(36, 40, 14, 17, '#cfe3f0', 1, C.ink, 0.9), mini(43, 52, C.orange, 'smile', 0.45),
    line('M53 43 L65 43 M53 48 L63 48 M53 53 L61 53 M36 64 L64 64 M36 69 L58 69', LN, 1.4)),
    g('translate(98 70) rotate(12)', path('M-12 -16 L10 -16 L14 -2 L10 12 L-12 12 Z', C.yellow, C.ink, 1.4), circle(6, -2, 2, C.white, C.ink, 0.9), line('M-8 -6 L2 2', RED, 2), T(-3, 8, '½', 10, RED))),
  // studentpub: a cosy bar run by students – the counter with taps, a student behind it, friends with glasses at a little table.
  'kmc.studentpub': all(rect(4, 8, 112, 104, '#5b4636', 4, C.ink, 2), ...[[20, 20], [50, 16], [80, 20]].map(([x, y]) => all(line(`M${x} 8 L${x} ${y}`, C.ink, 1), circle(x!, y! + 4, 4, '#ffd77a', C.ink, 1))),
    rect(4, 66, 112, 10, C.brown, 1, C.ink, 1.6), rect(4, 76, 112, 36, '#7a5236', 1, C.ink, 1.4), ...[70, 80, 90].map((x) => all(line(`M${x} 66 L${x} 52 L${x + 4} 52`, C.silver, 2.4), circle(x, 50, 2.2, RED, C.ink, 0.8))),
    mini(30, 52, BLUE, 'smile', 1, true), g('translate(30 46)', path('M-8 -8 L0 -12 L8 -8 L0 -4 Z', C.ink, null)), beer(48, 60, 0.7), beer(98, 60, 0.7),
    mini(26, 96, C.green, 'laugh', 0.9), mini(60, 96, C.orange, 'laugh', 0.9, true), mini(94, 96, C.purple, 'smile', 0.9), beer(42, 104, 0.6), beer(78, 104, 0.6)),
  // mingla: with a glass in her hand she goes from one little group to the next, a short chat with each.
  'kmc.mingla': all(ground, fig(14, C.navy, 'smile', { h: 0.62 }), fig(30, C.green, 'smile', { h: 0.62, hairStyle: 'long' }), fig(92, C.orange, 'smile', { h: 0.62 }), fig(108, C.sky, 'smile', { h: 0.62 }),
    say(22, 16, 22, 14, 22, 30, all(circle(17, 16, 1.6, C.navy, null), circle(22, 16, 1.6, C.navy, null), circle(27, 16, 1.6, C.navy, null))), say(100, 16, 22, 14, 100, 30, all(circle(95, 16, 1.6, C.navy, null), circle(100, 16, 1.6, C.navy, null), circle(105, 16, 1.6, C.navy, null))),
    path('M30 112 C44 104 76 104 90 112', 'none', HL, 1.6, ), path('M84 106 L90 112 L82 112', 'none', HL, 1.6),
    moving('kmc-mingla', '0%,10%{transform:translate(-14px,0)}50%,60%{transform:translate(14px,0)}100%{transform:translate(-14px,0)}', { dur: 4 }, fig(60, '#a3243b', 'smile', { h: 0.62, hairStyle: 'long' }, undefined, [[68, 86], [70, 78]]), wine(70, 80, '#f3e7b0', 0.7))),
  // gasque: an old festive hall with a chandelier and portraits – long table, candelabra, everyone in evening dress standing up to sing from the songbook.
  'kmc.gasque': all(rect(4, 8, 112, 104, '#7a2f3a', 4, C.ink, 2), ...[24, 96].map((x) => all(rect(x - 9, 16, 18, 22, '#e0b23c', 1, C.ink, 1.2), rect(x - 6, 19, 12, 16, '#5a4a3a', 1, null), circle(x, 25, 3, C.skin, null))),
    line('M60 8 L60 18', C.ink, 1.2), path('M46 22 Q60 30 74 22', 'none', GOLD, 2), ...[46, 53, 60, 67, 74].map((x) => all(line(`M${x} ${x === 60 ? 26 : 24} L${x} 18`, GOLD, 1.4), circle(x, 16, 1.6, '#fff3b0', null))),
    ...[[18, C.dark, false], [40, '#2f6b4a', true], [80, C.dark, false], [102, '#a3243b', true]].map(([x, c, l]) => mini(x as number, 64, c as string, 'laugh', 1.05, l as boolean)),
    ...[18, 40, 80, 102].map((x) => path(`M${x - 7} 78 L${x} 74 L${x + 7} 78 L${x + 7} 81 L${x} 77 L${x - 7} 81 Z`, C.white, C.ink, 0.9)),
    rect(4, 82, 112, 30, C.white, 1, C.ink, 1.6), ...[34, 60, 86].map((x) => all(rect(x - 1.4, 68, 2.8, 14, C.white, 1, C.ink, 0.8), path(`M${x} 63 q2 3 0 5 q-2 -2 0 -5 Z`, GOLD, null))), wine(24, 96, '#a3243b', 0.8), wine(96, 96, '#a3243b', 0.8),
    waBob('kmc-gasque', 3, music(60, 48, 0.8, GOLD))),
  // ── k39 Studentlägenhet och bostadskö ──
  // studentlägenhet: right by the university (left), a small flat of her own for students – a graduation-cap sign over the door, and inside, in one small room: bed, desk with books, her own little kitchen and her own shower.
  'kmc.studentlägenhet': all(ground, uni(18, 112, 0.5), line('M30 104 L36 104', LN, 1.4, '2 2'),
    rect(38, 30, 78, 82, '#f2e9da', 2, C.ink, 2), path('M36 31 L77 12 L118 31', 'none', C.ink, 2), circle(77, 22, 6.5, C.white, C.ink, 1.2),
    g('translate(77 22)', path('M-5 -1 L0 -3.6 L5 -1 L0 1.6 Z', C.dark, null), path('M-3 0 L-3 2.6 C-1 4 1 4 3 2.6 L3 0', C.dark, null), line('M4.4 -1 L4.4 3', GOLD, 0.9)),
    line('M98 30 L98 112', C.ink, 1.4), rect(100, 36, 14, 76, '#dff0f7', 0, null), line('M104 40 L104 46 M102 46 L108 46', C.silver, 2), path('M103 48 l-1 6 M106 48 l0 6 M109 48 l1 6', 'none', BLUE, 1), path('M100 40 C104 60 98 80 100 112', 'none', C.white, 2.4),
    rect(76, 66, 20, 20, C.white, 1, C.ink, 1.3), circle(81, 66, 2.4, C.dark, null), circle(90, 66, 2.4, C.dark, null), rect(80, 86, 16, 26, C.white, 1, C.ink, 1.2), line('M80 98 L96 98', C.ink, 0.8),
    path('M80 62 L88 62 L87 58 L81 58 Z', C.silver, C.ink, 0.9), line('M83 56 C81 53 85 51 83 48', C.grey2, 1),
    win(56, 48, 18, 14), rect(40, 76, 30, 4, C.tan, 1, C.ink, 1.2), line('M43 80 L43 96 M67 80 L67 96', C.brown, 2), book(48, 70, RED, 0.35), book(54, 70, BLUE, 0.35), rect(58, 66, 10, 9, C.dark, 1, C.ink, 0.9),
    rect(40, 100, 32, 8, C.purple, 2, C.ink, 1.2), rect(40, 96, 8, 5, C.white, 2, C.ink, 1), line('M42 108 L42 112 M70 108 L70 112', C.brown, 2),
    mini(60, 90, C.orange, 'smile', 0.62, true)),
  // köpoäng: the housing queue – each person has a bar of points that grows every day; the one with the tallest bar (gold) gets the key to the flat.
  'kmc.köpoäng': all(ground, block(100, 112, 28, 4, '#e6d3b3', 2), rect(96, 96, 8, 16, C.brown, 1, C.ink, 1.1),
    ...[[18, 14, C.grey], [38, 24, C.grey], [58, 36, C.grey], [78, 50, GOLD]].map(([x, h, c]) => all(rect((x as number) - 5, 68 - (h as number), 10, h as number, c as string, 1.5, C.ink, 1.1))),
    greyed(mini(18, 92, C.grey, 'smile', 0.8), mini(38, 92, C.grey, 'smile', 0.8, true), mini(58, 92, C.grey, 'smile', 0.8)), mini(78, 92, C.green, 'smile', 0.85, true),
    cal(4, 8, 30, 20, [0, 1, 2, 3, 4, 5, 6], C.green, 7, 1), arrow(36, 18, 48, 18, C.green, 1.8),
    waGrow('kmc-kopoang', g('translate(88 8)', circle(-8, 0, 5, 'none', C.gold, 2.4), line('M-3 0 L8 0 M5 0 L5 4 M8 0 L8 3', C.gold, 2.4)))),
  // möblerad: a room with everything already in it – bed, table and chair, lamp, rug; the grey room next to it is empty.
  'kmc.möblerad': all(greyed(rect(4, 30, 40, 60, C.white, 2, C.ink, 1.4), win(24, 50, 14, 12)),
    rect(50, 14, 66, 96, '#f2e9da', 3, C.ink, 2), line('M50 86 L116 86', C.ink, 1.2), win(96, 34, 16, 14), bed(72, 104, 0.55, BLUE), ellipse(84, 104, 22, 3, '#d98c6a', null),
    rect(92, 70, 20, 3, C.tan, 1, C.ink, 1.1), line('M95 73 L95 86 M109 73 L109 86', C.brown, 1.8), line('M90 64 L90 86 M86 76 L90 76', C.brown, 1.6), line('M106 70 L106 58', C.ink, 1), path('M101 58 L111 58 L108 52 L104 52 Z', GOLD, C.ink, 1),
    rect(54, 24, 14, 10, C.white, 1, C.ink, 1), rect(56, 26, 10, 6, '#bfe3f5', 0, null), ok(112, 20, 6)),
  // hyra ut: the owner gives her key to the new tenant, and the money goes back the other way – the flat behind them.
  'kmc.hyra-ut': all(ground, block(60, 48, 30, 2, '#e6d3b3', 2), rect(56, 36, 8, 12, C.brown, 1, C.ink, 1),
    fig(18, C.purple, 'smile', { h: 0.62, hairStyle: 'long' }, undefined, [[28, 84], [36, 80]]), fig(102, C.green, 'smile', { h: 0.62 }, [[92, 84], [84, 80]]),
    waIn('kmc-hyra-ut', -22, 0, g('translate(52 80)', circle(-5, 0, 4, 'none', C.gold, 2.2), line('M-1 0 L7 0 M4 0 L4 3', C.gold, 2.2))),
    waIn('kmc-hyra-ut-pengar', 24, 0, circle(66, 66, 4.6, C.gold, C.ink, 1.1), circle(74, 62, 4.6, C.gold, C.ink, 1.1)),
    arrow(38, 92, 74, 92, HL, 2), arrow(82, 54, 46, 54, C.gold, 2)),
  // flytta in: with a moving box in her arms she walks in through the open door of the new flat; more boxes wait on the floor.
  'kmc.flytta-in': all(ground, rect(56, 20, 60, 92, '#f2e9da', 2, C.ink, 2), rect(66, 44, 24, 68, '#fff3b0', 1, C.ink, 1.4), path('M66 44 L56 50 L56 112 L66 112 Z', C.brown, C.ink, 1.4),
    ...[[98, 100], [104, 88], [108, 100]].map(([x, y]) => rect(x! - 7, y! - 6, 14, 12, C.tan, 1, C.ink, 1.1)), rect(92, 30, 18, 14, C.white, 1, C.ink, 1), circle(101, 37, 3, GOLD, null),
    waIn('kmc-flytta-in', -30, 0, fig(56, C.orange, 'smile', { h: 0.62, hairStyle: 'long' }, [[48, 82], [52, 78]], [[64, 82], [60, 78]]), rect(46, 68, 20, 14, C.tan, 1, C.ink, 1.3), line('M46 72 L66 72', C.brown, 1))),
  // korridorsrum: one of the doors along the corridor is hers – it stands open on a small room with a bed; the shared kitchen is at the end.
  'kmc.korridorsrum': all(rect(4, 8, 112, 104, '#e9e1d2', 4, C.ink, 2), path('M40 36 L80 36 L80 76 L40 76 Z', '#f8efd8', C.ink, 1.4), path('M4 112 L40 76 L80 76 L116 112 Z', '#cdbfa6', C.ink, 1.4), line('M4 8 L40 36 M116 8 L80 36', C.ink, 1.4),
    rect(50, 44, 20, 24, C.white, 1, C.ink, 1), path('M54 52 L66 52 L66 60 L54 60 Z', C.silver, C.ink, 1), line('M57 50 C55 47 59 46 57 43 M63 50 C61 47 65 46 63 43', C.grey2, 1),
    path('M88 44 L104 30 L104 100 L88 84 Z', C.white, C.ink, 1.2), path('M16 30 L32 44 L32 84 L16 100 Z', '#fff3b0', C.ink, 1.4), path('M16 30 L4 26 L4 104 L16 100 Z', C.brown, C.ink, 1.2),
    path('M18 82 L30 74 L30 80 L18 90 Z', BLUE, C.ink, 1), path('M18 80 L22 77 L22 81 L18 84 Z', C.white, C.ink, 0.8), mini(24, 62, C.orange, 'smile', 0.6, true)),
  // ── k40 Pank och studentrabatt ──
  // extrajobb: evenings after the lectures she works a few hours at the till – the backpack with books is behind the counter, the moon outside.
  'kmc.extrajobb': all(rect(4, 8, 112, 104, '#f2ede2', 4, C.ink, 2), rect(70, 14, 40, 28, '#3b4366', 2, C.ink, 1.4), circle(98, 26, 6, '#f4ecb0', null), circle(101, 24, 5, '#3b4366', null),
    ...[0, 1].map((i) => all(rect(8, 22 + i * 20, 54, 3, C.tan, 1, C.ink, 1), ...[0, 1, 2, 3, 4].map((j) => rect(12 + j * 10, 12 + i * 20, 7, 10, [RED, GOLD, C.green, BLUE, C.orange][(i + j) % 5]!, 1, C.ink, 0.8)))),
    mini(46, 66, C.green, 'smile', 1.1, true), g('translate(46 62)', rect(-6, 4, 12, 8, C.white, 1, C.ink, 0.8)), rect(4, 78, 112, 34, C.tan, 1, C.ink, 1.6), rect(74, 64, 24, 14, C.dark, 2, C.ink, 1.2), rect(77, 67, 18, 8, '#9fe0a8', 1, null),
    path('M14 78 L12 62 L26 60 L28 78 Z', C.navy, C.ink, 1.2), book(20, 64, RED, 0.4), mini(104, 96, C.orange, 'smile', 0.8)),
  // knaper: at the till she counts her last coins one by one into her palm – the price on the screen is just barely covered; only bread and pasta in the basket.
  'kmc.knaper': all(ground, rect(4, 80, 112, 32, '#c9b79a', 2, C.ink, 1.8), line('M4 86 L116 86', C.ink, 1),
    rect(84, 50, 28, 18, C.dark, 2, C.ink, 1.4), rect(87, 53, 22, 12, '#9fe0a8', 1, null), ...[0, 1, 2].map((i) => circle(93 + i * 5, 59, 1.8, C.gold, C.ink, 0.6)), rect(94, 68, 8, 12, C.grey, 1, C.ink, 1),
    g('translate(62 78)', rect(-11, -10, 7, 10, '#e9c27a', 2, C.ink, 1), path('M-2 0 L-2 -12 L6 -12 L6 0 Z', '#f2e3b3', C.ink, 1), line('M0 -9 L4 -9', C.red, 1)),
    fig(36, C.sky, 'frown', { h: 0.92 }, [[24, 66], [30, 70]], [[50, 60], [62, 56]]), path('M24 22 C26 26 22 28 24 22 Z', '#9fd0f0', C.ink, 0.8),
    ellipse(64, 56, 8, 3.4, C.skin, C.ink, 1.2), circle(60, 53, 3, C.gold, C.ink, 0.9), circle(66, 53, 3, C.gold, C.ink, 0.9),
    moving('kmc-knaper', '0%,20%{transform:translate(0,-12px);opacity:0}45%,100%{transform:translate(0,0);opacity:1}', { dur: 2.4 }, circle(70, 52, 3, C.gold, C.ink, 0.9)),
    T(60, 44, '1', 6, C.ink), T(66, 44, '2', 6, C.ink), T(72, 44, '3', 6, C.ink)),
  // ── k41 Labb och slutspurt ──
  // labb: the lab room – a long bench with flasks and a rack of test tubes, a sink, and a student in a white coat and glasses.
  'kmc.labb': all(rect(4, 8, 112, 104, '#e6eef0', 4, C.ink, 2), rect(4, 76, 112, 6, '#5a6b74', 1, C.ink, 1.6), rect(8, 82, 104, 30, C.white, 1, C.ink, 1.4), line('M60 82 L60 112', C.ink, 1),
    ...[[14, 40], [36, 40], [86, 40], [108, 40]].map(([x, y]) => rect(x! - 8, y! - 26, 16, 22, '#cfe3f0', 1, C.ink, 1)),
    path('M76 52 L84 52 L84 60 L94 74 L66 74 L76 60 Z', 'rgba(220,240,252,0.7)', C.ink, 1.4), path('M70 70 L90 70 L94 74 L66 74 Z', C.green, null), rect(96, 64, 16, 10, C.tan, 1, C.ink, 1), ...[99, 104, 109].map((x, i) => all(rect(x - 1.6, 54, 3.2, 16, 'rgba(220,240,252,0.8)', 1, C.ink, 0.8), rect(x - 1.6, 62, 3.2, 8, [RED, BLUE, GOLD][i]!, 0, null))),
    F({ x: 34, top: C.white, bottom: C.navy, mood: 'smile', h: 0.62 }, undefined, [[44, 76], [52, 70]]), g('translate(34 72)', rect(-6.5, -17.6, 5.4, 3.4, 'none', 1, C.ink, 1), rect(1.1, -17.6, 5.4, 3.4, 'none', 1, C.ink, 1))),
  // labba: two students at the bench – she pours from the test tube into the flask and the liquid bubbles and changes colour; he writes it down.
  'kmc.labba': all(rect(4, 74, 112, 6, '#5a6b74', 1, C.ink, 1.6), line('M4 112 L116 112', C.grey2, 2), mini(28, 58, C.white, 'smile', 1.1, true), mini(96, 58, C.white, 'smile', 1.1), sheet(84, 62, 22, 14, 2),
    path('M54 44 L64 44 L64 54 L76 72 L42 72 L54 54 Z', 'rgba(220,240,252,0.7)', C.ink, 1.6), path('M48 64 L70 64 L76 72 L42 72 Z', C.purple, null),
    waSway('kmc-labba-ror', 10, g('translate(44 30) rotate(-40)', rect(-3, -16, 6, 22, 'rgba(220,240,252,0.8)', 2, C.ink, 1.1), rect(-3, -6, 6, 12, BLUE, 1, null))), line('M48 34 L36 46', C.ink, 4.6), line('M48 34 L36 46', C.white, 3),
    waIn('kmc-labba', 0, 16, circle(54, 58, 2.2, 'none', C.purple, 1.2), circle(60, 50, 2.6, 'none', C.purple, 1.2), circle(64, 40, 2, 'none', C.purple, 1.2), circle(58, 34, 1.6, 'none', C.purple, 1.2))),
  // kollegieblock: a big lined notebook with a metal spiral and punched holes along the edge; one page is half torn out.
  'kmc.kollegieblock': all(rect(22, 10, 76, 100, '#2f6b8a', 3, C.ink, 2), rect(28, 14, 68, 94, C.white, 1, C.ink, 1.4), ...Array.from({ length: 11 }, (_, i) => line(`M34 ${30 + i * 7} L92 ${30 + i * 7}`, '#a9c9e6', 1)), line('M40 18 L40 106', '#e89a9a', 1),
    ...Array.from({ length: 10 }, (_, i) => all(circle(28, 18 + i * 9.4, 2, '#f6f2ea', C.ink, 0.8), path(`M20 ${16 + i * 9.4} C16 ${18 + i * 9.4} 18 ${22 + i * 9.4} 28 ${20 + i * 9.4}`, 'none', C.silver, 2.2))),
    line('M46 36 L84 36 M46 43 L78 43 M46 50 L82 50', C.navy, 1.4), g('translate(96 80) rotate(35)', rect(-3, -22, 6, 32, GOLD, 1, C.ink, 1.2), path('M-3 10 L0 16 L3 10 Z', C.beige, C.ink, 1))),
  // slutspurt: the last days on the calendar – she runs as fast as she can with her books towards the finish line before the end.
  'kmc.slutspurt': all(ground, cal(70, 6, 46, 30, [12, 13], RED), line('M104 112 L104 52', C.ink, 1.6), path('M104 52 L116 56 L104 60 Z', C.white, C.ink, 1), line('M96 70 L112 70', HL, 2, '3 2'),
    waIn('kmc-slutspurt', -22, 0, g('rotate(12 54 112)', F({ x: 54, top: C.orange, mood: 'shock', h: 0.7, hairStyle: 'long' }, [[42, 66], [36, 74]], [[66, 60], [72, 52]]), book(72, 50, BLUE, 0.5)),
      line('M22 50 L34 50 M18 60 L32 60 M22 70 L34 70', C.grey, 2))),
  // läsa in: alone at home without a teacher (grey board) she works through the book chapter by chapter; ticks appear one by one.
  'kmc.läsa-in': all(ground, greyed(rect(6, 10, 40, 26, '#2f5a46', 2, C.ink, 1.4), mini(26, 52, C.grey, 'smile', 0.7)), line('M8 8 L46 40', RED, 2.4),
    rect(52, 10, 62, 54, C.white, 3, C.ink, 1.6), ...[0, 1, 2, 3].map((i) => all(rect(58, 16 + i * 12, 8, 8, '#f3f1ec', 1, C.ink, 1), line(`M70 ${20 + i * 12} L104 ${20 + i * 12}`, LN, 1.6))),
    waIn('kmc-lasa-in', 0, -6, ...[0, 1, 2].map((i) => path(`M59 ${20 + i * 12} L61.5 ${22.5 + i * 12} L65.5 ${16.5 + i * 12}`, 'none', C.green, 2))),
    rect(30, 86, 60, 4, C.tan, 1, C.ink, 1.4), mini(60, 74, C.purple, 'smile', 1, true), path('M46 86 L60 80 L74 86 L74 88 L60 83 L46 88 Z', BLUE, C.ink, 1.2), mug(86, 82, C.white, true)),
  // tentasal: a big hall with rows of small single desks far apart – everyone writes in silence; the clock on the wall.
  'kmc.tentasal': all(rect(4, 8, 112, 104, '#eae4d8', 4, C.ink, 2), circle(60, 22, 9, C.white, C.ink, 1.6), line('M60 22 L60 15 M60 22 L65 22', C.ink, 1.4),
    ...[[22, 52, 0.55], [60, 52, 0.55], [98, 52, 0.55], [16, 80, 0.7], [60, 80, 0.7], [104, 80, 0.7]].map(([x, y, s], i) => all(mini(x!, y!, [C.orange, C.green, C.sky, C.purple, C.navy, RED][i]!, 'flat', s!, i % 2 === 1), rect(x! - 12 * s! - 4, y! + 10 * s! + 2, 24 * s! + 8, 4, C.tan, 1, C.ink, 1), rect(x! - 6 * s!, y! + 10 * s!, 12 * s!, 3, C.white, 0, C.ink, 0.6))),
    line('M8 106 L112 106', C.grey2, 1.4)),
  // ── k42 Fikabröd och kakor ──
  // fikabröd: a plate full of things for fika – a cinnamon bun, cookies, a piece of cake and a small tart – next to the coffee.
  'kmc.fikabröd': g('translate(-4 -16) scale(1.1)', ellipse(56, 88, 48, 14, C.white, C.ink, 1.8), ellipse(56, 86, 40, 10, '#f3f1ec', null), bun(38, 78, 1.4),
    ...[[60, 84], [72, 80], [66, 74]].map(([x, y]) => all(circle(x!, y!, 7, '#e8b868', C.ink, 1.2), circle(x! - 2, y! - 1, 1, '#8a5a2b', null), circle(x! + 2, y! + 2, 1, '#8a5a2b', null))),
    path('M80 84 L96 84 L94 70 L82 70 Z', '#5b3420', C.ink, 1.2), rect(80, 66, 16, 5, '#f3f1ec', 1, C.ink, 1), mug(98, 58, C.white, true), mug(24, 58, RED, true)),
  // havremjölk: a carton with oats on it pours into the coffee; the coffee turns light.
  'kmc.havremjölk': all(ground, g('translate(40 54) rotate(-28)', rect(-16, -30, 32, 56, '#f2e6c4', 2, C.ink, 1.8), path('M-16 -30 L0 -42 L16 -30 Z', '#e8d6a0', C.ink, 1.6),
      line('M0 6 L0 -18', '#b08a3a', 1.6), ...[-14, -8, -2].map((y) => all(ellipse(-4, y, 3, 1.6, '#d8b15a', C.ink, 0.6), ellipse(4, y - 2, 3, 1.6, '#d8b15a', C.ink, 0.6))), path('M-12 16 C-4 12 4 20 12 16 L12 22 L-12 22 Z', C.white, null)),
    waIn('kmc-havremjolk', -6, -8, path('M66 46 C70 56 72 64 74 74', 'none', '#f6efd8', 4)), path('M60 78 L92 78 L88 106 C88 110 64 110 64 106 Z', C.white, C.ink, 1.8), path('M92 84 C102 84 102 98 89 98', 'none', C.ink, 1.8), ellipse(76, 80, 15, 3, '#c9a27a', C.ink, 1)),
  // chokladboll: round brown balls rolled in white coconut, on a little plate.
  'kmc.chokladboll': all(ellipse(60, 92, 50, 14, C.white, C.ink, 1.8), ...[[38, 78], [60, 82], [82, 78], [50, 64], [72, 64]].map(([x, y]) => all(circle(x!, y!, 12, '#5b3420', C.ink, 1.6),
    ...[[-5, -4], [3, -6], [6, 2], [-2, 4], [-7, 3], [1, -1], [8, -3]].map(([dx, dy]) => rect(x! + dx! - 1.2, y! + dy! - 0.6, 2.4, 1.2, C.white, 0.5, null))))),
  // mazarin: small tarts with white icing on top; one is cut so the yellow almond filling shows.
  'kmc.mazarin': g('translate(-6 -22) scale(1.1)', ellipse(60, 96, 50, 12, C.white, C.ink, 1.8),
    ...[[34, 70], [86, 70]].map(([x, y]) => all(path(`M${x! - 16} ${y} L${x! - 12} ${y! + 18} L${x! + 12} ${y! + 18} L${x! + 16} ${y} Z`, '#d9a35a', C.ink, 1.6), ...[-10, -4, 2, 8].map((dx) => line(`M${x! + dx} ${y! + 2} L${x! + dx * 0.8} ${y! + 16}`, '#b8823a', 1)), ellipse(x!, y!, 16, 4, C.white, C.ink, 1.4))),
    path('M50 84 L54 100 L74 100 L70 84 Z', '#d9a35a', C.ink, 1.4), path('M51 86 L54 98 L72 98 L69 86 Z', '#f2d27a', null), path('M50 84 L70 84', C.white, C.ink, 2.4)),
  // ── k43 Förfest och nachspiel ──
  // efterfest: the big party is over (grey hall, flat balloons, door shut) – the arrow goes on to a smaller party that keeps going.
  'kmc.efterfest': all(ground, greyed(rect(6, 40, 46, 72, C.white, 2, C.ink, 1.6), path('M6 40 L29 24 L52 40 Z', C.grey, C.ink, 1.4), rect(22, 86, 14, 26, C.grey, 1, C.ink, 1.2), ellipse(14, 58, 4, 3, C.grey, C.ink, 1), line('M14 61 L15 70', C.ink, 0.8), ellipse(44, 60, 3, 2.4, C.grey, C.ink, 1)),
    arrow(54, 70, 66, 70, HL, 2.6), rect(68, 46, 48, 66, '#fff3b0', 2, C.ink, 1.8), path('M68 46 L92 30 L116 46 Z', C.red, C.ink, 1.4),
    mini(80, 82, C.orange, 'laugh', 0.75), mini(104, 82, C.green, 'laugh', 0.75, true), mini(92, 100, C.purple, 'laugh', 0.75), ...[[78, 58, RED], [106, 56, BLUE]].map(([x, y, c]) => all(line(`M${x} ${(y as number) + 7} L${(x as number) + 1} ${(y as number) + 16}`, C.ink, 0.8), ellipse(x as number, y as number, 5, 6.5, c as string, C.ink, 1.1))),
    waBob('kmc-efterfest', 3, music(92, 20, 0.7, C.navy))),
  // nachspiel: three o'clock at night in a small flat – friends on the floor and the sofa chatting with glasses; next door the neighbour lies awake.
  'kmc.nachspiel': all(rect(4, 8, 112, 104, '#2e3352', 4, C.ink, 2), rect(10, 14, 72, 92, '#f6dfa8', 2, C.ink, 1.6), circle(98, 20, 6, '#f4ecb0', null), circle(101, 18, 5, '#2e3352', null),
    circle(66, 28, 8, C.white, C.ink, 1.2), line('M66 28 L66 23 M66 28 L70 30', C.ink, 1.2), rect(14, 72, 40, 18, C.purple, 4, C.ink, 1.4),
    mini(24, 66, C.orange, 'laugh', 0.85), mini(44, 66, C.green, 'laugh', 0.85, true), mini(68, 88, C.sky, 'laugh', 0.85), wine(36, 98, '#a3243b', 0.7), beer(56, 100, 0.6),
    rect(86, 56, 26, 22, '#3a405f', 2, C.ink, 1.2), mini(99, 70, C.grey, 'frown', 0.7), path('M92 52 l3 -3 M99 50 l0 -4 M106 52 l-3 -3', 'none', C.white, 1.2)),
  // vickning: around midnight (clock), party hats on – a plate of hot sausages and bread arrives, steaming.
  'kmc.vickning': all(circle(98, 22, 13, C.white, C.ink, 1.6), line('M98 22 L98 12 M98 22 L98.5 13', C.ink, 2), circle(98, 22, 1.4, C.ink, null),
    ...[[18, 36], [38, 30]].map(([x, y], i) => path(`M${x! - 6} ${y! + 6} L${x} ${y! - 10} L${x! + 6} ${y! + 6} Z`, [C.pink, GOLD][i]!, C.ink, 1.2)), mini(18, 56, C.navy, 'laugh', 0.9), mini(38, 50, '#a3243b', 'laugh', 0.9, true),
    ellipse(66, 92, 46, 13, C.white, C.ink, 1.8), ...[[50, 86], [62, 90], [74, 86]].map(([x, y]) => path(`M${x! - 10} ${y} C${x! - 10} ${y! - 6} ${x! + 10} ${y! - 6} ${x! + 10} ${y} C${x! + 10} ${y! + 5} ${x! - 10} ${y! + 5} ${x! - 10} ${y} Z`, '#c0603a', C.ink, 1.2)),
    path('M84 90 L104 90 L102 82 L86 82 Z', '#e8c27a', C.ink, 1.1), line('M54 72 C52 68 56 66 54 62 M64 74 C62 70 66 68 64 64 M74 72 C72 68 76 66 74 62', C.grey, 1.4)),
  // dra vidare: the group leaves the first place (a lit window) and walks on along the street to the next one (a bar sign with a glass).
  'kmc.dra-vidare': all(ground, rect(4, 44, 28, 68, '#e6d3b3', 2, C.ink, 1.6), rect(10, 54, 16, 14, '#fff3b0', 1, C.ink, 1), rect(12, 86, 12, 26, C.brown, 1, C.ink, 1.1),
    rect(88, 36, 28, 76, '#6a4a5a', 2, C.ink, 1.6), rect(92, 44, 20, 16, '#2e2e36', 3, C.ink, 1.2), wine(102, 58, '#ff6aa0', 0.7), rect(94, 86, 14, 26, '#f6c86a', 1, C.ink, 1.1),
    arrow(36, 30, 82, 30, HL, 2.4),
    moving('kmc-dra-vidare', '0%{transform:translate(-14px,0)}100%{transform:translate(16px,0)}', { dur: 3 }, fig(44, C.orange, 'laugh', { h: 0.55 }), fig(58, C.green, 'laugh', { h: 0.55, hairStyle: 'long' }), fig(72, C.purple, 'laugh', { h: 0.55 }))),
  // leg: at the door of the bar she holds up her ID card (photo, name, birth date); the doorman checks it.
  'kmc.leg': all(ground, rect(78, 20, 38, 92, '#4a3a5a', 2, C.ink, 1.6), rect(86, 34, 22, 78, '#2e2e36', 1, C.ink, 1.2),
    fig(96, C.black, 'calm', { h: 0.75, bg: '#2e2e36' }, [[84, 62], [76, 54]]), fig(26, C.orange, 'smile', { h: 0.7, hairStyle: 'long' }, undefined, [[40, 66], [46, 54]]),
    g('translate(54 42)', rect(-14, -10, 28, 19, C.white, 2, C.ink, 1.4), rect(-14, -10, 28, 5, BLUE, 2, null), rect(-11, -3, 9, 10, '#cfe3f0', 1, C.ink, 0.8), mini(-6.5, 3, C.orange, 'smile', 0.32, true), line('M1 -1 L11 -1 M1 3 L9 3 M1 6 L11 6', LN, 1.1))),
  // fylla (på fyllan): at a night party a tipsy student (rosy cheeks) sways with a raised beer and does not notice that the phone falls out of the pocket.
  'kmc.fylla-noun': all(rect(4, 8, 112, 104, '#3b4366', 4, C.ink, 2), circle(98, 24, 8, '#f4ecb0', null), circle(102, 21, 7, '#3b4366', null),
    path('M8 18 C30 28 50 28 72 18', 'none', C.ink, 0.8), ...[14, 26, 38, 50, 62].map((x, i) => circle(x + 4, 22 + (i % 2 ? 3 : 2), 2.4, [GOLD, RED, BLUE, C.green, C.orange][i]!, C.ink, 0.6)),
    waSway('kmc-fylla', 5, fig(50, C.orange, 'blush', { bg: '#3b4366' }, [[30, 62], [28, 74]], [[70, 44], [72, 30]]), beer(73, 26)),
    path('M38 30 c-2 -3 2 -5 0 -8 M62 22 c2 -3 -2 -5 0 -8', 'none', '#f08aa0', 1.4),
    g('translate(86 98) rotate(28)', rect(-5, -8, 10, 16, C.dark, 2, C.ink, 1.2), rect(-3.5, -6, 7, 11, '#9fd0f0', 1, null)), line('M74 82 L80 88 M78 78 L84 84', C.white, 1.2), line('M4 112 L116 112', C.grey, 2)),
  // packad: very drunk at night: a figure leans on a lamp post with swirly eyes, empty bottles around the feet.
  'kmc.packad': all(rect(4, 8, 112, 104, '#2e3350', 4, C.ink, 2), line('M86 112 L86 26', C.dark, 3.4), path('M78 26 L94 26 L90 18 L82 18 Z', C.dark, C.ink, 1.2), path('M80 27 L60 110 L112 110 L92 27 Z', 'rgba(255,240,160,0.18)', null), circle(86, 28, 3, '#fff3b0', null),
    g('rotate(-12 60 112)', fig(62, C.green, 'sick', { bg: '#2e3350' }, [[50, 66], [46, 78]], [[76, 52], [84, 46]])),
    star(30, 18, 5, GOLD), star(44, 8, 4.4, GOLD), star(60, 14, 5, GOLD), path('M26 30 C30 26 34 30 38 26 M54 26 C58 22 62 26 66 22', 'none', GOLD, 1.2),
    ...[[22, 108, -20], [32, 110, 70], [100, 108, 10], [108, 110, -80]].map(([x, y, r]) => g(`translate(${x} ${y}) rotate(${r})`, rect(-3, -10, 6, 12, '#3f9a5a', 1.5, C.ink, 1), rect(-1.5, -14, 3, 4, '#3f9a5a', 0.5, C.ink, 0.8))),
    line('M4 112 L116 112', C.grey, 2)),
  // baksmälla: the morning after: in bed, face in pain, harsh sun through the window, a glass of water by the bed, empty cans on the floor.
  'kmc.baksmälla': all(rect(70, 14, 36, 30, '#bfe6fa', 2, C.ink, 1.6), line('M88 14 L88 44 M70 29 L106 29', C.ink, 1), circle(98, 22, 5, GOLD, null), line('M92 30 L76 46 M98 32 L90 50 M86 26 L66 40', GOLD, 1.4),
    bed(52, 92, 1.2, C.purple), g('translate(-6 0)', mini(38, 76, C.sky, 'frown', 1)), path('M24 66 l-5 -4 M28 62 l-2 -6 M48 64 l5 -4', 'none', RED, 1.4),
    rect(94, 80, 16, 32, C.tan, 1, C.ink, 1.4), path('M98 66 L106 66 L105 80 L99 80 Z', 'rgba(220,240,252,0.8)', C.ink, 1.1), rect(99, 70, 6, 9, '#bfe6fa', 0.5, null),
    ...[[30, 109, 90], [44, 110, 75], [70, 109, 0]].map(([x, y, r]) => g(`translate(${x} ${y}) rotate(${r})`, rect(-3.5, -5, 7, 10, RED, 1.5, C.ink, 1), line('M-3.5 -2 L3.5 -2', C.white, 1))), line('M4 112 L116 112', C.grey2, 2)),
  // bakis: the next day at the kitchen table: green-faced in sunglasses, holding the head, a big glass of water and a coffee.
  'kmc.bakis': all(rect(14, 10, 32, 28, '#bfe6fa', 2, C.ink, 1.6), circle(24, 20, 5, GOLD, null), line('M14 24 L46 24 M30 10 L30 38', C.ink, 1),
    fig(64, C.purple, 'sick', { h: 1.05 }, [[46, 54], [50, 36]], [[82, 54], [78, 36]]),
    g('translate(64 -9.6)', rect(-8.5, 27, 7, 4.4, C.dark, 2, C.ink, 0.9), rect(1.5, 27, 7, 4.4, C.dark, 2, C.ink, 0.9), line('M-1.5 28.5 L1.5 28.5', C.ink, 1)),
    rect(8, 76, 104, 6, C.tan, 1, C.ink, 1.6), line('M16 82 L16 112 M104 82 L104 112', C.brown, 3),
    path('M28 54 L40 54 L38 76 L30 76 Z', 'rgba(220,240,252,0.8)', C.ink, 1.2), rect(30, 60, 8, 15, '#bfe6fa', 0.5, null), mug(94, 69, C.white, false)),
  // ångest (efter festen): the morning after, in bed: he scrolls to the photo of himself dancing on the table at the party, presses a hand to the forehead and cringes – he knows exactly what he did and regrets it.
  'kmc.ångest.2': all(rect(84, 10, 28, 26, '#bfe6fa', 2, C.ink, 1.4), line('M98 10 L98 36 M84 23 L112 23', C.ink, 1), circle(106, 16, 3.6, GOLD, null),
    ground, rect(6, 86, 108, 12, C.brown, 2, C.ink, 1.8), line('M10 98 L10 112 M110 98 L110 112', C.brown, 3), rect(8, 70, 22, 16, C.white, 5, C.ink, 1.4),
    circle(28, 70, 10, '#f6c3b0', C.ink, 1.6), path('M18 68 C18 56 38 56 38 68 C34 63 22 63 18 68 Z', C.hair, C.ink, 1.1),
    path('M21 69 l4 2 l-4 2 M35 69 l-4 2 l4 2', 'none', C.ink, 1.2), path('M24 77 q2 -2 4 0 q2 2 4 0', 'none', C.ink, 1.1), ellipse(21, 75, 2.4, 1.3, '#e86a7a', null), ellipse(35, 75, 2.4, 1.3, '#e86a7a', null),
    path('M34 86 C34 72 110 70 112 86 Z', C.sky, C.ink, 1.6), line('M40 80 L30 62', C.skin, 5), circle(29, 61, 3.4, C.skin, C.ink, 1.1),
    line('M50 78 L60 58', C.skin, 5), g('translate(62 46) rotate(8)', rect(-11, -18, 22, 34, C.dark, 3, C.ink, 1.6), rect(-9, -15, 18, 26, '#2f3b63', 1, null),
      rect(-8, 4, 16, 3, C.tan, 0.5, null), line('M-6 7 L-6 10 M6 7 L6 10', C.tan, 1), g('translate(0 -2)', line('M-2 6 L-3 0 M2 6 L3 0', C.navy, 1.6), rect(-3, -6, 6, 7, C.orange, 1, null), line('M-3 -4 L-7 -10 M3 -4 L7 -10', C.orange, 1.4), circle(0, -9, 2.6, C.skin, null), path('M-1.5 -9 q1.5 2 3 0', 'none', C.ink, 0.6)),
      path('M-8 -13 l2 2 M8 -13 l-2 2 M-7 -4 l2 0', 'none', GOLD, 0.8), beer(-6, 2, 0.35)), circle(58, 60, 3.4, C.skin, C.ink, 1.1),
    line('M16 50 q3 -6 6 0 q3 -6 6 0 q3 -6 6 0', '#7d8590', 1.6), path('M44 30 l-4 -4 M44 38 l-6 0', 'none', HL, 1.4), path('M40 60 C42 64 38 66 40 60 Z', '#9fd0f0', C.ink, 0.8)),
  // Systembolaget: the green state shop: a shop front with a green sign, bottles of wine in the window, a "20+" mark on the door and a customer showing her ID card.
  'kmc.Systembolaget': all(ground, rect(6, 22, 108, 90, '#e9e4d8', 2, C.ink, 1.8), rect(6, 22, 108, 16, '#1f7a4a', 2, C.ink, 1.8), path('M14 30 l6 -4 l6 4 l6 -4 l6 4', 'none', '#fff3b0', 2),
    rect(12, 46, 52, 40, '#cfe8f4', 2, C.ink, 1.6), line('M12 66 L64 66', C.brown, 2), ...[18, 26, 34, 42, 50, 58].map((x, i) => g(`translate(${x} ${i < 3 ? 64 : 64})`, rect(-3, -14, 6, 14, i % 2 ? '#7a1f3a' : '#2f6a3a', 1.5, C.ink, 0.9), rect(-1.2, -18, 2.4, 4, i % 2 ? '#7a1f3a' : '#2f6a3a', 0.5, C.ink, 0.7))),
    ...[20, 32, 44, 56].map((x, i) => g(`translate(${x} 84)`, rect(-3.5, -14, 7, 14, i % 2 ? '#2f6a3a' : '#c9a24a', 1.5, C.ink, 0.9), rect(-1.4, -18, 2.8, 4, i % 2 ? '#2f6a3a' : '#c9a24a', 0.5, C.ink, 0.7))),
    rect(72, 50, 34, 62, '#bfe0ee', 2, C.ink, 1.6), line('M89 50 L89 112', C.ink, 1), circle(98, 62, 7, C.white, C.ink, 1.2), T(98, 64.6, '20+', 6.4, RED),
    fig(40, C.orange, 'smile', { h: 0.62, hairStyle: 'long' }, undefined, [[52, 84], [60, 76]]), g('translate(62 72)', rect(-6, -4, 12, 8, C.white, 1.5, C.ink, 1), rect(-4.6, -2.4, 3.6, 4.8, '#cfe3f0', 0.5, null), line('M0 -1 L4.6 -1 M0 1.6 L4 1.6', LN, 0.9))),
  // fyllo: on a night street a drunk man with a bottle shouts and sings loudly; two people walk past with annoyed faces and keep away.
  'kmc.fyllo': all(rect(4, 8, 112, 104, '#2e3350', 4, C.ink, 2), circle(22, 24, 7, '#f4ecb0', null), circle(26, 21, 6, '#2e3350', null),
    g('rotate(-8 44 112)', fig(44, C.red, 'laugh', { bg: '#2e3350', h: 0.95 }, [[30, 58], [24, 44]], [[58, 60], [64, 72]]), g('translate(64 76)', rect(-3, -10, 6, 14, '#3f9a5a', 1.5, C.ink, 1), rect(-1.3, -14, 2.6, 4, '#3f9a5a', 0.5, C.ink, 0.8))),
    music(16, 46, 0.7, '#fff3b0'), music(62, 14, 0.8, '#fff3b0'), path('M50 20 l6 -3 M52 26 l7 0 M50 32 l6 3', 'none', '#fff3b0', 1.6),
    fig(88, C.sky, 'frown', { h: 0.68, bg: '#2e3350' }), fig(104, C.purple, 'angry', { h: 0.64, hairStyle: 'long', bg: '#2e3350' }), line('M4 112 L116 112', C.grey, 2)),
  // nyktra till: on a bench with a big bottle of water while the clock goes round; the dizzy stars rise from the head and fade: he becomes clear again.
  'kmc.nyktra-till': all(ground, rect(80, 14, 30, 30, C.white, 15, C.ink, 1.6), line('M95 29 L95 19', C.ink, 1.8), moving('kmc-nyktra-klocka', '0%{transform:rotate(0)}100%{transform:rotate(360deg)}', { dur: 3 }, g('translate(95 29)', line('M0 0 L7 4', RED, 1.6))),
    fig(48, C.green, 'calm', { h: 0.95 }, [[34, 64], [38, 76]], [[60, 62], [64, 52]]), g('translate(66 54)', rect(-4, -12, 8, 18, 'rgba(190,225,245,0.9)', 2, C.ink, 1.2), rect(-2, -15, 4, 3, BLUE, 0.5, C.ink, 0.8)),
    moving('kmc-nyktra-till', '0%{transform:translate(0,18px);opacity:1}100%{transform:translate(0,0);opacity:1}', { dur: 3 }, star(34, 10, 4.4, 'rgba(242,193,78,0.35)'), star(48, 6, 3.6, 'rgba(242,193,78,0.3)'), star(62, 10, 4, 'rgba(242,193,78,0.35)')),
    path('M40 22 l-4 -2 M56 22 l4 -2', 'none', C.ink, 1)),
  // skämmas: at a party a student has knocked over a glass (a puddle on the floor); others look at him, he goes red and hides the face in his hands, sinking down.
  'kmc.skämmas': all(ground, moving('kmc-skammas', '0%{transform:translate(0,-4px)}60%,100%{transform:translate(0,0)}', { dur: 2.6 }, fig(46, C.orange, 'blush', { h: 1 }, [[32, 52], [42, 26]], [[60, 52], [50, 26]]), ellipse(46, 26, 11, 6, 'rgba(232,80,80,0.35)', null)),
    path('M32 16 l-4 -3 M60 16 l4 -3 M30 24 l-5 0', 'none', RED, 1.4), path('M64 22 C66 26 62 28 64 22 Z', '#9fd0f0', C.ink, 0.8),
    ellipse(46, 110, 20, 3.2, 'rgba(190,225,245,0.9)', C.ink, 1), g('translate(66 108) rotate(80)', path('M-4 -6 L4 -6 L3 4 L-3 4 Z', 'rgba(220,240,252,0.8)', C.ink, 1)),
    fig(88, C.sky, 'shock', { h: 0.7 }), fig(106, C.purple, 'calm', { h: 0.66, hairStyle: 'long' }), path('M80 44 l-6 -2 M98 46 l-5 -3', 'none', C.ink, 1)),
};
