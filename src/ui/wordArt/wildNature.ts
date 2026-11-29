/**
 * Kultur & fritid → Naturupplevelser & reseliv → Skog, fjäll & kust, 4821–4827 (0.66): forest walks, mountain
 * hiking, days by a lake, archipelago trips, beaches and bathing, the seasons in nature and the senses outdoors.
 * No letters that give away the word (digits and simple signs are fine), no brands, no protected emblems.
 * Movement: `moving()`/`waIn()` move things with transform/opacity only; the base state is the poster frame.
 * The named part is orange (HL); grey is the reference.
 * Easily confused pairs get different kinds of picture: a wide gravel road with a grass strip (skogsväg) against two
 * people on a path between spruces (skogspromenad); a lone trunk outlined in orange (trädstam) against a hiker whose
 * leg swings over a fallen log (kliva över); a thicket on its own (snår) against a hiker pushing branches apart
 * (ta sig fram); a small cottage (fjällstuga) against a large building with a train (fjällstation); a hiker on an
 * up-arrow (uppstigning) against one on a down-arrow (nedstigning) and a mountain profile with a height bar
 * (höjdmeter); melting snow in a field (snösmältning) against a thermometer just over zero and dripping eaves
 * (töväder); a stream (porla), leaves kicked up (prassla), a boot on crusty snow (knastra), surf (brusa) and
 * sparkling snow (gnistra).
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, sparkle, waGrow, waIn, waPulse, type Svg } from './kit';
import { HL } from './people';

type Pt = [number, number];
const at = (x: number, y: number, s: number, ...k: Svg[]) => g(`translate(${x} ${y}) scale(${s})`, ...k);
const turn = (x: number, y: number, deg: number, ...k: Svg[]) => g(`translate(${x} ${y}) rotate(${deg})`, ...k);
const faded = (...k: Svg[]): Svg => `<g opacity="0.45" style="filter:grayscale(1)">${k.join('')}</g>`;
const num = (x: number, y: number, s: string, size: number, fill: string = C.ink) => `<text x="${x}" y="${y}" font-family="system-ui,sans-serif" font-weight="900" font-size="${size}" text-anchor="middle" fill="${fill}">${s}</text>`;
const check = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, circle(0, 0, 9, col, C.ink, 1.4), line('M-4.5 0 L-1 4 L5 -4', C.white, 2.6));
const cross = (x: number, y: number, s = 1, col: string = C.red) => at(x, y, s, line('M-6 -6 L6 6 M6 -6 L-6 6', col, 3.2));
const sky = (col = '#dff0fa') => rect(0, 0, 120, 112, col, 0, null);
/** Hidden at first, appears at `delay` % of the loop and stays (poster frame: visible). */
const appear = (name: string, delay: number, ...k: Svg[]) => moving(name, `0%,${delay}%{opacity:0}${delay + 12}%,100%{opacity:1}`, { dur: 3.2 }, ...k);

// ── Colours ──
const W = { water: '#7cc0e4', deep: '#4f97c7', foam: '#e9f6fd', grass: '#9bcf7f', moss: '#6fa85a', spruce: '#2f7a4d', rock: '#a9a59c', rock2: '#8c877d', sand: '#efd9a7', snow: '#f4f8fb', fell: '#b9b48a', redHouse: '#b5452f', night: '#2f3a5c' };

// ── People: a whole figure, feet at (0, 0) of the local frame; hips at y −30, shoulders at y −50, head at y −62 ──
type Face = 'smile' | 'flat' | 'sad' | 'o' | 'grin' | 'closed' | 'worried';
type Fig = { top?: string; bot?: string; hair?: string; hs?: 'short' | 'long' | 'bun' | 'cap' | 'hood'; face?: Face; look?: number; skin?: string; grey?: boolean;
  hL?: Pt; hR?: Pt; eL?: Pt; eR?: Pt; fL?: Pt; fR?: Pt; kL?: Pt; kR?: Pt; pack?: string; swim?: boolean; bare?: boolean };
function limb(a: Pt, b: Pt, col: string, mid?: Pt, w = 5.4): Svg {
  const d = `M${a[0]} ${a[1]} ${mid ? `L${mid[0]} ${mid[1]} ` : ''}L${b[0]} ${b[1]}`;
  return all(line(d, C.ink, w + 2.4), line(d, col, w));
}
function fig(x: number, y: number, s: number, o: Fig = {}): Svg {
  const grey = o.grey ?? false;
  const skin = grey ? C.grey2 : (o.skin ?? C.skin), top = grey ? C.grey : (o.top ?? C.sky), bot = grey ? '#8b9199' : (o.bot ?? C.navy), hair = grey ? '#8b9199' : (o.hair ?? C.hair);
  const lk = o.look ?? 0, f = o.face ?? 'smile';
  const fL = o.fL ?? [-6, 0], fR = o.fR ?? [6, 0], hL = o.hL ?? [-14, -28], hR = o.hR ?? [14, -28];
  const legCol = o.swim || o.bare ? skin : bot;
  const mouth = f === 'smile' ? line('M-2.8 -57.6 Q0 -55.2 2.8 -57.6', C.ink, 1.3) : f === 'flat' ? line('M-2.4 -57 L2.4 -57', C.ink, 1.3) : f === 'sad' ? line('M-2.8 -56 Q0 -58.4 2.8 -56', C.ink, 1.3)
    : f === 'o' ? ellipse(0, -57, 1.8, 2.2, C.ink, null) : f === 'grin' ? path('M-3.6 -58.4 Q0 -53 3.6 -58.4 Z', C.white, C.ink, 1.1) : f === 'worried' ? line('M-2.6 -56.4 Q-1 -57.6 0 -56.6 Q1 -55.6 2.6 -56.8', C.ink, 1.2) : line('M-2.8 -57.6 Q0 -55.2 2.8 -57.6', C.ink, 1.3);
  const eyes = f === 'closed' ? line(`M${-4.6 + lk} -63 Q${-3 + lk} -61.6 ${-1.4 + lk} -63 M${1.4 + lk} -63 Q${3 + lk} -61.6 ${4.6 + lk} -63`, C.ink, 1.2) : all(circle(-3 + lk, -63, 1.15, C.ink, null), circle(3 + lk, -63, 1.15, C.ink, null));
  const brows = f === 'worried' ? line('M-5 -66.4 L-1.6 -67.4 M5 -66.4 L1.6 -67.4', C.ink, 1) : '';
  const hairSvg = o.hs === 'cap' ? all(path('M-9 -64 C-9 -74 9 -74 9 -64 Z', C.red, C.ink, 1.2), line('M6 -64.5 L13 -64', C.ink, 2))
    : o.hs === 'hood' ? path('M-11 -60 C-12 -76 12 -76 11 -60 C9 -70 -9 -70 -11 -60 Z', top, C.ink, 1.3)
    : o.hs === 'long' ? path('M-8.6 -64 C-9 -74 9 -74 8.6 -64 C5 -68 -5 -68 -8.6 -64 Z', hair, C.ink, 1.1)
    : o.hs === 'bun' ? all(circle(0, -73, 3.4, hair, C.ink, 1), path('M-8.6 -64 C-9 -74 9 -74 8.6 -64 C5 -68 -5 -68 -8.6 -64 Z', hair, C.ink, 1.1))
    : path('M-8.6 -64 C-9 -74 9 -74 8.6 -64 C5 -68 -5 -68 -8.6 -64 Z', hair, C.ink, 1.1);
  return at(x, y, s,
    o.pack ? all(rect(-15, -54, 11, 24, o.pack, 3, C.ink, 1.4), line('M-14 -46 L-5 -46', C.ink, 1)) : '',
    limb([-3.5, -30], fL, legCol, o.kL), limb([3.5, -30], fR, legCol, o.kR),
    o.swim ? '' : all(ellipse(fL[0] - 1, fL[1], 4, 2.2, C.dark, C.ink, 1), ellipse(fR[0] + 1, fR[1], 4, 2.2, C.dark, C.ink, 1)),
    path('M-10 -52 Q0 -55 10 -52 L8.5 -28 L-8.5 -28 Z', o.swim ? skin : top, C.ink, 1.6), o.swim ? path('M-8.6 -34 L8.6 -34 L8.5 -28 L-8.5 -28 Z', top, C.ink, 1.2) : '',
    limb([-8.5, -50], hL, o.swim || o.bare ? skin : top, o.eL, 4.6), limb([8.5, -50], hR, o.swim || o.bare ? skin : top, o.eR, 4.6),
    circle(hL[0], hL[1], 2.8, skin, C.ink, 1.1), circle(hR[0], hR[1], 2.8, skin, C.ink, 1.1),
    o.hs === 'long' ? path('M-10 -64 C-12 -50 -8 -48 -3 -49 L3 -49 C8 -48 12 -50 10 -64 Z', hair, C.ink, 1.1) : '', rect(-2.6, -56, 5.2, 5, skin, 1, null), circle(0, -63, 8.5, skin, C.ink, 1.4), hairSvg, eyes, brows, mouth);
}

// ── Nature ──
const spruce = (x: number, base: number, h: number, col: string = W.spruce): Svg => all(rect(x - 1.6, base - h * 0.18, 3.2, h * 0.18, C.brown, 0, null),
  path(`M${x} ${base - h} L${x + h * 0.16} ${base - h * 0.62} L${x + h * 0.08} ${base - h * 0.62} L${x + h * 0.25} ${base - h * 0.3} L${x + h * 0.12} ${base - h * 0.3} L${x + h * 0.32} ${base - h * 0.14} L${x - h * 0.32} ${base - h * 0.14} L${x - h * 0.12} ${base - h * 0.3} L${x - h * 0.25} ${base - h * 0.3} L${x - h * 0.08} ${base - h * 0.62} L${x - h * 0.16} ${base - h * 0.62} Z`, col, C.ink, 1.3));
const birch = (x: number, base: number, h: number, crown: string = '#8fc96b'): Svg => all(ellipse(x, base - h * 0.72, h * 0.22, h * 0.3, crown, C.ink, 1.3),
  rect(x - 2.2, base - h * 0.62, 4.4, h * 0.62, C.white, 1, C.ink, 1.2), line(`M${x - 2} ${base - h * 0.5} L${x} ${base - h * 0.5} M${x} ${base - h * 0.3} L${x + 2} ${base - h * 0.3} M${x - 2} ${base - h * 0.15} L${x + 1} ${base - h * 0.15}`, C.ink, 1.2));
const bareTree = (x: number, base: number, h: number, col: string = '#6d5a4a'): Svg => line(`M${x} ${base} L${x} ${base - h} M${x} ${base - h * 0.55} L${x - h * 0.3} ${base - h * 0.85} M${x} ${base - h * 0.45} L${x + h * 0.32} ${base - h * 0.78} M${x} ${base - h * 0.75} L${x + h * 0.18} ${base - h * 0.95} M${x - h * 0.18} ${base - h * 0.7} L${x - h * 0.3} ${base - h * 0.62}`, col, 2.2);
const bush = (x: number, y: number, r: number, col: string = '#5f9a4a'): Svg => all(circle(x - r * 0.6, y, r * 0.7, col, C.ink, 1.2), circle(x + r * 0.6, y, r * 0.7, col, C.ink, 1.2), circle(x, y - r * 0.4, r * 0.8, col, C.ink, 1.2));
const sunC = (x: number, y: number, r = 7, col: string = C.yellow): Svg => all(...Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2; return line(`M${(x + Math.cos(a) * (r + 2.5)).toFixed(1)} ${(y + Math.sin(a) * (r + 2.5)).toFixed(1)} L${(x + Math.cos(a) * (r + 6)).toFixed(1)} ${(y + Math.sin(a) * (r + 6)).toFixed(1)}`, C.gold, 1.8); }), circle(x, y, r, col, C.ink, 1.4));
const cloudC = (x: number, y: number, s = 1, fill: string = C.white): Svg => at(x, y, s, path('M-14 6 C-20 6 -20 -4 -13 -4 C-12 -12 -2 -14 2 -8 C6 -14 16 -10 14 -3 C20 -3 20 6 14 6 Z', fill, C.ink, 1.4));
const moonC = (x: number, y: number, r = 7) => path(`M${x} ${y - r} A${r} ${r} 0 1 0 ${x + r * 0.9} ${y + r * 0.5} A${r * 0.8} ${r * 0.8} 0 1 1 ${x} ${y - r} Z`, C.yellow, C.ink, 1.2);
const fell = (y: number, col: string = W.fell): Svg => path(`M0 ${y} C14 ${y - 22} 28 ${y - 34} 44 ${y - 26} C56 ${y - 40} 72 ${y - 46} 88 ${y - 30} C100 ${y - 36} 112 ${y - 30} 120 ${y - 22} L120 ${y + 4} L0 ${y + 4} Z`, col, C.ink, 1.4);
const snowCaps = (y: number) => path(`M60 ${y - 42} C66 ${y - 46} 74 ${y - 46} 80 ${y - 38} L74 ${y - 36} L70 ${y - 40} L66 ${y - 36} L62 ${y - 39} Z`, W.snow, C.ink, 1);
const rockC = (x: number, y: number, w: number, h: number, col: string = W.rock) => path(`M${x - w / 2} ${y} C${x - w / 2} ${y - h * 0.7} ${x - w * 0.2} ${y - h} ${x} ${y - h} C${x + w * 0.3} ${y - h} ${x + w / 2} ${y - h * 0.6} ${x + w / 2} ${y} Z`, col, C.ink, 1.4);
const log = (x: number, y: number, len: number, r = 5, col: string = '#8a5a35') => all(rect(x - len / 2, y - r, len, r * 2, col, r, C.ink, 1.4), ellipse(x + len / 2 - 1, y, r * 0.7, r, '#d9b07a', C.ink, 1.2), circle(x + len / 2 - 1, y, r * 0.3, 'none', '#a0673d', 0.8));
const drop = (x: number, y: number, s = 1, col: string = W.deep) => at(x, y, s, path('M0 -5 C2.6 -1 3.4 1 3.4 2.4 C3.4 4.4 1.8 5.6 0 5.6 C-1.8 5.6 -3.4 4.4 -3.4 2.4 C-3.4 1 -2.6 -1 0 -5 Z', col, C.ink, 0.9));
const leaf = (x: number, y: number, deg: number, col: string, s = 1) => turn(x, y, deg, at(0, 0, s, path('M-5 0 C-2 -4 3 -4 5 0 C3 4 -2 4 -5 0 Z', col, C.ink, 1), line('M-4 0 L4 0', C.ink, 0.6)));
const gull = (x: number, y: number, s = 1) => at(x, y, s, line('M-7 0 Q-3.5 -4 0 0 Q3.5 -4 7 0', C.ink, 1.6));
const thermo = (x: number, y: number, level: number, col: string = C.red, s = 1) => at(x, y, s, rect(-4, -34, 8, 34, C.white, 4, C.ink, 1.6), rect(-2, -2 - level, 4, level + 2, col, 2, null), circle(0, 2, 6, col, C.ink, 1.6),
  line('M4 -28 L7 -28 M4 -20 L7 -20 M4 -12 L7 -12', C.ink, 1));
