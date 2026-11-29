/**
 * Kultur & fritid → Naturupplevelser & reseliv → Resmål & sevärdheter, 4831–4837 (0.66): historic sights, nature
 * reserves and national parks, museum visits, viewpoints, local food culture, hiking destinations and tourist
 * information – always from the visitor's side.
 * No letters that give away the word (digits, "?", "!" and simple signs are fine), no brands, no protected emblems.
 * Movement: `moving()`/`waIn()` move things with transform/opacity only; the base state is the poster frame.
 * The named part is orange (HL); grey is the reference.
 * Pairs that could be confused within a module get different kinds of picture: one walker arriving at a castle
 * (besöka) against a tourist kitted out with camera, map and sun hat (turist) and a flag-led group (guidad tur);
 * a famous tower that every head is thinking of next to a grey house nobody thinks of (berömd) against memories
 * that pop up round a delighted traveller (uppleva); a flat path with a child and a tick (lättvandrad) against a
 * steep scree slope with a sweating hiker (krävande) and a crowded trail with hearts beside an empty grey one
 * (populär); a spoon on its way to the mouth (smaka) against the flavours round a tongue (smak).
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, star, waPulse, type Svg } from './kit';
import { HL } from './people';

type Pt = [number, number];
const at = (x: number, y: number, s: number, ...k: Svg[]) => g(`translate(${x} ${y}) scale(${s})`, ...k);
const turn = (x: number, y: number, deg: number, ...k: Svg[]) => g(`translate(${x} ${y}) rotate(${deg})`, ...k);
const faded = (...k: Svg[]): Svg => `<g opacity="0.5" style="filter:grayscale(1)">${k.join('')}</g>`;
const num = (x: number, y: number, s: string, size: number, fill: string = C.ink) => `<text x="${x}" y="${y}" font-family="system-ui,sans-serif" font-weight="900" font-size="${size}" text-anchor="middle" fill="${fill}">${s}</text>`;
const check = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, circle(0, 0, 9, col, C.ink, 1.4), line('M-4.5 0 L-1 4 L5 -4', C.white, 2.6));
const cross = (x: number, y: number, s = 1, col: string = C.red) => at(x, y, s, line('M-6 -6 L6 6 M6 -6 L-6 6', col, 3.2));
const ground = line('M4 112 L116 112', C.grey2, 2);
const sky = (col = '#dff0fa') => rect(0, 0, 120, 112, col, 0, null);
/** Hidden at first, appears at `delay` % of the loop and stays (poster frame: visible). */
const appear = (name: string, delay: number, ...k: Svg[]) => moving(name, `0%,${delay}%{opacity:0}${delay + 12}%,100%{opacity:1}`, { dur: 3.6 }, ...k);
/** Slides in from (dx, dy) and rests (poster frame: at rest). */
const slide = (name: string, dx: number, dy: number, dur: number, ...k: Svg[]) => moving(name, `0%,12%{transform:translate(${dx}px,${dy}px)}60%,100%{transform:translate(0,0)}`, { dur }, ...k);

// ── People ──
type Face = 'smile' | 'flat' | 'sad' | 'open' | 'grin' | 'o' | 'think' | 'wow' | 'shut';
type Look = { top?: string; hair?: string; hs?: 'short' | 'long' | 'bun' | 'bald'; face?: Face; skin?: string; look?: number; beard?: boolean; hat?: string; sweat?: boolean };
/** A head (radius 10) centred on (0, 0). */
function headOnly(o: Look = {}): Svg {
  const skin = o.skin ?? C.skin, hair = o.hair ?? C.hair, lk = o.look ?? 0, f = o.face ?? 'smile';
  const mouth = f === 'smile' ? line('M-3.5 4 Q0 7 3.5 4', C.ink, 1.4) : f === 'flat' ? line('M-3 5 L3 5', C.ink, 1.4) : f === 'sad' ? line('M-3.5 6 Q0 3 3.5 6', C.ink, 1.4)
    : f === 'open' ? ellipse(0, 5, 2.8, 3.2, C.ink, null) : f === 'grin' || f === 'shut' ? path('M-4.5 3 Q0 9.5 4.5 3 Z', C.white, C.ink, 1.2) : f === 'o' ? circle(0, 5, 1.8, C.ink, null)
    : f === 'wow' ? ellipse(0, 5.2, 3, 3.8, C.ink, null) : line('M-2.4 5.2 L3 4.4', C.ink, 1.4);
  const brows = f === 'think' ? line('M-6 -4.6 L-2.5 -4.6 M2.5 -5.6 L6 -4.6', C.ink, 1.2) : f === 'sad' ? line('M-6 -3.4 L-2.5 -5 M6 -3.4 L2.5 -5', C.ink, 1.2) : f === 'wow' ? line('M-6.5 -6 Q-4 -8 -2 -6 M2 -6 Q4 -8 6.5 -6', C.ink, 1.2) : '';
  const eyes = f === 'shut' ? line(`M${-5 + lk} -0.5 Q${-3.6 + lk} -2.4 ${-2.2 + lk} -0.5 M${2.2 + lk} -0.5 Q${3.6 + lk} -2.4 ${5 + lk} -0.5`, C.ink, 1.3) : all(circle(-3.6 + lk, -0.5, f === 'wow' ? 1.7 : 1.3, C.ink, null), circle(3.6 + lk, -0.5, f === 'wow' ? 1.7 : 1.3, C.ink, null));
  return all(
    o.hs === 'long' ? path('M-10 -4 C-13 8 -12 15 -6 15 L-7 2 Z M10 -4 C13 8 12 15 6 15 L7 2 Z', hair, C.ink, 1.2) : '',
    circle(0, 0, 10, skin, C.ink, 1.6),
    o.hs === 'bun' ? circle(0, -11.5, 4, hair, C.ink, 1.2) : '',
    o.hs === 'bald' ? path('M-10 -1 C-11 -5 -9 -6 -8 -4 M10 -1 C11 -5 9 -6 8 -4', hair, C.ink, 1.2) : path('M-10 -1 C-11 -14 11 -14 10 -1 C6 -7 -6 -7 -10 -1 Z', hair, C.ink, 1.2),
    o.beard ? path('M-8 3 C-7 12 7 12 8 3 C5 8 -5 8 -8 3 Z', hair, C.ink, 1) : '',
    o.hat ? all(ellipse(0, -7, 16, 3.6, o.hat, C.ink, 1.4), path('M-8 -7 C-8 -17 8 -17 8 -7 Z', o.hat, C.ink, 1.4)) : '',
    eyes, brows, o.beard ? '' : mouth,
    o.sweat ? all(path('M12 -6 C10 -2 10 0 12 1 C14 0 14 -2 12 -6 Z', C.sky, C.ink, 0.8), path('M-12 -2 C-14 2 -14 4 -12 5 C-10 4 -10 2 -12 -2 Z', C.sky, C.ink, 0.8)) : '');
}
/** Head and shoulders; (x, y) = centre of the head, the bust ends at y + 30·s. */
const bust = (x: number, y: number, s: number, o: Look = {}): Svg => at(x, y, s, path('M-15 30 C-15 16 -9 12 0 12 C9 12 15 16 15 30 Z', o.top ?? C.sky, C.ink, 1.8), rect(-3, 7, 6, 7, o.skin ?? C.skin, 2, null), headOnly(o));
/** Sleeve with a round hand at the end; `mid` bends the arm at the elbow. */
const arm = (a: Pt, b: Pt, col: string = C.sky, mid?: Pt, skin: string = C.skin): Svg => {
  const d = `M${a[0]} ${a[1]} ${mid ? `L${mid[0]} ${mid[1]} ` : ''}L${b[0]} ${b[1]}`;
  return all(line(d, C.ink, 7.6), line(d, col, 5.2), circle(b[0], b[1], 3.8, skin, C.ink, 1.3));
};
type Fig = Look & { gy?: number; bot?: string; l?: Pt; r?: Pt; lm?: Pt; rm?: Pt; walk?: number; pack?: string; lean?: number; bend?: number };
/** A whole standing person, feet on (x, 112), about 80·s px tall. Hand points are relative to the feet. */
function fig(x: number, s: number, o: Fig = {}): Svg {
  const top = o.top ?? C.sky, bot = o.bot ?? C.navy, w = o.walk ?? 0, skin = o.skin ?? C.skin;
  const leg = (a: Pt, b: Pt) => all(line(`M${a[0]} ${a[1]} L${b[0]} ${b[1]}`, C.ink, 9), line(`M${a[0]} ${a[1]} L${b[0]} ${b[1]}`, bot, 6.4));
  const bend = o.bend ?? 0;
  const upper = all(
    o.pack ? all(rect(-19, -54, 12, 26, o.pack, 4, C.ink, 1.6), line('M-13 -50 L-13 -32', C.ink, 1)) : '',
    path('M-10 -50 C-11 -40 -10 -34 -9 -28 L9 -28 C10 -34 11 -40 10 -50 C6 -53 -6 -53 -10 -50 Z', top, C.ink, 1.8),
    o.pack ? line('M-9 -50 L-4 -34', C.ink, 2) : '',
    arm([-8, -47], o.l ?? [-13, -27], top, o.lm, skin), arm([8, -47], o.r ?? [13, -27], top, o.rm, skin),
    rect(-3, -56, 6, 6, skin, 2, null), at(0, -64, 0.95, headOnly(o)));
  return at(x, o.gy ?? 112, s, leg([-4, -30], [-4 - w, -1]), leg([4, -30], [4 + w, -1]), ellipse(-5 - w, 0, 5, 2.4, C.dark, null), ellipse(5 + w, 0, 5, 2.4, C.dark, null),
    bend ? g(`rotate(${bend} 0 -30)`, upper) : upper);
}
const bubble = (x: number, y: number, w: number, h: number, tail: Pt, ...k: Svg[]) => all(path(`M${x + w * 0.3} ${y + h} L${tail[0]} ${tail[1]} L${x + w * 0.55} ${y + h} Z`, C.white, C.ink, 1.6), rect(x, y, w, h, C.white, 8, C.ink, 1.8), rect(x + w * 0.3 + 1, y + h - 2.4, w * 0.25 - 2, 3.4, C.white, 0, null), ...k);
/** Thought bubble (little circles towards the head). */
const thought = (cx: number, cy: number, r: number, from: Pt, ...k: Svg[]) => all(circle(from[0], from[1], 1.8, C.white, C.ink, 1), circle((from[0] * 2 + cx) / 3, (from[1] * 2 + cy) / 3 + 2, 2.8, C.white, C.ink, 1.2), circle(cx, cy, r, C.white, C.ink, 1.6), ...k);
/** A small head with shoulders, for crowds. */
const head = (x: number, y: number, col: string, hair: string = C.hair, s = 1): Svg => at(x, y, s, path('M-8 12 C-8 5 -4 3 0 3 C4 3 8 5 8 12 Z', col, C.ink, 1.3), circle(0, -2, 5.4, C.skin, C.ink, 1.2), path('M-5.4 -3 C-5.6 -9 5.6 -9 5.4 -3 C3 -6 -3 -6 -5.4 -3 Z', hair, C.ink, 1));

