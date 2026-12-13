/**
 * Kompissvenska, group A (etapp 7: T01 Hälsa och hänga, T02 Småord i samtalet, T03 Reagera). Only the words
 * that are adjectives, nouns or verbs get a picture; the small words of the talk are text cards. Most pictures
 * are symbols: a small scene among friends where the feeling or the property dominates, faces carry the
 * attitude and a grey reference gives the contrast. Verbs move (drawn in the final state = poster frame).
 * No words in the pictures.
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, sparkle, star, waBob, waGrow, waIn, waPulse, waShake, waSway, type Svg } from './kit';
import { type Build } from './figures';
import { HL, T, arm, balloon, cloud, crossedArms, cup, dog, drops, heart, mini, note, sun } from './people';
import { P as F, type Mood, coin, drop, greyed } from './blindFix';
import { checkIcon } from './labelIcons';

// ── Geometry and figures ─────────────────────────────────────────────
const ground = line('M4 112 L116 112', C.grey2, 2);
const grass = all(rect(4, 104, 112, 9, '#bfe3a8', 0, null), ground);
/** Head and shoulder positions of a standing figure (figures.ts) at x with height factor h. */
const geo = (x: number, h = 1) => { const s = 0.84 * h, ty = 112 - 49 * s; return { s, hy: ty - 56 * s, hr: 10 * s, sy: ty - 38 * s, sl: x - 13 * s, sr: x + 13 * s }; };
const x0 = (q: ReturnType<typeof geo>, side: 1 | -1, x: number) => x + side * (q.hr + 2);
const hnd = (x: number, y: number) => circle(x, y, 3, C.skin, C.ink, 1.2);
/** An arm that starts at the shoulder (side −1 = picture-left, 1 = picture-right) and ends in a hand at (tx, ty). */
const reach = (x: number, h: number, side: -1 | 1, tx: number, ty: number) => { const q = geo(x, h); return all(arm(side < 0 ? q.sl : q.sr, q.sy, tx, ty), hnd(tx, ty)); };
const fig = (x: number, top: string, mood: Mood = 'smile', more: Partial<Build> = {}) => F({ x, top, mood, ...more });
/** Speech bubble centred on (cx, cy) whose tail points to (tx, ty). */
const say = (cx: number, cy: number, w: number, h: number, tx: number, ty: number, inner: Svg = '', fill: string = C.white) => {
  const L = cx - w / 2, R = cx + w / 2, Tp = cy - h / 2, B = cy + h / 2;
  let a: number[], b: number[], a2: number[], b2: number[];
  if (tx < L || tx > R) { const e = tx < L ? L : R, inw = tx < L ? 1.6 : -1.6, by = Math.max(Tp + 6, Math.min(B - 6, ty)); a = [e, by - 4.5]; b = [e, by + 4.5]; a2 = [e + inw, by - 3.6]; b2 = [e + inw, by + 3.6]; }
  else { const e = ty > cy ? B : Tp, inw = ty > cy ? -1.6 : 1.6, bx = Math.max(L + 7, Math.min(R - 7, tx)); a = [bx - 5, e]; b = [bx + 5, e]; a2 = [bx - 4, e + inw]; b2 = [bx + 4, e + inw]; }
  return all(path(`M${a[0]} ${a[1]} L${tx} ${ty} L${b[0]} ${b[1]} Z`, fill, C.ink, 1.5), rect(L, Tp, w, h, fill, 6, C.ink, 1.5), path(`M${a2[0]} ${a2[1]} L${tx} ${ty} L${b2[0]} ${b2[1]} Z`, fill, null), inner);
};
/** Bubble beside the head of the figure at x (side 1 = right of the head); f draws the content at the bubble centre. */
const sb = (x: number, h: number, side: 1 | -1, w: number, hh: number, f: (cx: number, cy: number) => Svg, dx = 0, dy = 0) => { const k = geo(x, h), cx = x + side * (k.hr + 6 + w / 2) + dx, cy = k.hy - 8 + dy; return say(cx, cy, w, hh, x + side * (k.hr + 1), k.hy, f(cx, cy)); };
/** Laugh marks beside a head. */
const laughM = (x: number, h = 1) => { const q = geo(x, h); return path(`M${x - q.hr - 3} ${q.hy - 9} l-4 -3 M${x - q.hr - 4} ${q.hy - 3} l-5 0 M${x + q.hr + 3} ${q.hy - 9} l4 -3 M${x + q.hr + 4} ${q.hy - 3} l5 0`, 'none', HL, 1.5); };
/** A figure sitting (front view): upper body of the standing figure, cut at the hips, with knees and shins to the floor at y = floor. */
const sit = (x: number, top: string, mood: Mood = 'smile', h = 1, more: Partial<Build> = {}, floor = 110, bottom: string = C.navy) => {
  const s = 0.84 * h, ty = 112 - 49 * s, hip = ty + 2 * s, knee = hip + 9 * s;
  return all(`<svg x="0" y="0" width="120" height="${hip.toFixed(1)}" overflow="hidden">${fig(x, top, mood, { h, bottom, ...more })}</svg>`,
    path(`M${x - 12 * s} ${hip - 3} L${x + 12 * s} ${hip - 3} L${x + 13 * s} ${knee} L${x - 13 * s} ${knee} Z`, bottom, C.ink, 1.8),
    rect(x - 12 * s, knee - 1, 8 * s, floor - knee - 3, bottom, 1, C.ink, 1.6), rect(x + 4 * s, knee - 1, 8 * s, floor - knee - 3, bottom, 1, C.ink, 1.6),
    rect(x - 14 * s, floor - 5, 11 * s, 5, C.black, 2, C.ink, 1.2), rect(x + 3 * s, floor - 5, 11 * s, 5, C.black, 2, C.ink, 1.2));
};
const face = (x: number, y: number, r: number, m: 'smile' | 'sad' | 'flat' | 'grin' = 'smile', col: string = C.yellow) => all(circle(x, y, r, col, C.ink, 1.1), circle(x - r * 0.36, y - r * 0.22, r * 0.13, C.ink, null), circle(x + r * 0.36, y - r * 0.22, r * 0.13, C.ink, null),
  m === 'flat' ? line(`M${x - r * 0.4} ${y + r * 0.38} L${x + r * 0.4} ${y + r * 0.38}`, C.ink, 1.1)
    : m === 'sad' ? path(`M${x - r * 0.42} ${y + r * 0.55} Q${x} ${y + r * 0.15} ${x + r * 0.42} ${y + r * 0.55}`, 'none', C.ink, 1.1)
      : path(`M${x - r * 0.46} ${y + r * 0.2} Q${x} ${y + r * (m === 'grin' ? 0.85 : 0.68)} ${x + r * 0.46} ${y + r * 0.2}${m === 'grin' ? ' Z' : ''}`, m === 'grin' ? '#c84a4a' : 'none', C.ink, 1.1));