const house = (x: number, base: number, w: number, h: number, col: string = W.redHouse, roof: string = C.dark) => all(rect(x - w / 2, base - h, w, h, col, 1, C.ink, 1.6), path(`M${x - w / 2 - 3} ${base - h} L${x} ${base - h - w * 0.4} L${x + w / 2 + 3} ${base - h} Z`, roof, C.ink, 1.6),
  rect(x - w / 2 + 3, base - h * 0.7, w * 0.22, h * 0.3, '#ffe9a8', 1, C.ink, 1), rect(x + w * 0.08, base - h * 0.55, w * 0.22, h * 0.55, C.brown, 1, C.ink, 1.2), line(`M${x - w / 2} ${base - h} L${x - w / 2} ${base} M${x + w / 2} ${base - h} L${x + w / 2} ${base}`, C.white, 1.4));
const boat = (x: number, y: number, s = 1, col: string = C.white) => at(x, y, s, path('M-22 -6 L22 -6 L16 4 L-16 4 Z', col, C.ink, 1.6), line('M-20 -3 L20 -3', C.brown, 1));
const shipFerry = (x: number, y: number, s = 1) => at(x, y, s, path('M-30 -4 L32 -4 L26 8 L-26 8 Z', C.white, C.ink, 1.6), rect(-18, -14, 34, 10, C.white, 2, C.ink, 1.4), ...[-14, -7, 0, 7].map((i) => rect(i, -12, 4, 4, '#bfe3f5', 1, C.ink, 0.8)), rect(-4, -24, 7, 10, C.dark, 1, C.ink, 1.2), rect(-4, -24, 7, 3, C.red, 0, null), line('M-30 2 L32 2', C.navy, 1.6));

// ── Hand-drawn pieces for the manual track (fjällstation, fridfull, naturupplevelse) ──
/** A framed panel of a picture series. */
const panel = (x: number, y: number, w: number, h: number, bg: string, edge: string = C.ink, ...k: Svg[]) => all(`<clipPath id="vnp${x}_${y}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4"/></clipPath>`, `<g clip-path="url(#vnp${x}_${y})">`, rect(x, y, w, h, bg, 4, null), ...k, '</g>', rect(x, y, w, h, 'none', 4, edge, 1.8));
/** A simple seated/standing person drawn by hand: head (cx, cy), r = head radius; `mood` sets the face. */
function person(cx: number, cy: number, r: number, body: string, mood: 'calm' | 'stress' | 'wow' | 'flat' | 'happy', hair: string = C.hair): Svg {
  const eyes = mood === 'calm' ? line(`M${cx - r * 0.55} ${cy} q${r * 0.2} ${r * 0.2} ${r * 0.4} 0 M${cx + r * 0.15} ${cy} q${r * 0.2} ${r * 0.2} ${r * 0.4} 0`, C.ink, 1.1)
    : mood === 'wow' ? all(circle(cx - r * 0.35, cy - r * 0.05, r * 0.2, C.white, C.ink, 0.9), circle(cx + r * 0.35, cy - r * 0.05, r * 0.2, C.white, C.ink, 0.9), circle(cx - r * 0.35, cy - r * 0.05, r * 0.08, C.ink, null), circle(cx + r * 0.35, cy - r * 0.05, r * 0.08, C.ink, null))
    : all(circle(cx - r * 0.35, cy, r * 0.11, C.ink, null), circle(cx + r * 0.35, cy, r * 0.11, C.ink, null));
  const mouth = mood === 'calm' || mood === 'happy' ? line(`M${cx - r * 0.3} ${cy + r * 0.4} Q${cx} ${cy + r * 0.62} ${cx + r * 0.3} ${cy + r * 0.4}`, C.ink, 1.1)
    : mood === 'wow' ? ellipse(cx, cy + r * 0.48, r * 0.2, r * 0.26, C.ink, null)
    : mood === 'stress' ? line(`M${cx - r * 0.3} ${cy + r * 0.5} l${r * 0.15} -${r * 0.1} l${r * 0.15} ${r * 0.1} l${r * 0.15} -${r * 0.1} l${r * 0.15} ${r * 0.1}`, C.ink, 1)
    : line(`M${cx - r * 0.28} ${cy + r * 0.45} L${cx + r * 0.28} ${cy + r * 0.45}`, C.ink, 1.1);
  const brows = mood === 'stress' ? line(`M${cx - r * 0.6} ${cy - r * 0.35} L${cx - r * 0.15} ${cy - r * 0.2} M${cx + r * 0.6} ${cy - r * 0.35} L${cx + r * 0.15} ${cy - r * 0.2}`, C.ink, 1) : '';
  return all(path(`M${cx - r * 1.5} ${cy + r * 3.4} C${cx - r * 1.5} ${cy + r * 1.6} ${cx - r * 0.8} ${cy + r * 1.1} ${cx} ${cy + r * 1.1} C${cx + r * 0.8} ${cy + r * 1.1} ${cx + r * 1.5} ${cy + r * 1.6} ${cx + r * 1.5} ${cy + r * 3.4} Z`, body, C.ink, 1.4),
    circle(cx, cy, r, C.skin, C.ink, 1.3), path(`M${cx - r} ${cy - r * 0.1} C${cx - r} ${cy - r * 1.4} ${cx + r} ${cy - r * 1.4} ${cx + r} ${cy - r * 0.1} C${cx + r * 0.5} ${cy - r * 0.7} ${cx - r * 0.5} ${cy - r * 0.7} ${cx - r} ${cy - r * 0.1} Z`, hair, C.ink, 1), eyes, brows, mouth);
}
const bench = (x: number, y: number, w: number) => all(rect(x, y, w, 4, C.brown, 1, C.ink, 1.2), rect(x, y - 10, w, 3.4, C.brown, 1, C.ink, 1.2), line(`M${x + 4} ${y + 4} L${x + 4} ${y + 12} M${x + w - 4} ${y + 4} L${x + w - 4} ${y + 12}`, C.dark, 1.8));