// ── Things ──
const pine = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, rect(-1.6, -6, 3.2, 6, C.brown, 1, null), path('M0 -34 L-11 -6 L11 -6 Z', col, C.ink, 1.4), path('M0 -40 L-8 -20 L8 -20 Z', col, C.ink, 1.4));
const leafy = (x: number, y: number, s = 1, col = '#6fb27a') => at(x, y, s, rect(-2, -14, 4, 14, C.brown, 1, C.ink, 1), circle(0, -22, 12, col, C.ink, 1.4), circle(-7, -17, 7, col, null), circle(7, -17, 7, col, null));
const mountain = (x: number, y: number, w: number, h: number, col = '#8a9bb0', snow = true) => all(path(`M${x - w / 2} ${y} L${x} ${y - h} L${x + w / 2} ${y} Z`, col, C.ink, 1.6),
  snow ? path(`M${x - w * 0.12} ${y - h * 0.76} L${x} ${y - h} L${x + w * 0.12} ${y - h * 0.76} L${x + w * 0.05} ${y - h * 0.8} L${x} ${y - h * 0.74} L${x - w * 0.05} ${y - h * 0.8} Z`, C.white, C.ink, 1) : '');
const sunDisk = (x: number, y: number, r = 6) => all(...Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2; return line(`M${(x + Math.cos(a) * (r + 2)).toFixed(1)} ${(y + Math.sin(a) * (r + 2)).toFixed(1)} L${(x + Math.cos(a) * (r + 5)).toFixed(1)} ${(y + Math.sin(a) * (r + 5)).toFixed(1)}`, C.gold, 1.8); }), circle(x, y, r, C.yellow, C.ink, 1.4));
const bird = (x: number, y: number, s = 1, col: string = C.ink) => at(x, y, s, line('M-6 -2 Q-3 -5 0 0 Q3 -5 6 -2', col, 1.6));
const camera = (x: number, y: number, s: number): Svg => at(x, y, s, rect(-12, -8, 24, 16, C.dark, 3, C.ink, 1.4), rect(-6, -11, 8, 4, C.dark, 1, C.ink, 1.2), circle(1, 0, 5.4, C.grey2, C.ink, 1.4), circle(1, 0, 2.6, C.navy, null));
const flash = (x: number, y: number, s = 1) => at(x, y, s, path('M0 -7 L2 -2 L7 0 L2 2 L0 7 L-2 2 L-7 0 L-2 -2 Z', C.yellow, C.ink, 0.8));
const coin = (x: number, y: number, r = 6): Svg => all(circle(x, y, r, C.gold, C.ink, 1.4), circle(x, y, r * 0.6, 'none', '#b88a1e', 1));
const crenel = (x: number, y: number, w: number, col: string) => all(...Array.from({ length: Math.floor(w / 6) }, (_, i) => rect(x + i * 6, y - 5, 4, 5, col, 0.5, C.ink, 1.2)));
/** A stone castle: two towers and a gate. (x, y) = bottom left, width 60·s. */
const castle = (x: number, y: number, s = 1, col = '#c9c2b4') => at(x, y, s,
  rect(10, -38, 40, 38, col, 1, C.ink, 1.8), crenel(10, -38, 40, col), rect(0, -54, 14, 54, col, 1, C.ink, 1.8), crenel(0, -54, 14, col), rect(46, -54, 14, 54, col, 1, C.ink, 1.8), crenel(46, -54, 14, col),
  path('M22 0 L22 -16 C22 -26 38 -26 38 -16 L38 0 Z', C.dark, C.ink, 1.6), rect(4, -44, 6, 9, C.dark, 3, null), rect(50, -44, 6, 9, C.dark, 3, null), line('M7 -54 L7 -66', C.ink, 1.4), path('M7 -66 L17 -62 L7 -58 Z', C.red, C.ink, 1));
/** A Swedish country church (white walls, dark roof, tower). (x, y) = bottom left. */
const church = (x: number, y: number, s = 1) => at(x, y, s,
  rect(0, -34, 26, 34, C.white, 1, C.ink, 1.8), path('M-3 -32 L13 -54 L29 -32 Z', '#5a5f6b', C.ink, 1.6), path('M10 -54 L10 -64 L16 -64 L16 -54', C.white, C.ink, 1.4), path('M9 -64 L13 -82 L17 -64 Z', '#5a5f6b', C.ink, 1.4), line('M13 -82 L13 -90 M10 -87 L16 -87', C.ink, 1.6),
  rect(26, -26, 34, 26, C.white, 1, C.ink, 1.8), path('M24 -24 L43 -40 L62 -24 Z', '#5a5f6b', C.ink, 1.6), path('M9 0 L9 -12 C9 -18 17 -18 17 -12 L17 0 Z', C.brown, C.ink, 1.4),
  path('M34 -8 L34 -16 C34 -21 40 -21 40 -16 L40 -8 Z', '#bfe3f5', C.ink, 1.2), path('M48 -8 L48 -16 C48 -21 54 -21 54 -16 L54 -8 Z', '#bfe3f5', C.ink, 1.2));