const check = (x: number, y: number, s = 1, col: string = C.green) => checkIcon(x, y, s, col);
const flower = (x: number, y: number, col: string = C.pink) => all(line(`M${x} ${y} L${x} ${y + 9}`, C.green, 1.4), ...[0, 72, 144, 216, 288].map((a) => circle(x + Math.cos((a * Math.PI) / 180) * 2.6, y + Math.sin((a * Math.PI) / 180) * 2.6, 2, col, C.ink, 0.6)), circle(x, y, 1.5, C.yellow, null));
/** A firework burst at (x, y). */
const burst = (x: number, y: number, r: number, col: string) => all(...Array.from({ length: 10 }, (_, i) => { const a = (i / 10) * Math.PI * 2; return line(`M${(x + Math.cos(a) * r * 0.35).toFixed(1)} ${(y + Math.sin(a) * r * 0.35).toFixed(1)} L${(x + Math.cos(a) * r).toFixed(1)} ${(y + Math.sin(a) * r).toFixed(1)}`, col, 2); }), circle(x, y, 2, col, null));
const paper = (x: number, y: number, rot = 0) => g(`translate(${x} ${y}) rotate(${rot})`, rect(-12, -15, 24, 30, C.white, 2, C.ink, 1.4), line('M-7 -6 L7 -6 M-7 -1 L7 -1 M-7 4 L3 4', C.grey2, 1.4));