// ── 4821 Skogspromenader ──
const M1: Record<string, Svg> = {
  // skogspromenad: two friends stroll side by side at an easy pace along a forest path (they move), footprints behind them, a dog trots along
  'vildn.skogspromenad': all(sky('#e7f4e4'), sunC(100, 16, 6), spruce(10, 86, 70), spruce(26, 82, 54), spruce(100, 84, 64), spruce(114, 88, 72), rect(0, 84, 120, 28, W.grass, 0, null),
    path('M0 104 C30 98 70 98 120 102 L120 110 C70 106 30 106 0 112 Z', '#c9a874', null), ...[10, 20, 30].map((x, i) => ellipse(x, 106 - i * 0.6, 2, 1.2, '#a88a5a', null)),
    moving('vn-promenad', '0%{transform:translate(-22px,0)}100%{transform:translate(10px,0)}', { dur: 4 },
      fig(52, 108, 0.6, { top: HL, hs: 'long', face: 'grin', look: 1.5, hL: [-6, -24], hR: [10, -36], eR: [12, -42], fL: [-10, 0], fR: [10, 0] }),
      fig(72, 107, 0.6, { top: HL, hs: 'short', face: 'smile', look: -1.5, hL: [-10, -36], eL: [-12, -42], hR: [6, -24], fL: [-10, 0], fR: [10, 0] }),
      at(90, 106, 1, ellipse(0, -5, 7, 4, C.tan, C.ink, 1.1), circle(7, -9, 3.4, C.tan, C.ink, 1.1), line('M-5 -2 L-6 2 M5 -2 L6 2 M-7 -6 L-11 -10', C.ink, 1.4)))),
  // skogsväg: a wide gravel road with two wheel tracks and a grass strip, running into the forest
  'vildn.skogsväg': all(sky('#e7f4e4'), rect(0, 62, 120, 50, W.grass, 0, null), ...[6, 18, 30, 92, 104, 116].map((x, i) => spruce(x, 66 + (i % 2) * 4, 46 + (i % 3) * 6)),
    path('M18 112 L50 62 L70 62 L102 112 Z', '#d8c08e', C.ink, 1.4), path('M52 112 L58 62 L62 62 L68 112 Z', '#8fbf6c', null), ...[[34, 100], [44, 86], [80, 96], [74, 80], [40, 106], [86, 106]].map(([x, y]) => circle(x!, y!, 1.2, '#a88a5a', null)),
    line('M18 112 L50 62 M102 112 L70 62', HL, 2.4), spruce(40, 64, 26), spruce(80, 64, 26)),
  // frisk luft: outside by the trees she breathes in deeply, arms wide – fresh air swirls in, the stuffy grey window is behind her
  'vildn.frisk-luft': all(sky('#e7f4e4'), faded(rect(4, 20, 30, 40, '#ddd', 2, C.ink, 1.4), rect(9, 26, 20, 16, '#bbb', 1, C.ink, 1), line('M12 34 l4 -3 l4 3 l4 -3', C.ink, 1)), spruce(100, 100, 70), spruce(112, 104, 56), rect(0, 100, 120, 12, W.grass, 0, null),
    fig(62, 108, 0.95, { top: HL, hs: 'long', face: 'closed', hL: [-26, -62], hR: [26, -62], eL: [-18, -56], eR: [18, -56] }),
    waIn('vn-luft', 20, 0, line('M98 30 C88 24 82 36 74 32', '#4fb0d8', 2.2), line('M100 46 C90 40 84 50 72 44', '#4fb0d8', 2.2), leaf(96, 24, 20, C.green, 0.8), leaf(102, 52, -10, C.green, 0.8))),
  // trädstam: one big pine – the trunk between the roots and the branches is outlined in orange
  'vildn.trädstam': all(sky('#eef6e8'), rect(0, 98, 120, 14, W.grass, 0, null), path('M30 22 C20 6 100 2 92 24 C104 30 96 46 82 42 C76 52 44 52 38 42 C22 46 18 30 30 22 Z', '#5f9a5a', C.ink, 1.6),
    line('M52 98 C44 102 38 106 32 108 M68 98 C76 102 84 106 90 108', C.grey, 3), rect(50, 40, 20, 60, '#b5733f', 3, HL, 3.2), line('M56 50 L56 60 M63 66 L63 78 M57 84 L57 92', '#7a4a26', 1.4), line('M60 44 L44 32 M60 46 L78 34', '#7a4a26', 3)),
  // kliva över: a fallen log across the path – her leg swings up and over it
  'vildn.kliva-över': all(sky('#e7f4e4'), spruce(12, 96, 60), spruce(110, 96, 64), rect(0, 96, 120, 16, W.grass, 0, null), path('M30 112 L42 96 L80 96 L92 112 Z', '#c9a874', null), log(60, 104, 54, 6),
    moving('vn-kliva', '0%,10%{transform:translate(-26px,0)}55%,100%{transform:translate(0,0)}', { dur: 3 }, fig(60, 110, 0.8, { top: HL, hs: 'short', fL: [-8, 0], fR: [24, -22], kR: [12, -36], hL: [-18, -36], hR: [16, -40] }))),
  // dunge: in the middle of an open meadow a small group of birches stands together
  'vildn.dunge': all(sky('#e8f5fb'), rect(0, 74, 120, 38, W.grass, 0, null), faded(...[4, 12, 20, 100, 108, 116].map((x) => spruce(x, 76, 26))), ellipse(60, 96, 30, 6, '#86bd6a', null),
    birch(44, 96, 46, '#f0a050'), birch(56, 98, 54, HL), birch(68, 96, 48, '#f0a050'), birch(78, 98, 40, '#f0a050'), ...[[18, 102], [96, 104], [30, 92], [104, 88]].map(([x, y]) => circle(x!, y!, 1.6, C.yellow, null))),
  // snår: a dense tangle of bushes and small trees, branches criss-crossing, a hare peeks out
  'vildn.snår': all(sky('#eef6e8'), rect(0, 100, 120, 12, W.grass, 0, null), bush(30, 82, 22, '#4f8a42'), bush(84, 80, 24, '#5a9a4a'), bush(58, 70, 22, '#467f3a'),
    moving('vn-snar', '0%,100%{transform:translate(0,0)}50%{transform:translate(2px,-1px)}', { dur: 2.2 }, line('M12 100 L30 52 M26 100 L48 50 M40 100 L22 58 M60 100 L76 46 M74 100 L58 48 M90 100 L108 56 M104 100 L84 50 M50 100 L66 60', '#5a3e28', 2), line('M20 70 L100 64 M14 86 L106 82', '#5a3e28', 1.4)),
    at(60, 96, 1, ellipse(0, 0, 7, 5, C.tan, C.ink, 1.1), ellipse(-2, -9, 2, 6, C.tan, C.ink, 1), ellipse(3, -9, 2, 6, C.tan, C.ink, 1), circle(-2, -1, 1, C.ink, null), circle(3, -1, 1, C.ink, null))),
  // ta sig fram: he pushes the branches apart with both arms and works his way forward through the thicket
  'vildn.ta-sig-fram': all(sky('#eef6e8'), rect(0, 100, 120, 12, W.grass, 0, null), bush(22, 78, 22, '#4f8a42'), bush(98, 78, 22, '#4f8a42'),
    moving('vn-fram', '0%{transform:translate(-14px,0)}100%{transform:translate(4px,0)}', { dur: 3.4 }, fig(58, 108, 0.82, { top: HL, hs: 'cap', face: 'worried', pack: C.green, hL: [-22, -50], hR: [24, -52], eL: [-16, -42], eR: [18, -42], fL: [-10, 0], fR: [10, 0] })),
    line('M30 50 C40 46 44 54 40 64 M90 46 C80 44 76 54 80 64 M28 70 L42 76 M92 68 L78 76', '#5a3e28', 2.2), leaf(38, 48, 30, '#5a9a4a'), leaf(84, 46, -30, '#5a9a4a'), leaf(30, 68, 0, '#5a9a4a'), leaf(90, 66, 10, '#5a9a4a')),
  // djurspår: a line of hoof prints leads across the snow towards the trees
  'vildn.djurspår': all(sky('#e6eef5'), faded(spruce(20, 56, 40), spruce(98, 56, 44), spruce(110, 58, 36)), rect(0, 54, 120, 58, W.snow, 0, null), line('M0 54 L120 54', C.grey2, 1.2),
    ...[[24, 104, 1.2], [40, 94, 1.1], [52, 84, 1], [64, 76, 0.9], [74, 68, 0.8], [82, 62, 0.7]].map(([x, y, s], i) => at(x!, y!, s!, g(`rotate(${-30 + i * 2})`, path('M-3.6 -6 C-5 -2 -4.6 4 -1.2 5 L-0.6 -5 Z', HL, C.ink, 0.9), path('M3.6 -6 C5 -2 4.6 4 1.2 5 L0.6 -5 Z', HL, C.ink, 0.9))))),
  // rensa tankarna: the cloud of worries (clock, letter, list) drifts away from her head – what is left is calm and a tree
  'vildn.rensa-tankarna': all(sky('#e7f4e4'), rect(0, 102, 120, 10, W.grass, 0, null), spruce(14, 104, 50), spruce(108, 104, 56), fig(60, 108, 0.82, { top: HL, hs: 'long', face: 'closed', hL: [-14, -30], hR: [14, -30] }),
    moving('vn-rensa', '0%,15%{transform:translate(0,0);opacity:1}80%,100%{transform:translate(40px,-14px);opacity:0}', { dur: 3.6 }, faded(cloudC(90, 22, 1.1, '#ddd'), circle(84, 22, 4, C.white, C.ink, 1), line('M84 22 L84 19 M84 22 L86 23', C.ink, 1), rect(92, 18, 8, 6, C.white, 1, C.ink, 1), line('M78 16 L100 30', C.ink, 1, '2 2'))),
    path('M58 28 C50 28 46 20 52 16 C54 8 66 8 68 14 C74 14 76 24 68 26 Z', C.white, C.ink, 1.4), circle(62, 34, 1.6, C.white, C.ink, 1), circle(60, 40, 1.2, C.white, C.ink, 0.8), spruce(60, 25, 13, C.green)),
  // skogsbad: she stands quite still among tall trees with her eyes closed – she listens (notes), smells (scent lines) and breathes
  'vildn.skogsbad': all(sky('#e2f2df'), ...[10, 26, 94, 110].map((x, i) => spruce(x, 108, 90 - (i % 2) * 12, '#2f6e48')), rect(0, 104, 120, 8, W.moss, 0, null),
    line('M44 0 L54 104 M70 0 L64 104', '#fff6c8', 6), fig(60, 108, 0.86, { top: HL, hs: 'bun', face: 'closed', hL: [-20, -36], hR: [20, -36] }),
    moving('vn-bad', '0%,100%{transform:translate(0,0);opacity:.4}50%{transform:translate(0,-6px);opacity:1}', { dur: 3.2 }, line('M30 50 C34 46 30 42 34 38 M88 50 C92 46 88 42 92 38', '#7a9a5a', 1.8), at(34, 30, 0.7, path('M0 6 L0 -10 L8 -12 L8 4', 'none', C.navy, 2), ellipse(-2.5, 6, 3.4, 2.6, C.navy, null), ellipse(5.5, 4, 3.4, 2.6, C.navy, null)), at(90, 28, 0.7, path('M0 6 L0 -10 L8 -12 L8 4', 'none', C.navy, 2), ellipse(-2.5, 6, 3.4, 2.6, C.navy, null), ellipse(5.5, 4, 3.4, 2.6, C.navy, null)))),
};

// ── 4822 Fjällvandring ──
const stick = (x: number, y: number, len: number, deg = 10) => turn(x, y, deg, line(`M0 0 L0 ${len}`, C.dark, 1.8));
const cabin = (x: number, base: number, s = 1, smoke = true) => at(x, base, s, smoke ? line('M14 -42 C10 -50 18 -54 14 -62 M14 -62 C10 -68 16 -72 13 -78', C.grey, 2) : '', rect(10, -44, 7, 12, C.dark, 1, C.ink, 1.2),
  rect(-20, -26, 40, 26, '#9a3b2a', 1, C.ink, 1.6), path('M-24 -26 L0 -44 L24 -26 Z', '#5a5a52', C.ink, 1.6), rect(-14, -18, 9, 8, '#ffe9a8', 1, C.ink, 1), line('M-9.5 -18 L-9.5 -10 M-14 -14 L-5 -14', C.white, 1), rect(4, -18, 9, 18, C.brown, 1, C.ink, 1.2),
  line('M-20 -26 L-20 0 M20 -26 L20 0', C.white, 1.4));