const flag = (x: number, y: number, col: string = HL, h = 16) => all(line(`M${x} ${y} L${x} ${y - h}`, C.ink, 1.6), path(`M${x} ${y - h} L${x + 11} ${y - h + 4} L${x} ${y - h + 8} Z`, col, C.ink, 1.1));
/** A red wooden cottage (Swedish), (x, y) = bottom left, width 36·s. */
const cottage = (x: number, y: number, s = 1, roof = '#4a4a52', wall = '#b8432f') => at(x, y, s, rect(0, -22, 36, 22, wall, 1, C.ink, 1.6), path('M-3 -21 L18 -36 L39 -21 Z', roof, C.ink, 1.6),
  rect(5, -16, 8, 8, C.white, 1, C.ink, 1.2), rect(23, -16, 8, 8, C.white, 1, C.ink, 1.2), line('M9 -16 L9 -8 M5 -12 L13 -12 M27 -16 L27 -8 M23 -12 L31 -12', C.ink, 0.8), rect(15, -12, 6, 12, C.white, 1, C.ink, 1.2));
const frame = (x: number, y: number, w: number, h: number, inner: Svg) => all(rect(x, y, w, h, '#c99a4a', 2, C.ink, 1.6), rect(x + 3, y + 3, w - 6, h - 6, '#e7f1f6', 1, C.ink, 0.8), inner);
const pedestal = (x: number, w = 18, h = 26) => all(rect(x - w / 2, 112 - h, w, h, '#e9e4da', 1, C.ink, 1.6), rect(x - w / 2 - 2, 112 - h - 3, w + 4, 4, '#d8d1c3', 1, C.ink, 1.2));
const vase = (x: number, y: number, s = 1, col = '#4a7fb5') => at(x, y, s, path('M-5 -22 L5 -22 L4 -18 C12 -14 12 -2 6 0 L-6 0 C-12 -2 -12 -14 -4 -18 Z', col, C.ink, 1.4), line('M-8 -10 L8 -10', C.white, 1.4));
const plate = (x: number, y: number, r = 12) => all(ellipse(x, y, r, r * 0.36, C.white, C.ink, 1.4), ellipse(x, y, r * 0.66, r * 0.22, 'none', C.grey2, 1));
const crate = (x: number, y: number, w: number, fill: Svg) => all(fill, rect(x, y, w, 10, C.tan, 1, C.ink, 1.4), line(`M${x} ${y + 5} L${x + w} ${y + 5}`, C.brown, 1));
const awning = (x: number, y: number, w: number, c1: string, c2: string = C.white) => all(...Array.from({ length: Math.round(w / 6) }, (_, i) => path(`M${x + i * 6} ${y} L${x + i * 6 + 6} ${y} L${x + i * 6 + 6} ${y + 8} Q${x + i * 6 + 3} ${y + 11} ${x + i * 6} ${y + 8} Z`, i % 2 ? c2 : c1, C.ink, 0.9)));
const lattice = (x: number, top: number, bot: number, wt: number, wb: number) => {
  const out: Svg[] = [line(`M${x - wb / 2} ${bot} L${x - wt / 2} ${top} M${x + wb / 2} ${bot} L${x + wt / 2} ${top}`, C.brown, 3)];
  const n = 5;
  for (let i = 0; i < n; i++) {
    const y1 = bot - ((bot - top) * i) / n, y2 = bot - ((bot - top) * (i + 1)) / n, w1 = wb - ((wb - wt) * i) / n, w2 = wb - ((wb - wt) * (i + 1)) / n;
    out.push(line(`M${x - w1 / 2} ${y1} L${x + w2 / 2} ${y2} M${x + w1 / 2} ${y1} L${x - w2 / 2} ${y2} M${x - w2 / 2} ${y2} L${x + w2 / 2} ${y2}`, '#8a5a2b', 1.6));
  }
  return all(...out);
};
const book = (x: number, y: number, w: number, h: number, col: string, deg = 0, ...k: Svg[]): Svg => turn(x, y, deg, rect(-w / 2, -h / 2, w, h, col, 2, C.ink, 1.6), line(`M${-w / 2 + 3} ${-h / 2} L${-w / 2 + 3} ${h / 2}`, C.ink, 1), ...k);
const leaflet = (x: number, y: number, col: string, deg = 0) => turn(x, y, deg, rect(-7, -10, 14, 20, C.white, 1, C.ink, 1.2), rect(-5, -8, 10, 7, col, 1, null), line('M-5 2 L5 2 M-5 5 L4 5', C.grey, 1));
const pin = (x: number, y: number, col: string = HL) => all(path(`M${x} ${y} C${x - 6} ${y - 7} ${x - 6} ${y - 14} ${x} ${y - 14} C${x + 6} ${y - 14} ${x + 6} ${y - 7} ${x} ${y} Z`, col, C.ink, 1.2), circle(x, y - 9.5, 2.2, C.white, null));
const clock = (x: number, y: number, r: number) => all(circle(x, y, r, C.white, C.ink, 1.4), line(`M${x} ${y} L${x} ${y - r * 0.6} M${x} ${y} L${x + r * 0.5} ${y + 0.2}`, C.ink, 1.4));
const mapSheet = (x: number, y: number, w: number, h: number) => all(path(`M${x} ${y} L${x + w / 3} ${y + 3} L${x + (2 * w) / 3} ${y} L${x + w} ${y + 3} L${x + w} ${y + h + 3} L${x + (2 * w) / 3} ${y + h} L${x + w / 3} ${y + h + 3} L${x} ${y + h} Z`, '#f3ecd0', C.ink, 1.4),
  path(`M${x + 3} ${y + h * 0.6} C${x + w * 0.3} ${y + h * 0.3} ${x + w * 0.6} ${y + h * 0.9} ${x + w - 3} ${y + h * 0.4}`, 'none', C.red, 1.4, ), ellipse(x + w * 0.7, y + h * 0.7, w * 0.12, h * 0.12, C.sky, null));
const moose = (x: number, y: number, s = 1) => at(x, y, s, path('M-16 -14 C-16 -24 10 -26 12 -16 L12 -10 C12 -6 -16 -6 -16 -10 Z', '#6b4a32', C.ink, 1.4), line('M-13 -8 L-13 6 M-7 -8 L-7 6 M6 -8 L6 6 M10 -8 L10 6', '#4a3424', 2.6),
  path('M10 -20 L16 -30 L24 -28 L26 -22 L22 -18 L16 -18 Z', '#6b4a32', C.ink, 1.4), path('M14 -30 C10 -36 12 -40 16 -38 C18 -42 22 -40 20 -34 M18 -30 C22 -36 26 -36 26 -32', 'none', '#c9a86b', 2.2), circle(20, -26, 1, C.ink, null));
const fox = (x: number, y: number, s = 1) => at(x, y, s, path('M-10 -8 C-10 -14 6 -14 8 -8 L8 -4 L-10 -4 Z', C.orange, C.ink, 1.2), path('M-10 -8 C-18 -10 -22 -4 -16 -2 C-14 -4 -12 -5 -10 -5 Z', C.orange, C.ink, 1.2), circle(-17, -3, 1.6, C.white, null),
  path('M6 -10 L10 -18 L12 -12 L16 -10 L10 -6 Z', C.orange, C.ink, 1.2), line('M-7 -4 L-7 1 M-2 -4 L-2 1 M3 -4 L3 1 M7 -4 L7 1', C.ink, 1.6), circle(11, -11, 0.9, C.ink, null));
const hare = (x: number, y: number, s = 1) => at(x, y, s, ellipse(0, -5, 7, 5, '#b6a48c', C.ink, 1.2), circle(6, -10, 3.4, '#b6a48c', C.ink, 1.2), path('M5 -13 L4 -22 L7 -14 M7 -13 L9 -21 L9 -13', '#b6a48c', C.ink, 1), circle(-7, -5, 2, C.white, C.ink, 0.8), circle(7, -10.5, 0.7, C.ink, null));
const squirrel = (x: number, y: number, s = 1) => at(x, y, s, path('M-2 0 C-12 -2 -14 -16 -6 -18 C-10 -12 -6 -6 -2 -6 Z', '#b5562a', C.ink, 1), ellipse(2, -4, 4, 5, '#b5562a', C.ink, 1), circle(3, -11, 3, '#b5562a', C.ink, 1), path('M2 -13 L2 -16 L4 -13', '#b5562a', C.ink, 0.8));

