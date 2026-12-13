/**
 * Kompissvenska, group A (etapp 7: T01 Hälsa och hänga, T02 Småord i samtalet, T03 Reagera). Only the words
 * that are adjectives, nouns or verbs get a picture; the small words of the talk are text cards. Most pictures
 * are symbols: a small scene among friends where the feeling or the property dominates, faces carry the
 * attitude and a grey reference gives the contrast. Verbs move (drawn in the final state = poster frame).
 * No words in the pictures.
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, sparkle, star, waBob, waGrow, waIn, waPulse, waShake, waSway, type Svg } from './kit';
import { type Build } from './figures';
import { HL, T, arm, cup, heart, sun } from './people';
import { P as F, type Mood, greyed } from './blindFix';
import { checkIcon } from './labelIcons';

// ── Geometry and figures ─────────────────────────────────────────────
const ground = line('M4 112 L116 112', C.grey2, 2);
const grass = all(rect(4, 104, 112, 9, '#bfe3a8', 0, null), ground);
/** Head and shoulder positions of a standing figure (figures.ts) at x with height factor h. */
const geo = (x: number, h = 1) => { const s = 0.84 * h, ty = 112 - 49 * s; return { s, hy: ty - 56 * s, hr: 10 * s, sy: ty - 38 * s, sl: x - 13 * s, sr: x + 13 * s }; };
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
};

/** Shared helpers kept for the later modules of the group (pruned when the group is done). */
export const KMA_KIT = { sb, face, T, ellipse, moving, waBob, waIn, waPulse, waShake, waSway };
