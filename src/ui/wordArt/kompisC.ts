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
const no = (x: number, y: number, r = 8) => all(circle(x, y, r, RED, C.ink, 1.2), line(`M${f1(x - r * 0.4)} ${f1(y - r * 0.4)} L${f1(x + r * 0.4)} ${f1(y + r * 0.4)} M${f1(x + r * 0.4)} ${f1(y - r * 0.4)} L${f1(x - r * 0.4)} ${f1(y + r * 0.4)}`, C.white, r * 0.25));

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
const SOFT = '#fde3d6';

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
  'kmc.fadder.1': all(ground, path('M96 112 L96 64 M90 64 L116 64 L116 76 L90 76 Z', C.ink, null), rect(88, 60, 28, 14, C.white, 2, C.ink, 1.3), arrow(92, 67, 112, 67, HL, 2.2), line('M100 74 L100 112', C.brown, 3),
    ov(30, RED, 6, 'smile', {}, [[24, 50], [44, 44]], [[56, 48], [72, 44]]), ov(56, OVG, 0, 'smile', { h: 0.82, hairStyle: 'long' })),
  // kår: one big union under one emblem speaks for all the students – the crowd below, the speaker at the university.
  'kmc.kår.1': all(ground, g('translate(86 74)', path('M-28 -36 L0 -50 L28 -36 Z', C.beige, C.ink, 1.6), rect(-26, -36, 52, 6, C.beige, 1, C.ink, 1.4), ...[-18, -6, 6, 18].map((cx) => rect(cx - 3, -30, 6, 26, C.white, 1, C.ink, 1.2)), rect(-28, -4, 56, 5, C.beige, 1, C.ink, 1.4)),
    g('translate(30 30)', path('M0 -18 L16 -12 C16 4 9 13 0 18 C-9 13 -16 4 -16 -12 Z', BLUE, C.ink, 1.8), star(0, -1, 8, GOLD)),
    ...[8, 22, 36, 50].map((x, i) => mini(x, 96, [C.orange, C.green, C.purple, C.sky][i]!, 'smile', 0.8, i % 2 === 1)), mini(16, 76, C.red, 'smile', 0.8), mini(42, 76, C.navy, 'smile', 0.8, true),
    line('M30 50 L30 66', C.grey, 1.4, '3 3'), waPulse('kmc-kar', say(84, 96, 28, 16, 62, 90, all(line('M76 92 L92 92 M76 97 L88 97 M76 102 L90 102', LN, 1.4)))), arrow(58, 86, 70, 80, HL, 2)),
  // kårhus: the students' own house – a flag with the union emblem, a sign with coffee and a beer glass, students going in.
  'kmc.kårhus.1': all(ground, rect(20, 44, 80, 68, '#c9775a', 2, C.ink, 2), path('M16 46 L60 22 L104 46 Z', C.dark, C.ink, 1.8), line('M60 22 L60 4', C.ink, 1.6), path('M60 4 L76 8 L60 12 Z', BLUE, C.ink, 1.1),
    ...[34, 86].map((x) => all(rect(x - 8, 54, 16, 14, '#fff3b0', 1, C.ink, 1.2), line(`M${x} 54 L${x} 68`, C.ink, 0.8))), rect(48, 50, 24, 18, C.white, 2, C.ink, 1.4), mug(56, 60, C.white, false), beer(66, 61, 0.7),
    rect(50, 80, 20, 32, C.brown, 1, C.ink, 1.4), circle(66, 96, 1.4, C.gold, null), mini(30, 98, C.green, 'smile', 0.8), mini(92, 98, C.orange, 'smile', 0.8, true)),
  // overall (studentoverall): the overall itself, top tied round the waist, both legs full of colourful patches.
  'kmc.overall.2': all(path('M40 30 L80 30 L84 106 L64 106 L60 56 L56 106 L36 106 Z', RED, C.ink, 2), path('M40 30 C30 34 22 48 26 60 L34 58 C32 48 36 40 42 38 Z M80 30 C90 34 98 48 94 60 L86 58 C88 48 84 40 78 38 Z', RED, C.ink, 1.8),
    path('M38 30 C50 24 70 24 82 30 C70 34 50 34 38 30 Z', '#b52a2a', C.ink, 1.6), path('M56 30 L60 22 L64 30', 'none', C.ink, 1.2),
    ...[[44, 50, GOLD], [46, 66, BLUE], [42, 82, C.white], [48, 96, C.purple], [74, 48, C.green], [74, 64, C.orange], [78, 80, GOLD], [72, 94, BLUE], [86, 68, C.white]].map(([x, y, c]) => all(circle(x as number, y as number, 5, c as string, C.ink, 1.1), circle(x as number, y as number, 2.6, 'none', C.ink, 0.6)))),
  // tygmärke: a round embroidered cloth patch is sewn onto the fabric; needle and thread go in and out.
  'kmc.tygmärke.1': all(rect(4, 8, 112, 104, RED, 6, C.ink, 2), line('M4 40 L116 40 M4 76 L116 76', '#c23a3a', 1, '2 4'),
    circle(56, 62, 30, GOLD, C.ink, 2), circle(56, 62, 26, 'none', C.white, 2, ), circle(56, 62, 22, BLUE, null), star(56, 62, 14, C.white),
    ...Array.from({ length: 16 }, (_, i) => { const a = (i / 16) * Math.PI * 2; return line(`M${f1(56 + Math.cos(a) * 28)} ${f1(62 + Math.sin(a) * 28)} L${f1(56 + Math.cos(a) * 32)} ${f1(62 + Math.sin(a) * 32)}`, C.ink, 1.4); }),
    waSway('kmc-tygmarke', 8, g('translate(94 34)', line('M-6 4 C10 -6 14 -18 6 -26', '#2a2a8a', 1.4), line('M-10 8 L18 -18', C.silver, 2.4), circle(16, -16, 1.2, C.paper, null)))),
  // spex: a student play on a little stage – a "Napoleon" with paper hat and wooden sword; the audience laughs and asks for the scene again with raised arms.
  'kmc.spex.1': all(rect(4, 6, 112, 70, '#5a2a3a', 2, C.ink, 2), path('M4 6 C14 30 18 50 16 76 L4 76 Z M116 6 C106 30 102 50 104 76 L116 76 Z', '#b0303a', C.ink, 1.6), rect(4, 70, 112, 8, C.brown, 1, C.ink, 1.6),
    g('translate(0 -36)', fig(60, C.navy, 'laugh', { h: 0.72, bg: '#5a2a3a' }, [[44, 76], [36, 70]], [[74, 74], [86, 62]]), path('M47 45 C50 33 70 33 73 45 C66 42 54 42 47 45 Z', C.ink, C.ink, 1), line('M86 62 L100 46', C.tan, 2.4), circle(60, 98, 2, GOLD, null)),
    ...[14, 34, 54, 74, 94].map((x, i) => mini(x + 6, 102, [C.orange, C.green, C.purple, C.sky, C.pink][i]!, 'laugh', 0.85, i % 2 === 0)),
    waBob('kmc-spex', 4, line('M30 96 L24 82 M70 96 L76 82', C.ink, 3.6), circle(24, 81, 2.4, C.skin, C.ink, 1), circle(76, 81, 2.4, C.skin, C.ink, 1))),
  // studentförening: the notice board with the student groups – football, film and Japan – and two students choosing one.
  'kmc.studentförening.1': all(ground, rect(8, 8, 104, 58, '#c99a6a', 3, C.ink, 2),
    ...[[28, C.white, ball(28, 32, 9)], [60, '#e3f0fa', clap(60, 34, 1.1)], [92, '#fdeaea', flagJp(92, 32, 1.2)]].map(([x, col, inner]) => all(rect((x as number) - 14, 16, 28, 40, col as string, 2, C.ink, 1.3), circle(x as number, 18, 2, RED, C.ink, 0.8), inner as Svg, ...[0, 1, 2].map((i) => mini((x as number) - 8 + i * 8, 50, [C.orange, C.green, C.sky][i]!, 'smile', 0.32)))),
    fig(40, C.orange, 'smile', { h: 0.62, hairStyle: 'long' }), fig(78, C.green, 'smile', { h: 0.62 }, undefined, [[86, 86], [92, 70]])),
};
// helpers for the later modules of the group (removed when all are used)
void [moving, waGrow, waShake, HI, think, ok, no, sheet, bun, wine, shot, book, music, uni, SOFT];