// ── 4831 Historiska sevärdheter ──
const M1: Record<string, Svg> = {
  // besöka: someone with a bag walks up to the castle gate and arrives (moves in from the left, waves at the gate)
  'sevrd.besöka': all(sky(), sunDisk(18, 18, 6), castle(54, 112, 1.05), path('M0 112 L120 112 L120 116 L0 116 Z', '#a7c98c', null),
    slide('sv-besok', -40, 0, 3.2, fig(36, 0.62, { top: HL, hs: 'long', walk: 5, l: [-12, -26], r: [14, -64], rm: [16, -48], face: 'grin' }), rect(22, 90, 9, 10, C.brown, 2, C.ink, 1.2)),
    line('M44 104 L52 104 M46 108 L54 108', C.grey, 1.4), ground),
  // turist: one person kitted out for sightseeing – sun hat, camera round the neck, open map, rolling suitcase
  'sevrd.turist': all(sky(), sunDisk(102, 16, 6), fig(56, 1.02, { top: '#f0c94a', bot: C.tan, hat: C.white, face: 'grin', l: [-24, -46], lm: [-20, -34], r: [22, -46], rm: [18, -34] }),
    line('M51 64 L57 76 L63 64', C.ink, 1), camera(57, 76, 0.55), mapSheet(24, 56, 20, 16), mapSheet(78, 56, 20, 16),
    rect(92, 84, 18, 24, C.red, 3, C.ink, 1.6), line('M96 84 L96 76 L106 76 L106 84', C.ink, 1.8), circle(96, 110, 2.4, C.dark, null), circle(106, 110, 2.4, C.dark, null), ground),
  // kyrka: a white country church with its tower and cross, a few gravestones beside it
  'sevrd.kyrka': all(sky(), church(26, 108, 1.15), path('M0 108 L120 108 L120 112 L0 112 Z', '#a7c98c', null), ...[8, 16].map((x) => path(`M${x - 3} 108 L${x - 3} 100 C${x - 3} 96 ${x + 3} 96 ${x + 3} 100 L${x + 3} 108 Z`, C.grey2, C.ink, 1)), leafy(110, 108, 0.8), ground),
  // berömd: the same orange tower is recognised everywhere – on a postcard, on the TV, on a phone and in the thoughts of
  // people all round the globe; the grey house below is unknown: its only viewer has a question mark
  'sevrd.berömd': all(g('translate(6 14) scale(0.9)', circle(60, 60, 25, '#8cc7e8', C.ink, 1.8), path('M44 48 C50 40 58 44 56 52 C54 58 46 58 44 48 Z M62 62 C70 58 78 62 76 72 C72 80 64 76 62 62 Z M52 70 C56 68 58 74 54 76 Z', '#7fbf7f', C.ink, 1)),
    ...([[6, 6, 'card'], [84, 6, 'tv']] as [number, number, string][]).map(([x, y, k]) => k === 'card' ? all(rect(x, y, 30, 22, C.white, 2, C.ink, 1.6), rect(x + 3, y + 3, 24, 16, '#dff0fa', 1, null), path(`M${x + 13} ${y + 19} L${x + 14.5} ${y + 7} L${x + 15.5} ${y + 7} L${x + 17} ${y + 19} Z`, HL, C.ink, 0.8), line(`M${x + 15} ${y + 7} L${x + 15} ${y + 4}`, C.ink, 0.8))
      : all(rect(x, y, 30, 22, C.dark, 3, C.ink, 1.6), rect(x + 3, y + 3, 24, 16, '#bfe3f5', 1, null), path(`M${x + 13} ${y + 19} L${x + 14.5} ${y + 7} L${x + 15.5} ${y + 7} L${x + 17} ${y + 19} Z`, HL, C.ink, 0.8), line(`M${x + 10} ${y + 22} L${x + 8} ${y + 26} M${x + 20} ${y + 22} L${x + 22} ${y + 26}`, C.ink, 1.2))),
    ...([[60, 40, 0, -12], [26, 76, -14, -10], [94, 76, 14, -10]] as [number, number, number, number][]).map(([x, y, dx, dy]) => all(head(x, y, C.green, C.hair, 0.7), thought(x + dx, y + dy - 12, 8, [x + dx * 0.3, y - 6], path(`M${x + dx - 2.5} ${y + dy - 6} L${x + dx - 0.6} ${y + dy - 18} L${x + dx + 0.6} ${y + dy - 18} L${x + dx + 2.5} ${y + dy - 6} Z`, HL, C.ink, 0.6)))),
    rect(96, 88, 14, 22, C.dark, 3, C.ink, 1.4), rect(98, 91, 10, 16, '#bfe3f5', 1, null), path('M101.5 106 L102.6 94 L103.4 94 L104.5 106 Z', HL, C.ink, 0.6),
    faded(cottage(8, 110, 0.55, C.grey, C.grey2), head(44, 100, C.grey, C.grey, 0.7), circle(44, 84, 6, C.white, C.ink, 1.2), num(44, 88, '?', 9, C.grey)), ground),
  // guidad tur: the guide walks first and holds up a little flag; the group follows her past the ruin
  'sevrd.guidad-tur': all(sky(), path('M70 112 L70 66 L74 70 L78 60 L82 68 L86 64 L86 84 L96 84 L96 62 L100 67 L104 56 L108 64 L112 60 L112 112 Z', '#c9c2b4', C.ink, 1.6), path('M88 112 L88 98 C88 92 94 92 94 98 L94 112 Z', C.dark, null),
    fig(58, 0.7, { top: HL, hs: 'bun', face: 'open', l: [-14, -27], r: [10, -76], rm: [16, -56] }), flag(65, 52, HL, 18), bubble(74, 20, 22, 14, [64, 52], line('M79 27 L91 27', C.grey, 1.4)),
    fig(40, 0.58, { top: C.green, walk: 3, look: 2 }), fig(25, 0.58, { top: C.purple, hs: 'long', walk: 3, look: 2 }), fig(10, 0.58, { top: C.sky, hat: C.white, walk: 3, look: 2 }), ground),
  // uppleva: memories pop up one after another round a delighted traveller – a castle, northern lights, a waterfall
  'sevrd.uppleva': all(bust(60, 80, 1.15, { top: HL, hs: 'long', face: 'wow' }),
    appear('sv-upp1', 5, thought(22, 30, 17, [46, 66], castle(10, 40, 0.4))),
    appear('sv-upp2', 30, thought(60, 22, 17, [60, 60], rect(43, 7, 34, 30, '#22324d', 6, null), path('M46 26 C54 10 62 30 74 12', 'none', '#7de0a8', 3), path('M48 32 C56 18 64 34 74 22', 'none', '#a8f0c8', 2))),
    appear('sv-upp3', 55, thought(98, 30, 17, [74, 66], rect(86, 18, 10, 26, '#9fd0f0', 1, C.ink, 1), path('M84 18 L98 18 L96 14 L86 14 Z', C.grey, C.ink, 1), line('M88 22 L88 40 M92 22 L92 42 M95 22 L95 38', C.white, 1.2))),
    star(30, 64, 3.4, C.yellow), star(92, 66, 3.4, C.yellow)),
};