export const KOMPISA: Record<string, Svg> = {
  // ── k2 Vad kul och vad skönt ─────────────────────────────────────
  // kul: two friends laugh together over a game of cards; a grey friend at the side only watches.
  'kma.kul': all(ground, greyed(fig(104, C.grey, 'smile', { face: 'neutral', h: 0.8 } as Partial<Build>)), fig(28, C.orange, 'laugh', { hairStyle: 'long', h: 0.92 }), fig(70, C.green, 'laugh', { h: 0.92 }),
    reach(28, 0.92, 1, 44, 66), reach(70, 0.92, -1, 54, 64), g('translate(44 63) rotate(-15)', rect(-4, -6, 8, 11, C.white, 1.5, C.ink, 1), heart(0, 0, 0.25)), g('translate(54 61) rotate(12)', rect(-4, -6, 8, 11, C.white, 1.5, C.ink, 1), star(0, 0, 2.5, C.red)),
    laughM(28, 0.92), laughM(70, 0.92), sparkle(49, 22, 4), sparkle(12, 30, 3)),
  // skön: someone sinks into a soft armchair with a warm cup, eyes closed in comfort; a sigh of relief.
  'kma.skön': all(ground, rect(20, 50, 76, 36, '#6f9bd1', 10, C.ink, 1.8), rect(18, 78, 80, 14, '#7aa7dc', 5, C.ink, 1.6), rect(20, 92, 76, 12, '#5a86bd', 3, C.ink, 1.6), line('M24 104 L24 111 M92 104 L92 111', C.brown, 3),
    sit(58, C.green, 'calm', 0.8, {}, 111), rect(10, 66, 14, 38, '#5a86bd', 6, C.ink, 1.6), rect(92, 66, 14, 38, '#5a86bd', 6, C.ink, 1.6),
    reach(58, 0.8, 1, 84, 70), cup(90, 66, C.rose), path('M40 36 q-6 -2 -9 -7 M38 30 q-5 -2 -7 -6', 'none', C.sky, 1.8)),
  // härlig: a sunny summer day in the grass, arms wide open and a big laugh; flowers and sun.
  'kma.härlig': all(rect(4, 6, 112, 100, '#dff0fb', 6, null), sun(96, 22, 9), grass, flower(14, 98), flower(26, 100, C.yellow), flower(104, 99), flower(92, 101, C.purple),
    fig(56, C.yellow, 'laugh', { hairStyle: 'long' }), reach(56, 1, -1, 26, 36), reach(56, 1, 1, 86, 36), sparkle(18, 26, 4), sparkle(74, 14, 3)),
  // underbar: someone stands in wonder before a sunset over the sea, with hearts in the eyes and sparkles all around.
  'kma.underbar': all(rect(4, 6, 112, 70, '#fbd9b8', 6, null), circle(86, 70, 18, '#f5a64a', null), rect(4, 70, 112, 36, '#5aa7e8', 0, null), line('M70 80 L100 80 M76 86 L96 86', C.white, 1.6), ground,
    fig(36, C.purple, 'love', { hairStyle: 'long' }), reach(36, 1, -1, 20, 72), reach(36, 1, 1, 52, 72), heart(58, 22, 0.5), sparkle(22, 18, 5), sparkle(70, 40, 4), sparkle(104, 30, 4)),
  // toppen: a friend holds up a sheet with a gold star and a big tick; the grey sheet beside it is just ordinary.
  'kma.toppen': all(ground, fig(40, C.sky, 'laugh'), reach(40, 1, 1, 66, 46), paper(78, 40, 6), star(78, 34, 7, C.gold), check(78, 48, 0.8), sparkle(98, 20, 5), sparkle(62, 20, 3),
    greyed(g('translate(100 90)', rect(-9, -12, 18, 24, C.white, 2, C.ink, 1.2), line('M-5 -5 L5 -5 M-5 0 L5 0 M-5 5 L2 5', C.grey, 1.2)))),
  // kanon (vard. jättebra): fireworks burst over a friend who jumps for joy.
  'kma.kanon-adj': all(rect(4, 6, 112, 100, '#2f3b63', 6, null), ground,
    waGrow('kma-kanon1', burst(30, 26, 15, C.yellow)), waGrow('kma-kanon2', burst(88, 20, 13, C.pink)), waGrow('kma-kanon3', burst(62, 40, 9, '#8fe0b0')),
    g('translate(0 -6)', fig(60, C.orange, 'laugh'), reach(60, 1, -1, 40, 46), reach(60, 1, 1, 80, 46)), line('M50 110 l-4 -3 M70 110 l4 -3', C.white, 1.4)),

  // ── k3 Hänga med och hitta på ────────────────────────────────────
  // hänga (umgås): three friends lounge on a sofa with snacks and chat in turns, no plan at all.
  'kma.hänga.3': all(ground, rect(10, 54, 100, 34, '#c98a5a', 10, C.ink, 1.8), rect(8, 80, 104, 12, '#d9a06e', 5, C.ink, 1.6), rect(10, 92, 100, 12, '#b5784a', 3, C.ink, 1.6),
    sit(30, C.orange, 'laugh', 0.72, { hairStyle: 'long' }, 111), sit(60, C.green, 'smile', 0.72, {}, 111), sit(90, C.purple, 'laugh', 0.72, {}, 111),
    reach(60, 0.72, 1, 70, 78), rect(66, 72, 8, 12, C.dark, 2, C.ink, 1),
    waPulse('kma-hang1', say(18, 18, 18, 14, 26, 32, face(18, 18, 4, 'grin'))), moving('kma-hang2', '0%,45%{opacity:.15}60%,100%{opacity:1}', { dur: 3.2 }, say(102, 18, 18, 14, 94, 32, face(102, 18, 4, 'grin')))),
  // gå ut (på kvällen): two friends walk off in the evening towards a restaurant with warm, lit windows.
  'kma.gå-ut.3': all(rect(4, 6, 112, 106, '#34406b', 6, null), circle(20, 22, 7, '#f6e7a8', null), circle(23, 20, 6, '#34406b', null), star(44, 16, 2, C.yellow), star(60, 26, 1.6, C.yellow),
    rect(68, 30, 46, 82, '#8a6b56', 2, C.ink, 1.6), path('M64 32 L91 16 L118 32 Z', C.red, C.ink, 1.4), rect(74, 44, 14, 14, '#ffd27a', 2, C.ink, 1.2), rect(94, 44, 14, 14, '#ffd27a', 2, C.ink, 1.2),
    rect(84, 76, 14, 36, '#5a3a2a', 2, C.ink, 1.4), circle(91, 68, 5, C.white, C.ink, 1), line('M89 65 L89 71 M93 65 L93 71', C.ink, 0.8), line('M4 112 L116 112', C.grey, 2),
    waIn('kma-gaut', -22, 0, fig(36, C.orange, 'laugh', { hairStyle: 'long', h: 0.82 }), fig(58, C.green, 'laugh', { h: 0.86 }))),
  // pigg på: one friend suggests the cinema; the other lights up and wants to go at once. The grey one is not keen.
  'kma.pigg.2': all(ground, fig(26, C.green, 'smile', { h: 0.9 }), sb(26, 0.9, 1, 26, 20, (x, y) => all(rect(x - 8, y - 5, 16, 11, C.dark, 2, C.ink, 1), path(`M${x - 2} ${y - 3} L${x + 4} ${y} L${x - 2} ${y + 3} Z`, C.white, null))),
    fig(78, C.yellow, 'laugh', { hairStyle: 'long' }), reach(78, 1, -1, 60, 18), reach(78, 1, 1, 96, 18), sparkle(56, 34, 4), sparkle(104, 10, 4), sparkle(100, 30, 3),
    greyed(fig(108, C.grey, 'sleepy', { h: 0.7 }))),

  // ── k5 Vad jobbigt och vad synd ──────────────────────────────────
  // jobbig: someone drags a heavy box up the stairs, sweating and frowning.
  'kma.jobbig': all(ground, path('M4 112 L4 100 L28 100 L28 88 L52 88 L52 76 L76 76 L76 64 L116 64 L116 112 Z', C.grey2, C.ink, 1.6),
    g('translate(0 -24)', fig(40, C.red, 'frown', { h: 0.76 }), rect(48, 60, 26, 22, C.tan, 2, C.ink, 1.6), line('M48 66 L74 66', '#a0673d', 1.2), reach(40, 0.76, 1, 50, 72)),
    drop(28, 22, 0.8), drop(52, 20, 0.7), path('M80 40 q4 -4 8 0 M82 34 q3 -3 6 0', 'none', C.grey, 1.4)),
  // tråkig: a slow lesson – grey lines on the board, a clock that hardly moves, a student who yawns and props up the head.
  'kma.tråkig': all(ground, rect(10, 10, 62, 40, '#2f5d4e', 3, C.ink, 1.8), line('M18 22 L62 22 M18 30 L58 30 M18 38 L50 38', '#9fb8ae', 1.8), circle(96, 24, 11, C.white, C.ink, 1.6), line('M96 24 L96 16 M96 24 L101 27', C.ink, 1.6),
    sit(60, C.sky, 'sleepy', 0.82, {}, 111), rect(22, 84, 76, 6, C.tan, 2, C.ink, 1.6), line('M28 90 L28 112 M92 90 L92 112', C.brown, 3), reach(60, 0.82, 1, 66, 66),
    T(80, 56, 'z', 9, C.navy), T(87, 49, 'z', 11, C.navy)),
  // trist: a grey, rainy day behind the window; the person inside just stares out without any joy.
  'kma.trist': all(rect(14, 10, 92, 62, '#aab4bf', 3, C.ink, 1.8), cloud(40, 26, 1.1, C.grey), cloud(78, 22, 1.2, '#8a939d'), drops(38, 40), drops(66, 48), drops(88, 38), drops(52, 58), line('M60 10 L60 72 M14 41 L106 41', C.ink, 1.4),
    ground, rect(10, 70, 100, 6, '#b8bec5', 2, C.ink, 1.4), greyed(fig(60, C.sky, 'frown', { h: 0.8 }))),
  // sorglig: two friends watch a sad film (a broken heart in the rain on the screen) and one of them cries.
  'kma.sorglig': all(ground, rect(28, 8, 64, 42, C.dark, 3, C.ink, 1.8), rect(32, 12, 56, 34, '#8fa3b8', 2, null), g('translate(60 30) scale(1.1)', path('M-1 8 C-12 0 -10 -10 -4 -10 C-1 -10 -1 -8 -1 -6 L-3 -2 L0 2 Z', C.red, C.ink, 1.2), path('M2 9 C13 1 11 -10 5 -10 C2 -10 1 -8 1 -6 L-1 -2 L2 2 Z', C.red, C.ink, 1.2)), line('M40 16 l-2 4 M80 16 l-2 4 M46 36 l-2 4', C.white, 1.2),
    fig(36, C.purple, 'frown', { h: 0.82, hairStyle: 'long' }), drop(31, 70, 0.7), drop(41, 72, 0.6), fig(84, C.orange, 'frown', { h: 0.84 }), drop(79, 70, 0.6)),
  // stackare: someone stands in the rain with a dropped ice cream at the feet; a friend comes with an umbrella and a kind face.
  'kma.stackare': all(ground, cloud(36, 14, 1.2, C.grey), drops(30, 28), drops(42, 40), drops(24, 52), fig(36, C.sky, 'frown', { h: 0.86 }), drop(31, 52, 0.7), drop(41, 54, 0.6),
    path('M16 110 C18 104 26 104 28 110 Z', C.pink, C.ink, 1.2), path('M22 104 L26 96 L30 104', C.tan, C.ink, 1),
    fig(88, C.green, 'smile', { h: 0.9 }), reach(88, 0.9, -1, 66, 40), path('M50 34 C50 18 82 18 82 34 C78 31 74 31 70 34 C66 31 62 31 58 34 C55 31 52 31 50 34 Z', C.purple, C.ink, 1.4), line('M66 34 L66 40', C.ink, 1.4)),
  // stackars: a small wet dog shivers in the rain; a person bends over it with a worried face.
  'kma.stackars': all(ground, cloud(30, 14, 1.1, C.grey), cloud(92, 18, 1, C.grey), drops(28, 28), drops(56, 34), drops(30, 50), drops(92, 32),
    waShake('kma-stackars', dog(44, 112, 1.2), drop(40, 78, 0.6), line('M26 88 q-4 4 0 8 M62 86 q4 4 0 8', C.sky, 1.4)),
    fig(92, C.orange, 'frown', { h: 0.95, hairStyle: 'long' }), reach(92, 0.95, -1, 66, 76)),

  // ── k6 Vi hörs ───────────────────────────────────────────────────
  // puss: a mum leans over and gives her child a quick kiss on the cheek; a small heart and a lip mark.
  'kma.puss': all(path('M4 112 C6 92 18 84 34 84 C48 84 56 92 58 112 Z', C.purple, C.ink, 1.8), path('M50 112 C54 96 62 92 76 92 C92 92 102 98 106 112 Z', C.yellow, C.ink, 1.8),
    path('M10 58 C8 30 30 26 40 34 C46 40 44 80 30 86 C18 88 12 76 10 58 Z', C.hair, C.ink, 1.6), circle(34, 60, 20, C.skin, C.ink, 1.8), path('M14 52 C16 36 36 32 46 42 C36 40 22 44 14 52 Z', C.hair, null),
    path('M36 54 q3 -3 6 0', 'none', C.ink, 1.4), ellipse(53, 66, 3.4, 4, '#e0566e', C.ink, 1.2),
    circle(76, 66, 22, C.skin, C.ink, 1.8), path('M54 60 C54 38 98 38 98 60 C92 50 62 50 54 60 Z', '#8a5a3a', C.ink, 1.6), path('M66 64 q3 -3 6 0 M80 64 q3 -3 6 0', 'none', C.ink, 1.4), path('M70 74 Q76 79 82 74', 'none', C.ink, 1.4),
    ellipse(64, 72, 3.4, 2, '#f08aa0', null), ellipse(90, 72, 3.4, 2, '#f08aa0', null), heart(56, 30, 0.7), path('M44 34 q-4 -4 -2 -8 M66 26 q4 -3 3 -8', 'none', '#e0566e', 1.4)),

  // ── k7 Lugnt och ingen fara ──────────────────────────────────────
  // ta det lugnt (lugna sig): a stressed, angry friend shakes; the calm friend slowly lowers both hands – calm down.
  'kma.ta-det-lugnt.2': all(ground, waShake('kma-lugnt1', fig(32, C.red, 'angry'), path('M12 18 l4 6 M20 12 l2 7 M44 12 l-2 7 M52 18 l-4 6', 'none', HL, 1.8)),
    fig(88, C.mint, 'calm'), moving('kma-lugnt2', '0%{transform:translate(0,-12px)}60%,100%{transform:translate(0,0)}', { dur: 2.4 }, reach(88, 1, -1, 62, 62), ellipse(60, 62, 6, 2.4, C.skin, C.ink, 1.2), path('M60 70 l0 8 l-3 -3 M60 78 l3 -3', 'none', C.green, 1.8))),

  // ── k8 Bli sen och ställa in ─────────────────────────────────────
  // hinna (ha tid): the minute hand runs towards the red mark, but the friend finishes the breakfast and gets the tick first.
  'kma.hinna.1': all(ground, circle(86, 34, 22, C.white, C.ink, 1.8), path('M86 34 L86 12 A22 22 0 0 1 97 15 Z', '#f6b8b0', null), circle(86, 34, 22, 'none', C.ink, 1.8), line('M86 34 L86 22', C.ink, 2),
    moving('kma-hinna1', '0%{transform:rotate(-140deg)}80%,100%{transform:rotate(0)}', { dur: 3, spin: true }, line('M86 34 L80 17', HL, 2.2), line('M86 34 L92 51', 'rgba(0,0,0,0)', 2.2)), circle(86, 34, 2, C.ink, null),
    rect(14, 84, 56, 5, C.tan, 2, C.ink, 1.6), line('M20 89 L20 112 M64 89 L64 112', C.brown, 3), fig(40, C.sky, 'smile', { h: 0.8 }), rect(14, 84, 56, 5, C.tan, 2, C.ink, 1.6), ellipse(50, 82, 9, 3, C.white, C.ink, 1.2),
    reach(40, 0.8, 1, 48, 62), cup(26, 78), waGrow('kma-hinna2', circle(86, 78, 10, C.green, C.ink, 1.4), path('M80 78 L84 82 L92 73', 'none', C.white, 2.6))),

  // ── k11 Haka på och chilla ───────────────────────────────────────
  // kolla (titta på): two friends on the sofa watch a match on the tv; the ball bounces on the screen.
  'kma.kolla.2': all(ground, rect(8, 22, 40, 30, C.dark, 3, C.ink, 1.8), rect(12, 26, 32, 22, '#7fc48a', 1, null), line('M28 26 L28 48', C.white, 1), rect(24, 52, 8, 6, C.dark, 1, C.ink, 1.2), rect(10, 58, 36, 54, '#c49a6c', 2, C.ink, 1.6),
    waBob('kma-kolla', 8, circle(22, 42, 3, C.white, C.ink, 1)),
    rect(56, 60, 60, 30, '#6f9bd1', 8, C.ink, 1.8), rect(54, 84, 64, 12, '#7aa7dc', 4, C.ink, 1.6), sit(72, C.orange, 'smile', 0.7, { hairStyle: 'long' }, 111), sit(100, C.green, 'smile', 0.7, {}, 111),
    line('M66 46 L46 38 M94 46 L46 38', HL, 1.2, '2 3')),
  // haka på: three friends are on their way; a fourth comes running from the side and joins them.
  'kma.haka-på': all(ground, fig(58, C.green, 'laugh', { h: 0.8 }), fig(78, C.purple, 'smile', { h: 0.84, hairStyle: 'long' }), fig(98, C.yellow, 'smile', { h: 0.78 }), path('M64 22 L100 22', 'none', C.grey, 1.4), path('M94 17 L100 22 L94 27', 'none', C.grey, 1.4),
    waIn('kma-haka', -26, 0, fig(28, C.orange, 'laugh', { h: 0.84 }), reach(28, 0.84, 1, 44, 52), line('M4 56 L10 56 M4 66 L10 66 M4 76 L10 76', C.grey, 1.6))),
  // hemmakväll: a dark evening outside; inside, someone sits under a blanket on the sofa with tea and a film.
  'kma.hemmakväll': all(rect(10, 10, 40, 34, '#2f3b63', 3, C.ink, 1.6), circle(24, 22, 6, '#f6e7a8', null), circle(27, 20, 5, '#2f3b63', null), star(40, 18, 1.8, C.yellow), line('M30 10 L30 44 M10 27 L50 27', C.ink, 1.2),
    ground, rect(62, 30, 50, 34, C.dark, 3, C.ink, 1.6), rect(66, 34, 42, 26, '#9fd0f0', 1, null), heart(87, 47, 0.5), rect(10, 64, 66, 30, '#c98a5a', 8, C.ink, 1.8), rect(8, 86, 70, 12, '#d9a06e', 4, C.ink, 1.6),
    sit(42, C.sky, 'calm', 0.72, { hairStyle: 'long' }, 111), path('M24 82 C30 74 56 74 62 82 L64 110 L22 110 Z', '#e88f9f', C.ink, 1.6), line('M30 86 L56 86 M30 96 L56 96', '#f6c0cb', 1.6), cup(90, 100, C.white), rect(80, 106, 22, 6, C.tan, 1, C.ink, 1.2)),

  // ── k13 Najs, gött och schysst ───────────────────────────────────
  // najs: a friend shows off a shiny new skateboard; the other is impressed. The grey old board lies to the side.
  'kma.najs': all(ground, fig(30, C.green, 'laugh', { h: 0.9 }), reach(30, 0.9, 1, 48, 40), sparkle(46, 24, 4),
    fig(84, C.orange, 'smile', { h: 0.94 }), reach(84, 0.94, -1, 66, 74), g('translate(64 80) rotate(-8)', rect(-22, -3, 44, 6, '#e85a8a', 3, C.ink, 1.4), circle(-14, 6, 3, C.yellow, C.ink, 1), circle(14, 6, 3, C.yellow, C.ink, 1)),
    sparkle(92, 60, 4), sparkle(40, 74, 3), greyed(g('translate(104 108)', rect(-12, -2, 24, 4, C.grey, 2, C.ink, 1), circle(-7, 3, 2, C.grey, C.ink, 0.8), circle(7, 3, 2, C.grey, C.ink, 0.8)))),
  // gött: lying in a hammock between two trees in the warm sun, eyes closed, completely content.
  'kma.gött': all(rect(4, 6, 112, 100, '#e6f4fb', 6, null), sun(88, 24, 9), grass, rect(10, 40, 6, 72, C.brown, 1, C.ink, 1.4), circle(13, 36, 12, '#6fae5a', C.ink, 1.4), rect(104, 40, 6, 72, C.brown, 1, C.ink, 1.4), circle(107, 36, 12, '#6fae5a', C.ink, 1.4),
    path('M16 62 Q60 96 104 62 L104 66 Q60 102 16 66 Z', '#e88f5a', C.ink, 1.6), circle(36, 72, 7, C.skin, C.ink, 1.4), path('M30 70 C30 63 42 63 42 70 C39 67 33 67 30 70 Z', C.hair, null), path('M33 72 q1.5 -1.6 3 0 M38 72 q1.5 -1.6 3 0', 'none', C.ink, 1), path('M34 75 Q36.5 77 39 75', 'none', C.ink, 1),
    path('M44 76 C56 84 72 84 86 74 L88 70 C74 78 58 78 44 72 Z', C.sky, C.ink, 1.4), line('M92 44 l-5 5 M98 50 l-6 3 M80 40 l-2 6', C.gold, 1.6)),
  // schysst: someone runs after a stranger and hands back the wallet that was dropped; the other is happy and thankful.
  'kma.schysst': all(ground, fig(32, C.green, 'smile', { h: 0.94 }), reach(32, 0.94, 1, 56, 62), rect(52, 56, 12, 9, '#8a5a3a', 2, C.ink, 1.2), coin(58, 50, 3),
    fig(86, C.yellow, 'laugh', { h: 0.92, hairStyle: 'long' }), reach(86, 0.92, -1, 66, 64), heart(60, 30, 0.6), path('M14 110 l-6 0 M16 104 l-6 0', 'none', C.grey, 1.4)),
  // gullig: a small puppy with big shiny eyes sits and wags its tail; the person bends forward with hearts in the eyes.
  'kma.gullig': all(ground, fig(84, C.pink, 'love', { hairStyle: 'long' }), reach(84, 1, -1, 62, 78), heart(56, 30, 0.5), heart(70, 22, 0.35),
    waBob('kma-gullig', 2, g('translate(38 112) scale(1.3)', dog(0, 0, 1))), sparkle(18, 60, 3)),
  // ljuvlig: in a garden full of flowers someone listens to sweet music with closed eyes and a soft smile.
  'kma.ljuvlig': all(rect(4, 6, 112, 100, '#fdf0f4', 6, null), grass, flower(14, 98), flower(24, 100, C.yellow), flower(98, 99, C.purple), flower(108, 97), flower(88, 101, C.pink),
    fig(56, C.lilac, 'calm', { hairStyle: 'long' }), heart(78, 30, 0.4), waBob('kma-ljuv', 3, note(80, 18, 0.9, C.purple), note(96, 30, 0.7, C.pink), note(30, 22, 0.8, C.purple)), sparkle(20, 40, 3), sparkle(96, 50, 3)),

  // ── k17 Det suger och kämpa på ───────────────────────────────────
  // sur (på dåligt humör): arms crossed, mouth down, a small dark cloud over the head; a friend offers a cup and is ignored.
  'kma.sur.3': all(ground, fig(36, C.purple, 'frown'), crossedArms(36), waBob('kma-sur', 2, cloud(18, 12, 0.7, '#7d8590')), path('M50 18 l4 -4 M52 26 l6 0', 'none', HL, 1.6),
    fig(90, C.yellow, 'smile', { h: 0.92, hairStyle: 'long' }), reach(90, 0.92, -1, 66, 70), cup(66, 66)),
  // irriterande: a fly circles around the head of someone who tries to read; the reader's face turns angry.
  'kma.irriterande': all(ground, fig(56, C.sky, 'angry'), reach(56, 1, -1, 46, 62), reach(56, 1, 1, 66, 62),
    g('translate(56 60)', path('M-14 -10 L0 -7 L14 -10 L14 6 L0 9 L-14 6 Z', C.white, C.ink, 1.4), line('M0 -7 L0 9', C.ink, 1), line('M-11 -4 L-3 -2 M-11 0 L-3 2 M3 -2 L11 -4 M3 2 L11 0', C.grey2, 1)), moving('kma-irr', '0%{transform:translate(0,0)}25%{transform:translate(28px,-8px)}50%{transform:translate(48px,10px)}75%{transform:translate(18px,16px)}100%{transform:translate(0,0)}', { dur: 2.2 },
      ellipse(30, 30, 2.6, 2, C.ink, null), ellipse(28, 27, 2.4, 1.4, '#dff1fb', C.ink, 0.6), ellipse(32, 27, 2.4, 1.4, '#dff1fb', C.ink, 0.6)),
    path('M76 24 l4 -4 M80 30 l6 -1 M36 22 l-4 -4', 'none', HL, 1.6)),
  // störig: a loud speaker on the other side of the room booms music; the person holds the hands over the ears.
  'kma.störig': all(ground, rect(78, 58, 28, 54, C.dark, 3, C.ink, 1.8), circle(92, 74, 7, C.grey, C.ink, 1.4), circle(92, 98, 10, C.grey, C.ink, 1.4), circle(92, 98, 3, C.ink, null),
    waPulse('kma-stor', path('M72 84 q-6 -8 0 -16 M66 88 q-10 -12 0 -24 M60 92 q-14 -16 0 -32', 'none', HL, 2), note(64, 40, 0.8, C.purple), note(78, 30, 0.7, C.purple)),
    fig(30, C.green, 'angry'), (() => { const q = geo(30); return all(arm(q.sl, q.sy, x0(q, -1, 30), q.hy + 2), hnd(x0(q, -1, 30), q.hy + 2), arm(q.sr, q.sy, x0(q, 1, 30), q.hy + 2), hnd(x0(q, 1, 30), q.hy + 2)); })()),
  // deppa: someone sits on the floor with the head on the knees; a grey rain cloud hangs over them and keeps raining.
  'kma.deppa': all(ground, greyed(rect(4, 6, 112, 100, '#c9ced4', 6, null)), ellipse(60, 108, 26, 4, '#d7dbe0', null),
    path('M44 110 C42 92 50 80 60 80 C70 80 78 92 76 110 Z', C.sky, C.ink, 1.8), path('M48 110 C50 98 56 92 62 94 C70 96 74 104 72 110 Z', C.navy, C.ink, 1.6),
    circle(60, 76, 10, C.skin, C.ink, 1.6), path('M50 74 C50 62 70 62 70 74 C66 68 54 68 50 74 Z', C.hair, C.ink, 1.2), path('M55 80 q5 -3 10 0', 'none', C.ink, 1.3), path('M54 76 l3 0 M63 76 l3 0', 'none', C.ink, 1.3),
    waBob('kma-depp', 3, cloud(60, 30, 1.3, '#7d8590'), moving('kma-depp2', '0%{transform:translate(0,-6px);opacity:0}30%{opacity:1}100%{transform:translate(0,18px);opacity:0}', { dur: 1.2 }, drops(60, 44), drops(54, 50)))),
  // gnälla: one friend complains on and on (a grumbling bubble that keeps shaking); the other looks tired and sighs.
  'kma.gnälla': all(ground, fig(32, C.orange, 'angry', { hairStyle: 'long' }), reach(32, 1, 1, 50, 66),
    waShake('kma-gnall', all(say(52, 14, 50, 20, 40, 22, all(cloud(38, 14, 0.45, '#7d8590'), T(58, 18, 'bla!', 8, C.red), T(70, 12, '…', 8, C.ink)) ))),
    fig(90, C.mint, 'sleepy'), path('M104 46 q6 -2 8 2', 'none', C.grey, 1.4), T(106, 40, '…', 9, C.grey)),
  // hopplös (dålig på något): yet another pancake burns black in the pan; the plate is full of burnt ones and the cook blushes.
  'kma.hopplös.2': all(ground, rect(6, 84, 70, 6, C.tan, 2, C.ink, 1.6), line('M12 90 L12 112 M70 90 L70 112', C.brown, 3),
    ellipse(28, 82, 12, 3, C.white, C.ink, 1.2), ellipse(28, 79, 9, 2.2, '#3a2a22', C.ink, 1), ellipse(28, 76, 9, 2.2, '#3a2a22', C.ink, 1), ellipse(28, 73, 9, 2.2, '#3a2a22', C.ink, 1),
    ellipse(58, 80, 12, 3.6, C.dark, C.ink, 1.4), line('M70 80 L82 74', C.dark, 3), ellipse(58, 78, 8, 2, '#3a2a22', null),
    waBob('kma-hopp', 2, path('M54 70 q-4 -6 0 -12 q4 -6 0 -12 M62 70 q-4 -6 0 -12 q4 -6 0 -12', 'none', C.grey, 2)),
    fig(96, C.red, 'blush', { h: 0.94 }), reach(96, 0.94, -1, 82, 74), (() => { const q = geo(96, 0.94); return all(arm(q.sr, q.sy, x0(q, 1, 96), q.hy - 4), hnd(x0(q, 1, 96), q.hy - 4)); })(), T(110, 14, '?', 10, C.navy)),

  // ── k19 Sak samma och slappna av ─────────────────────────────────
  // bry sig (om): a friend sits sad on a bench; the other comes over, puts a hand on the shoulder and a heart shows up.
  'kma.bry-sig': all(ground, fig(34, C.purple, 'frown', { h: 0.88, hairStyle: 'long' }), drop(46, 36, 0.5),
    waIn('kma-bry', 30, 0, fig(76, C.orange, 'smile'), reach(76, 1, -1, 44, 56), heart(58, 22, 0.6))),
  // hänga upp sig på: someone studies a tiny spot on the shirt through a magnifier, while the friend waits with balloons for the party.
  'kma.hänga-upp-sig-på': all(ground, fig(40, C.white, 'frown'), circle(44, 70, 1.6, '#8a5a3a', null), reach(40, 1, -1, 30, 66),
    waBob('kma-hupp', 2, reach(40, 1, 1, 56, 62), circle(48, 66, 7, 'rgba(220,240,255,0.5)', C.ink, 1.8), line('M53 71 L58 78', C.ink, 3)),
    g('translate(18 14)', path('M-16 -10 L16 -10 L16 8 L-4 8 L-8 14 L-8 8 L-16 8 Z', C.white, C.ink, 1.4), circle(0, -1, 2.6, '#8a5a3a', null), path('M8 -4 l3 -3 M-8 -4 l-3 -3', 'none', HL, 1.2)),
    fig(88, C.green, 'sleepy', { h: 0.9 }), reach(88, 0.9, 1, 102, 54), balloon(100, 18, C.red), balloon(108, 26, C.yellow), T(76, 24, '…', 10, C.grey)),

  // ── k24 Gilla och inte gilla ─────────────────────────────────────
  // gilla (tycka om): someone tastes an ice cream, smiles, and a heart pops up over it.
  'kma.gilla.2': all(ground, fig(50, C.yellow, 'smile', { hairStyle: 'long' }), reach(50, 1, 1, 66, 50), path('M62 44 L66 60 L70 44 Z', C.tan, C.ink, 1.4), circle(66, 40, 6, '#f6c1d0', C.ink, 1.4),
    waGrow('kma-gilla', heart(86, 30, 0.8))),
  // digga: with headphones on, someone nods and sways to the music they love; notes fly around.
  'kma.digga': all(ground, waSway('kma-digga1', 5, all(fig(56, C.purple, 'laugh'), path('M44 22 C44 8 68 8 68 22', 'none', C.dark, 2.6), rect(41, 20, 6, 10, C.red, 2, C.ink, 1.2), rect(65, 20, 6, 10, C.red, 2, C.ink, 1.2))),
    waBob('kma-digga2', 4, note(22, 30, 0.9, C.purple), note(92, 22, 0.8, C.pink), note(98, 48, 0.7, C.purple), note(18, 56, 0.7, C.pink))),
  // avsky: the alarm clock rings in the dark early morning; the person under the blanket glares at it, furious.
  'kma.avsky': all(rect(4, 6, 112, 100, '#3c4466', 6, null), circle(96, 22, 6, '#f6f2ea', null), ground, rect(8, 80, 104, 14, C.brown, 2, C.ink, 1.8), line('M12 94 L12 110 M108 94 L108 110', C.brown, 3),
    path('M30 80 C30 66 100 66 108 80 Z', C.sky, C.ink, 1.6), circle(24, 72, 9, C.skin, C.ink, 1.6), path('M15 70 C15 60 33 60 33 70 C29 66 19 66 15 70 Z', C.hair, null), path('M19 69 l4 2 M29 69 l-4 2', 'none', C.ink, 1.4), path('M20 77 Q24 74 28 77', 'none', C.ink, 1.3),
    waShake('kma-avsky', circle(58, 44, 9, C.red, C.ink, 1.6), circle(58, 44, 6, C.white, null), line('M58 44 L58 40 M58 44 L61 45', C.ink, 1.2), circle(51, 35, 3, C.gold, C.ink, 1), circle(65, 35, 3, C.gold, C.ink, 1), path('M44 38 l-5 -3 M44 46 l-6 0 M72 38 l5 -3 M72 46 l6 0', 'none', HL, 1.6)),
    path('M34 58 l4 -6 M40 60 l2 -7', 'none', HL, 1.6)),
  // vidrig: an old fish gives off a terrible green smell; the person holds their nose and turns away, feeling sick.
  'kma.vidrig': all(ground, rect(6, 86, 60, 6, C.tan, 2, C.ink, 1.6), line('M12 92 L12 112 M60 92 L60 112', C.brown, 3), ellipse(34, 84, 16, 3, C.white, C.ink, 1.2),
    path('M20 80 C26 72 40 72 46 80 L52 74 L52 86 L46 80 C40 88 26 88 20 80 Z', '#9aa88a', C.ink, 1.4), circle(25, 79, 1.4, C.ink, null),
    waBob('kma-vidrig', 3, path('M26 70 q-4 -6 0 -12 q4 -6 0 -12 M36 70 q-4 -6 0 -12 q4 -6 0 -12 M46 70 q-4 -6 0 -12 q4 -6 0 -12', 'none', '#6fae5a', 2.2)),
    fig(90, C.orange, 'sick'), reach(90, 1, -1, 88, 28)),
  // överskattad: a poster with five stars and a crowd that cheers – but the person who has tasted it looks unimpressed.
  'kma.överskattad': all(ground, rect(8, 8, 56, 40, C.white, 3, C.ink, 1.6), star(15, 24, 4.6), star(26, 24, 4.6), star(37, 24, 4.6), star(48, 24, 4.6), star(59, 24, 4.6), line('M16 38 L56 38', C.grey2, 2),
    mini(14, 66, C.red), mini(30, 64, C.green, true), mini(46, 66, C.sky), path('M8 58 l-3 -6 M22 56 l-2 -6 M52 56 l3 -6', 'none', HL, 1.4), rect(4, 72, 52, 40, '#e9e4da', 3, null),
    fig(88, C.mint, 'frown', { h: 0.94 }), reach(88, 0.94, -1, 72, 70), cup(70, 72), T(104, 26, '…', 12, C.grey)),
  // kass: a cheap umbrella has turned inside out in the rain and broken; the owner looks at it, annoyed.
  'kma.kass': all(cloud(30, 16, 1.1, C.grey), cloud(80, 12, 1, '#8a939d'), drops(24, 30), drops(70, 28), drops(100, 40), ground,
    fig(46, C.red, 'frown'), reach(46, 1, 1, 70, 64), line('M70 64 L76 30', C.ink, 2), path('M58 18 L76 30 L94 16 C88 26 82 30 76 30 C70 30 64 26 58 18 Z', '#5b7fb5', C.ink, 1.6), path('M64 22 L60 12 M88 20 L94 10', 'none', C.ink, 1.4)),
};

/** Shared helpers kept for the later modules of the group (pruned when the group is done). */
export const KMA_KIT = { sb, face, T, ellipse, moving, waBob, waIn, waPulse, waShake, waSway };
