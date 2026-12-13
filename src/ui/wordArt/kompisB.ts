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
};
void arrow; void ellipse; void moving; void waBob; void waGrow; void waIn; void waPulse; void waShake; void waSway; void greyed; void phone;