// ── 4832 Naturreservat och nationalparker ──
const M2: Record<string, Svg> = {
  // besöksregel: a rule board at the gate – dog on a lead (tick), no fire, no litter (crossed out); a visitor reads it
  'sevrd.besöksregel': all(sky('#e6f2e6'), pine(10, 112, 1), pine(110, 112, 0.9), line('M40 112 L40 74 M92 112 L92 74', C.brown, 3.4), rect(30, 8, 72, 68, '#6b4a32', 4, C.ink, 2), rect(34, 12, 64, 60, C.white, 2, C.ink, 1.4),
    // row 1: dog on lead, tick
    at(52, 30, 1, ellipse(0, 0, 8, 4.4, C.dark, null), circle(8, -4, 3.6, C.dark, null), line('M-4 3 L-4 8 M4 3 L4 8', C.dark, 1.8), line('M8 -4 L18 -10', C.ink, 1.2), circle(18, -10, 1.6, C.ink, null)), check(86, 26, 0.85),
    // row 2: fire, crossed
    at(52, 50, 1, path('M0 -9 C6 -3 6 3 0 6 C-6 3 -6 -3 0 -9 Z', C.orange, C.ink, 1.2), line('M-6 7 L6 7', C.brown, 2)), circle(52, 49, 10, 'none', C.red, 2.2), line('M45 42 L59 56', C.red, 2.2),
    // row 3: litter, crossed
    at(80, 50, 1, path('M-4 -6 L4 -6 L3 6 L-3 6 Z', C.grey, C.ink, 1), path('M-8 4 L-2 0 L0 6 Z', C.yellow, C.ink, 0.8)), circle(80, 49, 10, 'none', C.red, 2.2), line('M73 42 L87 56', C.red, 2.2),
    line('M40 64 L92 64', C.grey2, 1.4), fig(66, 0.5, { top: HL, hs: 'long', look: 0, l: [-6, -52], r: [6, -52], lm: [-12, -36], rm: [12, -36] }), ground),
  // naturvägledare: a guide in a green vest with binoculars shows two visitors a bird in the tree (open palm)
  'sevrd.naturvägledare': all(sky('#e6f2e6'), leafy(98, 112, 1.6), at(92, 70, 1, ellipse(0, 0, 6, 4, '#7a5a3a', C.ink, 1), circle(5, -3, 3, '#7a5a3a', C.ink, 1), path('M8 -3 L11 -2 L8 -1 Z', C.yellow, null)),
    fig(64, 0.86, { top: C.green, hs: 'short', hat: '#5b7a4a', face: 'open', r: [26, -60], rm: [16, -50], l: [-12, -27] }), rect(58, 66, 4, 4, C.dark, 1, null), rect(66, 66, 4, 4, C.dark, 1, null), line('M60 58 L60 66 M68 58 L68 66', C.ink, 0.8),
    path(`M62 50 L67 50 L67 54 L62 54 Z`, HL, null), rect(56, 48, 16, 4, HL, 1, null),
    fig(30, 0.62, { top: C.sky, look: 2 }), fig(14, 0.56, { top: C.red, hs: 'long', look: 2 }), ground),
  // djurliv: all the wild animals of one place together – a moose, a fox, a hare, a squirrel, birds
  'sevrd.djurliv': all(sky('#e6f2e6'), pine(16, 100, 1.2, '#3f7f55'), pine(104, 96, 1.1, '#3f7f55'), leafy(60, 76, 1.3), moose(40, 104, 1.05), fox(88, 110, 1.1), hare(18, 112, 1), squirrel(64, 50, 1), bird(30, 20, 1), bird(46, 14, 0.9), bird(88, 22, 1), ground),
  // slinga: seen from above – a dashed path goes round the lake and back to the start flag; a hiker on the way round
  'sevrd.slinga.3': all(rect(0, 0, 120, 120, '#cfe6c2', 0, null), pine(16, 40, 0.6), pine(100, 30, 0.6), pine(104, 108, 0.6), pine(14, 104, 0.6), ellipse(60, 62, 26, 18, '#8cc7e8', C.ink, 1.4),
    `<ellipse cx="60" cy="62" rx="42" ry="32" fill="none" stroke="${HL}" stroke-width="3" stroke-dasharray="6 4"/>`,
    path('M98 52 L102 60 L94 58 Z', HL, null), path('M22 72 L18 64 L26 66 Z', HL, null), path('M66 30 L58 30 L62 26 Z', HL, null), path('M54 94 L62 94 L58 98 Z', HL, null),
    flag(60, 96, C.green, 14), circle(99, 70, 4, C.red, C.ink, 1.2), circle(99, 64, 3, C.skin, C.ink, 1)),
};

// ── 4833 Museibesök på resa ──
const M3: Record<string, Svg> = {
  // audioguide: a visitor holds the little player to her ear in front of a painting; sound waves come out of it
  'sevrd.audioguide': all(rect(0, 0, 120, 112, '#efe9df', 0, null), frame(66, 14, 44, 34, all(path('M70 44 L80 30 L88 38 L96 26 L106 44 Z', C.green, null), sunDisk(98, 22, 3))), line('M66 60 L110 60', C.grey2, 1),
    fig(40, 1, { top: C.purple, hs: 'long', look: 2, face: 'smile', r: [14, -66], rm: [18, -50] }), rect(48, 38, 7, 13, HL, 2, C.ink, 1.4), rect(49.5, 40, 4, 4, C.white, 1, null),
    waPulse('sv-audio', path('M58 38 Q63 44 58 50', 'none', HL, 1.8), path('M62 34 Q69 44 62 54', 'none', HL, 1.8)), ground),
  // visning: a museum guide talks in front of the big painting and the vase; the group gathers in front of her
  'sevrd.visning.3': all(rect(0, 0, 120, 112, '#efe9df', 0, null), frame(56, 10, 50, 38, all(ellipse(81, 30, 9, 12, '#d9b48f', null), path('M70 44 C72 34 90 34 92 44 Z', C.navy, null))), pedestal(104, 14, 24), vase(104, 85, 0.8, HL),
    fig(62, 0.72, { top: HL, hs: 'bun', face: 'open', l: [-12, -27], r: [20, -58], rm: [14, -48] }),
    slide('sv-vis', -20, 0, 3.4, fig(34, 0.56, { top: C.green, look: 2 }), fig(20, 0.56, { top: C.sky, hs: 'long', look: 2 }), fig(8, 0.52, { top: C.red, look: 2 })), ground),
  // föremål: three old things, each on its own stand – a vase, a helmet, a coin
  'sevrd.föremål': all(rect(0, 0, 120, 112, '#efe9df', 0, null), pedestal(22, 22, 32), vase(22, 80, 1.1, HL), pedestal(60, 24, 44),
    at(60, 66, 1, path('M-11 0 C-11 -16 11 -16 11 0 L8 0 L8 -4 L-8 -4 L-8 0 Z', '#b9a37a', C.ink, 1.4), line('M0 -15 L0 -4', C.ink, 1.2), path('M-11 0 L-11 4 L-7 4 L-7 0 Z M11 0 L11 4 L7 4 L7 0 Z', '#b9a37a', C.ink, 1)),
    pedestal(98, 20, 26), coin(98, 80, 7), ...[22, 60, 98].map((x, i) => rect(x - 6, 112 - [32, 44, 26][i]! + 8, 12, 6, C.white, 1, C.ink, 0.8)), ground),
  // friluftsmuseum: outdoors – old cottages with grass roofs, a windmill, visitors strolling among them
  'sevrd.friluftsmuseum': all(sky(), path('M0 112 L0 90 C40 84 80 84 120 90 L120 112 Z', '#a7c98c', null), cottage(6, 96, 0.9, '#6f9a4a', '#a3532f'), cottage(70, 94, 0.8, '#6f9a4a', '#c08a4a'),
    at(56, 70, 1, path('M-5 0 L-3 -22 L3 -22 L5 0 Z', '#b08a5a', C.ink, 1.2), path('M-5 -22 L0 -28 L5 -22 Z', C.dark, C.ink, 1), g('rotate(20 0 -24)', line('M-16 -24 L16 -24 M0 -40 L0 -8', C.brown, 2.2), rect(1, -40, 4, 14, C.white, 0, C.ink, 0.8), rect(-16, -23, 14, 4, C.white, 0, C.ink, 0.8))),
    leafy(110, 104, 0.8), fig(42, 0.42, { top: HL, hs: 'long', walk: 3 }), fig(56, 0.42, { top: C.sky, walk: 3 }), fig(96, 0.4, { top: C.purple, walk: 3 }), ground),
};