const M2: Record<string, Svg> = {
  // fjällvandring: a hiker with a big pack and a stick walks over the open, treeless fell; snowy peaks behind
  'vildn.fjällvandring': all(sky(), fell(70, '#c7c39c'), snowCaps(70), rect(0, 74, 120, 38, '#b8b47e', 0, null), path('M10 112 C30 96 60 90 120 84', 'none', '#d8c08e', 4), ...[[16, 92], [96, 100], [30, 104]].map(([x, y]) => bush(x!, y!, 4, '#8a9a4a')),
    fig(64, 104, 0.82, { top: HL, hs: 'cap', pack: C.green, fL: [-10, 0], fR: [10, 0], hL: [-12, -26], hR: [16, -34] }), stick(77, 76, 32, -6)),
  // fjällstuga: a small red cabin with a chimney that smokes, alone by a lake below the fells
  'vildn.fjällstuga': all(sky(), fell(66), snowCaps(66), rect(0, 70, 120, 42, '#b8b47e', 0, null), ellipse(90, 98, 26, 7, W.water, C.ink, 1.2), cabin(42, 100, 1.1), bush(14, 104, 5, '#8a9a4a'), rect(4, 100, 30, 0.1, 'none', 0, null)),
  // stugvärd: at the cabin door the host (keys in hand) welcomes a tired hiker who has just arrived
  'vildn.stugvärd': all(sky(), fell(56), rect(0, 60, 120, 52, '#b8b47e', 0, null), rect(4, 30, 56, 82, '#9a3b2a', 1, C.ink, 1.6), path('M0 30 L32 10 L64 30 Z', '#5a5a52', C.ink, 1.6), rect(20, 60, 22, 52, '#ffe9a8', 1, C.ink, 1.6),
    fig(34, 110, 0.78, { top: HL, hs: 'bun', face: 'grin', hR: [20, -40], eR: [14, -44] }), at(52, 76, 1, circle(0, 0, 3, 'none', C.gold, 1.6), line('M2 2 L6 6 L8 4', C.gold, 1.6)),
    fig(86, 110, 0.8, { top: C.green, hs: 'cap', pack: C.navy, face: 'smile', hL: [-18, -42], eL: [-14, -46], fL: [-8, 0], fR: [8, 0] })),
  // torkrum: a warm room – wet socks, a jacket and gloves hang on lines and drip; boots stand by the heater
  'vildn.torkrum': all(rect(0, 0, 120, 112, '#efe2cc', 0, null), line('M4 18 L116 18 M4 46 L116 46', C.dark, 1.4),
    ...[[14, 18, C.red], [30, 18, C.navy], [46, 18, C.green], [96, 18, C.purple], [108, 18, C.red]].map(([x, y, col]) => all(path(`M${x} ${y} L${+x! + 6} ${y} L${+x! + 6} ${+y! + 14} L${+x! + 10} ${+y! + 18} L${+x! + 4} ${+y! + 20} L${x} ${+y! + 14} Z`, col as string, C.ink, 1.2), drop(+x! + 4, +y! + 26, 0.6))),
    path('M58 18 L82 18 L86 40 L80 40 L80 34 L60 34 L60 40 L54 40 Z', HL, C.ink, 1.4), drop(70, 44, 0.7),
    ...[[18, 46], [34, 46], [94, 46]].map(([x, y]) => all(path(`M${x! - 5} ${y} L${x! + 5} ${y} L${x! + 4} ${y! + 12} L${x! - 4} ${y! + 12} Z`, C.yellow, C.ink, 1.2), drop(x!, y! + 18, 0.6))),
    rect(30, 84, 60, 24, C.white, 3, C.ink, 1.6), ...[38, 48, 58, 68, 78].map((x) => line(`M${x} 88 L${x} 104`, C.grey2, 2)),
    moving('vn-tork', '0%{transform:translate(0,4px);opacity:0}50%{opacity:1}100%{transform:translate(0,-8px);opacity:0}', { dur: 2 }, line('M44 78 C40 72 48 68 44 62 M60 78 C56 72 64 68 60 62 M76 78 C72 72 80 68 76 62', HL, 1.6)),
    path('M8 108 L8 94 L18 94 L20 108 Z', C.dark, C.ink, 1.2), path('M96 108 L96 94 L106 94 L108 108 Z', C.dark, C.ink, 1.2)),
  // fjällstation: manual track: one big resort with many functions – a large building whose rooms are shown as icons (reception bell, beds, restaurant, shop) and a trail post with a hiker leaving from it; beside it, small and grey, an ordinary fell cabin for size
  'vildn.fjällstation': all(sky(), fell(40), snowCaps(40), rect(0, 44, 120, 68, '#b8b47e', 0, null),
    rect(6, 22, 80, 64, '#e9dcc0', 3, HL, 2.6), path('M2 22 L46 6 L90 22 Z', '#5a5a52', C.ink, 1.6),
    ...[[8, 26], [46, 26], [8, 54], [46, 54]].map(([x, y]) => rect(x! + 2, y! + 2, 34, 24, C.white, 2, C.ink, 1.2)),
    at(27, 44, 1, path('M-8 2 C-8 -8 8 -8 8 2 Z', C.gold, C.ink, 1.2), rect(-10, 2, 20, 3, C.dark, 1, null), circle(0, -8, 1.6, C.gold, C.ink, 0.8)),
    at(65, 44, 1, rect(-12, -2, 24, 6, C.sky, 1, C.ink, 1), rect(-12, -7, 7, 5, C.white, 2, C.ink, 1), line('M-12 4 L-12 8 M12 4 L12 8', C.ink, 1.4)),
    at(27, 72, 1, ellipse(0, 2, 9, 3, C.white, C.ink, 1.1), line('M-14 -6 L-14 6 M-16 -6 L-16 -1 M-12 -6 L-12 -1 M14 -6 L14 6', C.ink, 1.2), ellipse(14, -4, 1.6, 3, C.grey2, C.ink, 0.8)),
    at(65, 72, 1, path('M-8 -4 L8 -4 L6 8 L-6 8 Z', HL, C.ink, 1.2), path('M-4 -4 C-4 -10 4 -10 4 -4', 'none', C.ink, 1.2)),
    line('M96 104 L96 60', C.brown, 2.4), path('M96 62 L112 62 L116 66 L112 70 L96 70 Z', C.yellow, C.ink, 1.2),
    moving('vn-stn', '0%{transform:translate(-8px,0)}100%{transform:translate(8px,0)}', { dur: 3 }, at(104, 104, 1, circle(0, -20, 3, C.skin, C.ink, 1), rect(-3, -16, 6, 10, C.green, 1, C.ink, 1), rect(-6, -16, 4, 8, C.navy, 1, C.ink, 0.8), line('M-2 -6 L-4 0 M2 -6 L4 0', C.ink, 1.6))),
    faded(at(30, 108, 0.5, rect(-14, -18, 28, 18, '#9a3b2a', 1, C.ink, 1.6), path('M-18 -18 L0 -30 L18 -18 Z', '#5a5a52', C.ink, 1.6)))),
  // fjälltopp: the very top of the fell, with a cairn – a hiker cheers up there
  'vildn.fjälltopp': all(sky(), path('M0 112 L60 30 L120 112 Z', '#b8b47e', C.ink, 1.6), path('M48 46 L60 30 L72 46 L66 44 L60 50 L54 44 Z', W.snow, C.ink, 1.2), circle(60, 28, 14, 'none', HL, 3),
    path('M58 30 L62 30 L63 26 L57 26 Z', C.grey, C.ink, 1), fig(66, 30, 0.42, { top: C.green, hs: 'cap', hL: [-16, -64], hR: [16, -64], pack: C.navy }), cloudC(20, 30, 0.8), cloudC(100, 60, 0.7)),
  // uppstigning: the path climbs steeply – the hiker leans forward on the way up, the orange arrow points up the slope
  'vildn.uppstigning': all(sky(), path('M0 112 L0 104 L104 22 L120 22 L120 112 Z', '#b8b47e', C.ink, 1.6), path('M118 22 L104 22 L112 14 Z', W.snow, C.ink, 1), line('M8 96 L96 26', '#d8c08e', 4),
    fig(52, 64, 0.62, { top: C.green, hs: 'cap', pack: C.navy, face: 'worried', fL: [-10, 6], fR: [8, -6], hL: [-6, -24], hR: [18, -34] }), line('M40 98 L94 54', HL, 4), path('M98 50 L86 52 L94 62 Z', HL, C.ink, 1)),
  // nedstigning: the path goes steeply down – the hiker leans back on the way down, the orange arrow points down the slope
  'vildn.nedstigning': all(sky(), path('M0 22 L16 22 L120 104 L120 112 L0 112 Z', '#b8b47e', C.ink, 1.6), path('M2 22 L16 22 L8 14 Z', W.snow, C.ink, 1), line('M24 26 L112 96', '#d8c08e', 4),
    fig(68, 64, 0.62, { top: C.green, hs: 'cap', pack: C.navy, face: 'o', fL: [-8, -6], fR: [10, 6], hL: [-18, -34], hR: [6, -24] }), line('M26 54 L80 98', HL, 4), path('M84 102 L72 100 L80 90 Z', HL, C.ink, 1)),
  // höjdmeter: a mountain in profile with an orange bar from the foot to the top (how far up), the long way along the ground in grey
  'vildn.höjdmeter': all(sky('#f1f6f8'), path('M8 100 C30 96 50 40 70 30 C80 34 96 80 112 100 Z', '#c7c39c', C.ink, 1.6), line('M8 104 L112 104', C.grey, 2, '4 3'),
    line('M70 100 L70 34', HL, 3.4), path('M70 28 L65 37 L75 37 Z', HL, C.ink, 1), path('M70 104 L65 95 L75 95 Z', HL, C.ink, 1), line('M64 30 L76 30', HL, 2), num(92, 64, '600', 13, HL), fig(20, 100, 0.28, { top: C.green })),
  // snöfält: a big patch of snow on a green summer slope; flowers around it, two small hikers cross it
  'vildn.snöfält': all(sky(), path('M0 112 L0 60 C30 40 70 30 120 44 L120 112 Z', '#9ec27a', C.ink, 1.6), path('M24 82 C30 60 70 52 96 62 C104 74 90 92 60 94 C40 96 22 92 24 82 Z', W.snow, HL, 2.6),
    ...[[12, 100, C.yellow], [104, 98, C.pink], [16, 70, C.white], [110, 70, C.yellow], [40, 104, C.pink]].map(([x, y, c]) => circle(x as number, y as number, 2, c as string, C.ink, 0.8)), sunC(100, 14, 6), fig(50, 80, 0.32, { top: C.red, pack: C.navy }), fig(64, 78, 0.32, { top: C.green, pack: C.navy })),
  // fjällväder: on the same day the sun is suddenly gone – on the left sun, on the right dark cloud, snow and hard wind
  'vildn.fjällväder': all(rect(0, 0, 60, 112, '#dff0fa', 0, null), rect(60, 0, 60, 112, '#7d8796', 0, null), fell(84), rect(0, 88, 120, 24, '#b8b47e', 0, null), sunC(24, 22, 8),
    cloudC(92, 22, 1.3, C.grey), ...[[80, 40], [92, 50], [104, 42], [86, 60], [110, 58], [98, 70]].map(([x, y]) => circle(x!, y!, 2, C.white, null)), line('M64 36 L116 30 M66 48 L112 44 M70 60 L118 56', C.white, 1.6),
    fig(60, 106, 0.6, { top: HL, hs: 'hood', face: 'worried', pack: C.navy })),
  // fjällräddning: a rescue helicopter hovers over the snow; two rescuers carry a person on a stretcher
  'vildn.fjällräddning': all(sky('#e4eef5'), fell(70, '#e9eef2'), rect(0, 74, 120, 38, W.snow, 0, null),
    moving('vn-heli', '0%,100%{transform:translate(0,0)}50%{transform:translate(0,-3px)}', { dur: 1.4 }, at(64, 22, 1, line('M-30 -10 L30 -10', C.dark, 2), line('M0 -10 L0 -6', C.dark, 2), path('M-18 -6 C-22 4 -14 10 0 10 L16 10 C22 10 24 0 18 -6 Z', HL, C.ink, 1.6), path('M16 2 L40 0 L40 -4 L18 -4', HL, C.ink, 1.4), rect(-12, -3, 12, 7, '#bfe3f5', 2, C.ink, 1), line('M-12 14 L14 14 M-6 10 L-6 14 M8 10 L8 14', C.dark, 1.6))),
    fig(30, 106, 0.62, { top: C.red, hs: 'cap', hR: [16, -30] }), fig(92, 106, 0.62, { top: C.red, hs: 'cap', hL: [-16, -30] }), rect(38, 84, 46, 6, C.yellow, 2, C.ink, 1.4), ellipse(56, 82, 14, 4, C.navy, C.ink, 1), circle(72, 81, 4, C.skin, C.ink, 1)),
};

