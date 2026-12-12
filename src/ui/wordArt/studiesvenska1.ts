/**
 * Studiesvenska T01 – Beskriva och förklara (etapp 5): words for defining, parts and wholes, examples,
 * amount, the order of a text, interpretation and theories. Most words are abstract: small study scenes
 * (sheets with grey lines, a board, books, charts, small heads) where the property is orange and a grey
 * reference gives the contrast. Verbs move (the moving part is drawn in its final state = poster frame).
 * No letters or words, only numbers and signs.
 */
import { C, all, arrow, circle, ellipse, g, line, moving, path, rect, waGrow, waIn, waSpin, type Svg } from './kit';
import { P, greyed, type Mood } from './blindFix';
import { T } from './people';

const HL = C.accent;
const SOFT = '#fde3d6';
const HI = '#f6e08a';
const BLUE = '#5aa7e8';
const f1 = (n: number) => +n.toFixed(1);
const range = (n: number) => Array.from({ length: n }, (_, i) => i);
const ground = line('M4 112 L116 112', C.grey2, 2);
/** A sheet with n grey text lines. */
const sheet = (x: number, y: number, w: number, h: number, n = 4, lc: string = '#b8bec5') =>
  all(rect(x, y, w, h, C.white, 2, C.ink, 1.4), ...range(n).map((i) => { const yy = f1(y + 8 + i * ((h - 14) / Math.max(1, n - 1))); return line(`M${x + 5} ${yy} L${x + w - 5 - (i % 2) * 6} ${yy}`, lc, 1.6); }));
/** Head-and-shoulders. */
const mini = (x: number, y: number, col: string, s = 1, mood: 'smile' | 'flat' = 'smile', long = false) => g(`translate(${x} ${y}) scale(${s})`,
  long ? path('M-8 -6 C-9 6 9 6 8 -6 Z', C.hair, null) : '', path('M-10 16 C-10 4 10 4 10 16 Z', col, C.ink, 1.4), circle(0, -6, 7.5, C.skin, C.ink, 1.4),
  path('M-7.5 -8 C-7.5 -16 7.5 -16 7.5 -8 C4 -11 -4 -11 -7.5 -8 Z', C.hair, null), circle(-2.6, -6, 1, C.ink, null), circle(2.6, -6, 1, C.ink, null),
  mood === 'smile' ? path('M-2.6 -2.6 Q0 -0.6 2.6 -2.6', 'none', C.ink, 1.1) : line('M-2.4 -2 L2.4 -2', C.ink, 1.1));
const greyMini = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, path('M-10 16 C-10 4 10 4 10 16 Z', C.grey, C.ink, 1.2), circle(0, -6, 7.5, C.grey2, C.ink, 1.2));
const fig = (x: number, top: string, mood: Mood = 'smile', h = 1, more: object = {}) => P({ x, top, mood, h, ...more });
const think = (cx: number, cy: number, w: number, h: number, side: 1 | -1, inner: Svg = '') => all(ellipse(cx, cy, w / 2, h / 2, C.white, C.ink, 1.5), circle(cx - side * (w / 4), cy + h / 2 + 4, 2.6, C.white, C.ink, 1.1), circle(cx - side * (w / 4 + 5), cy + h / 2 + 10, 1.8, C.white, C.ink, 1), inner);
const board = (x: number, y: number, w: number, h: number, inner: Svg = '') => all(rect(x, y, w, h, '#2f5d4e', 3, C.ink, 1.8), rect(x + 2, y + 2, w - 4, h - 4, 'none', 2, '#a0673d', 1.4), inner);
const openBook = (x: number, y: number, s = 1, col: string = BLUE, hi = false) => g(`translate(${x} ${y}) scale(${s})`,
  path('M-16 9 C-12 7 -6 7 0 10 C6 7 12 7 16 9 L16 12 C12 10 6 10 0 13 C-6 10 -12 10 -16 12 Z', col, C.ink, 1.1),
  path('M0 -6 C-6 -9 -12 -9 -16 -7 L-16 9 C-12 7 -6 7 0 10 C6 7 12 7 16 9 L16 -7 C12 -9 6 -9 0 -6 Z', C.white, C.ink, 1.4), line('M0 -6 L0 10', C.ink, 1.1),
  line('M-13 -3 L-4 -2 M-13 1 L-4 2 M-13 5 L-4 6 M4 -2 L13 -3 M4 2 L13 1 M4 6 L13 5', hi ? HL : C.grey, hi ? 1.4 : 1));