// ── 4834 Utsiktsplatser ──
const M4: Record<string, Svg> = {
  // utsiktstorn: a tall wooden tower on the hill with a platform at the top; tiny people up there looking out
  'sevrd.utsiktstorn': all(sky(), path('M0 112 L0 96 C30 80 90 80 120 96 L120 112 Z', '#a7c98c', null), pine(18, 98, 0.8), pine(100, 100, 0.8), pine(30, 102, 0.6),
    lattice(60, 28, 92, 18, 34), rect(46, 22, 28, 6, HL, 1, C.ink, 1.6), line('M46 22 L46 14 M74 22 L74 14 M46 15 L74 15', C.ink, 1.4), path('M44 14 L60 4 L76 14 Z', HL, C.ink, 1.4),
    head(54, 14, C.sky, C.hair, 0.6), head(66, 14, C.red, C.hair, 0.6), ground),
  // trappa: a flight of steps going up, with a handrail
  'sevrd.trappa': all(sky('#eef0f2'), path('M10 112 L10 100 L28 100 L28 88 L46 88 L46 76 L64 76 L64 64 L82 64 L82 52 L100 52 L100 40 L114 40 L114 112 Z', HL, C.ink, 2),
    line('M10 100 L28 100 M28 88 L46 88 M46 76 L64 76 M64 64 L82 64 M82 52 L100 52', '#b8431f', 1.4), line('M14 80 L104 22', C.dark, 2.6), ...[19, 37, 55, 73, 91].map((x) => line(`M${x} ${100 - (x - 19) * 0.667} L${x} ${76 - (x - 19) * 0.65}`, C.dark, 1.6)), ground),
  // topp: the very top of the mountain – a cairn and a flag, a hiker with the arms up; clouds below
  'sevrd.topp.2': all(sky(), mountain(60, 112, 116, 92, '#8a9bb0', false), path('M48 32 L60 20 L72 32 Z', '#a8b6c6', null), circle(60, 22, 9, 'none', HL, 2.6),
    path('M55 22 L65 22 L63 17 L57 17 Z', C.grey, C.ink, 1), flag(60, 17, HL, 12), fig(72, 0.22, { gy: 30, top: C.red, l: [-14, -76], r: [14, -76], face: 'grin' }),
    ellipse(20, 70, 14, 5, C.white, null), ellipse(100, 64, 16, 5, C.white, null), ground),
  // hisnande: the feeling – she catches her breath at an enormous view: wide eyes, open mouth, hand on the heart,
  // sparkles round her head, while the mountains and the deep fjord stretch away to the horizon
  'sevrd.hisnande': all(rect(0, 0, 120, 120, '#cfe8f7', 0, null), mountain(18, 70, 50, 56), mountain(56, 70, 60, 66), mountain(102, 70, 56, 52), path('M0 70 L120 70 L120 120 L0 120 Z', '#6aa0c8', null),
    path('M0 70 C20 76 30 90 26 120 L0 120 Z M120 70 C100 78 92 92 96 120 L120 120 Z', '#7a6a56', C.ink, 1.4), sunDisk(98, 14, 5),
    bust(60, 80, 1.2, { top: HL, hs: 'long', face: 'wow' }), arm([48, 112], [58, 100], HL, [42, 106]),
    line('M40 70 L34 66 M42 62 L36 56 M78 70 L84 66 M76 62 L82 56', C.gold, 2), star(30, 80, 3.4, C.yellow), star(90, 80, 3.4, C.yellow), star(60, 60, 3.6, C.yellow)),
  // panorama: from the summit you see in every direction – lake, town, forest, mountains – along a wide arc
  'sevrd.panorama': all(sky(), mountain(16, 70, 40, 36), mountain(44, 70, 36, 28), mountain(104, 70, 40, 40), rect(0, 70, 120, 42, '#a7c98c', 0, null), ellipse(30, 86, 22, 7, '#8cc7e8', C.ink, 1.2),
    ...[74, 82, 90].map((x, i) => rect(x, 78 - i * 2, 6, 8 + i * 2, [C.red, C.white, C.yellow][i]!, 1, C.ink, 1)), pine(104, 92, 0.5), pine(112, 94, 0.5), pine(96, 94, 0.5),
    `<path d="M10 52 A54 40 0 0 1 110 52" fill="none" stroke="${HL}" stroke-width="2.6" stroke-dasharray="5 4"/>`, path('M6 46 L10 56 L14 47 Z', HL, null), path('M114 46 L110 56 L106 47 Z', HL, null),
    path('M40 112 L60 98 L80 112 Z', '#8a7a64', C.ink, 1.4), fig(60, 0.3, { top: HL, l: [-18, -50], r: [18, -50] })),
  // blicka ut: she stands at the railing with a hand over the eyes and looks far out to sea – the line of sight reaches the horizon
  'sevrd.blicka-ut': all(sky(), rect(0, 58, 120, 54, '#6aa8d6', 0, null), line('M0 58 L120 58', C.navy, 1.4), path('M96 56 L110 56 L106 60 L98 60 Z', C.white, C.ink, 1), line('M103 56 L103 48', C.ink, 1), path('M103 48 L109 54 L103 54 Z', C.white, C.ink, 0.8),
    rect(0, 92, 52, 20, '#9b8a74', 0, C.ink, 1.6), line('M0 84 L52 84 M8 84 L8 92 M26 84 L26 92 M44 84 L44 92', C.brown, 2.4),
    fig(24, 0.7, { gy: 92, top: HL, hs: 'long', look: 2, r: [8, -66], rm: [16, -54], l: [10, -36], lm: [-6, -38] }),
    appear('sv-blick1', 5, line('M34 48 L56 51.4', HL, 2, '4 4')), appear('sv-blick2', 25, line('M58 51.7 L78 54.8', HL, 2, '4 4')), appear('sv-blick3', 45, line('M80 55.1 L96 57.6', HL, 2, '4 4'))),
};

