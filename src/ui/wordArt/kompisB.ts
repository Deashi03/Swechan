/**
 * Kompissvenska T04/T05 – Förstärka och svära, Slang och chatt (etapp 7): people words, slang verbs
 * (moving scenes: the moving part is drawn in its final state = poster frame) and intensified
 * adjectives as small symbol scenes where the property dominates and a grey reference gives the
 * contrast. Swear words only as comic-strip signs (#@!) in a speech bubble. No letters that give the word away.
 */
import { C, all, arrow, sparkle, star, circle, ellipse, g, line, moving, path, rect, waBob, waGrow, waIn, waPulse, waShake, waSway, waSpin, type Svg } from './kit';
import { P, drop, greyed, type Mood } from './blindFix';
import { T, bubble, phone, flake, thought, note as mnote } from './people';

const HL = C.accent;
const ground = line('M4 112 L116 112', C.grey2, 2);
const f1 = (n: number) => +n.toFixed(1);
/** Head centre and scale of a P figure of height factor h. */
const headY = (h = 1) => f1(112 - 49 * 0.84 * h - 56 * 0.84 * h);
const fig = (x: number, top: string, mood: Mood = 'smile', h = 1, more: object = {}) => P({ x, top, mood, h, ...more });
const grey = (x: number, h = 1, more: object = {}) => P({ x, h, grey: true, ...more });
/** A cap on a P figure. */
const cap = (x: number, h = 1, col: string = C.red) => { const s = 0.84 * h, y = headY(h);
  return g(`translate(${x} ${y}) scale(${f1(s)})`, path('M-10.5 -3 C-10.5 -15 10.5 -15 10.5 -3 Z', col, C.ink, 1.6), path('M2 -3 L17 -3 C17 0 10 1 2 -1 Z', col, C.ink, 1.4)); };
/** A family: two parents behind, two children in front; `who` is drawn in colour, the rest grey. */
const family = (who: 'dad' | 'mum' | 'bro' | 'sis') => {
  const dad = who === 'dad' ? fig(34, C.navy, 'smile', 1) : grey(34, 1);
  const mum = who === 'mum' ? fig(86, C.red, 'smile', 0.96, { hairStyle: 'long' }) : grey(86, 0.96, { hairStyle: 'long' });
  const bro = who === 'bro' ? fig(48, C.green, 'laugh', 0.66) : grey(48, 0.66);
  const sis = who === 'sis' ? fig(72, C.orange, 'laugh', 0.66, { hairStyle: 'long' }) : grey(72, 0.66, { hairStyle: 'long' });
  return all(ground, dad, mum, bro, sis);
};
/** A thick limb: ink outline with a coloured core. */
const limb = (d: string, col: string, w = 5) => line(d, C.ink, w + 2) + line(d, col, w);
/** A small face at (x, y), radius r; mood: smile, flat, sad, laugh, closed. */
const face = (x: number, y: number, r: number, mood: 'smile' | 'flat' | 'sad' | 'laugh' | 'closed' = 'smile', hairCol: string = C.hair, long = false) => all(
  long ? path(`M${x - r * 1.1} ${y} C${x - r * 1.3} ${y + r * 1.6} ${x + r * 1.3} ${y + r * 1.6} ${x + r * 1.1} ${y} Z`, hairCol, C.ink, 1.2) : '',
  circle(x, y, r, C.skin, C.ink, 1.5), path(`M${x - r} ${y - r * 0.2} C${x - r} ${y - r * 1.4} ${x + r} ${y - r * 1.4} ${x + r} ${y - r * 0.2} C${x + r * 0.5} ${y - r * 0.7} ${x - r * 0.5} ${y - r * 0.7} ${x - r} ${y - r * 0.2} Z`, hairCol, C.ink, 1.2),
  mood === 'closed' || mood === 'laugh' ? path(`M${x - r * 0.55} ${y + r * 0.05} q${r * 0.2} ${-r * 0.25} ${r * 0.4} 0 M${x + r * 0.15} ${y + r * 0.05} q${r * 0.2} ${-r * 0.25} ${r * 0.4} 0`, 'none', C.ink, 1.1)
    : all(circle(x - r * 0.35, y + r * 0.05, r * 0.12, C.ink, null), circle(x + r * 0.35, y + r * 0.05, r * 0.12, C.ink, null)),
  mood === 'smile' || mood === 'closed' ? path(`M${x - r * 0.3} ${y + r * 0.45} Q${x} ${y + r * 0.7} ${x + r * 0.3} ${y + r * 0.45}`, 'none', C.ink, 1.1)
    : mood === 'laugh' ? path(`M${x - r * 0.35} ${y + r * 0.35} Q${x} ${y + r * 0.95} ${x + r * 0.35} ${y + r * 0.35} Z`, '#c84a4a', C.ink, 1)
    : mood === 'sad' ? path(`M${x - r * 0.3} ${y + r * 0.6} Q${x} ${y + r * 0.35} ${x + r * 0.3} ${y + r * 0.6}`, 'none', C.ink, 1.1)
    : line(`M${x - r * 0.3} ${y + r * 0.5} L${x + r * 0.3} ${y + r * 0.5}`, C.ink, 1.1));
/** A standing person with free arms. Arm ends are given relative to the shoulder (in canvas units at h = 1). */
type Arm = [number, number];
const stander = (x: number, top: string, mood: 'smile' | 'flat' | 'sad' | 'laugh' | 'closed' = 'smile', h = 1,
  o: { long?: boolean; armL?: Arm; armR?: Arm; bottom?: string; grey?: boolean } = {}) => {
  const k = h, bot = o.grey ? C.grey : (o.bottom ?? C.navy), tp = o.grey ? C.grey : top;
  const hip = 112 - 44 * k, sh = 112 - 76 * k, hy = 112 - 88 * k;
  const aL = o.armL ?? [-6, 30], aR = o.armR ?? [6, 30];
  const arm = (sx: number, [dx, dy]: Arm) => all(limb(`M${f1(sx)} ${f1(sh + 3 * k)} L${f1(sx + dx * k)} ${f1(sh + 3 * k + dy * k)}`, tp, 5 * k), circle(f1(sx + dx * k), f1(sh + 3 * k + dy * k), 3 * k, o.grey ? C.grey2 : C.skin, C.ink, 1.2));
  return all(
    limb(`M${f1(x - 5 * k)} ${f1(hip)} L${f1(x - 6 * k)} ${f1(110 - 2 * k)}`, bot, 7 * k), limb(`M${f1(x + 5 * k)} ${f1(hip)} L${f1(x + 6 * k)} ${f1(110 - 2 * k)}`, bot, 7 * k),
    path(`M${f1(x - 11 * k)} 112 l${f1(9 * k)} 0 l0 ${f1(-4 * k)} l${f1(-7 * k)} 0 Z M${f1(x + 11 * k)} 112 l${f1(-9 * k)} 0 l0 ${f1(-4 * k)} l${f1(7 * k)} 0 Z`, C.black, C.ink, 1.2),
    arm(x - 11 * k, aL), arm(x + 11 * k, aR),
    path(`M${f1(x - 12 * k)} ${f1(hip + 2 * k)} L${f1(x - 11 * k)} ${f1(sh)} C${f1(x - 8 * k)} ${f1(sh - 4 * k)} ${f1(x + 8 * k)} ${f1(sh - 4 * k)} ${f1(x + 11 * k)} ${f1(sh)} L${f1(x + 12 * k)} ${f1(hip + 2 * k)} Z`, tp, C.ink, 1.8),
    o.grey ? all(circle(x, hy, 9 * k, C.grey2, C.ink, 1.5)) : face(x, hy, 9 * k, mood, C.hair, o.long));
};
/** A person sitting on a seat at height `seat` (feet on y = 112), knees towards `dir`. */
const sitter = (x: number, seat: number, top: string, mood: 'smile' | 'flat' | 'sad' | 'laugh' | 'closed' = 'smile', dir: 1 | -1 = 1, more: { long?: boolean; lean?: number; bottom?: string } = {}) => {
  const lean = more.lean ?? 0, bot = more.bottom ?? C.navy;
  return all(limb(`M${x} ${seat} L${x + dir * 18} ${seat} L${x + dir * 20} 110`, bot, 7), path(`M${x + dir * 18} 108 l${dir * 8} 0 l0 4 l${-dir * 9} 0 Z`, C.black, C.ink, 1.2),
    g(`rotate(${lean} ${x} ${seat})`, path(`M${x - 9} ${seat + 2} L${x - 8} ${seat - 24} C${x - 6} ${seat - 30} ${x + 6} ${seat - 30} ${x + 8} ${seat - 24} L${x + 9} ${seat + 2} Z`, top, C.ink, 1.8),
      face(x, seat - 36, 8.5, mood, C.hair, more.long)));
};
/** A person walking (side view, facing `dir`), feet on y = 112. */
const walker = (x: number, top: string, dir: 1 | -1 = 1, mood: 'smile' | 'flat' | 'sad' | 'laugh' | 'closed' = 'smile', run = false) => {
  const st = run ? 14 : 9;
  return all(limb(`M${x} 80 L${x - dir * st} 110`, C.navy, 6), limb(`M${x} 80 L${x + dir * st} ${run ? 104 : 110}`, C.navy, 6),
    limb(`M${x} 54 L${x - dir * (run ? 12 : 8)} ${run ? 66 : 74}`, top, 4.4),
    path(`M${x - 8} 82 L${x - 7} 52 C${x - 5} 46 ${x + 5} 46 ${x + 7} 52 L${x + 8} 82 Z`, top, C.ink, 1.8),
    limb(`M${x} 54 L${x + dir * (run ? 14 : 8)} ${run ? 62 : 74}`, top, 4.4),
    g(`rotate(${run ? dir * 8 : 0} ${x} 46)`, face(x + dir * 1, 38, 8.5, mood)));
};
const tick = (x: number, y: number, k = 1, col: string = C.green) => line(`M${f1(x - 5 * k)} ${y} L${f1(x - 1.5 * k)} ${f1(y + 4 * k)} L${f1(x + 6 * k)} ${f1(y - 5 * k)}`, col, 2.4 * k);
/** A hand with the thumb up (or down). */
const thumb = (x: number, y: number, k = 1, down = false, sleeve: string = C.navy) => g(`translate(${x} ${y}) scale(${k}) rotate(${down ? 180 : 0})`, rect(-9, -2, 6, 13, sleeve, 1, C.ink, 1.2), path('M-3 -2 L1 -2 L3 -11 C3.5 -14 8 -14 8 -10 L7 -3 L12 -3 C15 -3 15 1 13 2 C15 3 14 6 12 6 C13 7 12 10 10 10 L-3 10 Z', C.skin, C.ink, 1.3));
const heartAt = (x: number, y: number, k = 1, fill: string = C.red) => g(`translate(${x} ${y}) scale(${k})`, path('M0 8 C-12 0 -10 -10 -4 -10 C-1 -10 0 -8 0 -6 C0 -8 1 -10 4 -10 C10 -10 12 0 0 8 Z', fill, C.ink, 1.4));
/** A banknote (x, y = top left). */
const note = (x: number, y: number, rot = 0, col = '#9fd3a8') => g(`translate(${x} ${y}) rotate(${rot})`, rect(0, 0, 34, 18, col, 2, C.ink, 1.4), circle(17, 9, 5, 'none', '#4f9d69', 1.4), rect(3, 3, 28, 12, 'none', 1, '#4f9d69', 0.8));
const coin = (x: number, y: number, r = 5) => all(circle(x, y, r, C.gold, C.ink, 1.2), circle(x, y, r * 0.55, 'none', '#b88a20', 1));
const tableTop = (y = 84) => all(rect(8, y, 104, 6, C.tan, 2, C.ink, 1.8), line(`M16 ${y + 6} L16 112 M104 ${y + 6} L104 112`, C.brown, 3));
/** A plate of food: meatballs, potatoes and greens. */
/** A plate of chips (French fries). */
const plateFries = (x: number, y: number) => all(ellipse(x, y - 2, 18, 5, C.white, C.ink, 1.4), ...[-10, -6, -2, 2, 6, 10].map((dx, i) => g(`rotate(${(i % 3 - 1) * 14} ${x + dx} ${y - 6})`, rect(x + dx - 1.5, y - 14, 3, 12, C.yellow, 1, C.ink, 0.8))));
const meal = (x: number, y: number, s = 1) => g(`translate(${x} ${y}) scale(${s})`, ellipse(0, 0, 22, 7, C.white, C.ink, 1.6), ellipse(0, -1, 15, 4, '#eef0f2', null),
  ...[-9, -3, 3].map((dx, i) => circle(dx, -4 - (i % 2) * 2, 3.6, '#8a5a34', C.ink, 1)), ellipse(10, -4, 4.5, 3.4, '#f2d27a', C.ink, 1), ellipse(14, -3, 3.5, 2.6, '#f2d27a', C.ink, 1), path('M-14 -3 q3 -5 6 0', '#6fae5a', C.ink, 0.9));