// ── 4823 Vistelse vid sjöar ──
const fish = (x: number, y: number, s = 1, col: string = '#7a9a6a', flip = false) => at(x, y, s, g(flip ? 'scale(-1 1)' : '', path('M-12 0 C-6 -7 6 -7 10 0 C6 7 -6 7 -12 0 Z', col, C.ink, 1.2), path('M10 0 L17 -5 L17 5 Z', col, C.ink, 1.2), circle(-7, -1.5, 1.2, C.ink, null), line('M-2 -5 L-2 5 M3 -5 L3 5', '#4a6a3a', 0.8)));
const float = (x: number, y: number, s = 1) => at(x, y, s, path('M-4 0 C-4 -6 4 -6 4 0 Z', C.red, C.ink, 1.1), path('M-4 0 C-4 6 4 6 4 0 Z', C.white, C.ink, 1.1), line('M0 -6 L0 -10', C.ink, 1));
const jetty = (x0: number, x1: number, y: number, col: string = '#c49a6c') => all(rect(x0, y - 4, x1 - x0, 6, col, 1, C.ink, 1.4), ...Array.from({ length: Math.floor((x1 - x0) / 12) }, (_, i) => line(`M${x0 + 6 + i * 12} ${y + 2} L${x0 + 6 + i * 12} ${y + 18}`, '#7a5a3a', 2.4)));
const rowboat = (x: number, y: number, s = 1, col: string = '#c0703a', oars = true) => at(x, y, s, oars ? line('M-10 -2 L-30 10 M8 -2 L28 10', '#a0673d', 2.2) : '', oars ? all(ellipse(-31, 11, 4, 1.8, '#a0673d', C.ink, 0.8), ellipse(29, 11, 4, 1.8, '#a0673d', C.ink, 0.8)) : '', path('M-26 -6 L26 -6 C24 2 18 6 0 6 C-18 6 -24 2 -26 -6 Z', col, C.ink, 1.6), line('M-22 -2 L22 -2', '#7a4a26', 1), line('M-6 -6 L-6 0 M10 -6 L10 0', '#7a4a26', 1.6));
const M3: Record<string, Svg> = {
  // napp: under the surface a fish bites the hook – the float is pulled down and rings spread on the water
  'vildn.napp.2': all(rect(0, 0, 120, 40, '#e6f3fa', 0, null), rect(0, 40, 120, 72, W.water, 0, null), line('M0 40 L120 40', C.ink, 1.2), line('M0 10 C30 4 60 4 74 30', C.brown, 2.6), line('M74 30 L76 40', C.ink, 0.8),
    moving('vn-napp', '0%,40%{transform:translate(0,-5px)}55%{transform:translate(0,4px)}70%{transform:translate(0,-1px)}85%,100%{transform:translate(0,3px)}', { dur: 2.4 }, float(76, 42, 1.2), line('M76 46 L76 80 C76 86 70 86 70 82', C.ink, 0.8), fish(84, 82, 1.1, HL)),
    ellipse(76, 40, 12, 2.4, 'none', HL, 1.4), ellipse(76, 40, 20, 3.6, 'none', HL, 1), ...[[20, 90], [40, 70]].map(([x, y]) => line(`M${x} ${y} C${x! + 4} ${y! - 6} ${x! + 8} ${y! + 6} ${x! + 12} ${y}`, '#a6d6ee', 1.6))),
  // sjöutsikt: from the kitchen window you look straight out over a lake with forest on the far shore
  'vildn.sjöutsikt': all(rect(0, 0, 120, 112, '#efe2cc', 0, null), rect(16, 12, 88, 64, '#dff0fa', 2, null), rect(16, 50, 88, 26, W.water, 0, null), ...[22, 34, 46, 78, 92].map((x) => spruce(x, 52, 16)), sunC(86, 26, 5),
    rect(16, 12, 88, 64, 'none', 2, HL, 4), line('M60 12 L60 76 M16 44 L104 44', '#e9dcc5', 0), rect(10, 76, 100, 6, C.tan, 1, C.ink, 1.4), path('M30 70 L34 76 L26 76 Z', C.green, C.ink, 1), at(84, 72, 1, path('M-5 -4 L5 -4 L4 4 L-4 4 Z', C.white, C.ink, 1.2)), rect(20, 82, 80, 30, '#d8c9ad', 0, null)),
  // badbrygga: a small wooden jetty for swimming, with a ladder into the lake and a towel on it
  'vildn.badbrygga': all(sky('#e6f3fa'), rect(0, 70, 120, 42, W.water, 0, null), path('M0 70 L0 58 C10 56 20 60 28 70 Z', W.grass, C.ink, 1.2), faded(spruce(108, 66, 30), spruce(98, 68, 24)),
    rect(20, 62, 74, 7, '#c49a6c', 1, HL, 2.4), ...[30, 50, 70, 88].map((x) => line(`M${x} 69 L${x} 92`, '#7a5a3a', 2.6)), line('M86 62 L86 90 M94 62 L94 90 M86 70 L94 70 M86 78 L94 78 M86 86 L94 86', C.silver, 1.8),
    path('M40 62 L56 62 L56 58 L40 58 Z', C.red, C.ink, 1), moving('vn-brygga', '0%{transform:translate(-8px,0)}100%{transform:translate(8px,0)}', { dur: 2.6 }, line('M4 80 l12 0 M34 96 l14 0 M66 84 l10 0 M100 100 l12 0', C.white, 1.6))),
  // ta ett dopp: he goes quickly down into the lake from the jetty and comes up again, splashing
  'vildn.ta-ett-dopp': all(sky('#e6f3fa'), rect(0, 64, 120, 48, W.water, 0, null), jetty(4, 44, 62), path('M16 58 L30 58 L30 55 L16 55 Z', C.red, C.ink, 1),
    moving('vn-dopp', '0%,20%{transform:translate(0,0)}40%{transform:translate(0,16px)}60%,100%{transform:translate(0,0)}', { dur: 2.6 }, fig(74, 100, 0.72, { top: HL, swim: true, hs: 'short', face: 'grin', hL: [-16, -60], hR: [16, -60], eL: [-14, -52], eR: [14, -52] })),
    rect(44, 70, 76, 42, W.water, 0, null), line('M54 70 C60 64 66 76 72 70 C78 64 84 76 92 70', C.white, 2), drop(56, 60, 0.8, '#bfe3f5'), drop(94, 58, 0.8, '#bfe3f5'), drop(66, 54, 0.7, '#bfe3f5')),
  // spegelblank: no wind at all – the forest, the sun and the sky are mirrored exactly in the lake
  'vildn.spegelblank': all(rect(0, 0, 120, 56, '#ffe7c2', 0, null), rect(0, 56, 120, 56, '#f2d3a8', 0, null), sunC(60, 30, 7), ...[10, 22, 34, 86, 98, 110].map((x, i) => spruce(x, 56, 30 + (i % 3) * 6, '#3c6a4a')),
    g('translate(0 112) scale(1 -1)', faded(sunC(60, 30, 7), ...[10, 22, 34, 86, 98, 110].map((x, i) => spruce(x, 56, 30 + (i % 3) * 6, '#3c6a4a')))), line('M0 56 L120 56', HL, 2)),
  // plaska: a child in the shallow water slaps the surface with both hands – drops fly
  'vildn.plaska': all(sky('#e6f3fa'), rect(0, 76, 120, 36, W.water, 0, null), rect(0, 104, 120, 8, W.sand, 0, null), fig(60, 112, 0.66, { top: HL, swim: true, hs: 'long', face: 'grin', hL: [-22, -26], hR: [22, -26], eL: [-16, -36], eR: [16, -36] }),
    rect(0, 92, 120, 12, W.water, 0, null), moving('vn-plask', '0%{transform:translate(0,10px) scale(.6);opacity:0}30%{opacity:1}100%{transform:translate(0,-6px);opacity:.9}', { dur: 1.2 }, drop(36, 74, 1, '#bfe3f5'), drop(28, 82, 0.9, '#bfe3f5'), drop(44, 70, 0.8, '#bfe3f5'), drop(84, 74, 1, '#bfe3f5'), drop(92, 82, 0.9, '#bfe3f5'), drop(76, 70, 0.8, '#bfe3f5')),
    line('M30 94 C36 90 42 98 48 94 M72 94 C78 90 84 98 90 94', C.white, 2)),
  // roddbåt: a small wooden boat with two oars on the lake – no motor
  'vildn.roddbåt': all(sky('#e6f3fa'), faded(spruce(10, 60, 24), spruce(22, 60, 30), spruce(100, 60, 26), spruce(112, 60, 22)), rect(0, 58, 120, 54, W.water, 0, null), rowboat(60, 80, 1.5, HL), line('M10 100 l14 0 M90 104 l16 0', C.white, 1.4)),
  // åra: one long oar, flat at one end, in orange – the boat it belongs to is grey
  'vildn.åra': all(sky('#e6f3fa'), rect(0, 70, 120, 42, W.water, 0, null), faded(rowboat(78, 84, 1, C.grey, false)), turn(50, 56, -30, rect(-2.4, -44, 4.8, 64, HL, 2, C.ink, 1.4), path('M-7 20 L7 20 L6 42 C3 46 -3 46 -6 42 Z', HL, C.ink, 1.6), rect(-3.4, -44, 6.8, 8, '#a0673d', 2, C.ink, 1))),
  // fiskekort: a permit card with a fish and a lake on it, held up next to a rod
  'vildn.fiskekort': all(sky('#eef6e8'), rect(0, 80, 120, 32, W.water, 0, null), turn(60, 52, -6, rect(-34, -22, 68, 44, C.white, 4, HL, 3), rect(-30, -18, 60, 12, W.water, 2, null), fish(-6, -12, 0.7, '#5a8a6a'), num(14, 14, '7', 14, C.navy), line('M-26 4 L0 4 M-26 12 L-6 12', C.grey, 2), circle(22, -2, 6, 'none', C.red, 1.6)),
    line('M98 112 L112 30', C.brown, 2.4), line('M112 30 L114 60', C.ink, 0.8)),
  // metspö: a simple rod with a line, a float and a hook, lying on the jetty next to a tin of worms
  'vildn.metspö': all(sky('#e6f3fa'), rect(0, 78, 120, 34, W.water, 0, null), jetty(0, 120, 76), line('M10 72 L108 22', HL, 3.2), line('M108 22 L110 50', C.ink, 0.9), float(110, 56, 1.2), line('M110 62 L110 70 C110 74 106 74 106 70', C.ink, 1),
    rect(14, 62, 14, 10, C.silver, 2, C.ink, 1.2), line('M18 62 C16 58 22 56 20 60 M24 62 C26 57 22 56 25 58', C.pink, 1.6)),
  // myggmedel: she sprays her arm – the mosquitoes turn away
  'vildn.myggmedel': all(sky('#eef6e8'), rect(0, 100, 120, 12, W.grass, 0, null), fig(40, 108, 0.86, { top: C.green, hs: 'long', bare: true, hL: [-24, -40], eL: [-18, -46], hR: [14, -46], eR: [14, -34] }),
    at(54, 66, 1, rect(-4, -10, 8, 18, HL, 2, C.ink, 1.4), rect(-2.6, -15, 5.2, 5, C.white, 1, C.ink, 1)), waIn('vn-spray', 8, 4, line('M58 52 C66 48 74 50 80 46 M58 56 C66 56 74 58 82 58', '#9fd3e8', 2, '2 3')),
    ...[[90, 40], [100, 58], [92, 74]].map(([x, y]) => all(at(x!, y!, 1, line('M-4 0 L4 0 M-2 0 L-4 4 M0 0 L0 4 M2 0 L4 4', C.ink, 1), ellipse(-3, -3, 3, 1.4, '#cfe3ef', C.ink, 0.6), ellipse(3, -3, 3, 1.4, '#cfe3ef', C.ink, 0.6), line('M-4 0 L-9 -1', C.ink, 0.8)), cross(x! + 10, y! - 6, 0.5)))),
};

// ── 4824 Skärgårdsutflykter ──
const boathouse = (x: number, base: number, s = 1, col: string = W.redHouse) => at(x, base, s, rect(-12, -22, 24, 22, col, 1, C.ink, 1.4), path('M-15 -22 L0 -34 L15 -22 Z', C.dark, C.ink, 1.4), rect(-6, -14, 12, 14, '#5a3e28', 1, C.ink, 1.2), line('M-12 -22 L-12 0 M12 -22 L12 0', C.white, 1.2));
const M4: Record<string, Svg> = {
  // innerskärgård: seen from above – the mainland on the left, then big green islands with houses close to it (orange), the small bare rocks far out in grey
  'vildn.innerskärgård': all(rect(0, 0, 120, 112, W.water, 0, null), path('M0 0 L26 0 C22 30 30 50 20 70 C14 90 24 100 18 112 L0 112 Z', '#8fbf6c', C.ink, 1.4), ...[[10, 30], [8, 70]].map(([x, y]) => house(x!, y!, 8, 6)),
    path('M34 20 C44 12 58 18 56 32 C54 44 40 44 36 36 C30 30 30 24 34 20 Z', '#8fbf6c', HL, 2.4), path('M38 62 C50 54 66 60 62 76 C58 88 42 86 38 78 C32 72 32 66 38 62 Z', '#8fbf6c', HL, 2.4), path('M60 40 C66 34 76 38 74 48 C72 54 62 54 60 48 Z', '#8fbf6c', HL, 2.4),
    house(46, 32, 7, 5), house(52, 74, 7, 5), spruce(42, 74, 9), spruce(66, 46, 8), spruce(48, 26, 8), faded(...[[96, 20, 6], [106, 44, 4], [92, 66, 5], [110, 86, 4], [98, 100, 3], [84, 90, 3]].map(([x, y, r]) => circle(x!, y!, r!, W.rock, C.ink, 1)))),
  // ångbåtsbrygga: the white archipelago boat lays to at the island's jetty, where people with bags wait by a little shed
  'vildn.ångbåtsbrygga': all(sky('#e6f3fa'), rect(0, 74, 120, 38, W.water, 0, null), path('M0 74 L0 56 C20 50 40 54 52 74 Z', W.grass, C.ink, 1.2), spruce(14, 58, 22), rect(26, 56, 14, 12, C.yellow, 1, C.ink, 1.2), path('M24 56 L33 50 L42 56 Z', C.dark, C.ink, 1),
    rect(20, 68, 50, 6, '#c49a6c', 1, HL, 2.4), ...[30, 46, 62].map((x) => line(`M${x} 74 L${x} 92`, '#7a5a3a', 2.4)), fig(50, 68, 0.3, { top: C.red }), fig(58, 68, 0.3, { top: C.green, hs: 'long' }), shipFerry(94, 84, 0.9)),
  // rökeri: a small red building with smoke from the chimney; inside, fish hang on racks over the fire
  'vildn.rökeri': all(sky('#e6f3fa'), rect(0, 96, 120, 16, W.grass, 0, null), rect(20, 40, 80, 58, W.redHouse, 1, C.ink, 1.6), path('M14 40 L60 16 L106 40 Z', C.dark, C.ink, 1.6), rect(78, 10, 10, 22, C.dark, 1, C.ink, 1.2),
    moving('vn-rok', '0%{transform:translate(0,6px);opacity:0}40%{opacity:1}100%{transform:translate(4px,-10px);opacity:0}', { dur: 2.6 }, line('M83 8 C78 2 88 -2 84 -8', C.grey, 3)),
    rect(32, 50, 56, 40, '#4a3a30', 2, C.ink, 1.4), line('M36 56 L84 56', C.silver, 1.6), ...[42, 54, 66, 78].map((x) => turn(x, 66, 90, fish(0, 0, 0.6, '#c99a4a'))), path('M48 90 L52 82 L56 88 L60 80 L64 88 L68 82 L72 90 Z', HL, C.ink, 1)),
  // vindskyddad: the wind (arrows) hits the rock and stops – behind it, in the cove, she sits calmly and the candle flame stands straight
  'vildn.vindskyddad': all(sky('#e6f3fa'), rect(0, 86, 120, 26, W.water, 0, null), path('M44 112 L44 50 C52 30 70 30 78 46 L84 112 Z', W.rock, C.ink, 1.6), path('M84 112 L84 92 C96 88 110 88 120 92 L120 112 Z', W.rock2, C.ink, 1.2),
    ...[38, 56, 74].map((y) => all(line(`M2 ${y} L30 ${y}`, C.grey, 2.4), path(`M30 ${y - 4} L38 ${y} L30 ${y + 4} Z`, C.grey, null))), fig(100, 92, 0.5, { top: HL, hs: 'long', face: 'smile', fL: [-10, 0], fR: [10, 0], hL: [-14, -36], hR: [14, -36] }),
    rect(86, 82, 4, 8, C.white, 1, C.ink, 0.8), path('M88 82 C86 78 88 74 88 72 C90 76 90 78 88 82 Z', C.yellow, C.ink, 0.8)),
  // kobbe: far out at sea, a tiny bare rock island – no trees, only a gull
  'vildn.kobbe': all(sky('#e6f3fa'), rect(0, 70, 120, 42, W.water, 0, null), path('M30 86 C34 66 52 58 66 62 C80 64 90 74 92 86 Z', W.rock, HL, 2.6), line('M44 72 L52 70 M66 70 L74 76', W.rock2, 1.6), at(64, 60, 1, ellipse(0, 0, 5, 3, C.white, C.ink, 1), circle(4, -3, 2.4, C.white, C.ink, 1), path('M6 -3 L9 -2 L6 -1.6 Z', C.yellow, null)),
    gull(24, 30), gull(96, 22), line('M10 96 l14 0 M90 100 l16 0 M50 104 l12 0', C.white, 1.4)),
  // naturhamn: a sheltered bay between two rocky islands – a boat lies there with a line to the rock and an anchor, but there is no jetty
  'vildn.naturhamn': all(sky('#e6f3fa'), rect(0, 60, 120, 52, W.water, 0, null), path('M0 60 L0 112 L30 112 C40 96 34 80 42 70 C30 62 14 60 0 60 Z', W.rock, C.ink, 1.4), path('M120 60 L120 112 L90 112 C80 96 86 80 78 70 C90 62 106 60 120 60 Z', W.rock, C.ink, 1.4), spruce(12, 66, 16), spruce(108, 66, 18),
    boat(60, 84, 1, HL), line('M60 78 L60 46', C.dark, 1.6), path('M60 48 L60 74 L76 74 Z', C.white, C.ink, 1.2), line('M40 82 L44 76', C.ink, 1), line('M38 72 L46 80', C.dark, 1), line('M74 90 L84 104', C.dark, 1, '2 2'), at(86, 106, 0.8, line('M0 -6 L0 6 M-5 3 C-5 7 5 7 5 3', C.dark, 1.6))),
  // gästhamn: a marina with many visiting boats at the pontoon, and a service house with a shower sign
  'vildn.gästhamn': all(sky('#e6f3fa'), rect(0, 66, 120, 46, W.water, 0, null), rect(0, 52, 44, 16, W.grass, 0, null), rect(6, 36, 30, 18, C.white, 1, C.ink, 1.4), path('M4 36 L21 28 L38 36 Z', HL, C.ink, 1.4),
    at(21, 44, 1, line('M-3 -4 L3 -4 L3 0', C.navy, 1.4), line('M-2 1 l-1 3 M0 1 l0 3 M2 1 l1 3', '#5aa7d6', 1.2)), rect(44, 70, 76, 5, '#c49a6c', 1, C.ink, 1.4),
    ...[54, 74, 94, 112].map((x, i) => all(boat(x, 86, 0.5, [C.white, C.sky, C.white, C.yellow][i]!), line(`M${x} 82 L${x} ${50 + (i % 2) * 6}`, C.dark, 1.2), line(`M${x} 82 L${x} 75`, C.ink, 0.8)))),
  // hamnkrog: a restaurant terrace by the harbour – tables with umbrellas, a plate of prawns, boats beyond
  'vildn.hamnkrog': all(sky('#e6f3fa'), rect(0, 54, 120, 22, W.water, 0, null), boat(58, 70, 0.6), line('M58 66 L58 40', C.dark, 1.2), path('M58 42 L58 64 L70 64 Z', C.white, C.ink, 1), rect(0, 76, 120, 36, '#c49a6c', 0, null), ...[4, 16, 28, 40, 52, 64, 76, 88, 100, 112].map((x) => line(`M${x} 76 L${x} 112`, '#a07a50', 1)),
    ...[[30, 86], [86, 86]].map(([x, y]) => all(line(`M${x} ${y! - 34} L${x} ${y! + 8}`, C.dark, 1.6), path(`M${x! - 20} ${y! - 30} L${x} ${y! - 40} L${x! + 20} ${y! - 30} Z`, x === 30 ? HL : C.white, C.ink, 1.4), rect(x! - 16, y!, 32, 4, C.white, 1, C.ink, 1.2), line(`M${x! - 12} ${y! + 4} L${x! - 12} ${y! + 22} M${x! + 12} ${y! + 4} L${x! + 12} ${y! + 22}`, C.dark, 1.6))),
    ellipse(30, 85, 8, 2.4, C.white, C.ink, 1), ...[-4, 0, 4].map((dx) => path(`M${30 + dx - 2} 84 C${30 + dx - 2} 80 ${30 + dx + 2} 80 ${30 + dx + 2} 84`, C.pink, C.ink, 0.6))),
  // sjöbod: a row of small red wooden boathouses right at the water, a boat in the open door
  'vildn.sjöbod': all(sky('#e6f3fa'), rect(0, 80, 120, 32, W.water, 0, null), rect(0, 66, 120, 14, W.rock, 0, null), boathouse(22, 82, 1.2, C.grey), boathouse(60, 82, 1.4, HL), boathouse(98, 82, 1.2, C.grey), at(60, 80, 0.5, rowboat(0, 0, 1, '#c0703a', false)),
    ...[10, 36, 46, 74, 86, 110].map((x) => line(`M${x} 82 L${x} 96`, '#7a5a3a', 2.2)), line('M8 104 l14 0 M80 106 l16 0', C.white, 1.4)),
};