// ── 4835 Lokal matkultur ──
const M5: Record<string, Svg> = {
  // traditionell: the old grey photo of grandmother serving the dish, and today the same dish served the same way
  'sevrd.traditionell': all(faded(rect(6, 14, 46, 58, '#e8dcc2', 2, C.ink, 2), bust(29, 38, 0.8, { top: C.grey, hs: 'bun', hair: '#bbb' }), plate(29, 62, 12), circle(25, 59, 3.4, C.white, C.ink, 1), circle(33, 59, 3.4, C.white, C.ink, 1)),
    line('M54 44 L64 44', C.grey, 2), path('M62 39 L68 44 L62 49 Z', C.grey, null),
    bust(92, 38, 1, { top: HL, hs: 'long', face: 'grin' }), plate(92, 76, 16), circle(87, 72, 4.4, C.white, C.ink, 1.2), circle(97, 72, 4.4, C.white, C.ink, 1.2), line('M86 70 L88 68 M96 70 L98 68', C.red, 1.6), ground),
  // smak: the flavours round the tongue – sweet (a sweet), sour (lemon), salty (salt), bitter (coffee)
  'sevrd.smak': all(circle(60, 60, 26, C.skin, C.ink, 2), path('M44 66 Q60 80 76 66 Q60 72 44 66 Z', '#c0504d', C.ink, 1.6), path('M52 70 C52 84 68 84 68 70 Z', '#f08a8a', C.ink, 1.6), line('M60 72 L60 80', '#c0504d', 1.2), circle(50, 52, 2, C.ink, null), circle(70, 52, 2, C.ink, null),
    at(18, 22, 1, ellipse(0, 0, 8, 6, C.pink, C.ink, 1.2), path('M-8 0 L-14 -4 L-14 4 Z M8 0 L14 -4 L14 4 Z', C.pink, C.ink, 1)), at(102, 22, 1, path('M-13 0 C-10 -8 10 -8 13 0 C10 8 -10 8 -13 0 Z', C.yellow, C.ink, 1.2), ellipse(0, 0, 6, 3.6, '#fbe7a1', '#d9a520', 0.8), line('M-6 0 L6 0 M0 -3.6 L0 3.6', '#d9a520', 0.8)),
    at(18, 98, 1, path('M-5 -10 L5 -10 L6 8 L-6 8 Z', C.white, C.ink, 1.2), rect(-5, -14, 10, 4, C.grey, 1, C.ink, 1), circle(-2, -5, 0.8, C.ink, null), circle(2, -5, 0.8, C.ink, null)),
    at(102, 98, 1, path('M-8 -6 L8 -6 L6 8 L-6 8 Z', C.white, C.ink, 1.2), path('M8 -3 C13 -3 13 4 7 4', 'none', C.ink, 1.2), ellipse(0, -6, 7, 2, '#5a3a22', null)),
    ...([[30, 36], [90, 36], [30, 86], [90, 86]] as Pt[]).map(([x, y]) => line(`M${x} ${y} L${60 + (x - 60) * 0.55} ${60 + (y - 60) * 0.55}`, HL, 1.6, '3 3'))),
  // smaka: she takes a spoonful from the pot and tastes it – the spoon travels up to her mouth
  'sevrd.smaka.2': all(rect(0, 70, 120, 42, '#e9e1d2', 0, null), rect(0, 70, 120, 6, C.tan, 1, C.ink, 1.4), path('M62 76 L64 104 L98 104 L100 76 Z', C.grey, C.ink, 1.8), ellipse(81, 76, 19, 4, '#c0504d', C.ink, 1.4),
    line('M70 66 C68 62 72 60 70 56 M86 66 C84 62 88 60 86 56', C.grey2, 1.4),
    bust(38, 40, 1.15, { top: HL, hs: 'long', face: 'shut' }),
    moving('sv-smaka', '0%,10%{transform:translate(32px,30px)}55%,100%{transform:translate(0,0)}', { dur: 3 }, arm([50, 72], [50, 50], HL, [62, 66]), line('M48 52 L44 46', C.grey, 2.4), ellipse(43, 45, 3.6, 2.4, C.grey, C.ink, 1)),
    star(66, 22, 3.4, C.yellow), star(16, 22, 3, C.yellow)),
  // gårdsbutik: the little red shop on the farm – crates of vegetables, eggs and jars outside, the field and a cow behind
  'sevrd.gårdsbutik': all(sky(), path('M0 70 L120 70 L120 112 L0 112 Z', '#b9d99a', null), ellipse(104, 74, 9, 5, C.white, C.ink, 1.2), circle(98, 72, 1.6, C.ink, null), line('M100 78 L100 82 M108 78 L108 82', C.ink, 1.4),
    at(10, 100, 1.4, rect(0, -26, 44, 26, '#b8432f', 1, C.ink, 1.4), path('M-4 -25 L22 -42 L48 -25 Z', C.dark, C.ink, 1.4), path('M16 0 L16 -16 L28 -16 L28 0 Z', '#f3e7cf', C.ink, 1.2), rect(3, -20, 9, 8, C.white, 1, C.ink, 1), rect(32, -20, 9, 8, C.white, 1, C.ink, 1)),
    rect(30, 46, 22, 8, HL, 2, C.ink, 1.2), at(41, 50, 0.7, path('M-5 2 C-5 -4 5 -4 5 2 Z', C.green, null)),
    crate(66, 100, 18, all(circle(70, 99, 3, C.red, C.ink, 0.8), circle(76, 99, 3, C.red, C.ink, 0.8), circle(81, 99, 3, C.red, C.ink, 0.8))), crate(88, 100, 18, all(ellipse(92, 99, 2.4, 3, C.white, C.ink, 0.8), ellipse(97, 99, 2.4, 3, C.white, C.ink, 0.8), ellipse(102, 99, 2.4, 3, C.white, C.ink, 0.8))),
    rect(70, 84, 7, 9, C.gold, 2, C.ink, 1), rect(80, 84, 7, 9, C.gold, 2, C.ink, 1), rect(66, 92, 40, 3, C.brown, 1, null), ground),
  // saluhall: inside the big hall with the arched glass roof – stalls with fish, cheese and bread, shoppers between them
  'sevrd.saluhall': all(rect(0, 0, 120, 112, '#ece6d8', 0, null), path('M4 40 C4 6 116 6 116 40', '#cfe6f3', C.ink, 2), line('M30 14 L30 40 M60 8 L60 40 M90 14 L90 40', C.ink, 1.2), line('M4 40 L116 40', C.ink, 2),
    awning(4, 56, 34, C.sky), rect(4, 66, 34, 20, '#f6f2ea', 1, C.ink, 1.4), ...[10, 20, 30].map((x) => path(`M${x - 5} 74 Q${x} 70 ${x + 5} 74 L${x + 7} 72 L${x + 7} 76 L${x + 5} 74 Q${x} 78 ${x - 5} 74 Z`, '#9fb4c6', C.ink, 0.8)),
    awning(43, 56, 34, C.yellow), rect(43, 66, 34, 20, '#f6f2ea', 1, C.ink, 1.4), path('M48 76 L58 68 L58 76 Z', C.yellow, C.ink, 1), circle(68, 73, 5, '#f2d16b', C.ink, 1),
    awning(82, 56, 34, HL), rect(82, 66, 34, 20, '#f6f2ea', 1, C.ink, 1.4), ellipse(92, 74, 7, 4, C.tan, C.ink, 1), ellipse(106, 74, 6, 4, '#c08a4a', C.ink, 1),
    head(30, 102, C.green, C.hair, 0.9), head(60, 100, C.purple, '#8a5a2b', 0.9), head(92, 102, C.red, C.hair, 0.9), ground),
  // delikatess: the silver lid is lifted – on the small plate a tiny, special portion that sparkles
  'sevrd.delikatess': all(rect(0, 74, 120, 38, '#f1e7e7', 0, null), rect(0, 74, 120, 4, '#d9c4c4', 0, null), plate(60, 92, 26), ellipse(60, 88, 12, 4, '#f3e3c2', C.ink, 1.2),
    ...[[54, 86], [58, 85], [62, 86], [66, 86], [57, 88], [61, 88], [64, 88]].map(([x, y]) => circle(x!, y!, 1.6, HL, C.ink, 0.5)), path('M54 84 C56 80 60 82 58 84', 'none', C.green, 1.4),
    slide('sv-deli', 0, 20, 3, path('M28 60 C28 30 92 30 92 60 Z', C.silver, C.ink, 1.8), circle(60, 34, 3, C.silver, C.ink, 1.2)), star(30, 76, 3.4, C.gold), star(92, 72, 3.4, C.gold), star(60, 18, 4, C.gold)),
};

// ── 4836 Vandringsdestinationer ──
const M6: Record<string, Svg> = {
  // vandrare: a hiker on the trail – big rucksack, walking poles, boots and hat; mountains behind
  'sevrd.vandrare': all(sky(), mountain(28, 80, 60, 50), mountain(90, 80, 70, 60), path('M0 80 L120 80 L120 112 L0 112 Z', '#b9d99a', null), path('M0 108 C40 104 60 96 120 92', 'none', '#c9b48f', 6),
    fig(60, 1, { top: HL, bot: '#5b6b4a', hat: '#5b7a4a', walk: 7, pack: C.green, l: [-20, -22], lm: [-16, -38], r: [16, -26], rm: [12, -38] }), line('M40 90 L36 112', C.dark, 1.8), line('M76 86 L82 112', C.dark, 1.8)),
  // populär: two trails – the grey one is empty; on the other, lots of hikers in a row and hearts above them
  'sevrd.populär': all(sky(), faded(path('M4 112 L22 40 L30 40 L28 112 Z', '#d9cfb8', null), pine(12, 60, 0.6, C.grey)), path('M40 112 L70 30 L84 30 L116 112 Z', '#e6d3b3', null),
    ...([[74, 50, C.green, 0.16], [80, 62, C.yellow, 0.19], [70, 72, C.purple, 0.22], [88, 82, HL, 0.25], [64, 92, C.green, 0.28], [96, 100, C.sky, 0.31], [58, 112, C.red, 0.34], [86, 112, C.purple, 0.34]] as [number, number, string, number][]).map(([x, y, c, k]) => fig(x, k, { gy: y, top: c, pack: C.dark, face: 'grin' })),
    ...[[56, 30], [74, 18], [94, 30]].map(([x, y]) => path(`M${x} ${y! + 6} C${x! - 8} ${y} ${x! - 6} ${y! - 6} ${x} ${y! - 2} C${x! + 6} ${y! - 6} ${x! + 8} ${y} ${x} ${y! + 6} Z`, C.red, C.ink, 1)), ground),
  // lättvandrad: the trail itself is easy – wide, flat and smooth, start and goal flags close together; a relaxed walker
  // strolls with nothing heavy, a tick; small grey reference above: a steep, stony path
  'sevrd.lättvandrad': all(sky(), rect(0, 76, 120, 36, '#b9d99a', 0, null), path('M0 92 L120 92 L120 108 L0 108 Z', '#efe2c4', C.ink, 1.6), ...[12, 30, 48, 66, 84, 102].map((x) => circle(x, 100, 0.9, '#c9b48f', null)),
    flag(10, 92, C.green, 14), flag(108, 92, HL, 14), fig(56, 0.62, { gy: 102, top: HL, walk: 4, face: 'grin', l: [-10, -32], r: [10, -32] }), check(96, 50, 1.3),
    faded(rect(4, 6, 40, 30, C.white, 3, C.ink, 1.4), path('M6 34 L42 10 L42 34 Z', '#9b8a74', C.ink, 1.2), ellipse(22, 26, 3, 2, C.grey, null), ellipse(32, 20, 3, 2, C.grey, null), cross(36, 30, 0.6))),
  // krävande: the trail itself is hard – long, steep and stony, the summit flag still far away; the hiker bends under a
  // heavy rucksack and sweats; small grey reference above: an easy, flat path
  'sevrd.krävande': all(sky(), sunDisk(18, 14, 6), path('M0 112 L60 70 L84 54 L120 18 L120 112 Z', '#9b8a74', C.ink, 2), ...[[24, 100], [44, 90], [70, 72], [96, 50], [34, 108], [80, 70], [108, 36], [56, 86]].map(([x, y]) => ellipse(x!, y!, 5, 3, C.grey, C.ink, 1)),
    flag(114, 24, C.green, 12), line('M20 106 L60 78 L84 62 L112 30', '#c9b48f', 1.6, '3 3'),
    fig(52, 0.7, { gy: 76, top: HL, pack: C.dark, face: 'sad', sweat: true, bend: 30, walk: 5, l: [-6, -26], r: [22, -30] }), rect(30, 34, 14, 18, C.dark, 3, C.ink, 1.4),
    faded(rect(48, 4, 34, 20, C.white, 3, C.ink, 1.2), line('M50 18 L80 18', C.tan, 3), check(74, 11, 0.5)), ground),
  // pilgrimsled: a long winding trail with way-markers leads to an old church on the hill; a walker with a staff
  'sevrd.pilgrimsled': all(sky(), path('M0 112 L0 70 C30 54 60 60 120 50 L120 112 Z', '#b9d99a', null), church(78, 54, 0.5),
    path('M10 112 C40 100 20 86 50 80 C74 76 60 66 88 58', 'none', '#e6d3b3', 7), ...[[34, 100], [44, 82], [68, 70]].map(([x, y]) => all(line(`M${x} ${y} L${x} ${y! - 10}`, C.brown, 2), circle(x!, y! - 11, 3, HL, C.ink, 1))),
    fig(22, 0.56, { top: '#7a6a56', hat: '#7a6a56', walk: 4, r: [16, -40], pack: C.tan }), line('M33 82 L35 112', C.brown, 2)),
};