const fork = (x: number, y: number, rot = 0) => g(`translate(${x} ${y}) rotate(${rot})`, rect(-1, 0, 2, 16, C.silver, 1, C.ink, 0.8), path('M-3 0 L-3 -6 M-1 0 L-1 -6 M1 0 L1 -6 M3 0 L3 -6', 'none', C.ink, 0.9), rect(-3.4, -1, 6.8, 2.4, C.silver, 1, C.ink, 0.8));
const sparklePair = (x: number, y: number) => all(line(`M${x} ${y - 6} L${x} ${y + 6} M${x - 6} ${y} L${x + 6} ${y}`, C.gold, 2), line(`M${x + 12} ${y + 8} l0 6 M${x + 9} ${y + 11} l6 0`, C.gold, 1.6));
const ball = (x: number, y: number, r = 6) => all(circle(x, y, r, C.white, C.ink, 1.4), path(`M${x - 2} ${y - 2} l3 -1 l2 2 l-1 3 l-3 0 Z`, C.ink, null));

export const KOMPISB: Record<string, Svg> = {
  // ── Kille, tjej och polare ──
  /** A young man. */
  'kmb.kille': all(ground, fig(60, C.sky, 'smile', 1, { hairStyle: 'short' })),
  /** A young woman with long hair. */
  'kmb.tjej': all(ground, fig(60, C.orange, 'smile', 1, { hairStyle: 'long' })),
  /** Two friends laughing and giving each other a high five. */
  'kmb.kompis': all(ground, stander(36, C.green, 'laugh', 1, { armR: [12, -28] }), stander(84, C.orange, 'laugh', 0.96, { long: true, armL: [-12, -28] }),
    line('M54 6 l-3 -4 M60 4 l0 -4 M66 6 l3 -4', HL, 2)),
  /** An unknown guy with a cap at a bus stop; a grey onlooker wonders who he is. */
  'kmb.snubbe': all(ground, rect(98, 30, 4, 82, C.grey, 1, C.ink, 1.2), rect(90, 20, 20, 12, C.yellow, 2, C.ink, 1.4),
    fig(74, C.dark, 'calm', 1, { hairStyle: 'short' }), cap(74, 1, C.red), grey(26, 0.9), bubble(30, 14, 18, T(30, 19, '?', 14, C.navy))),
  /** The lads: three boys with a football. */
  'kmb.grabb': all(ground, fig(22, C.green, 'laugh', 0.72), fig(56, C.sky, 'laugh', 0.78), fig(96, C.red, 'laugh', 0.72), ball(76, 105)),
  /** Family: the brother is in colour. */
  'kmb.brorsa': family('bro'),
  /** Family: the sister is in colour. */
  'kmb.syrra': family('sis'),
  /** Family: the father is in colour. */
  'kmb.farsa': family('dad'),
  /** Family: the mother is in colour. */
  'kmb.morsa': family('mum'),
  // ── Käk, bärs och stålar ──
  /** A big plate of everyday food with a fork, steam rising. */
  'kmb.käk': all(tableTop(86), meal(60, 82, 1.7), fork(100, 70, 20), line('M48 56 q-3 -5 0 -10 q3 -5 0 -10 M60 52 q-3 -5 0 -10 q3 -5 0 -10 M72 56 q-3 -5 0 -10 q3 -5 0 -10', C.grey2, 1.6)),
  /** Someone eating at a table: the fork goes from the plate to the mouth again and again. */
  'kmb.käka': all(fig(60, C.green, 'smile', 1), tableTop(84), meal(60, 82, 1.2),
    moving('kmb-kaka', '0%,100%{transform:translate(0,0)}45%,55%{transform:translate(4px,34px)}', { dur: 2 },
      line('M71 44 L66 30', C.ink, 6), line('M71 44 L66 30', C.green, 4), circle(66, 30, 3.2, C.skin, C.ink, 1.2), fork(66, 30, -150), circle(64, 16, 2.4, '#8a5a34', C.ink, 0.9))),
  /** A bowl of popcorn and nuts and an open bag of crisps: salty snacks. */
  'kmb.snacks': all(tableTop(92),
    g('translate(30 90)', path('M-16 0 L-12 -30 L12 -30 L16 0 Z', '#e2483d', C.ink, 1.6), path('M-12 -30 L-10 -36 L10 -36 L12 -30', 'none', C.ink, 1.4), circle(0, -16, 6, C.yellow, C.ink, 1.2), ...[-6, 0, 6].map((dx) => ellipse(dx, -38, 4, 3, '#f4cf72', C.ink, 1))),
    g('translate(78 90)', path('M-24 -14 C-24 2 24 2 24 -14 Z', '#5aa7e8', C.ink, 1.6),
      ...[[-16, -18], [-8, -21], [0, -19], [8, -22], [16, -18], [-12, -25], [4, -27], [12, -26], [-4, -24]].map(([dx, dy]) => circle(dx!, dy!, 3.6, '#fdf3d8', C.ink, 0.9)),
      ellipse(-18, -12, 3, 2, '#b5793f', C.ink, 0.8), ellipse(18, -13, 3, 2, '#b5793f', C.ink, 0.8))),
  /** A glass of beer with foam and a brown bottle. */
  'kmb.bärs': all(tableTop(94),
    path('M44 92 L42 46 L70 46 L68 92 Z', '#f2b23c', C.ink, 1.8), path('M40 48 C38 38 48 34 52 40 C54 32 66 34 66 40 C74 38 74 48 70 48 Z', C.white, C.ink, 1.6),
    path('M70 56 C80 56 80 78 69 78', 'none', C.ink, 2.4), ...[[52, 70], [58, 80], [60, 62]].map(([x, y]) => circle(x!, y!, 1.6, '#fde7a8', null)),
    path('M86 92 L86 66 C86 60 90 58 90 52 L90 40 L96 40 L96 52 C96 58 100 60 100 66 L100 92 Z', '#7a4a22', C.ink, 1.6), rect(87, 70, 12, 10, '#f2e3c0', 1, C.ink, 1)),
  /** A big pile of banknotes and coins. */
  'kmb.stålar': all(ground, note(18, 90, -6), note(40, 92, 4), note(62, 88, -3, '#b7dfa0'), note(30, 80, 8), note(52, 76, -8, '#b7dfa0'), note(36, 64, 3),
    coin(90, 104, 6), coin(100, 98, 6), coin(94, 90, 6), coin(16, 106, 5), sparklePair(60, 50)),
  /** A price tag with a number and the coins that pay it. */
  'kmb.spänn': all(ground, g('translate(48 46) rotate(-10)', path('M-22 -14 L18 -14 L30 0 L18 14 L-22 14 Z', C.white, C.ink, 1.8), circle(20, 0, 3, C.paper, C.ink, 1.2), T(-4, 8, '50', 20, C.ink)),
    coin(30, 100, 9), coin(52, 102, 9), coin(74, 100, 9), coin(96, 102, 9), coin(63, 88, 9)),
  /** A wallet so full of money that notes stick out of it. */
  'kmb.kosing': all(ground, note(30, 40, -20), note(52, 34, 10, '#b7dfa0'), note(40, 30, -4),
    rect(20, 50, 80, 50, '#7a4a22', 6, C.ink, 2), path('M64 62 L100 62 L100 88 L64 88 C58 88 58 62 64 62 Z', '#8f5a2c', C.ink, 1.6), circle(70, 75, 3, C.gold, C.ink, 1.2), sparklePair(96, 26)),
  /** A sack of money with coins spilling out. */
  'kmb.deg.2': all(ground, path('M36 110 C20 110 22 72 44 60 L40 48 L80 48 L76 60 C98 72 100 110 84 110 Z', C.beige, C.ink, 2), path('M42 52 L78 52', 'none', '#a0673d', 3),
    circle(60, 86, 12, C.gold, C.ink, 1.6), circle(60, 86, 7, 'none', '#b88a20', 1.4), coin(98, 106, 6), coin(106, 98, 5), coin(16, 106, 6), note(70, 32, 20), note(28, 34, -14, '#b7dfa0')),
  // ── Plugga, softa och dra ──
  /** A student at a desk with an open book and a lamp; the pen writes. */
  'kmb.plugga': all(sitter(44, 88, C.sky, 'flat', 1, { lean: 8 }), rect(4, 84, 112, 6, C.tan, 2, C.ink, 1.8), line('M100 90 L100 112', C.brown, 3),
    g('translate(78 82)', path('M0 -6 C-6 -9 -12 -9 -16 -7 L-16 0 C-12 -2 -6 -2 0 1 C6 -2 12 -2 16 0 L16 -7 C12 -9 6 -9 0 -6 Z', C.white, C.ink, 1.3), line('M0 -6 L0 1', C.ink, 1)),
    ...[0, 1, 2].map((i) => rect(10, 78 - i * 6, 24, 6, [C.red, C.green, C.denim][i]!, 1, C.ink, 1.2)),
    line('M104 84 L104 54 L92 46', C.ink, 2.2), path('M84 42 L98 42 L94 52 L88 52 Z', C.yellow, C.ink, 1.4),
    limb('M50 62 L70 76', C.sky, 4.4),
    moving('kmb-plugga', '0%,100%{transform:translate(0,0)}25%{transform:translate(3px,-1px)}50%{transform:translate(6px,0)}75%{transform:translate(3px,1px)}', { dur: 1.2 },
      line('M70 76 L78 66', C.navy, 2.4), circle(70, 76, 2.8, C.skin, C.ink, 1.1))),
  /** Two friends lounging on a blanket in the park, music in their ears, notes floating up. */
  'kmb.softa': all(rect(4, 92, 112, 20, '#bfe3a6', 0, null), path('M14 100 L106 100 L112 110 L8 110 Z', '#e86a5c', C.ink, 1.6),
    sitter(36, 98, C.orange, 'closed', 1, { long: true, lean: -16 }), sitter(78, 98, C.green, 'closed', 1, { lean: -16 }),
    waBob('kmb-softa', 4, ...[[50, 36], [64, 26], [92, 34]].map(([x, y]) => g(`translate(${x} ${y})`, path('M0 6 L0 -8 L7 -10 L7 4', 'none', C.navy, 1.8), ellipse(-2, 6, 2.8, 2.2, C.navy, null), ellipse(5, 4, 2.8, 2.2, C.navy, null)))),
    circle(104, 18, 8, C.yellow, C.ink, 1.4)),
  /** Someone waves goodbye and walks out of the door. */
  'kmb.dra.2': all(ground, rect(82, 30, 30, 82, '#8a6a4c', 1, C.ink, 1.8), path('M82 30 L70 36 L70 112 L82 112 Z', '#b89070', C.ink, 1.6), rect(86, 34, 22, 78, '#2f2f38', 0, null),
    grey(22, 0.86), limb('M30 52 L38 36', C.grey, 4.4),
    moving('kmb-dra', '0%{transform:translate(-26px,0)}70%,100%{transform:translate(0,0)}', { dur: 2.6 },
      walker(90, C.sky, 1, 'smile'), limb('M90 54 L82 38', C.sky, 4.4), circle(82, 36, 3.2, C.skin, C.ink, 1.2))),
  /** Someone hurries off: speed lines and a puff of dust behind. */
  'kmb.sticka.3': all(ground,
    moving('kmb-sticka', '0%{transform:translate(-40px,0)}60%,100%{transform:translate(0,0)}', { dur: 1.8 },
      walker(76, C.orange, 1, 'smile', true), line('M22 50 L50 50 M14 64 L48 64 M26 78 L52 78', C.grey, 2.4),
      path('M40 110 C34 104 40 98 46 102 C48 96 58 98 56 106 C60 106 60 112 54 112 L42 112 Z', C.grey2, C.ink, 1.2))),
  /** Two friends chatting: the speech bubbles come and go. */
  'kmb.snacka': all(ground, fig(32, C.orange, 'laugh', 0.9, { hairStyle: 'long' }), fig(88, C.green, 'smile', 0.92),
    waPulse('kmb-snacka-a', bubble(40, 18, 30, path('M30 16 q3 -3 6 0 q3 3 6 0 q3 -3 6 0', 'none', C.navy, 1.4))),
    moving('kmb-snacka-b', '0%,100%{opacity:.25}50%{opacity:1}', { dur: 1.6 }, bubble(80, 24, 30, path('M70 22 q3 -3 6 0 q3 3 6 0 q3 -3 6 0', 'none', C.navy, 1.4), false))),
  /** One friend shows another something on a phone: the phone comes forward and its screen shines. */
  'kmb.kolla-in': all(ground, fig(30, C.green, 'smile', 0.92), fig(90, C.orange, 'shock', 0.9, { hairStyle: 'long' }),
    limb('M42 52 L56 50', C.green, 4.4),
    waIn('kmb-kolla', -10, 6, g('translate(62 46)', rect(-7, -12, 14, 24, C.dark, 3, C.ink, 1.4), rect(-5, -9, 10, 17, '#bfe3f5', 1, null), path('M0 -6 L1.6 -2 L5 -2 L2.2 0.6 L3.4 4.6 L0 2.2 L-3.4 4.6 L-2.2 0.6 L-5 -2 L-1.6 -2 Z', C.yellow, C.ink, 0.8)),
      line('M72 36 L78 33 M72 46 L80 46 M72 56 L78 59', HL, 1.6))),
  /** Slumped in an armchair in front of a pile of books and a gym bag: shakes the head, no energy. */
  'kmb.palla': all(rect(8, 70, 46, 30, C.purple, 6, C.ink, 1.8), rect(4, 78, 12, 26, C.purple, 4, C.ink, 1.6), rect(46, 78, 12, 26, C.purple, 4, C.ink, 1.6),
    sitter(30, 92, C.grey, 'sad', 1, { lean: -12 }),
    ...[0, 1, 2, 3].map((i) => rect(78, 104 - i * 7, 26, 7, [C.red, C.green, C.denim, C.yellow][i]!, 1, C.ink, 1.2)),
    ellipse(72, 30, 24, 16, C.white, C.ink, 1.5), circle(50, 50, 3, C.white, C.ink, 1.1), circle(42, 58, 2, C.white, C.ink, 1),
    ...[0, 1, 2].map((i) => rect(62, 34 - i * 6, 20, 6, [C.red, C.green, C.denim][i]!, 1, C.ink, 1)),
    waShake('kmb-palla', line('M58 16 L86 42 M86 16 L58 42', '#e8302c', 3)),
    line('M8 112 L112 112', C.grey2, 2)),
  /** Facing a pile of dirty dishes with an empty battery: no energy for it. */
  'kmb.orka.2': all(ground, rect(62, 78, 52, 34, C.white, 2, C.ink, 1.6),
    ...[0, 1, 2, 3].map((i) => ellipse(86 + (i % 2) * 4, 74 - i * 6, 16, 4, i % 2 ? '#e6e9ec' : C.white, C.ink, 1.3)), path('M78 52 L80 40 M96 54 L100 44', 'none', '#b5793f', 1.6),
    fig(32, C.sky, 'frown', 0.92),
    moving('kmb-orka', '0%,100%{opacity:1}50%{opacity:.2}', { dur: 1.4 }, rect(20, 4, 26, 12, C.white, 2, C.ink, 1.6), rect(46, 7, 3, 6, C.ink, 1, null), rect(22, 6, 4, 8, '#e8302c', 1, null))),
  // ── Jätte, skit och as ──
  /** Jätte- is the polite one: the student tells the teacher (glasses, grey hair, at the desk) that it went very well – a big tick in the bubble, both smile politely. */
  'kmb.jättebra': all(ground, rect(64, 76, 52, 6, C.tan, 2, C.ink, 1.6), line('M70 82 L70 112 M110 82 L110 112', C.brown, 3), rect(96, 66, 14, 10, C.white, 1, C.ink, 1), line('M99 70 L107 70 M99 73 L105 73', C.grey2, 1),
    stander(88, C.purple, 'smile', 0.92, { armL: [-2, 26], armR: [2, 26] }), path('M79 30 C79 20 97 20 97 30 C95 25 81 25 79 30 Z', '#c9c9c9', C.ink, 1.2), circle(84.5, 31, 3.2, 'none', C.ink, 1.1), circle(91.5, 31, 3.2, 'none', C.ink, 1.1), line('M87.7 31 L88.3 31', C.ink, 1.1),
    stander(30, C.sky, 'smile', 0.9, { armL: [-3, 28], armR: [3, 28] }), line('M24 42 L30 48 L36 42', C.white, 1.6),
    bubble(48, 16, 30, tick(48, 16, 1.2), true)),
  /** Skit- is for friends: two pals in caps bump fists and shout – a loud, jagged bubble with a big tick and stars. */
  'kmb.skitbra': all(ground, stander(30, C.green, 'laugh', 0.92, { armL: [-12, -20], armR: [21, 4] }), cap(30, 0.936, C.red), stander(90, C.orange, 'laugh', 0.92, { long: true, armL: [-21, 4], armR: [12, -20] }),
    path('M54 42 l-3 -4 M60 40 l0 -5 M66 42 l3 -4', 'none', HL, 1.6),
    path('M38 6 L46 12 L54 4 L60 12 L68 4 L74 12 L84 8 L80 18 L88 24 L78 28 L80 38 L70 32 L62 40 L56 32 L46 38 L46 28 L36 26 L42 18 Z', C.yellow, C.ink, 1.6), tick(62, 22, 1.3),
    star(14, 16, 6), star(106, 18, 6), sparkle(104, 44, 4)),
  /** On a swing, laughing, with the hair flying; a grey reference only smiles. */
  'kmb.jättekul': all(ground, line('M56 4 L104 4', C.brown, 4), greyed(fig(22, C.sky, 'smile', 0.8)),
    waSway('kmb-jkul', 10, line('M70 4 L64 76 M92 4 L94 76', C.ink, 1.6), rect(58, 76, 42, 5, C.brown, 2, C.ink, 1.4),
      sitter(80, 76, C.orange, 'laugh', 1, { long: true, lean: -6 }), sparkle(102, 30, 5), sparkle(62, 26, 4))),
  /** Skit- for friends again: two pals crash their bumper cars into each other and roar with laughter – a crash star between them. */
  'kmb.skitkul': all(rect(4, 6, 112, 6, C.grey2, 1, null), line('M4 12 L116 12', C.ink, 1), rect(4, 100, 112, 12, '#dcd6c8', 0, null), ground,
    line('M28 12 L28 64 M92 12 L92 64', C.grey, 1.6), path('M24 12 l4 -4 l4 4 M88 12 l4 -4 l4 4', 'none', C.gold, 1.4),
    waIn('kmb-skitkul-a', -8, 0, sitter(28, 76, C.green, 'laugh', 1, {}), path('M6 106 L6 84 C6 76 14 72 22 72 L44 74 C52 74 56 80 56 88 L56 106 Z', C.red, C.ink, 1.8), rect(4, 98, 54, 8, C.dark, 4, C.ink, 1.6)),
    waIn('kmb-skitkul-b', 8, 0, sitter(92, 76, C.orange, 'laugh', -1, { long: true }), path('M114 106 L114 84 C114 76 106 72 98 72 L76 74 C68 74 64 80 64 88 L64 106 Z', C.sky, C.ink, 1.8), rect(62, 98, 54, 8, C.dark, 4, C.ink, 1.6)),
    path('M60 74 L63 82 L70 80 L65 86 L70 92 L62 90 L60 98 L58 90 L50 92 L55 86 L50 80 L57 82 Z', C.yellow, C.ink, 1.3), line('M20 30 l-4 -4 M38 30 l4 -4 M84 30 l-4 -4 M102 30 l4 -4', HL, 1.6)),
  /** Very stylish: sunglasses, a smart jacket and sparkles; a grey plain figure as reference. */
  'kmb.skitsnygg': all(ground, greyed(fig(24, C.sky, 'smile', 0.82)),
    fig(76, C.dark, 'smile', 1), path('M66 46 L76 70 L86 46', 'none', C.white, 2), rect(64, 20, 9, 5, C.black, 2, C.ink, 1), rect(79, 20, 9, 5, C.black, 2, C.ink, 1), line('M73 22 L79 22', C.ink, 1.2),
    sparkle(54, 18, 6), sparkle(100, 26, 5), sparkle(98, 64, 4)),
  /** Laughing so hard that the whole body shakes, tears in the eyes, hand on the belly. */
  'kmb.asgarva': all(ground, greyed(fig(22, C.sky, 'smile', 0.78)),
    waShake('kmb-asgarva', g('rotate(8 74 112)', fig(74, C.orange, 'laugh', 1, { hairStyle: 'long' })), drop(62, 30, 1.1), drop(88, 32, 1.1), line('M54 14 l-5 -4 M98 16 l5 -4 M56 26 l-6 0 M96 28 l6 0', HL, 2))),
  /** Bundled up and shivering in the snow, the thermometer far below zero. */
  'kmb.svinkall': all(rect(4, 96, 112, 16, C.white, 0, null), ground,
    waShake('kmb-svinkall', fig(52, C.denim, 'frown', 1), rect(41, 40, 22, 7, C.red, 3, C.ink, 1.2), path('M41 22 C41 6 63 6 63 22 Z', C.red, C.ink, 1.4), circle(52, 6, 3.4, C.white, C.ink, 1),
      line('M38 26 l-4 0 M66 26 l4 0', '#5aa7d6', 1.8)),
    rect(92, 20, 10, 70, C.white, 5, C.ink, 1.6), circle(97, 92, 8, '#5aa7d6', C.ink, 1.6), rect(95, 74, 4, 16, '#5aa7d6', 1, null),
    ...[[14, 20], [26, 40], [12, 64], [82, 12], [78, 50], [110, 104]].map(([x, y]) => flake(x!, y!, 0.8))),
  // ── Grymt, sjukt och galet ──
  /** grym (slang): a friend's skill is top class. He plays a guitar solo; the two friends watching hold up score cards with the top mark, 10 and 10,
   *  with big laughs – that is grymt! Not something hard to believe (otrolig) or a thrill (häftig): a verdict on how good someone is at something. */
  'kmb.grym.2': all(ground,
    stander(34, C.purple, 'laugh', 0.9, { armL: [-13, 11], armR: [-4, 33] }),
    g('rotate(32 40 76)', limb('M34 76 L4 76', C.brown, 3), rect(0, 73, 7, 6, C.dark, 1.5, C.ink, 1), ellipse(46, 76, 9, 8, C.red, C.ink, 1.6), ellipse(36, 76, 7, 6.4, C.red, C.ink, 1.6), ellipse(41, 76, 9.5, 6, C.red, null),
      circle(40, 76, 2.6, C.dark, null), line('M10 75 L50 75 M10 77 L50 77', C.white, 0.5)),
    circle(14, 56, 2.8, C.skin, C.ink, 1.2), circle(39.6, 76, 2.8, C.skin, C.ink, 1.2),
    waBob('kmb-grym', 4, mnote(10, 28, 0.9, C.purple), mnote(56, 20, 0.8, C.pink), sparkle(22, 12, 4), sparkle(58, 46, 3)),
    stander(80, C.green, 'laugh', 0.74, { armL: [-2, -22], armR: [2, -22] }), rect(68, 20, 24, 19, C.white, 2, C.ink, 1.6), T(80, 35, '10', 14, C.red),
    stander(106, C.orange, 'laugh', 0.68, { long: true, armL: [-2, -22], armR: [2, -22] }), rect(96, 28, 21, 17, C.white, 2, C.ink, 1.6), T(106.5, 41.5, '10', 12, C.red),
    line('M66 14 l-4 -4 M94 14 l4 -4', HL, 1.6)),
  /** A roller coaster loop, the car at the top with arms in the air. */
  'kmb.häftig': all(ground, path('M4 104 C30 104 40 96 46 70 C52 34 92 34 92 64 C92 92 58 92 60 64 C62 40 96 30 116 52', 'none', C.red, 4),
    line('M20 104 L20 112 M40 92 L40 112 M70 90 L70 112 M100 44 L100 112', C.grey, 2),
    g('translate(72 42) rotate(4)', rect(-12, -4, 24, 10, C.yellow, 3, C.ink, 1.4), face(-5, -10, 5, 'laugh'), face(6, -10, 5, 'laugh', C.hair, true), limb('M-8 -14 L-12 -24', C.sky, 3), limb('M9 -14 L13 -24', C.orange, 3)),
    sparkle(22, 30, 5), sparkle(108, 16, 5)),
  /** In shorts and a T-shirt in the snow; a grey friend in a winter coat stares at him. */
  'kmb.galen': all(rect(4, 98, 112, 14, C.white, 0, null), ground, ...[[14, 12], [50, 8], [104, 14], [88, 40], [10, 50]].map(([x, y]) => flake(x!, y!, 0.7)),
    stander(36, C.grey, 'flat', 0.94, { grey: true }), path('M24 54 L48 54 L50 90 L22 90 Z', C.grey, C.ink, 1.4),
    stander(84, C.yellow, 'laugh', 1, { bottom: C.skin, armL: [-10, -22], armR: [10, -22] }), rect(72, 66, 24, 18, C.red, 2, C.ink, 1.4),
    T(48, 26, '!?', 14, HL)),
  /** Walking a rope high between two buildings; a grey onlooker below holds his head. */
  'kmb.vansinnig': all(ground, rect(4, 44, 22, 68, C.grey2, 1, C.ink, 1.6), rect(94, 44, 22, 68, C.grey2, 1, C.ink, 1.6),
    ...[0, 1, 2].map((i) => all(rect(9, 52 + i * 18, 5, 8, C.white, 1, C.ink, 0.8), rect(17, 52 + i * 18, 5, 8, C.white, 1, C.ink, 0.8), rect(99, 52 + i * 18, 5, 8, C.white, 1, C.ink, 0.8), rect(107, 52 + i * 18, 5, 8, C.white, 1, C.ink, 0.8))),
    line('M26 46 L94 46', C.ink, 1.4), g('translate(60 46)', limb('M-3 0 L-3 -14 M3 0 L3 -14', C.navy, 3), path('M-6 -14 L-6 -28 L6 -28 L6 -14 Z', C.orange, C.ink, 1.2), face(0, -34, 5, 'laugh'), limb('M-6 -26 L-18 -30 M6 -26 L18 -30', C.orange, 2.6)),
    stander(60, C.grey, 'flat', 0.5, { grey: true, armL: [-4, -14], armR: [4, -14] }), drop(70, 70, 0.8)),
  /** Cool things: a skateboard with flames and bright sneakers, with sparkles. */
  'kmb.ball': all(ground, line('M12 70 L28 66 M10 82 L26 78', C.grey, 2), g('translate(64 56) rotate(-14)', rect(-40, -5, 80, 10, C.dark, 5, C.ink, 1.6), path('M-30 -2 C-24 -10 -20 0 -16 -6 C-12 0 -8 -10 -4 -2 Z', C.orange, null), path('M4 -2 C10 -10 14 0 18 -6 C22 0 26 -10 30 -2 Z', C.yellow, null),
      circle(-26, 9, 5, C.white, C.ink, 1.3), circle(26, 9, 5, C.white, C.ink, 1.3)),
    g('translate(34 100)', path('M-16 6 L-14 -10 L0 -10 C4 -4 14 -2 18 2 L18 8 L-16 8 Z', C.reflex, C.ink, 1.6), rect(-16, 6, 34, 4, C.white, 1, C.ink, 1.2), line('M-8 -6 L-2 -2 M-6 -10 L0 -6', C.ink, 1.2)),
    g('translate(84 100)', path('M-16 6 L-14 -10 L0 -10 C4 -4 14 -2 18 2 L18 8 L-16 8 Z', C.reflex, C.ink, 1.6), rect(-16, 6, 34, 4, C.white, 1, C.ink, 1.2), line('M-8 -6 L-2 -2 M-6 -10 L0 -6', C.ink, 1.2)),
    sparkle(16, 24, 6), sparkle(60, 18, 5), sparkle(106, 28, 6)),
  /** The northern lights over dark mountains, a small figure looking up: like a dream. */
  'kmb.magisk.2': all(rect(4, 4, 112, 108, '#1d2b4f', 4, null),
    waPulse('kmb-magisk', path('M4 40 C30 20 50 50 72 30 C90 14 104 30 116 22 L116 44 C100 52 90 36 72 52 C50 70 30 40 4 62 Z', '#5fe0a0', null),
      path('M4 54 C30 40 52 66 74 50 C92 38 104 50 116 44 L116 54 C104 62 92 50 74 62 C52 78 30 54 4 70 Z', '#9bf0c4', null)),
    ...[[14, 14], [40, 10], [96, 10], [108, 70], [24, 80]].map(([x, y]) => circle(x!, y!, 1.4, C.white, null)),
    path('M4 112 L4 92 L30 74 L52 92 L74 70 L116 96 L116 112 Z', '#2a3550', C.ink, 1.4), path('M24 78 L30 74 L36 79 Z M68 74 L74 70 L80 75 Z', C.white, null),
    stander(60, C.red, 'smile', 0.3)),
  /** A tiny person holding a huge fish; a grey normal-sized fish as reference. */
  'kmb.otrolig': all(ground, rect(4, 104, 112, 8, '#8cc7e8', 0, null),
    greyed(g('translate(18 96)', ellipse(0, 0, 9, 4, C.grey, C.ink, 1.2), path('M8 0 L14 -4 L14 4 Z', C.grey, C.ink, 1))),
    g('translate(76 60) rotate(-62)', ellipse(0, 0, 38, 14, '#7fb0a0', C.ink, 2), path('M38 0 L52 -12 L52 12 Z', '#7fb0a0', C.ink, 1.8), circle(-28, -3, 2.4, C.ink, null), path('M-40 4 L-32 4', 'none', C.ink, 1.4), line('M-10 -12 L-6 12 M4 -13 L8 13', '#5d8f80', 1.4)),
    stander(44, C.orange, 'laugh', 0.62, { armR: [14, -14] }), T(30, 40, '!!', 14, HL)),
  // ── Förkortningar i chatten ──
  /** A message flies from one phone to another. */
  'kmb.messa': all(g('translate(28 70)', rect(-14, -26, 28, 52, C.dark, 5, C.ink, 1.8), rect(-11, -21, 22, 40, '#bfe3f5', 2, null), rect(-8, -2, 16, 8, C.white, 3, C.ink, 1)),
    g('translate(92 70)', rect(-14, -26, 28, 52, C.dark, 5, C.ink, 1.8), rect(-11, -21, 22, 40, '#bfe3f5', 2, null), rect(-8, -16, 16, 8, C.white, 3, C.ink, 1), rect(-8, -4, 16, 8, '#a8dcc0', 3, C.ink, 1)),
    path('M38 50 C50 30 70 30 82 44', 'none', C.grey, 1.6, ), path('M78 40 L83 45 L76 47 Z', C.grey, null),
    moving('kmb-messa', '0%{transform:translate(-44px,24px);opacity:.3}60%,100%{transform:translate(0,0);opacity:1}', { dur: 2.4 },
      g('translate(60 30)', rect(-12, -8, 24, 16, '#a8dcc0', 4, C.ink, 1.4), path('M-6 8 L-2 8 L-8 13 Z', '#a8dcc0', C.ink, 1), line('M-7 -2 L7 -2 M-7 3 L3 3', C.ink, 1.2)))),
  /** A photo is posted: it slides up into a feed on a phone and hearts appear. */
  'kmb.posta.2': all(g('translate(60 62)', rect(-30, -50, 60, 100, C.dark, 7, C.ink, 2), rect(-26, -44, 52, 86, C.white, 2, null),
      rect(-22, 22, 44, 14, '#eef0f2', 2, C.ink, 0.8),
      moving('kmb-posta', '0%{transform:translate(0,40px);opacity:.2}55%,100%{transform:translate(0,0);opacity:1}', { dur: 2.6 },
        rect(-22, -38, 44, 52, '#bfe3f5', 2, C.ink, 1.2), circle(10, -26, 6, C.yellow, C.ink, 1), path('M-22 6 L-8 -12 L4 2 L12 -6 L22 6 L22 14 L-22 14 Z', C.green, C.ink, 1))),
    waGrow('kmb-posta-h', g('translate(100 24) scale(0.6)', path('M0 8 C-12 0 -10 -10 -4 -10 C-1 -10 0 -8 0 -6 C0 -8 1 -10 4 -10 C10 -10 12 0 0 8 Z', C.red, C.ink, 1.4)),
      g('translate(20 40) scale(0.5)', path('M0 8 C-12 0 -10 -10 -4 -10 C-1 -10 0 -8 0 -6 C0 -8 1 -10 4 -10 C10 -10 12 0 0 8 Z', C.red, C.ink, 1.4))),
    arrow(108, 100, 108, 70, HL, 3)),
  // ── Peppa, dissa och garva ──
  /** Two friends laughing out loud at a joke; laughter marks bounce around them. */
  'kmb.garva.2': all(ground, stander(36, C.green, 'laugh', 0.92, { armR: [6, 16] }), stander(84, C.orange, 'laugh', 0.92, { long: true, armL: [-6, 16] }),
    waBob('kmb-garva', 4, line('M18 18 l-5 -4 M22 10 l-2 -6 M100 10 l2 -6 M104 18 l5 -4 M56 12 l0 -6 M64 12 l0 -6', HL, 2))),
  /** A thumb taps the heart under a photo on a phone; the heart pops up red. */
  'kmb.lajka': all(g('translate(56 60)', rect(-28, -48, 56, 96, C.dark, 7, C.ink, 2), rect(-24, -42, 48, 82, C.white, 2, null),
      rect(-20, -36, 40, 40, '#bfe3f5', 2, C.ink, 1), circle(8, -26, 5, C.yellow, C.ink, 1), path('M-20 2 L-8 -12 L2 -2 L10 -8 L20 2 L20 4 L-20 4 Z', C.green, C.ink, 1),
      heartAt(-12, 20, 0.8, C.white), line('M2 18 L18 18 M2 24 L12 24', C.grey2, 2)),
    waGrow('kmb-lajka', heartAt(44, 80, 0.8), heartAt(96, 30, 1.2), heartAt(104, 54, 0.8)),
    moving('kmb-lajka-t', '0%,100%{transform:translate(0,0)}40%{transform:translate(4px,-6px)}', { dur: 1.6 }, thumb(54, 96, 1.1, false, C.sky))),
  /** One person sneers with a thumb down at another, who looks sad; the bubble comes again and again. */
  'kmb.dissa': all(ground, stander(30, C.dark, 'flat', 0.95, { armR: [14, -4] }), thumb(52, 52, 0.9, true, C.dark),
    stander(90, C.sky, 'sad', 0.86),
    waIn('kmb-dissa', -14, 0, bubble(56, 18, 30, thumb(56, 18, 0.6, true, C.dark)), line('M74 30 L78 36 M70 34 L72 40', C.grey, 1.4))),
  /** Furious: red face, fists, steam out of the head; shakes with anger. */
  'kmb.lacka': all(ground, waShake('kmb-lacka', stander(60, C.green, 'flat', 1, { armL: [-12, 10], armR: [12, 10] }),
      circle(60, 24, 9, '#f08a7a', C.ink, 1.5), path('M51 22 C51 10 69 10 69 22 C65 18 55 18 51 22 Z', C.hair, C.ink, 1.2),
      line('M54 23 L58 25 M66 23 L62 25', C.ink, 1.4), line('M56 30 L64 30', C.ink, 1.4)),
    moving('kmb-lacka-s', '0%{transform:translate(0,6px);opacity:.2}60%,100%{transform:translate(0,0);opacity:1}', { dur: 1.4 },
      path('M40 18 C34 14 38 6 44 10 C46 4 54 8 50 14 Z', C.grey2, C.ink, 1.1), path('M80 18 C74 14 78 6 84 10 C86 4 94 8 90 14 Z', C.grey2, C.ink, 1.1)),
    line('M36 30 l-8 -2 M84 30 l8 -2', HL, 2.2)),
  /** A hand sneaks in and snatches a chip from a friend's plate. */
  'kmb.sno': all(tableTop(86), stander(32, C.orange, 'flat', 0.9, { long: true }), plateFries(48, 84),
    stander(92, C.green, 'smile', 0.9),
    moving('kmb-sno', '0%{transform:translate(0,0)}40%{transform:translate(-24px,8px)}70%,100%{transform:translate(0,0)}', { dur: 2.4 },
      limb('M82 50 L72 64', C.green, 4.4), circle(72, 64, 3.4, C.skin, C.ink, 1.2), rect(64, 58, 3, 12, C.yellow, 1, C.ink, 0.8)),
    T(22, 22, '!', 14, HL)),
  /** Days crossed off one by one up to the circled day with the concert; she bounces with the tickets in her hand and already sees the stage in her head. */
  'kmb.peppad': all(ground, g('translate(64 50)', rect(0, 0, 50, 40, C.white, 2, C.ink, 1.6), rect(0, 0, 50, 9, C.red, 2, C.ink, 1.6),
      ...Array.from({ length: 12 }, (_, i) => { const cx = 7 + (i % 6) * 7.4, cy = 16 + Math.floor(i / 6) * 11; return i < 10 ? line(`M${f1(cx - 2.6)} ${cy - 3} L${f1(cx + 2.6)} ${cy + 3} M${f1(cx + 2.6)} ${cy - 3} L${f1(cx - 2.6)} ${cy + 3}`, C.red, 1.4) : i === 10 ? all(circle(cx, cy, 4.6, 'none', HL, 1.8), star(cx, cy, 2.6)) : rect(cx - 2, cy - 2, 4, 4, C.grey2, 0.5, null); })),
    waBob('kmb-peppad', 4, stander(34, C.orange, 'laugh', 0.86, { long: true, armL: [-12, -16], armR: [12, -18] }), g('translate(20 32) rotate(-16)', rect(-8, -5, 16, 10, C.yellow, 2, C.ink, 1.2), line('M3 -5 L3 5', C.ink, 0.9)), g('translate(50 30) rotate(14)', rect(-8, -5, 16, 10, C.yellow, 2, C.ink, 1.2), line('M3 -5 L3 5', C.ink, 0.9))),
    thought(86, 18, 40, all(rect(70, 22, 32, 6, '#6b4a8a', 1, C.ink, 1), face(86, 15, 4, 'laugh'), line('M74 8 L80 20 M98 8 L92 20', C.yellow, 1.6), mnote(96, 16, 0.45, C.purple)), true),
    sparkle(10, 60, 4), sparkle(60, 40, 3)),
  /** Ready to go: sporty clothes and headband, fist up, energy lines. */
  'kmb.taggad': all(ground, stander(56, C.red, 'flat', 1, { bottom: C.dark, armL: [-8, 26], armR: [12, -20] }),
    rect(47, 18, 18, 4, C.yellow, 1, C.ink, 1), line('M50 22 L54 21 M62 21 L66 22', C.ink, 1.4), path('M53 31 Q56 29 59 31', 'none', C.ink, 1.2),
    moving('kmb-taggad', '0%,100%{opacity:1}50%{opacity:.3}', { dur: 1.2 }, line('M80 10 L90 4 M82 22 L94 22 M80 34 L90 40 M32 10 L22 4 M30 22 L18 22 M32 34 L22 40', HL, 2.4))),
  // ── Skämta och retas ──
  /** Telling a joke with a wink; the friend laughs. The joke bubble pops up again and again. */
  'kmb.skoja': all(ground, stander(34, C.sky, 'smile', 0.95, { armR: [12, -6] }), path('M28 24.5 q2 -2 4 0', 'none', C.ink, 1.4),
    stander(88, C.orange, 'laugh', 0.92, { long: true }), line('M78 22 l-4 -3 M100 22 l4 -3', HL, 1.8),
    waGrow('kmb-skoja', bubble(56, 14, 26, all(circle(56, 12, 6, C.yellow, C.ink, 1), circle(54, 11, 0.9, C.ink, null), path('M57 11 q1.4 -1 2.8 0', 'none', C.ink, 0.9), path('M53.4 14 Q56 16.6 58.6 14', 'none', C.ink, 1))))),
  /** Copying a friend's silly dance: the copy sways while the others laugh; the friend blushes. */
  'kmb.driva-med': all(ground, stander(24, C.green, 'flat', 0.9, { armL: [-10, -16], armR: [10, -16] }), ellipse(19, 34, 2, 1.2, '#f08aa0', null), ellipse(29, 34, 2, 1.2, '#f08aa0', null),
    waSway('kmb-driva', 8, stander(62, C.orange, 'laugh', 0.9, { long: true, armL: [-10, -16], armR: [10, -16] })),
    stander(100, C.sky, 'laugh', 0.82), line('M92 24 l-3 -4 M108 24 l3 -4', HL, 1.8)),
  /** Dad proudly shows off his outfit – bucket hat, shirt tucked high, bum bag, white socks in sandals – while the teenager next to him covers her eyes in embarrassment. */
  'kmb.töntig': all(ground, stander(44, C.white, 'smile', 1, { bottom: '#c8a46a', armL: [-10, 22], armR: [16, -8] }), rect(33, 62, 22, 4, C.brown, 1, C.ink, 1),
    ellipse(44, 70, 9, 5, '#9be15d', C.ink, 1.3), line('M36 68 L52 68', C.ink, 0.8), ...[40, 46, 52].map((y) => line(`M37 ${y} L51 ${y}`, '#f39ac0', 1.6)),
    rect(34, 96, 8, 12, C.white, 1, C.ink, 1), rect(46, 96, 8, 12, C.white, 1, C.ink, 1), path('M31 112 L43 112 M47 112 L59 112 M33 108 L41 110 M49 108 L57 110', 'none', C.brown, 2.2),
    path('M33 20 C33 10 55 10 55 20 L59 24 L29 24 Z', '#e0c070', C.ink, 1.4), sparkle(70, 30, 4),
    stander(94, C.dark, 'flat', 0.86, { long: true, armL: [-4, 26], armR: [-12, -15] }), ellipse(90, 41, 2.2, 1.2, '#f08aa0', null), ellipse(99, 41, 2.2, 1.2, '#f08aa0', null),
    path('M84 22 l-4 -4 M104 22 l4 -4 M108 32 l5 0', 'none', C.grey, 1.4), drop(108, 44, 0.6)),
  /** The one in the uncool outfit stands alone; two grey figures laugh at him behind their hands. */
  'kmb.tönt': all(ground, stander(80, '#f39ac0', 'sad', 0.96, { bottom: '#c8a46a' }), rect(70, 90, 4, 18, C.white, 1, C.ink, 0.8), rect(86, 90, 4, 18, C.white, 1, C.ink, 0.8),
    circle(76, 28, 3.6, 'none', C.ink, 1.2), circle(85, 28, 3.6, 'none', C.ink, 1.2), line('M79.6 28 L81.4 28', C.ink, 1.2),
    greyed(stander(20, C.grey, 'laugh', 0.8), stander(46, C.grey, 'laugh', 0.8, { long: true, armL: [-4, -20] })), line('M28 22 l4 -4 M34 26 l5 -2', HL, 1.6)),
  /** Two grown-ups sticking out their tongues at each other over a toy; a child shakes the head. */
  'kmb.larvig': all(ground, stander(26, C.green, 'flat', 1, { armR: [16, 6] }), stander(94, C.orange, 'flat', 1, { long: true, armL: [-16, 6] }),
    ellipse(26, 33, 2.2, 3, '#e86a7a', C.ink, 0.8), ellipse(94, 33, 2.2, 3, '#e86a7a', C.ink, 0.8),
    g('translate(60 46)', rect(-8, -6, 16, 12, C.yellow, 2, C.ink, 1.2), circle(-4, 8, 3, C.dark, null), circle(4, 8, 3, C.dark, null)),
    greyed(stander(60, C.grey, 'flat', 0.5)), line('M52 76 l-4 -2 M68 76 l4 -2', C.grey, 1.4)),
  /** Nose in the air and arms crossed, looking down on a smaller person. */
  'kmb.dryg': all(ground, stander(40, C.dark, 'flat', 1, { armL: [-2, 22], armR: [2, 22] }),
    limb('M28 52 L50 60', C.dark, 5), limb('M52 52 L30 60', C.dark, 5),
    rect(31, 22, 18, 4, C.skin, 0, null), line('M32 24 L37 23 M43 23 L48 24', C.ink, 1.6), path('M36 32 Q40 30.5 44 32', 'none', C.ink, 1.2),
    line('M50 18 L56 14', C.ink, 1.2),
    greyed(stander(90, C.grey, 'sad', 0.72)), line('M58 26 L78 46', C.grey, 1.4, '2 2')),
  /** A silly propeller hat and fake glasses with a big nose. */
  'kmb.fånig': all(ground, stander(60, C.sky, 'smile', 1),
    path('M51 22 C51 12 69 12 69 22 Z', C.red, C.ink, 1.4), rect(52, 16, 16, 3, C.yellow, 1, null), line('M60 12 L60 6', C.ink, 1.4),
    waSpin('kmb-fanig', 0.8, ellipse(60, 6, 10, 2.4, C.green, C.ink, 1)),
    circle(56, 26, 3, 'none', C.ink, 1.2), circle(64, 26, 3, 'none', C.ink, 1.2), ellipse(60, 30, 3, 4, '#f0b090', C.ink, 1),
    greyed(stander(20, C.grey, 'flat', 0.8)), T(24, 22, '?', 12, C.navy)),
  // ── Dödstrött och pyttelite ──
  /** The lecturer drones on with a flat, endless line; the student stares with empty eyes – so bored that a cobweb has grown between the head and the desk. The clock hardly moves. */
  'kmb.urtråkig': all(ground, rect(6, 10, 46, 30, '#3c5a4a', 2, C.ink, 1.6), ...[0, 1, 2].map((i) => line(`M11 ${17 + i * 7} L${46 - i * 6} ${17 + i * 7}`, C.white, 1.2)),
    stander(22, C.grey, 'flat', 0.74, { armR: [10, -10] }), bubble(44, 52, 30, line('M31 52 L35 50 L39 52 L43 50 L47 52 L51 50 L55 52', C.grey, 1.4), true),
    circle(100, 18, 10, C.white, C.ink, 1.6), line('M100 18 L100 11 M100 18 L105 20', C.ink, 1.6),
    sitter(70, 92, C.sky, 'flat', 1, { lean: 8 }), rect(78, 86, 38, 6, C.tan, 2, C.ink, 1.8), line('M110 92 L110 112', C.brown, 3), limb('M76 66 L84 84', C.sky, 4.4), circle(84, 84, 3, C.skin, C.ink, 1.1),
    g('translate(86 64)', ...[[-14, -14], [-2, -20], [12, -12], [16, 6], [14, 20]].map(([x, y]) => line(`M0 0 L${x} ${y}`, '#8a8f96', 0.9)), path('M-7 -7 Q0 -8 -1 -10 Q6 -8 6 -6 Q9 -2 8 3 Q8 8 7 10 M-11 -11 Q-2 -14 -2 -16 Q8 -13 9 -9 Q13 -3 12 5 Q12 12 11 15', 'none', '#8a8f96', 0.9)),
    line('M98 70 L98 78', '#8a8f96', 0.8), circle(98, 80, 2, C.ink, null), path('M95 79 l-2 -1 M95 81 l-2 1 M101 79 l2 -1 M101 81 l2 1', 'none', C.ink, 0.8)),
  /** A big slice of cake on a plate; a smiling face with stars; a grey plain bread roll beside. */
  'kmb.jättegod': all(tableTop(92), greyed(ellipse(22, 86, 10, 6, '#d9b27a', C.ink, 1.4)),
    ellipse(66, 88, 30, 7, C.white, C.ink, 1.6), path('M42 84 L90 84 L90 60 L42 70 Z', '#f6e7c8', C.ink, 1.6), path('M42 70 L90 60 L90 66 L42 76 Z', '#f2a7b8', null), path('M40 70 L92 58 L90 54 L42 64 Z', C.white, C.ink, 1.4),
    circle(80, 52, 5, C.red, C.ink, 1.2), line('M80 47 q2 -4 5 -4', '#4f9d69', 1.4), face(64, 30, 11, 'laugh'), heartAt(88, 22, 0.8), sparkle(40, 22, 6), sparkle(104, 40, 5)),
  /** A grand villa behind a gate with a sports car and stacks of gold; a grey small house far behind. */
  'kmb.stenrik': all(ground, greyed(rect(6, 84, 16, 18, C.white, 1, C.ink, 1.2), path('M4 85 L14 76 L24 85 Z', C.grey, C.ink, 1.2)),
    rect(36, 42, 66, 50, C.white, 2, C.ink, 1.8), path('M30 44 L69 20 L108 44 Z', C.red, C.ink, 1.8), ...[0, 1, 2].map((i) => all(rect(42 + i * 20, 52, 10, 12, '#8cc7e8', 1, C.ink, 1.1), rect(42 + i * 20, 72, 10, 12, '#8cc7e8', 1, C.ink, 1.1))),
    rect(64, 70, 10, 22, C.brown, 1, C.ink, 1.2), ...[0, 1, 2, 3].map((i) => coin(16 + (i % 2) * 6, 108 - Math.floor(i / 2) * 6 - i, 5)),
    g('translate(80 104)', path('M-20 4 L-18 -4 L-8 -8 L8 -8 L16 -2 L20 4 Z', C.yellow, C.ink, 1.4), circle(-12, 5, 3.4, C.dark, C.ink, 1), circle(12, 5, 3.4, C.dark, C.ink, 1)),
    sparkle(22, 16, 6), sparkle(110, 14, 5), sparklePair(16, 60)),
  /** A shocked shopper reads a price tag far longer than the receipt; the grey cheap tag beside. */
  'kmb.svindyr': all(ground, stander(30, C.green, 'sad', 0.92, { armR: [14, -8] }),
    g('translate(78 50) rotate(8)', path('M-26 -16 L16 -16 L30 0 L16 16 L-26 16 Z', C.white, C.ink, 1.8), circle(20, 0, 3, C.paper, C.ink, 1.2), T(-6, 6, '9999', 15, C.red)),
    greyed(g('translate(90 92) rotate(-6)', path('M-14 -8 L8 -8 L16 0 L8 8 L-14 8 Z', C.white, C.ink, 1.2), T(-4, 4, '9', 10, C.ink))),
    waShake('kmb-svindyr', T(54, 26, '!!', 14, HL))),
  /** A pupil with a sweaty brow in front of a huge pile of books and an exam full of red crosses. */
  'kmb.skitsvår': all(tableTop(86), sitter(26, 82, C.orange, 'sad', 1, { lean: 4 }), drop(18, 44, 0.9), drop(40, 42, 0.8),
    rect(50, 66, 36, 18, C.white, 2, C.ink, 1.4), ...[0, 1].map((i) => line(`M${56 + i * 16} ${71} l6 6 M${62 + i * 16} ${71} l-6 6`, C.red, 1.8)),
    ...[0, 1, 2, 3, 4, 5].map((i) => rect(88 + (i % 2) * 2, 76 - i * 9, 24, 9, [C.red, C.green, C.denim, C.yellow, C.purple, C.orange][i]!, 1, C.ink, 1.2)),
    waShake('kmb-skitsvar', T(56, 40, '?!', 16, HL))),
  /** A calendar with one date circled in red and a big exclamation mark; an alarm clock rings beside it. */
  'kmb.superviktig': all(rect(14, 22, 62, 72, C.white, 3, C.ink, 1.8), rect(14, 22, 62, 14, C.red, 3, C.ink, 1.8),
    ...[0, 1, 2, 3].map((r) => all(...[0, 1, 2, 3].map((c) => rect(20 + c * 14, 42 + r * 12, 8, 7, C.grey2, 1, null)))),
    waPulse('kmb-superviktig', circle(52, 57, 8, 'none', HL, 2.6)), T(98, 64, '!', 40, HL),
    waShake('kmb-superviktig2', g('translate(96 92)', circle(0, 0, 12, C.yellow, C.ink, 1.6), circle(-9, -10, 4, C.yellow, C.ink, 1.2), circle(9, -10, 4, C.yellow, C.ink, 1.2), line('M0 0 L0 -7 M0 0 L5 3', C.ink, 1.6))),
    line('M80 80 l-6 -4 M80 96 l-6 4', C.ink, 1.4)),
  // ── Episkt och klockrent ──
  /** Like a scene from a film: black widescreen bars with film holes, a huge sunset, and the friends standing on the ridge in a heroic pose. */
  'kmb.episk.2': all(rect(4, 22, 112, 70, '#f6b26b', 0, null), rect(4, 22, 112, 22, '#e98a6a', 0, null), rect(4, 44, 112, 14, '#f4a261', 0, null),
    waSpin('kmb-episk', 30, ...[0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330].map((a) => g(`rotate(${a} 60 78)`, path('M58 40 L62 40 L60 58 Z', '#fde3a0', null)))),
    circle(60, 78, 20, '#ffd27a', C.ink, 1.4), path('M4 92 L4 82 L30 74 L52 80 L70 72 L92 78 L116 70 L116 92 Z', '#3b3350', C.ink, 1.4),
    g('translate(0 -26) scale(1)', stander(42, '#2e2840', 'laugh', 0.52, { bottom: '#2e2840', armL: [-10, -14], armR: [6, 12] }), stander(60, '#2e2840', 'smile', 0.56, { long: true, bottom: '#2e2840', armL: [-6, 12], armR: [12, -16] }), stander(78, '#2e2840', 'smile', 0.5, { bottom: '#2e2840' })),
    path('M30 54 C24 52 20 56 14 54', 'none', '#2e2840', 2.2),
    rect(4, 6, 112, 16, C.black, 3, null), rect(4, 92, 112, 20, C.black, 3, null), ...Array.from({ length: 9 }, (_, i) => all(rect(9 + i * 12.5, 10, 6, 6, C.paper, 1, null), rect(9 + i * 12.5, 99, 6, 6, C.paper, 1, null)))),
  /** Brutally strong: she presses a barbell so heavy that the bar bends and the floor cracks; her friend stares with the jaw dropped. */
  'kmb.brutal.2': all(ground, path('M28 112 L34 104 L30 98 M58 112 L52 106 L58 100', 'none', C.ink, 1.2),
    stander(44, C.red, 'flat', 0.86, { long: true, bottom: C.dark, armL: [-14, -26], armR: [14, -26] }), rect(36, 15, 16, 3, C.yellow, 1, C.ink, 1),
    path('M4 32 Q44 20 86 32', 'none', C.ink, 4.4), path('M4 32 Q44 20 86 32', 'none', C.silver, 2.6),
    ...[[10, 31, 15], [78, 31, 15]].map(([x, y, r]) => all(circle(x!, y!, r!, C.dark, C.ink, 1.8), circle(x!, y!, r! * 0.55, '#555', C.ink, 1), circle(x!, y!, 2, C.silver, null))),
    waShake('kmb-brutal', path('M20 50 l-6 2 M24 58 l-6 4 M66 50 l6 2 M62 58 l6 4', 'none', HL, 1.8)), drop(56, 30, 0.7),
    stander(104, C.green, 'flat', 0.7, { armL: [-6, 18], armR: [6, 18] }), ellipse(104, 54, 2, 3, '#c84a4a', C.ink, 0.8), T(104, 30, '!!', 12, HL)),
  /** A statue of a famous figure on a pedestal with a star; small people take photos of it. */
  'kmb.legendarisk': all(ground, rect(36, 74, 48, 30, C.grey2, 2, C.ink, 1.8), rect(30, 102, 60, 10, C.grey2, 2, C.ink, 1.6), star(60, 89, 8),
    g('translate(15 -12) scale(0.75)', stander(60, '#b9a98a', 'smile', 0.9, { armR: [16, -20], bottom: '#b9a98a' })),
    g('translate(16 92)', face(0, 0, 6, 'smile'), rect(-4, 6, 8, 14, C.green, 2, C.ink, 1.2), rect(2, -6, 6, 9, C.dark, 1, C.ink, 1)),
    g('translate(104 92)', face(0, 0, 6, 'smile', C.hair, true), rect(-4, 6, 8, 14, C.sky, 2, C.ink, 1.2), rect(-8, -6, 6, 9, C.dark, 1, C.ink, 1)),
    sparkle(18, 30, 5), sparkle(102, 28, 5), sparkle(86, 54, 4)),
  /** A ball drops perfectly through the middle of the hoop along a dotted arc; a big tick. */
  'kmb.klockren': all(rect(66, 10, 44, 30, C.white, 2, C.ink, 1.8), rect(80, 20, 16, 12, 'none', 1, C.red, 1.6), line('M88 40 L88 112', C.grey, 3),
    ellipse(88, 46, 12, 3, 'none', C.red, 2.4), path('M77 46 L81 62 L95 62 L99 46 M81 54 L95 54 M84 46 L86 62 M92 46 L90 62', 'none', C.ink, 1),
    path('M14 96 C24 30 70 10 88 40', 'none', C.grey2, 2, ), circle(88, 54, 6, C.orange, C.ink, 1.4), line('M82 54 L94 54 M88 48 L88 60', C.ink, 0.9),
    tick(28, 40, 2.2), ground),
  /** Far, far better than the rest: she has already crossed the finish line at an easy stroll, waving and smiling, while the grey runners struggle far behind; a long arrow shows the gap. */
  'kmb.suverän': all(ground, line('M66 50 L66 112', C.grey, 2), rect(62, 44, 8, 8, C.black, 0, null), rect(62, 44, 4, 4, C.white, 0, null), rect(66, 48, 4, 4, C.white, 0, null),
    walker(90, C.green, 1, 'laugh', false), limb('M90 54 L100 38', C.green, 4.4), circle(100, 37, 3, C.skin, C.ink, 1.1), path('M104 30 l3 -3 M106 36 l4 0', 'none', C.grey, 1.2),
    greyed(g('translate(0 40) scale(0.65)', walker(16, C.grey, 1, 'sad', true), walker(40, C.grey, 1, 'sad', true))), drop(6, 70, 0.5), drop(36, 70, 0.5),
    arrow(32, 100, 84, 100, HL, 2.4), arrow(84, 100, 32, 100, HL, 2.4), star(90, 14, 7), sparkle(110, 50, 4)),
  /** A tiny person looks up at a huge snowy mountain and a waterfall. */
  'kmb.mäktig.2': all(rect(4, 4, 112, 108, '#dceffa', 16, null), path('M4 112 L38 20 L60 50 L80 8 L116 112 Z', '#7d86a0', C.ink, 1.8),
    path('M30 42 L38 20 L46 32 L40 30 Z', C.white, C.ink, 1), path('M70 32 L80 8 L90 30 L82 26 Z', C.white, C.ink, 1),
    waBob('kmb-maktig', 1.5, path('M66 56 L72 56 L74 112 L64 112 Z', '#8cc7e8', C.ink, 1.2), line('M68 62 L68 104 M71 66 L71 108', C.white, 1.2)),
    rect(4, 104, 112, 8, '#6fae5a', 0, null), g('translate(26 73) scale(0.28)', stander(0, C.red, 'smile', 1, { armL: [-6, 20], armR: [6, 20] })), sparkle(104, 18, 5)),
  /** Someone proudly stands next to a very tall tower of blocks; a grey friend claps, surprised. */
  'kmb.imponerande': all(ground, ...[0, 1, 2, 3, 4, 5, 6, 7].map((i) => rect(52 + (i % 2) * 3, 100 - i * 11, 22, 11, [C.red, C.yellow, C.green, C.denim, C.orange, C.purple, C.sky, C.red][i]!, 1, C.ink, 1.2)),
    star(64, 6, 6), stander(26, C.orange, 'laugh', 0.9, { armR: [16, -14] }), stander(96, C.green, 'smile', 0.85, { armL: [-8, 4], armR: [-4, 4] }),
    waShake('kmb-imponerande', T(98, 34, '!', 16, HL)), sparkle(40, 20, 4)),
  /** A champion on the top step lifts a trophy over the head; grey runners-up stand beside. */
  'kmb.oslagbar': all(ground, greyed(g('translate(0 -16)', stander(25, C.grey, 'sad', 0.55, { grey: true })), g('translate(0 -20)', stander(95, C.grey, 'sad', 0.55, { grey: true }))),
    rect(42, 84, 36, 28, C.white, 2, C.ink, 1.6), T(60, 104, '1', 16), rect(8, 96, 34, 16, C.white, 2, C.ink, 1.4), rect(78, 92, 34, 20, C.white, 2, C.ink, 1.4),
    g('translate(0 -28) scale(1)', stander(60, C.red, 'laugh', 0.6, { armL: [-8, -20], armR: [8, -20] })),
    g('translate(60 5)', path('M-8 0 L8 0 L5 11 L-5 11 Z', C.gold, C.ink, 1.3), rect(-4, 11, 8, 5, C.gold, 1, C.ink, 1)), sparkle(38, 18, 5), sparkle(84, 18, 5)),
  /** One sparkling gem among plain grey stones: nothing else is like it. */
  'kmb.makalös': all(ground, ...[[16, 100, 10], [36, 104, 8], [86, 102, 9], [104, 104, 7], [26, 88, 7], [96, 88, 6]].map(([x, y, r]) => greyed(ellipse(x!, y!, r!, r! * 0.7, C.grey2, C.ink, 1.2))),
    ellipse(60, 108, 24, 4, '#e6e1d4', null),
    waPulse('kmb-makalos', sparkle(38, 46, 7), sparkle(84, 40, 6), sparkle(72, 18, 5)),
    path('M42 62 L52 50 L68 50 L78 62 L60 100 Z', '#8cc7e8', C.ink, 1.8), path('M42 62 L78 62 M52 50 L56 62 L60 100 L64 62 L68 50', 'none', C.ink, 1), path('M54 54 L58 60', C.white, null)),
  // ── Fula ord att känna igen ──
  /** Gud (vad stor du har blivit)!: the boy shoots up to his new height beside the old pencil marks; his aunt gasps with both hands on the cheeks, eyes wide – a soft burst of surprise, no anger. */
  'kmb.gud.2': all(ground, rect(90, 14, 26, 98, '#e8dcc4', 1, C.ink, 1.6), ...[0, 1, 2].map((i) => line(`M90 ${88 - i * 14} L100 ${88 - i * 14}`, C.red, 1.6)), line('M90 26 L100 26', HL, 2),
    moving('kmb-gud-grow', '0%,15%{transform:translate(84px,112px) scale(1,0.6) translate(-84px,-112px)}60%,100%{transform:translate(84px,112px) scale(1,1) translate(-84px,-112px)}', { dur: 3 }, stander(84, C.green, 'smile', 1.08)),
    arrow(108, 86, 108, 30, C.green, 2),
    ...[0, 45, 90, 135, 180, 225, 270, 315].map((a) => g(`rotate(${a} 32 36)`, line('M32 12 L32 6', '#f08aa0', 2))),
    fig(32, C.purple, 'shock', 0.82, { hairStyle: 'long' }), limb('M23 56 L24 46 M41 56 L40 46', C.purple, 3.6), circle(25, 44, 2.8, C.skin, C.ink, 1.1), circle(39, 44, 2.8, C.skin, C.ink, 1.1),
    sparkle(58, 18, 4), sparkle(10, 22, 3)),
  // ── Fan, jävlar och helvete ──
  /** Hitting his thumb with a hammer while building a shelf: the speech bubble fills with #@! signs; a grey child covers the ears. */
  'kmb.svära': all(ground, rect(78, 40, 34, 72, '#d9b27a', 2, C.ink, 1.6), line('M78 64 L112 64 M78 88 L112 88', C.ink, 1.4),
    fig(52, C.red, 'angry', 1), circle(72, 62, 3.4, C.skin, C.ink, 1.2), limb('M60 60 L72 62', C.red, 4.4),
    moving('kmb-svara', '0%,40%,100%{transform:rotate(0)}20%{transform:rotate(-40deg)}', { dur: 1.4, spin: true },
      line('M46 52 L70 60', C.brown, 3), rect(66, 54, 10, 8, C.grey, 1, C.ink, 1.2)),
    line('M76 54 l4 -4 M78 60 l5 0', HL, 1.6),
    waShake('kmb-svara-b', bubble(88, 16, 40, T(88, 21, '#@!%', 12, HL))),
    greyed(g('translate(-6 0)', fig(18, C.sky, 'shock', 0.6)), circle(6, 60, 3, C.skin, C.ink, 1), circle(18, 60, 3, C.skin, C.ink, 1))),
  /** Smoke rises from an old car that will not start; the driver beside it gets a small #@! bubble. */
  'kmb.jäkla': all(ground, g('translate(70 92)', path('M-40 14 L-40 0 L-26 -2 L-16 -16 L16 -16 L26 -2 L40 0 L40 14 Z', C.sky, C.ink, 1.8), rect(-12, -13, 22, 10, '#dceffa', 1, C.ink, 1.1),
      circle(-24, 15, 7, C.dark, C.ink, 1.4), circle(24, 15, 7, C.dark, C.ink, 1.4)),
    waBob('kmb-jakla', 4, circle(104, 74, 6, C.grey2, null), circle(110, 62, 7, C.grey2, null), circle(104, 50, 5, C.grey2, null)),
    stander(22, C.orange, 'sad', 0.82, { armR: [10, -16], armL: [-6, 10] }),
    bubble(50, 16, 30, T(50, 21, '#@!', 12, HL))),
  /** Patting the pockets in front of a locked door, keys left inside; a #@! bubble. */
  'kmb.fan.2': all(ground, rect(70, 20, 40, 92, C.brown, 2, C.ink, 1.8), circle(78, 68, 3, C.gold, C.ink, 1.2), rect(76, 72, 4, 6, C.ink, 1, null),
    path('M96 34 C96 28 104 28 104 34', 'none', C.ink, 1.2), rect(94, 34, 12, 12, '#dceffa', 2, C.ink, 1.1), circle(100, 40, 2.4, C.gold, C.ink, 0.9), line('M101 41 L106 45', C.gold, 1.4),
    fig(46, C.green, 'angry', 0.95), waShake('kmb-fan', circle(37, 80, 3, C.skin, C.ink, 1.1), circle(55, 80, 3, C.skin, C.ink, 1.1)),
    bubble(22, 16, 32, T(22, 21, '#@!', 13, HL), false)),
  /** jävla: the strongest swear word as an ADJECTIVE before a noun – "the damned phone!". Close-up: a hand holds up the smashed phone that will not work,
   *  and the curse hangs ON the thing itself, a red tag with #@!! tied to it, flames behind it (the strongest word). The furious owner is only a small face in the
   *  corner. The neighbours (fan, jäkla, svära) put the #@! in a speech bubble as an exclamation; here it is attached to the object. */
  'kmb.jävla': all(
    limb('M30 120 L50 94', C.red, 14), ellipse(50, 90, 9, 7, C.skin, C.ink, 1.6),
    g('translate(64 62) rotate(-10)', rect(-21, -36, 42, 72, C.dark, 7, C.ink, 1.8), rect(-17, -29, 34, 56, '#bfe3f5', 2, null),
      path('M4 -6 L-10 -22 L-16 -16 M4 -6 L14 -24 L17 -14 M4 -6 L-15 10 L-8 20 M4 -6 L16 6 M4 -6 L1 25 M-10 -22 L-17 -24 M16 6 L17 18', 'none', C.ink, 1.2),
      circle(4, -6, 3, 'none', C.ink, 1), circle(0, 31, 2.4, C.grey, null), path('M-6 -10 L6 2 M6 -10 L-6 2', 'none', '#e8302c', 2.4)),
    ellipse(44, 74, 5, 4, C.skin, C.ink, 1.3), ellipse(86, 74, 5, 3.4, C.skin, C.ink, 1.2), ellipse(86, 82, 5, 3.4, C.skin, C.ink, 1.2), ellipse(85, 90, 5, 3.4, C.skin, C.ink, 1.2),
    line('M78 24 L85 32', C.ink, 1.4),
    waShake('kmb-javla', g('translate(-6 15)', path('M92 18 C88 8 96 4 94 -2 C100 4 104 2 104 -4 C110 4 116 6 114 18 Z', '#f2a03a', null), path('M96 16 C94 10 100 8 99 4 C104 8 108 8 108 4 C112 10 112 14 110 16 Z', C.yellow, null)),
      g('translate(97 35) rotate(12)', rect(-15, -9, 30, 18, '#e8302c', 3, C.ink, 1.6), circle(-11, 0, 1.6, C.white, C.ink, 0.8), T(2.5, 4, '#@!!', 9, C.white))),
    g('translate(20 24)', circle(0, 0, 14, '#f4a3a0', C.ink, 1.6), path('M-14 -2 C-14 -18 14 -18 14 -2 C8 -9 -8 -9 -14 -2 Z', C.hair, C.ink, 1.2),
      path('M-8 -3 L-2 0 M8 -3 L2 0', 'none', C.ink, 1.6), circle(-5, 3, 1.4, C.ink, null), circle(5, 3, 1.4, C.ink, null), rect(-5, 7, 10, 4, C.white, 1, C.ink, 1.1), line('M-1.6 7 L-1.6 11 M1.6 7 L1.6 11', C.ink, 0.6)),
    path('M4 14 q-4 -4 -1 -8 M36 14 q4 -4 1 -8', 'none', C.grey2, 2), line('M34 32 L44 40', HL, 1.6)),
};
void arrow; void ellipse; void moving; void waBob; void waGrow; void waIn; void waPulse; void waShake; void waSway; void greyed; void phone;