// ── 4825 Stränder och bad ──
const beach = (y = 84) => all(sky('#e6f3fa'), rect(0, y - 26, 120, 26, W.water, 0, null), line(`M0 ${y - 4} C20 ${y - 8} 40 ${y} 60 ${y - 4} C80 ${y - 8} 100 ${y} 120 ${y - 4}`, W.foam, 3), rect(0, y - 2, 120, 114 - y, W.sand, 0, null));
const jelly = (x: number, y: number, s: number, col: string, long: boolean) => at(x, y, s, path('M-12 0 C-12 -14 12 -14 12 0 Z', col, C.ink, 1.4),
  long ? line('M-9 0 C-11 10 -6 18 -9 30 M-4 0 C-6 12 -1 20 -4 34 M2 0 C0 12 5 20 2 34 M8 0 C6 10 11 18 8 30', col, 1.6) : line('M-8 0 C-9 4 -7 6 -8 8 M0 0 C-1 4 1 6 0 8 M8 0 C7 4 9 6 8 8', col, 1.4),
  long ? '' : all(circle(-4, -5, 2, 'none', '#b07ab0', 1), circle(4, -5, 2, 'none', '#b07ab0', 1)));
const M5: Record<string, Svg> = {
  // badtemperatur: a thermometer stands in the water, half under the surface – it shows how warm the water is
  'vildn.badtemperatur': all(sky('#e6f3fa'), rect(0, 60, 120, 52, W.water, 0, null), line('M0 60 C20 56 40 64 60 60 C80 56 100 64 120 60', W.foam, 2.4), thermo(60, 92, 20, HL, 1.6),
    rect(0, 76, 120, 36, W.water, 0, null), g('opacity="0.55"', thermo(60, 92, 20, HL, 1.6)), num(92, 52, '19°', 14, HL), circle(22, 62, 4.4, C.skin, C.ink, 1.2), path('M17.6 61 C17.6 55 26.4 55 26.4 61', C.hair, C.ink, 1), line('M14 64 C18 61 26 61 30 64', C.white, 1.4)),
  // badkruka: she stands at the edge hugging herself and shivering, one toe in the cold water – her friend already swims and waves
  'vildn.badkruka': all(beach(90), fig(84, 96, 0.42, { top: C.green, swim: true, hL: [-14, -66], hR: [14, -40] }), rect(56, 76, 64, 12, W.water, 0, null), line('M60 76 C68 72 76 80 84 76 C92 72 100 80 108 76', C.white, 1.4),
    moving('vn-kruka', '0%,100%{transform:translate(0,0)}25%,75%{transform:translate(-1.6px,0)}50%{transform:translate(1.6px,0)}', { dur: 0.5 }, fig(32, 110, 0.8, { top: HL, swim: true, hs: 'long', face: 'worried', hL: [8, -40], hR: [-8, -40], eL: [-10, -34], eR: [10, -34], fR: [12, -4] })),
    line('M10 48 L14 52 M8 58 L13 58 M52 48 L48 52 M54 58 L49 58', '#5aa7d6', 1.6)),
  // hoppa i: from the end of the jetty he jumps out and down into the lake
  'vildn.hoppa-i': all(sky('#e6f3fa'), rect(0, 70, 120, 42, W.water, 0, null), jetty(0, 40, 68),
    moving('vn-hopp', '0%,10%{transform:translate(-30px,6px)}45%{transform:translate(-6px,-14px)}75%,100%{transform:translate(0,0)}', { dur: 2.4 }, turn(70, 52, 20, fig(0, 20, 0.6, { top: HL, swim: true, hs: 'short', face: 'grin', hL: [-14, -74], hR: [14, -74], fL: [-6, 0], fR: [8, -6], kR: [6, -14] }))),
    line('M60 84 C66 80 74 88 80 84', C.white, 2), line('M66 86 L62 78 M74 86 L78 78 M70 86 L70 76', '#bfe3f5', 1.6)),
  // badvett: a sign with two rules – swim together with someone (green tick), never jump into water you do not know (red cross)
  'vildn.badvett': all(sky('#e6f3fa'), rect(0, 86, 120, 26, W.water, 0, null), line('M60 76 L60 112', C.brown, 4), rect(8, 14, 104, 62, C.white, 4, HL, 3),
    rect(14, 38, 44, 24, W.water, 2, null), circle(28, 40, 4, C.skin, C.ink, 1), circle(42, 40, 4, C.skin, C.ink, 1), line('M22 46 C28 42 34 50 40 46 C44 44 48 48 52 46', C.white, 1.4), check(36, 26, 0.8),
    rect(64, 38, 44, 24, W.water, 2, null), path('M74 62 C78 54 92 54 96 62 Z', W.rock, C.ink, 1), turn(86, 32, 160, line('M0 0 L0 12 M0 2 L-5 8 M0 2 L5 8', C.ink, 1.6), circle(0, -3, 3, C.skin, C.ink, 1)), cross(86, 26, 0.9)),
  // simkunnig: can swim: he crawls safely far out in deep water past the buoys (tick); grey, a person stays at the edge in armbands and does not dare
  'vildn.simkunnig': all(sky('#e6f3fa'), rect(0, 50, 120, 62, W.deep, 0, null), line('M0 50 C20 46 40 54 60 50 C80 46 100 54 120 50', W.foam, 2.4), ...[48, 64, 80].map((x) => circle(x, 52, 3, C.yellow, C.ink, 1)), line('M48 52 L80 52', C.ink, 0.8, '2 2'),
    moving('vn-sim', '0%{transform:translate(-10px,0)}100%{transform:translate(6px,0)}', { dur: 2.6 }, at(92, 70, 0.8, ellipse(0, 4, 24, 6, HL, C.ink, 1.4), circle(-24, 0, 6.5, C.skin, C.ink, 1.2), path('M-30 -2 C-30 -10 -18 -10 -18 -2', C.hair, C.ink, 1), limb([-14, 2], [-28, -12], C.skin, [-20, -14], 4.6), limb([14, 4], [28, 10], C.skin, undefined, 4.6))), check(100, 30, 1),
    rect(0, 66, 30, 46, '#c49a6c', 0, C.ink, 1.4), faded(fig(16, 66, 0.5, { swim: true, face: 'worried', hL: [-12, -36], hR: [12, -36] }), circle(7, 47, 3.4, C.orange, C.ink, 1), circle(25, 47, 3.4, C.orange, C.ink, 1))),
  // parasoll: a big striped umbrella stands in the sand and makes a round shadow
  'vildn.parasoll': all(beach(70), ellipse(60, 100, 34, 6, '#d7bd85', null), line('M60 40 L62 102', C.dark, 2.4), path('M24 44 C30 22 90 22 96 44 Z', HL, C.ink, 1.6), path('M42 44 C46 26 54 24 60 25 C66 24 74 26 78 44 Z', C.white, C.ink, 1.2), path('M54 44 C56 30 58 26 60 25 C62 26 64 30 66 44 Z', HL, C.ink, 1)),
  // solstol: an empty deckchair with striped cloth on the sand
  'vildn.solstol': all(beach(70), line('M40 104 L76 56 M50 104 L84 76 M80 104 L60 80', C.brown, 3), path('M44 98 L74 60 L80 64 L56 100 Z', HL, C.ink, 1.4), line('M52 88 L60 92 M58 80 L66 84 M64 72 L72 76', C.white, 2.4)),
  // sandslott: a castle of wet sand with towers, a bucket and a spade beside it
  'vildn.sandslott': all(beach(64), path('M30 100 L30 70 L36 70 L36 66 L40 66 L40 70 L46 70 L46 80 L74 80 L74 70 L80 70 L80 66 L84 66 L84 70 L90 70 L90 100 Z', '#e0b56a', C.ink, 1.6), path('M54 80 L54 64 L66 64 L66 80 Z', '#e0b56a', C.ink, 1.4), path('M52 64 L60 52 L68 64 Z', '#e0b56a', C.ink, 1.4), line('M60 52 L60 44', C.ink, 1), path('M60 44 L68 47 L60 50 Z', HL, null),
    rect(56, 88, 8, 12, '#a07a40', 2, C.ink, 1), path('M96 104 L98 86 L110 86 L112 104 Z', C.sky, C.ink, 1.4), line('M14 84 L22 102', C.red, 2.4), path('M20 98 L26 104 L20 108 L16 102 Z', C.red, C.ink, 1)),
  // uppblåsbar: a ring that is pumped full of air – the air arrows go in and it grows
  'vildn.uppblåsbar': all(beach(64), waGrow('vn-blas', ellipse(54, 94, 30, 10, HL, C.ink, 1.6), ellipse(54, 92, 13, 3.4, W.sand, C.ink, 1.2), line('M30 90 C40 86 46 86 50 88 M60 99 C70 100 78 98 82 94', C.white, 2)),
    rect(96, 84, 10, 22, C.navy, 2, C.ink, 1.4), line('M101 84 L101 72 M95 72 L107 72', C.ink, 2), line('M96 102 C90 104 88 100 84 96', C.ink, 1.4), waIn('vn-blas2', 10, 0, line('M78 82 L70 82 M74 78 L70 82 L74 86', C.sky, 2))),
  // brännmanet: a red jellyfish with very long tentacles – a zap where it touches a leg; the round, harmless one is grey with a tick
  'vildn.brännmanet': all(rect(0, 0, 120, 112, W.water, 0, null), line('M0 10 C20 6 40 14 60 10 C80 6 100 14 120 10', W.foam, 2.4), jelly(46, 44, 1.8, HL, true), limb([90, 30], [86, 104], C.skin, [92, 70], 7),
    path('M74 70 L80 66 L78 72 L84 70', C.yellow, C.ink, 1.2), faded(jelly(98, 100, 0.9, '#d8c2e8', false)), check(110, 84, 0.6)),
};