// ── 4837 Reseguider och turistinformation ──
const M7: Record<string, Svg> = {
  // turistbyrå: the office with brochure racks and a map on the wall; a traveller with a suitcase asks at the counter
  'sevrd.turistbyrå': all(rect(0, 0, 120, 112, '#eef3f7', 0, null), mapSheet(66, 8, 46, 30), pin(84, 26), rect(6, 10, 20, 50, C.tan, 2, C.ink, 1.4),
    ...[0, 1, 2].map((r) => all(leaflet(11, 18 + r * 15, [C.sky, C.green, HL][r]!), leaflet(21, 18 + r * 15, [C.yellow, C.red, C.purple][r]!))),
    bust(62, 52, 0.9, { top: C.green, hs: 'long', face: 'smile', look: 2 }), rect(36, 72, 60, 40, HL, 2, C.ink, 2), rect(36, 72, 60, 5, '#b8431f', 1, null),
    fig(106, 0.62, { top: C.purple, look: -2, face: 'open', pack: C.red }), bubble(96, 22, 18, 14, [104, 44], num(105, 33, '?', 11, C.navy))),
  // reseguide: a thick travel guide book – a picture of a mountain on the cover, coloured tabs; open beside it, maps and photos
  'sevrd.reseguide': all(book(38, 62, 44, 62, HL, -6, rect(-16, -24, 32, 24, '#dff0fa', 2, C.ink, 1), path('M-14 -2 L-4 -16 L4 -8 L10 -14 L14 -2 Z', C.green, null), sunDisk(8, -18, 3), line('M-14 10 L14 10 M-14 16 L8 16', C.white, 2.2)),
    ...[0, 1, 2].map((i) => rect(58, 40 + i * 10, 8, 6, [C.yellow, C.sky, C.green][i]!, 1, C.ink, 1)), rect(14, 90, 46, 6, '#f3e7cf', 1, C.ink, 1.2),
    path('M66 70 L92 66 L116 70 L116 106 L92 102 L66 106 Z', C.white, C.ink, 1.6), line('M92 66 L92 102', C.ink, 1.2), path('M70 92 C76 80 82 92 88 80', 'none', C.red, 1.4), rect(96, 74, 16, 12, C.sky, 1, C.ink, 1), line('M96 92 L112 92 M96 96 L108 96', C.grey, 1.2), ground),
  // informera: at the counter the staff explain – opening hours, the date and the way appear one after another in her bubble
  'sevrd.informera': all(rect(0, 0, 120, 112, '#eef3f7', 0, null), bust(30, 50, 1, { top: C.green, hs: 'long', face: 'open', look: 2 }), arm([40, 76], [56, 64], C.green, [48, 80]), rect(0, 80, 66, 32, HL, 2, C.ink, 2),
    bubble(44, 4, 72, 34, [44, 46], ''), appear('sv-inf1', 5, clock(58, 21, 9)), appear('sv-inf2', 30, rect(72, 12, 18, 18, C.white, 2, C.ink, 1.2), rect(72, 12, 18, 5, C.red, 2, C.ink, 1.2), rect(78, 21, 6, 6, HL, 1, null)), appear('sv-inf3', 55, mapSheet(94, 12, 16, 16)),
    fig(96, 0.66, { top: C.purple, look: -2, face: 'smile' })),
  // sightseeing: an open-top bus full of tourists with cameras drives past the sights (a tower, a palace)
  'sevrd.sightseeing': all(sky(), path('M8 76 L12 30 L18 30 L22 76 Z', '#c9c2b4', C.ink, 1.4), path('M10 30 L15 18 L20 30 Z', C.green, C.ink, 1.2), rect(80, 50, 36, 26, '#e8dcc2', 1, C.ink, 1.4), path('M78 50 L98 38 L118 50 Z', C.green, C.ink, 1.4), ...[84, 94, 104].map((x) => rect(x, 56, 6, 8, C.white, 1, C.ink, 0.8)),
    path('M18 96 L18 60 L104 60 L104 96 Z', HL, C.ink, 2), rect(18, 76, 86, 4, C.white, 0, null), ...[26, 44, 62, 80].map((x) => rect(x, 82, 12, 10, '#bfe3f5', 1, C.ink, 1)), rect(92, 64, 10, 10, '#bfe3f5', 1, C.ink, 1),
    head(30, 52, C.green, C.hair, 0.9), head(48, 52, C.sky, '#c9a227', 0.9), head(66, 52, C.purple, C.hair, 0.9), head(84, 52, C.yellow, C.hair, 0.9), camera(40, 46, 0.4), camera(76, 46, 0.4), flash(34, 38, 0.7),
    circle(34, 98, 7, C.dark, C.ink, 1.6), circle(88, 98, 7, C.dark, C.ink, 1.6), circle(34, 98, 2.6, C.grey, null), circle(88, 98, 2.6, C.grey, null), line('M4 106 L116 106', C.grey, 2)),
  // gratis: a price tag that says 0 and a crossed-out coin; the hand takes the map without paying
  'sevrd.gratis': all(turn(46, 50, -14, path('M-30 -18 L22 -18 L36 0 L22 18 L-30 18 Z', HL, C.ink, 2), circle(24, 0, 4, C.white, C.ink, 1.4), num(-6, 13, '0', 34, C.white)), line('M70 46 C80 40 86 30 92 24', C.ink, 1.4),
    coin(30, 92, 11), cross(30, 92, 2), mapSheet(66, 78, 30, 22), arm([116, 116], [92, 92], C.sky, [110, 96]), ground),
};

export const SIGHTS_MOTIFS: Record<string, Svg> = { ...M1, ...M2, ...M3, ...M4, ...M5, ...M6, ...M7 };