const tick = (x: number, y: number, s = 1, col: string = C.green) => line(`M${f1(x - 5 * s)} ${y} L${f1(x - 1.5 * s)} ${f1(y + 4 * s)} L${f1(x + 6 * s)} ${f1(y - 5 * s)}`, col, 2.4 * s);
const cross = (x: number, y: number, s = 1, col: string = '#e8302c') => line(`M${x - 6 * s} ${y - 6 * s} L${x + 6 * s} ${y + 6 * s} M${x + 6 * s} ${y - 6 * s} L${x - 6 * s} ${y + 6 * s}`, col, 2.6 * s);
const dashRect = (x: number, y: number, w: number, h: number, col: string = HL, sw = 2) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="none" stroke="${col}" stroke-width="${sw}" stroke-dasharray="4 3"/>`;
const magnifier = (x: number, y: number, r = 9, rot = 45) => g(`translate(${x} ${y}) rotate(${rot})`, line(`M${r} 0 L${r + 12} 0`, '#7a4a2a', 4), circle(0, 0, r, 'rgba(220,240,252,0.45)', C.ink, 2));
const bird = (x: number, y: number, s = 1, col: string = HL) => g(`translate(${x} ${y}) scale(${s})`, path('M-8 0 C-4 -8 0 -6 0 0 C0 -6 4 -8 8 0 C4 -3 2 -2 0 2 C-2 -2 -4 -3 -8 0 Z', col, C.ink, 1.2));
const gear = (x: number, y: number, r: number, col: string = HL) => {
  const teeth = range(8).map((i) => { const a = (i / 8) * Math.PI * 2; return g(`rotate(${f1((a * 180) / Math.PI)} ${x} ${y})`, rect(x - r * 0.18, y - r - 3, r * 0.36, 5, col, 1, C.ink, 1)); });
  return all(...teeth, circle(x, y, r, col, C.ink, 1.4), circle(x, y, r * 0.35, C.white, C.ink, 1.2));
};
const coin = (x: number, y: number, r = 5) => all(circle(x, y, r, C.gold, C.ink, 1.2), circle(x, y, r * 0.55, 'none', '#b88a20', 1));
const heart = (x: number, y: number, s = 1, fill: string = C.red) => g(`translate(${x} ${y}) scale(${s})`, path('M0 8 C-12 0 -10 -10 -4 -10 C-1 -10 0 -8 0 -6 C0 -8 1 -10 4 -10 C10 -10 12 0 0 8 Z', fill, C.ink, 1.4));
const tree = (x: number, base: number, s = 1, col = '#6fae5a') => g(`translate(${x} ${base}) scale(${s})`, rect(-2, -14, 4, 14, C.brown, 1, C.ink, 1), circle(0, -20, 10, col, C.ink, 1.3));
const house = (x: number, y: number, s = 1, col: string = C.tan, roof: string = C.red) => g(`translate(${x} ${y}) scale(${s})`, path('M-12 0 L-12 -14 L12 -14 L12 0 Z', col, C.ink, 1.3), path('M-15 -13 L0 -25 L15 -13 Z', roof, C.ink, 1.3), rect(-3, -8, 6, 8, C.brown, 1, C.ink, 1));
const bars = (x: number, base: number, hs: number[], cols: string[], w = 12, gap = 6) => all(...hs.map((h, i) => rect(x + i * (w + gap), base - h, w, h, cols[i % cols.length]!, 1.5, C.ink, 1.3)));
const cloudy = (x: number, y: number, s = 1, fill: string = C.white) => g(`translate(${x} ${y}) scale(${s})`, path('M-14 6 C-20 6 -20 -4 -13 -4 C-12 -12 -2 -14 2 -8 C6 -14 16 -10 14 -3 C20 -3 20 6 14 6 Z', fill, C.ink, 1.4));
const drop = (x: number, y: number, s = 1, col: string = '#8cc7e8') => path(`M${x} ${y - 5 * s} C${x + 4 * s} ${y} ${x + 3 * s} ${y + 4 * s} ${x} ${y + 4 * s} C${x - 3 * s} ${y + 4 * s} ${x - 4 * s} ${y} ${x} ${y - 5 * s} Z`, col, C.ink, 0.8);
const q = (x: number, y: number, sz = 14, col: string = C.navy) => T(x, y + sz * 0.36, '?', sz, col);
const bulb = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, ...[-1, 0, 1].map((i) => line(`M${i * 11} ${-13 - (i === 0 ? 2 : 0)} l${i * 3} -4`, C.gold, 2)), circle(0, 0, 8, C.yellow, C.ink, 1.5), rect(-4, 7, 8, 6, C.grey, 1, C.ink, 1.1));
const brace = (x1: number, x2: number, y: number, col: string = HL, down = true) => { const m = (x1 + x2) / 2, d = down ? 6 : -6; return line(`M${x1} ${y} Q${x1} ${y + d} ${x1 + 6} ${y + d} L${m - 4} ${y + d} Q${m} ${y + d} ${m} ${y + d * 2} Q${m} ${y + d} ${m + 4} ${y + d} L${x2 - 6} ${y + d} Q${x2} ${y + d} ${x2} ${y}`, col, 2.6); };
const pot = (x: number, y: number) => all(path(`M${x - 11} ${y - 14} L${x + 11} ${y - 14} L${x + 8} ${y} L${x - 8} ${y} Z`, '#c8714a', C.ink, 1.4), rect(x - 13, y - 17, 26, 4, '#b5603c', 1, C.ink, 1.2));
const sci = (x: number, h = 1, mood: Mood = 'calm') => { const s = 0.84 * h, y0 = 112 - 49 * s, hy = y0 - 56 * s, hr = 10 * s;
  return all(P({ x, top: '#f4f6f8', mood, h }), circle(x - hr * 0.36, hy, hr * 0.3, 'rgba(255,255,255,0.3)', C.ink, 1), circle(x + hr * 0.36, hy, hr * 0.3, 'rgba(255,255,255,0.3)', C.ink, 1)); };
const flask = (x: number, y: number, s = 1, col: string = C.green) => g(`translate(${x} ${y}) scale(${s})`, path('M-3 -12 L3 -12 L3 -4 L10 8 C11 11 9 12 7 12 L-7 12 C-9 12 -11 11 -10 8 L-3 -4 Z', 'rgba(220,240,252,0.7)', C.ink, 1.3), path('M-7.5 4 L7.5 4 L10 8 C11 11 9 12 7 12 L-7 12 C-9 12 -11 11 -10 8 Z', col, null), line('M-4 -12 L4 -12', C.ink, 1.6));

/** Small experience icons: a mountain hike, a cooking pot, a book. (x, y) = centre. */
const icon = (x: number, y: number, k: string, s = 1) => g(`translate(${x} ${y}) scale(${s})`,
  k === 'mtn' ? all(path('M-12 8 L-3 -8 L2 0 L5 -4 L12 8 Z', '#9fc6a0', C.ink, 1.3), path('M-6 -3 L-3 -8 L0 -3 Z', C.white, null))
    : k === 'pot' ? all(path('M-9 -2 L9 -2 L7 9 L-7 9 Z', '#c8714a', C.ink, 1.3), rect(-11, -5, 22, 3.6, '#b5603c', 1, C.ink, 1.1), line('M-3 -8 q-2 -3 0 -6 M3 -8 q-2 -3 0 -6', C.grey, 1.2))
    : all(path('M0 -5 C-4 -8 -9 -8 -12 -6 L-12 8 C-9 6 -4 6 0 9 C4 6 9 6 12 8 L12 -6 C9 -8 4 -8 0 -5 Z', BLUE, C.ink, 1.3), line('M0 -5 L0 9', C.ink, 1.1), path('M-10 -4 L-2 -3 L-2 6 L-10 5 Z M2 -3 L10 -4 L10 5 L2 6 Z', C.white, null)));

export const STUDIESVENSKA1: Record<string, Svg> = {
  // ── Definiera och beskriva ──
  /** What a word means: a card with a word (dark bar) – arrow – the meaning appears (a bird leaves an open cage). */
  'sv1.innebära': all(rect(6, 40, 38, 26, C.white, 3, C.ink, 1.6), rect(12, 50, 26, 7, C.ink, 2, null),
    waIn('sv1-inneb-a', -12, 0, arrow(48, 53, 64, 53, HL, 3)),
    think(90, 48, 52, 50, 1, all(path('M74 62 L74 42 C74 34 90 32 90 42', 'none', C.grey, 1.6), path('M74 62 L90 62 L90 50', 'none', C.grey, 1.6), line('M78 62 L78 44 M82 62 L82 40 M86 62 L86 44', C.grey, 1.2),
      moving('sv1-inneb-b', '0%{transform:translate(-14px,12px);opacity:.2}60%,100%{transform:translate(0,0);opacity:1}', { dur: 2.8 }, bird(100, 36, 1.1)))),
    fig(26, C.orange, 'calm', 0.42), q(14, 90, 12, C.navy)),
  /** Make up a share: six of ten heads are orange and move into the bracket that marks the part. */
  'sv1.utgöra': all(rect(6, 28, 108, 54, C.white, 4, C.grey2, 1.4),
    ...range(4).map((i) => greyMini(80 + (i % 2) * 18, 44 + Math.floor(i / 2) * 20, 0.62)),
    waIn('sv1-utg', 30, 0, ...range(6).map((i) => mini(20 + (i % 3) * 18, 44 + Math.floor(i / 3) * 20, HL, 0.62))),
    dashRect(8, 31, 62, 48, HL, 2.2), brace(10, 68, 86), T(39, 112, '60 %', 14, HL), T(98, 108, '40 %', 10, C.grey)),
  /** What a word refers to: one highlighted word in a text, an arrow from it to the thing it is about. */
  'sv1.avse': all(sheet(6, 14, 52, 66, 6), rect(12, 35, 22, 6, HI, 1, null), line('M13 38 L33 38', C.ink, 2.4),
    waIn('sv1-avse', -20, 10, path('M34 36 C58 18 82 22 88 44', 'none', HL, 3), path('M84 40 L89 47 L93 39 Z', HL, HL, 1.2)),
    house(90, 84, 1.3, C.tan, HL), greyed(tree(108, 92, 0.6), house(24, 104, 0.7)), ground),

  // ── Delar och helhet ──
  /** The content of a text (manual track): left the closed grey cover – you see nothing of what it says; right the opened page, and each paragraph turns into a small picture of what it tells (a sunny day, a walk to a house, a meal with a friend). No box, nothing to unpack: the content is what the lines say. */
  'sv1.innehåll.2': all(greyed(rect(6, 46, 26, 36, C.grey, 3, C.ink, 1.6), line('M10 46 L10 82', C.ink, 1.2), rect(13, 54, 14, 4, C.grey2, 1, null)),
    arrow(34, 64, 44, 64, HL, 2.6),
    path('M46 6 L108 6 L114 12 L114 112 L46 112 Z', C.white, C.ink, 1.8), path('M108 6 L108 12 L114 12', 'none', C.ink, 1.4),
    ...range(3).map((i) => { const y = 12 + i * 34, nm = `sv1-innh-${i}`;
      const pic = i === 0 ? all(circle(96, y + 11, 6, C.yellow, C.ink, 1.2), ...range(6).map((k) => { const a = (k / 6) * Math.PI * 2; return line(`M${f1(96 + Math.cos(a) * 8.5)} ${f1(y + 11 + Math.sin(a) * 8.5)} L${f1(96 + Math.cos(a) * 11)} ${f1(y + 11 + Math.sin(a) * 11)}`, C.gold, 1.4); }))
        : i === 1 ? all(line(`M83 ${y + 24} L110 ${y + 24}`, '#6fae5a', 2), house(103, y + 23, 0.55, C.tan, HL), g(`translate(0 ${y - 88})`, fig(88, C.orange, 'smile', 0.2)))
        : all(ellipse(96, y + 18, 12, 3.4, C.white, C.ink, 1.2), circle(96, y + 14, 4, HL, C.ink, 1), mini(85, y + 9, BLUE, 0.42), mini(107, y + 9, C.green, 0.42, 'smile', true));
      return all(rect(50, y, 30, 28, i === 1 ? HI : 'none', 2, null), ...range(4).map((k) => line(`M52 ${y + 4 + k * 7} L${78 - (k === 3 ? 10 : 0)} ${y + 4 + k * 7}`, '#9aa3ad', 1.6)),
        moving(nm, `0%,${10 + i * 12}%{transform:translate(-14px,0) scale(.4);opacity:0}${40 + i * 12}%,100%{transform:translate(0,0) scale(1);opacity:1}`, { dur: 4.2, spin: true }, rect(83, y, 28, 28, '#eef6fb', 4, HL, 1.8), pic),
        line(`M79 ${y + 14} L83 ${y + 14}`, HL, 1.8)); })),
  /** A course covers ten weeks: a row of ten week squares, an orange bracket grows over all of them. */
  'sv1.omfatta': all(rect(4, 20, 112, 24, C.white, 3, C.ink, 1.4), rect(4, 20, 112, 8, HL, 3, C.ink, 1.4), openBook(60, 92, 1.4, C.green),
    ...range(10).map((i) => rect(7 + i * 10.8, 31, 8.6, 9, i < 10 ? SOFT : C.white, 1.5, C.ink, 1)),
    moving('sv1-omf', '0%{transform:scaleX(.1);opacity:.3}60%,100%{transform:scaleX(1);opacity:1}', { dur: 3 }, `<g style="transform-origin:6px 50px">${brace(6, 114, 48)}</g>`),
    T(60, 70, '10', 13, HL)),
  /** One thing, several sides: a box with three faces; one face (coin) is lit, the others (heart, leaf) are grey. */
  'sv1.aspekt': all(path('M60 34 L88 48 L60 62 L32 48 Z', '#e4e7eb', C.ink, 1.6), path('M32 48 L60 62 L60 96 L32 82 Z', SOFT, HL, 2.4), path('M60 62 L88 48 L88 82 L60 96 Z', '#d8dde2', C.ink, 1.6),
    coin(46, 72, 7), greyed(heart(74, 74, 0.8), path('M54 46 C60 38 68 42 64 50 C58 52 54 50 54 46 Z', C.green, C.ink, 1)),
    mini(14, 74, C.orange, 0.9), arrow(22, 72, 34, 72, HL, 2.4), greyed(mini(106, 72, C.green, 0.9), mini(60, 16, C.purple, 0.8)), ground),
  /** The rest: four eggs have already been taken out into the bowl (grey); the remaining six in the carton are lit up in orange. */
  'sv1.övrig': all(rect(6, 60, 108, 48, '#e9dcc4', 6, C.ink, 1.6), rect(48, 62, 64, 44, SOFT, 5, null),
    ...[17, 38].flatMap((x) => [74, 95].map((y) => `<circle cx="${x}" cy="${y}" r="8" fill="#d8c7a6" stroke="${C.grey}" stroke-width="1.4" stroke-dasharray="3 2"/>`)),
    ...[60, 82, 103].flatMap((x) => [74, 95].map((y) => all(ellipse(x, y, 7, 8.6, '#f3d3a4', C.ink, 1.6), ellipse(x - 2, y - 3, 2, 3, 'rgba(255,255,255,0.7)', null)))), dashRect(48, 62, 64, 44, HL, 2.6),
    greyed(path('M6 26 C6 50 52 50 52 26 Z', C.white, C.ink, 1.6), waIn('sv1-ovrig', 6, 46, ...[[16, 24], [26, 21], [36, 24], [44, 22]].map(([x, y]) => ellipse(x!, y!, 5.5, 6.8, '#f3d3a4', C.ink, 1.3))), arrow(28, 58, 28, 50, C.ink, 2)),
    ...[60, 82, 103].map((x) => arrow(x, 50, x, 58, HL, 2))),

  // ── Exempel och precisering ──
  /** General: one big umbrella covers a whole crowd of different people. */
  'sv1.allmän': all(path('M8 52 C12 18 108 18 112 52 C100 46 92 46 84 52 C76 46 68 46 60 52 C52 46 44 46 36 52 C28 46 20 46 8 52 Z', HL, C.ink, 1.8), line('M60 22 L60 16', C.ink, 2.4),
    ...range(10).map((i) => mini(14 + (i % 5) * 23, 70 + Math.floor(i / 5) * 24, [C.green, C.purple, C.orange, BLUE, C.yellow][(i * 3) % 5]!, 0.8, 'smile', i % 2 === 1))),
  /** Specific: among many grey things, a magnifier and a ring pick out one particular thing. */
  'sv1.specifik': all(...range(12).map((i) => { const x = 16 + (i % 4) * 28, y = 22 + Math.floor(i / 4) * 32; return i === 6 ? '' : greyed(rect(x - 8, y - 8, 16, 16, C.grey2, 3, C.ink, 1)); }),
    rect(64, 46, 16, 16, HL, 3, C.ink, 1.4), circle(72, 54, 16, 'none', HL, 2.6), magnifier(72, 54, 16, 45), tick(98, 88, 1.2, HL)),
  /** General rule: one rule sheet with a tick, arrows to many different cases, all ticked. */
  'sv1.generell': all(rect(44, 8, 32, 36, C.white, 3, HL, 2.4), tick(60, 24, 1.4, HL), line('M50 36 L70 36', C.grey, 1.6),
    ...[[16, 80], [44, 90], [76, 90], [104, 80]].map(([x, y], i) => all(arrow(60, 46, x!, y! - 16, HL, 2), i === 0 ? circle(x!, y!, 9, BLUE, C.ink, 1.4) : i === 1 ? rect(x! - 8, y! - 8, 16, 16, C.green, 2, C.ink, 1.4) : i === 2 ? path(`M${x} ${y! - 10} L${x! + 10} ${y! + 8} L${x! - 10} ${y! + 8} Z`, C.yellow, C.ink, 1.4) : path(`M${x! - 9} ${y} L${x} ${y! - 9} L${x! + 9} ${y} L${x} ${y! + 9} Z`, C.purple, C.ink, 1.4), tick(x! + 10, y! + 14, 0.7))), ground),

  // ── Mängd och omfattning ──
  /** Degree: a gauge with low, middle and high; the needle stands high. */
  'sv1.grad.4': all(path('M14 86 A46 46 0 0 1 44 43 L52 58 A30 30 0 0 0 30 86 Z', '#e4e7eb', C.ink, 1.4), path('M44 43 A46 46 0 0 1 76 43 L68 58 A30 30 0 0 0 52 58 Z', '#f6d8c8', C.ink, 1.4), path('M76 43 A46 46 0 0 1 106 86 L90 86 A30 30 0 0 0 68 58 Z', HL, C.ink, 1.4),
    line('M60 86 L92 56', C.ink, 3.4), circle(60, 86, 5, C.ink, null), T(26, 104, '−', 16, C.grey), T(94, 104, '+', 16, HL)),
  /** Increased: last year's grey bar and this year's taller orange bar with an arrow up. */
  'sv1.ökad': all(line('M14 100 L106 100 M14 100 L14 16', C.ink, 1.6), greyed(rect(26, 66, 24, 34, C.grey, 2, C.ink, 1.3)), rect(66, 34, 24, 66, HL, 2, C.ink, 1.3),
    moving('sv1-okad', '0%{transform:translateY(8px);opacity:.3}60%,100%{transform:translateY(0);opacity:1}', { dur: 2.4 }, arrow(52, 62, 64, 30, C.green, 3))),
  /** Extensive: a very thick book (many pages) next to a grey thin booklet. */
  'sv1.omfattande': all(greyed(rect(12, 78, 24, 6, C.grey, 1, C.ink, 1.2)),
    ...range(7).map((i) => rect(48, 96 - i * 11, 60, 11, i % 2 ? C.white : '#f4efe4', 1, C.ink, 1)), rect(44, 18, 68, 12, HL, 2, C.ink, 1.6), rect(44, 96, 68, 8, HL, 2, C.ink, 1.6),
    line('M52 28 L52 96', C.grey2, 1), T(78, 62, '900', 13, C.navy), ground),
  /** Extent: a colour has spread far over the field; the measuring arrow shows how far it reaches. A small grey patch for contrast. */
  'sv1.utsträckning': all(rect(4, 12, 112, 80, '#e4efd8', 8, C.grey2, 1.4),
    greyed(path('M92 70 C90 62 102 60 106 66 C112 70 106 80 98 78 C92 78 92 74 92 70 Z', C.grey, C.ink, 1.2), line('M92 100 L106 100 M92 95 L92 105 M106 95 L106 105', C.grey, 2)),
    waGrow('sv1-utstr', path('M12 54 C8 34 30 20 48 24 C62 16 86 24 86 42 C92 58 82 82 60 82 C44 90 16 80 12 54 Z', SOFT, HL, 2.6)), circle(46, 52, 5, HL, C.ink, 1.2),
    line('M12 56 L12 104 M86 44 L86 104', HL, 1.4, '3 3'), arrow(49, 100, 13, 100, HL, 2.6), arrow(49, 100, 85, 100, HL, 2.6)),
  /** Additional: three blue blocks and one more orange block that comes in with a plus. */
  'sv1.ytterligare': all(...range(3).map((i) => rect(10 + i * 24, 66, 20, 34, BLUE, 2, C.ink, 1.4)),
    waIn('sv1-ytter', 20, -20, rect(86, 66, 20, 34, HL, 2, C.ink, 1.4), T(96, 52, '+', 24, HL)), ground),

  // ── Ordning i en text ──
  /** Following: an arrow on a page points down from the heading line to the items that come after it. */
  'sv1.följande': all(rect(18, 6, 84, 106, C.white, 3, C.ink, 1.6), greyed(line('M26 18 L92 18 M26 26 L84 26', C.grey, 1.6)), rect(24, 34, 52, 7, C.navy, 1, null), T(82, 41, ':', 14, C.navy),
    ...range(4).map((i) => all(circle(32, 56 + i * 14, 3, HL, null), line(`M40 ${56 + i * 14} L${90 - (i % 2) * 10} ${56 + i * 14}`, HL, 2))),
    arrow(108, 40, 108, 100, HL, 2.6)),
  /** Present: a time line with a grey house in the past, an orange house now (with a person) and a dashed one later. */
  'sv1.nuvarande': all(arrow(6, 98, 114, 98, C.ink, 1.8), greyed(house(22, 84, 1.1)), house(60, 84, 1.4, C.tan, HL), fig(78, C.orange, 'smile', 0.38),
    `<g opacity="0.5">${path('M86 84 L86 70 L110 70 L110 84 Z', 'none', C.grey, 1.4).replace('/>', ' stroke-dasharray="3 3"/>')}${path('M83 71 L98 59 L113 71', 'none', C.grey, 1.4)}</g>`,
    circle(60, 98, 4, HL, C.ink, 1.2), circle(22, 98, 3, C.grey, null), circle(98, 98, 3, 'none', C.grey, 1.2)),

  // ── Förklara och tolka ──
  /** Explanation: a teacher shows a step diagram on the board; the student's question mark turns into a bulb. */
  'sv1.förklaring.1': all(board(6, 12, 62, 46, all(circle(18, 35, 6, BLUE, C.ink, 1.2), arrow(25, 35, 33, 35, C.white, 1.8), circle(39, 35, 6, C.yellow, C.ink, 1.2), arrow(46, 35, 54, 35, C.white, 1.8), circle(60, 35, 5, HL, C.ink, 1.2))),
    fig(30, C.purple, 'smile', 0.62, { hairStyle: 'long' }), fig(92, C.orange, 'laugh', 0.62), greyed(q(78, 26, 16)), bulb(100, 30, 0.9), arrow(80, 38, 92, 32, HL, 2)),
  /** Based on (manual track): her own experiences sit in her thought bubble (a mountain hike, cooking, a book she read); the same three pieces drop down and become the foundation stones, and her idea (the bulb) is set on top of exactly them. */
  'sv1.utifrån.2': all(ground,
    fig(18, C.purple, 'calm', 0.62, { hairStyle: 'long' }),
    think(66, 20, 76, 30, 1, ''), circle(32, 50, 1.4, C.white, C.ink, 0.9),
    ...[[44, 'mtn'], [66, 'pot'], [88, 'book']].map(([x, k]) => icon(x as number, 20, k as string, 0.8)),
    line('M44 34 L46 90 M66 36 L66 70 M88 34 L86 90', C.grey, 1.3, '3 3'),
    ...[[46, 'mtn'], [86, 'book'], [66, 'pot']].map(([x, k], i) => moving(`sv1-utifr-${i}`, `0%,${8 + i * 10}%{transform:translate(0,-60px);opacity:0}${30 + i * 10}%,100%{transform:translate(0,0);opacity:1}`, { dur: 4.2 },
      k === 'pot' ? all(rect(53, 70, 26, 20, SOFT, 3, HL, 2.2), icon(66, 80, 'pot', 0.75)) : all(rect((x as number) - 13, 90, 26, 21, SOFT, 3, HL, 2.2), icon(x as number, 100, k as string, 0.75)))),
    moving('sv1-utifr-top', '0%,50%{transform:translate(0,-40px);opacity:0}70%,100%{transform:translate(0,0);opacity:1}', { dur: 4.2 }, bulb(66, 54, 1.25))),

  // ── Teorier och modeller ──
  /** Research: a researcher with a flask, a magnifier and a chart of results. */
  'sv1.forskning': all(sci(30, 0.9), rect(52, 72, 62, 6, C.tan, 2, C.ink, 1.4), line('M58 78 L58 112 M108 78 L108 112', C.brown, 2.4), flask(66, 60, 1), magnifier(84, 60, 7, 40),
    rect(76, 14, 38, 36, C.white, 2, C.ink, 1.4), bars(82, 44, [10, 18, 26], [BLUE, C.green, HL], 7, 4), ground),
  /** Approach (attitude): the same pile of study books – the grey one turns away under a rain cloud; the orange one turns to it gladly, with a sun in her thoughts. */
  'sv1.förhållningssätt': all(...range(6).map((i) => rect(44 + (i % 2) * 2, 100 - i * 10, 30, 10, [BLUE, C.red, C.green, C.yellow, C.purple, C.orange][i]!, 2, C.ink, 1.3)),
    greyed(fig(18, C.green, 'frown', 0.62), think(22, 22, 30, 20, -1, all(cloudy(22, 20, 0.55, C.grey2), line('M16 28 l-2 4 M22 28 l-2 4 M28 28 l-2 4', C.navy, 1.4))), arrow(26, 104, 6, 104, C.ink, 2)),
    fig(100, C.orange, 'laugh', 0.62, { hairStyle: 'long' }), think(98, 22, 30, 22, 1, all(circle(98, 22, 5, C.yellow, C.ink, 1.2), ...range(8).map((i) => { const a = (i / 8) * Math.PI * 2; return line(`M${f1(98 + Math.cos(a) * 7)} ${f1(22 + Math.sin(a) * 7)} L${f1(98 + Math.cos(a) * 9.5)} ${f1(22 + Math.sin(a) * 9.5)}`, C.gold, 1.4); }))),
    waIn('sv1-forhs', 14, 0, arrow(88, 74, 78, 74, HL, 3)), ground),
  /** Model: the real world (grey, detailed) – arrow – a simple diagram of sea, cloud and rain. */
  'sv1.modell.4': all(greyed(rect(4, 54, 46, 52, '#bfe3f5', 3, C.ink, 1.2), tree(16, 82, 0.7), tree(40, 80, 0.8), house(28, 90, 0.7), cloudy(26, 64, 0.6), path('M4 96 C16 90 30 100 50 94 L50 106 L4 106 Z', '#5aa7e8', null)),
    arrow(52, 70, 64, 70, HL, 2.6),
    rect(66, 14, 50, 92, C.white, 3, HL, 2.2), circle(91, 32, 9, C.white, C.ink, 1.4), cloudy(91, 32, 0.45), drop(105, 56, 1.3), circle(91, 86, 9, '#5aa7e8', C.ink, 1.4),
    arrow(98, 40, 104, 48, C.ink, 1.6), arrow(102, 64, 96, 78, C.ink, 1.6), arrow(83, 78, 83, 42, C.ink, 1.6)),
  /** Principle: two different machines (grey outlines) share the same orange gears inside. */
  'sv1.princip.2': all(rect(6, 30, 46, 64, '#eef1f4', 6, C.ink, 1.4), rect(68, 46, 46, 48, '#eef1f4', 6, C.ink, 1.4), greyed(rect(12, 36, 34, 8, C.grey2, 2, null), line('M80 54 L102 54', C.grey, 2)),
    waSpin('sv1-princ-a', 6, gear(24, 66, 9)), gear(38, 80, 6, C.yellow), waSpin('sv1-princ-b', 6, gear(86, 72, 9)), gear(100, 86, 6, C.yellow), ground),
  /** Precondition: with water the plant grows (tick); the grey pot without water has nothing (cross). */
  'sv1.förutsättning.1': all(greyed(pot(26, 108), line('M26 92 L26 84 M26 86 C22 84 20 86 20 86', C.brown, 2)), cross(26, 62, 0.8),
    pot(84, 108), line('M84 92 L84 66', C.green, 3), path('M84 76 C74 70 70 74 72 78 C76 80 82 78 84 76 Z M84 70 C94 62 98 66 96 70 C92 74 86 72 84 70 Z', C.green, C.ink, 1.2),
    g('translate(56 22) rotate(25)', path('M0 0 L22 0 L20 16 L2 16 Z', HL, C.ink, 1.4), path('M22 4 L36 -6', 'none', C.ink, 3), path('M-2 4 C-8 4 -8 12 -2 12', 'none', C.ink, 2)),
    drop(84, 46, 1.2), drop(90, 54, 1), drop(78, 54, 1), tick(104, 60, 0.9)),
};