// ── 4826 Naturens årstider ──
const clockC = (x: number, y: number, r: number, hDeg: number, mDeg = 0, face: string = C.white): Svg => all(circle(x, y, r, face, C.ink, 1.6),
  line(`M${x} ${y} L${(x + Math.sin((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} ${(y - Math.cos((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} M${x} ${y} L${(x + Math.sin((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)} ${(y - Math.cos((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)}`, C.ink, 1.8), circle(x, y, 1.4, C.ink, null));
const icicles = (x0: number, x1: number, y: number) => all(...Array.from({ length: Math.floor((x1 - x0) / 7) }, (_, i) => path(`M${x0 + i * 7} ${y} L${x0 + i * 7 + 5} ${y} L${x0 + i * 7 + 2.5} ${y + 6 + (i % 3) * 3} Z`, '#dff3ff', C.ink, 0.8)));
const M6: Record<string, Svg> = {
  // vårvinter: deep snow everywhere, but a strong sun – she sits against the sunny wall in sunglasses, skis beside her, the icicles drip
  'vildn.vårvinter': all(sky('#cfeaff'), sunC(98, 18, 10), rect(0, 80, 120, 32, W.snow, 0, null), rect(4, 26, 56, 58, '#d8c9ad', 1, C.ink, 1.6), path('M0 26 L32 8 L64 26 Z', W.snow, C.ink, 1.6), icicles(4, 60, 26), drop(18, 44, 0.6), drop(39, 46, 0.6),
    fig(36, 100, 0.62, { top: HL, hs: 'cap', face: 'grin', fL: [-10, 0], fR: [16, 0], kL: [-12, -30], kR: [16, -30], hL: [-14, -30], hR: [18, -32] }), rect(30, 59.4, 12, 3.2, C.dark, 1.6, null),
    line('M78 108 L84 56 M86 108 L92 56', C.navy, 2.6), faded(spruce(104, 84, 22)), line('M0 80 L120 80', C.grey2, 1)),
  // skare: the snow seen in cross-section – a hard, shiny crust on top (orange) and soft snow under it; she walks on top and does not sink
  'vildn.skare': all(sky('#e6eef5'), rect(0, 62, 120, 50, '#e8f1f8', 0, null), ...[[12, 80], [30, 96], [52, 84], [74, 100], [96, 82], [108, 98], [20, 104], [64, 74], [86, 92]].map(([x, y]) => circle(x!, y!, 1.6, '#c4d8e8', null)),
    rect(0, 58, 120, 6, '#f6fbff', 0, HL, 2.4), waPulse('vn-skare', ...[16, 48, 80, 104].map((x) => sparkle(x, 56, 4, C.gold))), fig(60, 58, 0.5, { top: C.green, hs: 'cap', fL: [-8, 0], fR: [8, 0], hL: [-14, -26], hR: [14, -34] }), faded(spruce(108, 58, 30), spruce(12, 58, 26))),
  // snösmältning: in spring the last snow in the field shrinks, water runs off it into a growing stream; flowers come up
  'vildn.snösmältning': all(sky('#e2f1fb'), sunC(98, 18, 8), rect(0, 60, 120, 52, '#a3c97f', 0, null),
    moving('vn-smalt', '0%{transform:scale(1.25);opacity:1}100%{transform:scale(.85);opacity:.85}', { dur: 3.4, spin: true }, path('M20 82 C24 66 56 62 70 70 C80 76 74 90 56 92 C40 94 18 92 20 82 Z', W.snow, HL, 2.4)),
    path('M66 88 C78 92 82 100 96 104 C104 106 112 104 120 106 L120 112 L94 112 C84 108 74 100 62 94 Z', W.water, C.ink, 1), waIn('vn-smalt2', -10, -4, drop(78, 96, 0.7), drop(92, 102, 0.7)), ...[[14, 100], [36, 104], [100, 74]].map(([x, y]) => all(line(`M${x} ${y} L${x} ${y! - 6}`, C.green, 1.4), circle(x!, y! - 8, 2.4, C.white, C.ink, 0.8)))),
  // töväder: the thermometer shows just over zero, the eaves drip, the snow on the street is grey slush with puddles
  'vildn.töväder': all(sky('#c9d3dc'), cloudC(30, 16, 1, '#e3e7ea'), rect(0, 22, 76, 64, '#d8c9ad', 0, C.ink, 1.6), path('M0 22 L80 22 L80 16 L0 16 Z', W.snow, C.ink, 1.4), icicles(2, 78, 22), rect(14, 40, 18, 18, '#bfe3f5', 1, C.ink, 1.2), rect(44, 40, 18, 18, '#bfe3f5', 1, C.ink, 1.2),
    moving('vn-to', '0%{transform:translate(0,0);opacity:1}80%{transform:translate(0,40px);opacity:1}100%{transform:translate(0,48px);opacity:0}', { dur: 1.4 }, drop(9, 34, 0.6), drop(37, 36, 0.6), drop(65, 34, 0.6)),
    rect(0, 86, 120, 26, '#b9bfc4', 0, null), ellipse(36, 98, 18, 4, '#8fb0c8', C.ink, 1), ellipse(86, 104, 14, 3, '#8fb0c8', C.ink, 1), path('M0 92 C10 88 20 94 30 90 L30 96 L0 98 Z', '#e6e9ec', null),
    thermo(100, 74, 14, HL, 1.3), line('M90 56 L110 56', C.ink, 1.4), num(100, 30, '+2', 11, HL)),
  // spricka ut: on a birch twig the buds open and the first small, bright green leaves come out
  'vildn.spricka-ut': all(sky('#eef7e8'), line('M10 100 C40 84 70 70 110 40', '#6d5a4a', 3.4), line('M44 82 C46 70 52 62 60 58 M76 64 C84 60 88 50 96 48', '#6d5a4a', 2),
    ...[[60, 58, -30], [96, 48, -10], [110, 40, 20], [30, 92, -50]].map(([x, y, d], i) => all(ellipse(x!, y!, 2.6, 4, '#8a6a4a', C.ink, 0.8), moving(`vn-spr${i}`, '0%,15%{transform:scale(.1);opacity:0}70%,100%{transform:scale(1);opacity:1}', { dur: 3, spin: true }, leaf(x! - 5, y! - 6, d! - 20, '#9fdc6a', 1.2), leaf(x! + 5, y! - 6, d! + 20, '#9fdc6a', 1.2)))),
    circle(70, 70, 2.4, '#8a6a4a', C.ink, 0.8)),
  // sensommar: late August – a yellow field with round bales, ripe apples on the tree, the evening sun low and orange
  'vildn.sensommar': all(rect(0, 0, 120, 70, '#fde2b8', 0, null), circle(22, 58, 12, '#f6a64a', C.ink, 1.2), rect(0, 66, 120, 46, '#e6c45a', 0, null), line('M0 66 L120 66', C.ink, 1),
    ...[[46, 86], [70, 80], [92, 92]].map(([x, y]) => all(circle(x!, y!, 8, '#d8b04a', C.ink, 1.4), circle(x!, y!, 4, 'none', '#a88a3a', 1))),
    rect(98, 36, 5, 34, C.brown, 1, C.ink, 1.2), circle(100, 30, 18, '#6aa04a', C.ink, 1.4), ...[[92, 26], [106, 22], [98, 38], [110, 34], [88, 36]].map(([x, y]) => circle(x!, y!, 2.6, C.red, C.ink, 0.8)), leaf(80, 100, 30, C.yellow), leaf(110, 104, -20, C.yellow)),
  // höstrusk: grey sky, hard slanting rain and wind – his umbrella turns inside out, wet leaves fly
  'vildn.höstrusk': all(rect(0, 0, 120, 112, '#9aa4ae', 0, null), cloudC(30, 14, 1.4, '#7d8796'), cloudC(90, 18, 1.2, '#7d8796'), ...Array.from({ length: 14 }, (_, i) => line(`M${8 + i * 8} ${30 + (i % 3) * 8} l-8 14`, '#e1eef6', 1.4)),
    rect(0, 100, 120, 12, '#7a8a6a', 0, null), fig(60, 108, 0.72, { top: C.navy, hs: 'hood', face: 'worried', hR: [18, -60], eR: [14, -50] }), line('M73 64 L80 36', C.dark, 1.6), path('M64 28 C70 40 90 42 96 30 L88 36 L80 30 L72 36 Z', HL, C.ink, 1.4),
    leaf(24, 60, 40, '#c9a227'), leaf(100, 70, -20, '#b5452f'), leaf(14, 86, 10, '#c9a227'), ellipse(30, 106, 14, 2.4, '#8fa4b8', null)),
  // senhöst: November – bare trees, a pale grey sky, white frost on the grass and brown leaves on the ground
  'vildn.senhöst': all(rect(0, 0, 120, 112, '#d6dade', 0, null), circle(92, 22, 7, '#eef0f2', C.ink, 1), bareTree(28, 98, 70), bareTree(76, 98, 56), bareTree(104, 98, 40), rect(0, 96, 120, 16, '#9aaa8a', 0, null),
    ...Array.from({ length: 16 }, (_, i) => line(`M${4 + i * 7.4} 100 l1.4 -4`, C.white, 1.4)), ...[[18, 104], [44, 106], [66, 102], [90, 106]].map(([x, y], i) => leaf(x!, y!, i * 40, '#8a5a35', 0.9)), at(56, 40, 1, ellipse(0, 0, 6, 4, C.black, null), circle(5, -3, 2.6, C.black, null), path('M7 -3 L10 -2 L7 -1.6 Z', C.dark, null))),
  // höstmörker: already dark at four in the afternoon – the windows are lit, the street lamp is on, a walker wears a reflector
  'vildn.höstmörker': all(rect(0, 0, 120, 112, W.night, 0, null), rect(0, 96, 120, 16, '#4a4f5c', 0, null), clockC(96, 22, 12, 120, 0), house(34, 96, 40, 34, '#7a4a3a', '#30333c'),
    line('M84 96 L84 46 L94 46', '#c0c6cc', 2.4), path('M90 46 L98 46 L96 50 L92 50 Z', '#c0c6cc', C.ink, 1), path('M94 50 L80 96 L108 96 Z', '#fff3b0', null), fig(94, 104, 0.5, { top: C.dark, hs: 'cap' }), circle(98, 84, 2.4, HL, C.ink, 0.8)),
};

