/**
 * Kompissvenska T04/T05 – Förstärka och svära, Slang och chatt (etapp 7): people words, slang verbs
 * (moving scenes: the moving part is drawn in its final state = poster frame) and intensified
 * adjectives as small symbol scenes where the property dominates and a grey reference gives the
 * contrast. Swear words only as comic-strip signs (#@!) in a speech bubble. No letters that give the word away.
 */
import { C, all, arrow, circle, ellipse, g, line, moving, path, rect, waBob, waGrow, waIn, waPulse, waShake, waSway, type Svg } from './kit';
import { P, greyed, type Mood } from './blindFix';
import { T, bubble, phone } from './people';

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
/** A banknote (x, y = top left). */
const note = (x: number, y: number, rot = 0, col = '#9fd3a8') => g(`translate(${x} ${y}) rotate(${rot})`, rect(0, 0, 34, 18, col, 2, C.ink, 1.4), circle(17, 9, 5, 'none', '#4f9d69', 1.4), rect(3, 3, 28, 12, 'none', 1, '#4f9d69', 0.8));
const coin = (x: number, y: number, r = 5) => all(circle(x, y, r, C.gold, C.ink, 1.2), circle(x, y, r * 0.55, 'none', '#b88a20', 1));
const tableTop = (y = 84) => all(rect(8, y, 104, 6, C.tan, 2, C.ink, 1.8), line(`M16 ${y + 6} L16 112 M104 ${y + 6} L104 112`, C.brown, 3));
/** A plate of food: meatballs, potatoes and greens. */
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
  'kmb.kompis': all(ground, fig(36, C.green, 'laugh'), fig(84, C.orange, 'laugh', 0.96, { hairStyle: 'long' }),
    rect(49.4, 40, 8, 44, C.paper, 0, null), rect(63, 42, 8.2, 44, C.paper, 0, null),
    line('M47 42 L57 20', C.ink, 6.4), line('M47 42 L57 20', C.green, 4.4), line('M73 43 L63 20', C.ink, 6.4), line('M73 43 L63 20', C.orange, 4.4),
    circle(57.5, 18, 3.6, C.skin, C.ink, 1.4), circle(62.5, 18, 3.6, C.skin, C.ink, 1.4), line('M54 9 l-3 -4 M60 7 l0 -5 M66 9 l3 -4', HL, 2)),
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
};
void arrow; void ellipse; void moving; void waBob; void waGrow; void waIn; void waPulse; void waShake; void waSway; void greyed; void phone;