// ── 4827 Naturupplevelsers sinnesintryck ──
const noteC = (x: number, y: number, s = 1, col: string = C.navy) => at(x, y, s, path('M0 6 L0 -10 L8 -12 L8 4', 'none', col, 2), ellipse(-2.5, 6, 3.4, 2.6, col, null), ellipse(5.5, 4, 3.4, 2.6, col, null));
const bird = (x: number, y: number, s = 1, col: string = '#8a6a4a', open = false) => at(x, y, s, ellipse(0, 0, 7, 5, col, C.ink, 1.1), circle(6, -4, 3.6, col, C.ink, 1.1), circle(7, -5, 0.8, C.ink, null), open ? path('M9.4 -5 L13 -6.4 L9.6 -3.6 L13 -2 L9.4 -2.6 Z', C.yellow, C.ink, 0.6) : path('M9.4 -5 L12.6 -4 L9.4 -3 Z', C.yellow, null), path('M-6 -1 L-12 -4 L-11 2 Z', col, C.ink, 1));
const boot = (x: number, y: number, s = 1, col: string = C.dark) => at(x, y, s, path('M-6 -22 L6 -22 L6 -6 L18 -2 L18 4 L-6 4 Z', col, C.ink, 1.4), line('M-6 0 L18 0', C.ink, 1));
const crunch = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, line('M-10 -2 L-16 -6 M-10 4 L-17 6 M10 -2 L16 -6 M10 4 L17 6 M0 -8 L0 -14', col, 1.8), path('M-6 0 L-3 -3 L0 0 L3 -3 L6 0', 'none', col, 1.4));
const M7: Record<string, Svg> = {
  // naturupplevelse: manual track: a picture series. 1 (small, grey): an ordinary day at the computer. 2 (big, colour): out on a mountain top she meets a huge view at sunrise and is overwhelmed. 3: back home she still smiles at the memory (thought bubble with the mountain and a heart)
  'vildn.naturupplevelse': all(rect(0, 0, 120, 112, C.white, 0, null),
    panel(2, 2, 38, 50, '#dcdcdc', C.grey, faded(rect(8, 30, 26, 4, C.brown, 1, C.ink, 1), rect(14, 16, 16, 12, C.dark, 1, C.ink, 1), person(21, 36, 3.6, C.navy, 'flat'), circle(30, 10, 4, C.white, C.ink, 0.8))),
    path('M42 26 L48 26 L48 22 L54 28 L48 34 L48 30 L42 30 Z', HL, null),
    panel(44, 2, 74, 78, '#ffe2b8', HL, circle(81, 46, 14, '#f6a64a', null), ...[0, 1, 2, 3, 4, 5, 6].map((i) => { const a = Math.PI + (i / 6) * Math.PI; return line(`M${(81 + Math.cos(a) * 18).toFixed(1)} ${(46 + Math.sin(a) * 18).toFixed(1)} L${(81 + Math.cos(a) * 30).toFixed(1)} ${(46 + Math.sin(a) * 30).toFixed(1)}`, '#f6a64a', 2); }),
      path('M44 64 L60 44 L70 54 L84 36 L100 56 L110 48 L118 58 L118 80 L44 80 Z', '#8a8f9a', C.ink, 1.2), path('M70 80 C74 70 82 66 90 66 C98 66 104 72 106 80 Z', '#5a5f6a', C.ink, 1.2),
      person(88, 54, 3.8, HL, 'wow'), line('M83 60 L76 50 M93 60 L100 50', C.skin, 2.6), line('M80 44 l-4 -4 M96 44 l4 -4 M88 42 l0 -6', C.yellow, 1.8)),
    path('M64 84 L60 92 L56 88 Z', HL, null), line('M70 82 C68 92 56 96 46 96', HL, 2.2),
    panel(2, 58, 40, 52, '#fdf3e6', C.ink, person(20, 92, 4, C.green, 'happy'), rect(2, 102, 40, 8, C.tan, 0, null),
      ellipse(26, 72, 12, 8, C.white, C.ink, 1), circle(16, 82, 1.6, C.white, C.ink, 0.8), path('M18 76 L24 68 L28 72 L32 66 L36 76 Z', '#8a8f9a', C.ink, 0.8),
      moving('vn-minne', '0%,100%{transform:translate(0,0)}50%{transform:translate(0,-2px)}', { dur: 2.4 }, path('M30 66 C28 64 25 66 30 70 C35 66 32 64 30 66 Z', C.red, C.ink, 0.8)))),
  // fågelkvitter: on a branch many small birds sing at the same time, notes everywhere
  'vildn.fågelkvitter': all(sky('#eef7e8'), line('M0 70 C40 60 80 64 120 54', '#6d5a4a', 4), leaf(20, 66, 20, '#8fc96b'), leaf(70, 58, -20, '#8fc96b'), leaf(104, 52, 10, '#8fc96b'),
    bird(26, 60, 1.1, '#c9a26a', true), bird(52, 56, 1.1, '#6a8ab0', true), bird(80, 54, 1.1, '#b07a4a', true), bird(104, 48, 1, '#9a9a5a', true),
    moving('vn-kvitt', '0%{transform:translate(0,6px);opacity:0}40%{opacity:1}100%{transform:translate(0,-6px);opacity:.8}', { dur: 1.8 }, noteC(36, 34, 0.7, HL), noteC(62, 28, 0.6, HL), noteC(90, 26, 0.7, HL), noteC(112, 22, 0.5, HL), noteC(18, 38, 0.5, HL))),
  // porla: a small stream runs between mossy stones in the forest – the water flows on with soft little sounds
  'vildn.porla': all(sky('#e2f2df'), spruce(12, 60, 40), spruce(108, 60, 44), rect(0, 56, 120, 56, W.moss, 0, null), path('M44 56 C40 70 30 80 20 112 L70 112 C70 90 66 72 60 56 Z', W.water, C.ink, 1.2),
    moving('vn-porla', '0%{transform:translate(0,-10px);opacity:0}30%{opacity:1}100%{transform:translate(-4px,14px);opacity:0}', { dur: 1.6 }, line('M50 62 C48 70 44 74 40 82 M58 66 C58 74 54 80 52 88 M44 86 C40 94 36 98 34 106', C.white, 2)),
    rockC(34, 92, 14, 8, W.rock), rockC(62, 80, 12, 7, W.rock), rockC(52, 104, 12, 6, W.rock2), at(84, 72, 1, path('M0 0 C4 -4 4 -10 0 -14 M6 2 C12 -4 12 -12 6 -18', 'none', HL, 1.8))),
  // prassla: walking through dry autumn leaves – a foot kicks them up and they rustle
  'vildn.prassla': all(sky('#fbefdc'), bareTree(100, 90, 50, '#8a6a4a'), rect(0, 86, 120, 26, '#c9a46a', 0, null), ...[[10, 96], [26, 104], [44, 98], [80, 102], [96, 96], [110, 106]].map(([x, y], i) => leaf(x!, y!, i * 50, ['#d9862a', '#b5452f', '#c9a227'][i % 3]!, 1.2)),
    limb([46, 40], [60, 90], C.navy, [50, 66], 7), boot(58, 94, 1, C.brown),
    moving('vn-prassla', '0%{transform:translate(0,14px) rotate(0);opacity:0}30%{opacity:1}100%{transform:translate(0,-6px);opacity:1}', { dur: 1.6 }, leaf(82, 74, 30, '#d9862a', 1.3), leaf(94, 66, -40, '#b5452f', 1.3), leaf(72, 62, 80, '#c9a227', 1.2), leaf(86, 54, 10, '#d9862a', 1.1)),
    at(100, 80, 1, line('M0 0 L6 -4 M2 6 L9 4 M-2 -6 L2 -12', HL, 1.6))),
  // knastra: a boot steps down on hard, frozen snow – crunch marks spring out round it
  'vildn.knastra': all(sky('#e6eef5'), rect(0, 80, 120, 32, W.snow, 0, null), ...[[14, 88], [30, 96], [96, 90], [108, 100], [80, 104]].map(([x, y]) => circle(x!, y!, 1.4, '#c4d8e8', null)),
    moving('vn-knastra', '0%{transform:translate(0,-18px)}40%,100%{transform:translate(0,0)}', { dur: 1.6 }, limb([50, 20], [54, 74], C.navy, [48, 50], 8), boot(54, 80, 1.3, C.dark)),
    appear('vn-knastra2', 30, crunch(62, 84, 1.4))),
  // brusa: big waves roll in and break on the rocks with white foam – a loud, steady sound
  'vildn.brusa': all(sky('#d8e4ec'), rect(0, 40, 120, 72, W.deep, 0, null), path('M80 112 L84 76 C92 66 108 66 120 72 L120 112 Z', W.rock, C.ink, 1.6),
    moving('vn-brusa', '0%{transform:translate(-20px,0)}100%{transform:translate(6px,0)}', { dur: 2 }, path('M0 70 C16 50 36 50 52 66 C58 56 70 54 76 62 L76 80 L0 80 Z', W.water, C.ink, 1.2), path('M40 62 C46 54 56 54 60 60 C64 52 74 52 80 60', 'none', C.white, 3)),
    path('M74 70 C78 58 88 54 92 62 C96 50 108 52 106 64', W.foam, C.ink, 1), circle(98, 50, 2, W.foam, null), circle(88, 46, 1.6, W.foam, null), circle(106, 44, 2, W.foam, null), line('M0 96 C20 90 40 100 60 94 C80 88 90 98 84 100', C.white, 2), at(14, 24, 1, path('M0 0 C4 -4 4 -10 0 -14 M6 2 C12 -4 12 -12 6 -18', 'none', HL, 1.8))),
  // gnistra: a field of fresh snow under the sun – thousands of small lights twinkle in it
  'vildn.gnistra': all(sky('#cfeaff'), sunC(96, 18, 9), rect(0, 54, 120, 58, W.snow, 0, null), faded(spruce(14, 56, 30), spruce(28, 56, 22)), line('M0 54 L120 54', C.grey2, 1),
    waPulse('vn-gnis', ...[[22, 70], [46, 64], [70, 76], [92, 66], [108, 80], [34, 90], [60, 98], [86, 94], [14, 104], [104, 104]].map(([x, y], i) => sparkle(x!, y!, i % 2 ? 4 : 6, i % 3 ? '#5aa7d6' : HL)))),
  // barrdoft: she holds a spruce twig to her nose, eyes closed – green scent lines rise from it
  'vildn.barrdoft': all(sky('#e2f2df'), spruce(100, 112, 90, '#2f6e48'), rect(0, 104, 120, 8, W.moss, 0, null), fig(46, 112, 0.92, { top: C.purple, hs: 'bun', face: 'closed', hR: [16, -66], eR: [16, -50] }),
    at(66, 46, 1, line('M-4 6 L14 -10', '#5a3e28', 1.6), ...[-2, 2, 6, 10].map((t) => line(`M${t} ${2 - t} l-4 -4 M${t} ${2 - t} l4 4`, '#2f7a4d', 1.6))),
    moving('vn-barr', '0%{transform:translate(8px,6px);opacity:0}40%{opacity:1}100%{transform:translate(-4px,-4px);opacity:0}', { dur: 2.2 }, line('M60 36 C56 32 60 28 56 24 M66 34 C62 30 66 26 62 22', HL, 1.8))),
  // havsluft: on the shore by the open sea he breathes in deeply – the wind from the sea brings fresh, salty air
  'vildn.havsluft': all(sky('#e6f3fa'), rect(0, 50, 120, 46, W.deep, 0, null), line('M10 62 l12 0 M40 70 l14 0 M74 60 l12 0', C.white, 1.4), rect(0, 94, 120, 18, W.rock, 0, null), gull(36, 22), gull(52, 30, 0.8),
    fig(92, 104, 0.82, { top: C.navy, hs: 'short', face: 'closed', hL: [-24, -56], hR: [24, -56], eL: [-18, -50], eR: [18, -50] }),
    waIn('vn-hav', -24, 0, line('M14 34 C30 28 46 40 66 34', HL, 2), line('M10 48 C28 42 46 54 70 46', HL, 2), circle(30, 38, 1.4, C.white, C.ink, 0.6), circle(52, 44, 1.4, C.white, C.ink, 0.6), circle(44, 30, 1.4, C.white, C.ink, 0.6))),
  // ljum: on a scale from cold (snowflake) to hot (sun) the marker stands in the middle – a mild summer evening, he sits out in a T-shirt
  'vildn.ljum': all(rect(0, 0, 120, 112, '#f7e3cf', 0, null), rect(10, 16, 100, 10, C.white, 5, C.ink, 1.4), rect(10, 16, 33, 10, '#bfdcf0', 5, null), rect(77, 16, 33, 10, '#f3b0a0', 5, null), rect(10, 16, 100, 10, 'none', 5, C.ink, 1.4),
    faded(at(8, 21, 1, line('M0 -6 L0 6 M-5 -3 L5 3 M-5 3 L5 -3', C.navy, 1.6)), sunC(114, 21, 3.4)), path('M60 30 L54 40 L66 40 Z', HL, C.ink, 1), rect(55, 12, 10, 18, 'none', 3, HL, 2.6),
    moonC(20, 52, 6), rect(0, 96, 120, 16, '#9bcf7f', 0, null), fig(60, 106, 0.66, { top: HL, bare: true, face: 'smile', hL: [-14, -26], hR: [14, -26] })),
  // fridfull: manual track: the same park bench twice. Top, grey: hunched, stressed, phone, clock, cars and noise. Below, in colour: the same person leans back with closed eyes and a smile, sun, birds and flowers – the feeling makes the difference, not water
  'vildn.fridfull': all(
    panel(4, 4, 112, 48, '#d6d6d6', C.grey, faded(rect(4, 40, 112, 12, '#999', 0, null), rect(10, 42, 18, 7, '#777', 2, C.ink, 1), rect(84, 44, 20, 7, '#777', 2, C.ink, 1), circle(98, 16, 7, C.white, C.ink, 1.2), line('M98 16 L98 11 M98 16 L102 18', C.ink, 1.2),
      bench(40, 36, 40), person(56, 20, 5.4, C.navy, 'stress'), rect(62, 28, 5, 8, C.dark, 1, C.ink, 0.8), line('M38 12 l-6 -4 M36 20 l-8 0 M78 10 l6 -4 M28 34 l-6 4', C.ink, 1.4), cross(14, 14, 0.7, C.dark))),
    panel(4, 58, 112, 50, '#fbe8d6', C.ink, rect(4, 96, 112, 12, '#a8d48a', 0, null), sunC(98, 70, 6), bench(40, 92, 40), person(58, 76, 5.4, HL, 'calm'),
      line('M50 86 L44 80 M66 86 L72 80', C.skin, 3), ...[[16, 100, C.yellow], [26, 104, C.pink], [90, 102, C.white], [104, 104, C.yellow]].map(([x, y, c]) => circle(x as number, y as number, 2, c as string, C.ink, 0.8)),
      at(28, 70, 1, line('M-4 0 Q-2 -2.6 0 0 Q2 -2.6 4 0', C.ink, 1.2)), at(80, 64, 1, line('M-4 0 Q-2 -2.6 0 0 Q2 -2.6 4 0', C.ink, 1.2)),
      moving('vn-frid', '0%,100%{transform:translate(0,0)}50%{transform:translate(0,-3px)}', { dur: 3.6 }, path('M74 74 C71 71 66 74 74 80 C82 74 77 71 74 74 Z', C.red, C.ink, 1)))),
};

export const WILDNATURE_MOTIFS: Record<string, Svg> = { ...M1, ...M2, ...M3, ...M4, ...M5, ...M6, ...M7 };
