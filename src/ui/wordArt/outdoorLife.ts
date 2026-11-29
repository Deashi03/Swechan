/**
 * Kultur & fritid → Naturupplevelser & reseliv → Friluftsliv, 4811–4817 (0.66): hiking gear, trails and markings,
 * tent and camp, map and compass, fire and outdoor cooking, the right of public access and safety on an outing.
 * No letters that give away the word (digits and simple signs are fine), no brands, no protected emblems.
 * Movement: `moving()`/`waIn()` move things with transform/opacity only; the base state is the poster frame.
 * The named part is orange (HL); grey is the reference.
 * Easily confused pairs get different kinds of picture: a whole trail winding to the horizon (led) against a close-up
 * of a painted band on one trunk (ledmarkering), a stone cairn on bare fell (röse) and poles with red crosses in snow
 * (kryssled); a hiker who walks on along the marks (följa) against one who leaves them for an unmarked side path
 * (gå fel) and two who sit with their packs off (rasta); a bag with a sleeping face (sovsäck) against an empty mat
 * that stops the cold (liggunderlag); one long-johns set laid out (underställ) against three nested garments
 * (lager på lager); a tent close up (tält) against a wild site by the lake (lägerplats) and rows of tents with a
 * service house (campingplats); a tent that rises (slå upp) against one that comes down into its bag (ta ner).
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, star, waGrow, waIn, waPulse, waSway, type Svg } from './kit';
import { HL } from './people';

type Pt = [number, number];
const at = (x: number, y: number, s: number, ...k: Svg[]) => g(`translate(${x} ${y}) scale(${s})`, ...k);
const turn = (x: number, y: number, deg: number, ...k: Svg[]) => g(`translate(${x} ${y}) rotate(${deg})`, ...k);
const faded = (...k: Svg[]): Svg => `<g opacity="0.45" style="filter:grayscale(1)">${k.join('')}</g>`;
const num = (x: number, y: number, s: string, size: number, fill: string = C.ink) => `<text x="${x}" y="${y}" font-family="system-ui,sans-serif" font-weight="900" font-size="${size}" text-anchor="middle" fill="${fill}">${s}</text>`;
const check = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, circle(0, 0, 9, col, C.ink, 1.4), line('M-4.5 0 L-1 4 L5 -4', C.white, 2.6));
const cross = (x: number, y: number, s = 1, col: string = C.red) => at(x, y, s, line('M-6 -6 L6 6 M6 -6 L-6 6', col, 3.2));
const ground = line('M4 112 L116 112', C.grey2, 2);
const SKY = '#dff0fa', GRASS = '#cfe6b8', SNOW = '#f4f8fb', WATER = '#8cc7e8', FELL = '#d9d2bf';
const appear = (name: string, delay: number, ...k: Svg[]) => moving(name, `0%,${delay}%{opacity:0}${delay + 12}%,100%{opacity:1}`, { dur: 3.2 }, ...k);

// ── People ──
type Face = 'smile' | 'flat' | 'open' | 'o' | 'think' | 'sleep' | 'worry';
type Look = { top?: string; pants?: string; hair?: string; long?: boolean; face?: Face; pack?: string | null; grey?: boolean; hat?: string };
const mouth = (f: Face): Svg => f === 'smile' ? line('M-3 3.5 Q0 6 3 3.5', C.ink, 1.3) : f === 'open' ? ellipse(0, 4.5, 2.4, 2.8, C.ink, null) : f === 'o' ? circle(0, 4.5, 1.6, C.ink, null)
  : f === 'worry' ? line('M-3 5.5 Q0 3 3 5.5', C.ink, 1.3) : f === 'think' ? line('M-2 4.6 L3 4', C.ink, 1.3) : line('M-2.6 4.5 L2.6 4.5', C.ink, 1.3);
/** Head at (0,0), r 8. */
function headOf(o: Look): Svg {
  const skin = o.grey ? C.grey2 : C.skin, hair = o.grey ? '#8b9199' : (o.hair ?? C.hair), f = o.face ?? 'smile';
  const eyes = f === 'sleep' ? line('M-5 -0.5 L-2 -0.5 M2 -0.5 L5 -0.5', C.ink, 1.3) : all(circle(-3, -0.5, 1.1, C.ink, null), circle(3, -0.5, 1.1, C.ink, null));
  return all(o.long ? path('M-8.5 -3 C-11 10 -6 12 0 11 C6 12 11 10 8.5 -3 Z', hair, C.ink, 1.1) : '', circle(0, 0, 8, skin, C.ink, 1.5),
    o.hat ? path('M-9 -3 C-9 -12 9 -12 9 -3 Z', o.hat, C.ink, 1.3) : path('M-8 -1 C-9 -11 9 -11 8 -1 C5 -6 -5 -6 -8 -1 Z', hair, C.ink, 1.1), eyes, f === 'sleep' ? '' : mouth(f));
}
/** Standing hiker seen from the front, feet on (x, y); about 64·s tall. `hands` override the hand positions (local coords). */
function hiker(x: number, y: number, s: number, o: Look = {}, hands?: [Pt, Pt], stride = 4): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green), pants = o.grey ? '#8b9199' : (o.pants ?? C.navy), skin = o.grey ? C.grey2 : C.skin;
  const [l, r] = hands ?? [[-13, -26], [13, -26]];
  const armL = `M-8 -46 L${l[0]} ${l[1]}`, armR = `M8 -46 L${r[0]} ${r[1]}`;
  return at(x, y, s,
    o.pack === null ? '' : rect(-11, -56, 22, 26, o.grey ? C.grey : (o.pack ?? HL), 5, C.ink, 1.6),
    line(`M-4 -26 L${-stride - 3} -2 M4 -26 L${stride + 3} -2`, C.ink, 7.4), line(`M-4 -26 L${-stride - 3} -2 M4 -26 L${stride + 3} -2`, pants, 5),
    ellipse(-stride - 4, -1.5, 5, 3, C.brown, C.ink, 1.3), ellipse(stride + 4, -1.5, 5, 3, C.brown, C.ink, 1.3),
    path('M-10 -50 L10 -50 L9 -25 L-9 -25 Z', top, C.ink, 1.8),
    o.pack === null ? '' : line('M-6 -50 L-5 -30 M6 -50 L5 -30', C.dark, 1.6),
    line(armL, C.ink, 6.6), line(armL, top, 4.4), circle(l[0], l[1], 3, skin, C.ink, 1.2),
    line(armR, C.ink, 6.6), line(armR, top, 4.4), circle(r[0], r[1], 3, skin, C.ink, 1.2),
    g('translate(0 -59)', headOf(o)));
}
/** Head-and-shoulders bust, (x, y) = centre of the head. */
function bust(x: number, y: number, s: number, o: Look = {}): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green);
  return at(x, y, s, path('M-15 30 C-15 16 -9 12 0 12 C9 12 15 16 15 30 Z', top, C.ink, 1.8), rect(-3, 7, 6, 7, o.grey ? C.grey2 : C.skin, 2, null), g('scale(1.2)', headOf(o)));
}
const handAt = (x: number, y: number) => circle(x, y, 3.6, C.skin, C.ink, 1.3);

// ── Nature ──
const pine = (x: number, y: number, s = 1, col: string = C.green): Svg => at(x, y, s, rect(-2, -6, 4, 8, C.brown, 1, C.ink, 1.2), path('M0 -40 L-11 -18 L-6 -18 L-14 -4 L14 -4 L6 -18 L11 -18 Z', col, C.ink, 1.4));
const birch = (x: number, y: number, s = 1): Svg => at(x, y, s, rect(-3, -34, 6, 34, C.white, 1, C.ink, 1.3), line('M-3 -26 L0 -26 M1 -18 L3 -18 M-3 -10 L-1 -10', C.ink, 1.4), ellipse(0, -40, 13, 11, '#9fd18a', C.ink, 1.3));
const stone = (x: number, y: number, w: number, h: number, col = '#a7a39a') => ellipse(x, y, w, h, col, C.ink, 1.4);
const fellBg = all(rect(0, 0, 120, 112, SKY, 0, null), path('M0 70 L28 36 L50 58 L78 22 L120 64 L120 112 L0 112 Z', FELL, C.ink, 1.6), path('M70 32 L78 22 L86 30 L80 28 Z', C.white, null));
const forestBg = all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 70, 120, 42, GRASS, 0, null));
const sunAt = (x: number, y: number, r = 7) => all(...Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2; return line(`M${(x + Math.cos(a) * (r + 2)).toFixed(1)} ${(y + Math.sin(a) * (r + 2)).toFixed(1)} L${(x + Math.cos(a) * (r + 5)).toFixed(1)} ${(y + Math.sin(a) * (r + 5)).toFixed(1)}`, C.gold, 1.8); }), circle(x, y, r, C.yellow, C.ink, 1.4));
const moon = (x: number, y: number, r = 7) => path(`M${x} ${y - r} A${r} ${r} 0 1 0 ${x + r * 0.9} ${y + r * 0.5} A${r * 0.8} ${r * 0.8} 0 1 1 ${x} ${y - r} Z`, C.yellow, C.ink, 1.2);
const flake = (x: number, y: number, s = 1) => at(x, y, s, line('M0 -6 L0 6 M-5 -3 L5 3 M-5 3 L5 -3', '#5aa7d6', 1.6));
const mosquito = (x: number, y: number, s = 1) => at(x, y, s, ellipse(0, 0, 5, 2, C.dark, null), ellipse(-1, -3, 3, 1.5, 'rgba(255,255,255,0.7)', C.ink, 0.8), ellipse(2, -3, 3, 1.5, 'rgba(255,255,255,0.7)', C.ink, 0.8), line('M5 0 L10 1 M-2 1 L-5 5 M1 1 L0 5 M3 1 L4 5', C.ink, 0.9));

// ── Things ──
const tent = (x: number, y: number, s: number, col: string = HL): Svg => at(x, y, s, path('M-30 0 C-28 -26 28 -26 30 0 Z', col, C.ink, 1.8), path('M-8 0 L0 -18 L8 0 Z', '#7a3a1e', C.ink, 1.4), line('M-30 0 C-14 -30 14 -30 30 0', C.ink, 1, '2 2'), line('M-30 0 L-38 4 M30 0 L38 4', C.grey, 1.2));
const pack = (x: number, y: number, s: number, col: string = HL): Svg => at(x, y, s, rect(-12, -30, 24, 30, col, 6, C.ink, 1.8), rect(-12, -30, 24, 9, col, 6, C.ink, 1.6), rect(-8, -14, 16, 10, col, 3, C.ink, 1.4), path('M-6 -30 C-6 -36 6 -36 6 -30', 'none', C.ink, 1.6));
const boot = (x: number, y: number, s: number, col: string = C.brown): Svg => at(x, y, s, path('M-6 -18 L4 -18 L5 -6 L14 -3 L14 2 L-7 2 Z', col, C.ink, 1.6), line('M-3 -14 L3 -14 M-3 -10 L3 -10', C.white, 1.1), rect(-7, 0, 21, 3, C.dark, 1, C.ink, 1));
const bottle = (x: number, y: number, s: number, col: string = HL): Svg => at(x, y, s, rect(-7, -26, 14, 28, col, 4, C.ink, 1.8), rect(-4, -32, 8, 7, C.dark, 2, C.ink, 1.4), rect(-5, -14, 10, 14, '#bfe3f5', 2, null));
const mapSheet = (x: number, y: number, w: number, h: number, ...k: Svg[]) => all(rect(x, y, w, h, '#f7f1dc', 2, C.ink, 1.6), line(`M${x + w / 3} ${y} L${x + w / 3} ${y + h} M${x + (2 * w) / 3} ${y} L${x + (2 * w) / 3} ${y + h}`, C.grey2, 1), ...k);
/** Compass base plate; the needle points up (north) unless `needle` says otherwise. */
const compass = (x: number, y: number, s: number, needle = 0, plateDeg = 0): Svg => turn(x, y, plateDeg, g(`scale(${s})`, rect(-12, -22, 24, 40, 'rgba(230,240,248,0.9)', 4, C.ink, 1.6), line('M0 -20 L0 -12', HL, 2.4), path('M0 -22 L-3 -16 L3 -16 Z', HL, null), circle(0, 4, 10, C.white, C.ink, 1.6),
  turn(0, 4, needle - plateDeg, path('M0 -9 L2.6 0 L-2.6 0 Z', C.red, C.ink, 0.8), path('M0 9 L2.6 0 L-2.6 0 Z', C.white, C.ink, 0.8))));
const fire = (x: number, y: number, s: number): Svg => at(x, y, s, line('M-12 2 L12 -4 M-12 -4 L12 2', C.brown, 4), path('M0 -22 C6 -14 10 -10 8 -2 C6 2 -6 2 -8 -2 C-10 -8 -4 -12 0 -22 Z', C.orange, C.ink, 1.4), path('M0 -12 C3 -8 4 -6 3 -2 L-3 -2 C-4 -6 -2 -8 0 -12 Z', C.yellow, null));
const stoneRing = (x: number, y: number, w: number) => all(...Array.from({ length: 7 }, (_, i) => stone(x - w / 2 + (i * w) / 6, y, 5, 3.4)));
const phone = (x: number, y: number, s: number, ...k: Svg[]) => at(x, y, s, rect(-14, -26, 28, 52, C.dark, 5, C.ink, 1.8), rect(-11, -21, 22, 40, '#eaf4fb', 2, null), ...k);
const bars = (x: number, y: number, n: number, col: string = HL) => all(...[0, 1, 2, 3].map((i) => rect(x + i * 5, y - 4 - i * 3, 3.6, 4 + i * 3, i < n ? col : C.grey2, 1, null)));
const house = (x: number, y: number, s: number, col: string = C.red) => at(x, y, s, rect(-16, -20, 32, 20, col, 1, C.ink, 1.6), path('M-20 -20 L0 -36 L20 -20 Z', C.dark, C.ink, 1.6), rect(-4, -12, 8, 12, C.white, 1, C.ink, 1.2), rect(-13, -16, 7, 6, '#bfe3f5', 1, C.ink, 1), rect(6, -16, 7, 6, '#bfe3f5', 1, C.ink, 1));
const clock = (x: number, y: number, r: number, hDeg: number, mDeg = 0) => all(circle(x, y, r, C.white, C.ink, 1.6),
  line(`M${x} ${y} L${(x + Math.sin((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} ${(y - Math.cos((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} M${x} ${y} L${(x + Math.sin((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)} ${(y - Math.cos((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)}`, C.ink, 1.8));
const bench = (x: number, y: number, w: number) => all(rect(x - w / 2, y, w, 4, C.brown, 1, C.ink, 1.3), line(`M${x - w / 2 + 3} ${y + 4} L${x - w / 2 + 3} ${y + 12} M${x + w / 2 - 3} ${y + 4} L${x + w / 2 - 3} ${y + 12}`, C.brown, 2.4));
const markBand = (x: number, y: number, w = 6, h = 4) => rect(x - w / 2, y - h / 2, w, h, HL, 1, C.ink, 0.8);
const trunk = (x: number, y: number, s = 1) => at(x, y, s, rect(-3, -30, 6, 30, C.brown, 1, C.ink, 1.2), path('M0 -54 L-12 -26 L12 -26 Z', C.green, C.ink, 1.3));

// ── 4811 Vandringsutrustning ──
const M1: Record<string, Svg> = {
  // friluftsliv: free time out in nature – a tent by the lake, a hiker on the path, a canoe on the water, the sun and a heart
  'frilv.friluftsliv': all(rect(0, 0, 120, 112, SKY, 0, null), path('M0 60 L30 30 L52 50 L80 22 L120 56 L120 112 L0 112 Z', '#b9d39c', C.ink, 1.4), rect(0, 70, 120, 42, GRASS, 0, null),
    ellipse(80, 84, 34, 9, WATER, C.ink, 1.4), path('M66 82 L94 82 L90 86 L70 86 Z', C.red, C.ink, 1.2), circle(80, 78, 3, C.skin, C.ink, 1), line('M74 76 L88 88', C.brown, 1.6),
    tent(26, 92, 0.55, C.yellow), hiker(50, 108, 0.42, { top: HL, pack: C.green }), pine(108, 104, 0.6), pine(8, 76, 0.5), sunAt(102, 16, 6), at(56, 22, 1, path('M0 6 C-10 -1 -8 -9 -3 -9 C-1 -9 0 -7 0 -5 C0 -7 1 -9 3 -9 C8 -9 10 -1 0 6 Z', C.red, C.ink, 1.2)), ground),
  // vandringsutrustning: everything for the hike laid out on the floor – backpack, boots, bottle, map, jacket, head torch
  'frilv.vandringsutrustning': all(rect(6, 20, 108, 90, '#efe6d3', 4, C.ink, 1.4), pack(60, 74, 1.25, HL), boot(18, 104, 0.9), boot(34, 106, 0.9),
    bottle(96, 104, 0.85, C.sky), mapSheet(80, 28, 28, 22, line('M84 44 C90 34 96 46 104 32', HL, 1.4, '2 2')), path('M10 28 L34 28 L38 38 L32 40 L32 60 L12 60 L12 40 L6 38 Z', C.red, C.ink, 1.4), line('M22 28 L22 60', C.ink, 1),
    at(100, 70, 1, ellipse(0, 0, 10, 3.4, 'none', C.dark, 2.6), rect(-4, -4, 8, 7, C.yellow, 2, C.ink, 1.2))),
  // sovsäck: someone asleep inside the bag in the tent at night – only the face shows, Z Z
  'frilv.sovsäck': all(rect(0, 0, 120, 112, '#2f3a5c', 0, null), moon(18, 16, 7), star(44, 12, 2, C.white), star(100, 20, 2, C.white), rect(0, 96, 120, 16, '#4b5a49', 0, null),
    path('M14 92 C14 74 26 70 40 70 L100 72 C112 74 114 88 108 96 L22 98 C16 98 14 96 14 92 Z', HL, C.ink, 2), path('M18 84 C20 72 38 70 44 78 C40 92 22 94 18 84 Z', '#c6431f', C.ink, 1.4), line('M48 74 L48 96', C.ink, 1, '3 2'), line('M60 74 C74 70 90 72 104 76', '#c6431f', 1.2),
    g('translate(31 82) rotate(-75)', headOf({ face: 'sleep' })), num(58, 52, 'Z', 12, C.white), num(70, 40, 'Z', 9, C.white), line('M4 112 L116 112', '#8a93a8', 2)),
  // liggunderlag: an empty thin mat rolled out on the ground – the cold from the ground (flakes, arrows) stops under it
  'frilv.liggunderlag': all(forestBg, rect(0, 92, 120, 20, '#9c8a6e', 0, null), ...[20, 44, 68, 92].map((x) => all(flake(x, 104, 0.8), line(`M${x} 98 L${x} 92`, '#5aa7d6', 1.6), path(`M${x - 3} 93 L${x} 89 L${x + 3} 93 Z`, '#5aa7d6', null))),
    path('M10 86 L96 86 L96 80 L10 80 Z', HL, C.ink, 1.8), ...[22, 34, 46, 58, 70, 82].map((x) => line(`M${x} 81 L${x} 85`, '#c6431f', 1.2)), circle(102, 78, 9, HL, C.ink, 1.8), circle(102, 78, 5, 'none', '#c6431f', 1.4), circle(102, 78, 1.6, '#c6431f', null),
    pine(16, 60, 0.6), pine(104, 58, 0.5), line('M4 92 L116 92', C.ink, 1.6)),
  // underställ: the long-sleeved wool top and the long johns laid out, nothing else
  'frilv.underställ': all(path('M30 8 L50 8 C52 12 68 12 70 8 L90 8 L108 22 L102 34 L90 26 L90 56 L30 56 L30 26 L18 34 L12 22 Z', '#e9e3d6', C.ink, 1.8), path('M50 8 C54 16 66 16 70 8', 'none', C.ink, 1.4),
    line('M34 20 L86 20 M34 32 L86 32 M34 44 L86 44', '#c9bfa8', 1.4, '3 3'), path('M36 62 L84 62 L86 112 L66 112 L60 76 L54 112 L34 112 Z', '#e9e3d6', C.ink, 1.8), line('M38 72 L82 72 M38 86 L56 86 M64 86 L82 86 M38 100 L55 100 M65 100 L83 100', '#c9bfa8', 1.4, '3 3'),
    rect(34, 106, 20, 6, '#d6cdb9', 1, C.ink, 1.2), rect(66, 106, 20, 6, '#d6cdb9', 1, C.ink, 1.2)),
  // lager på lager: three layers inside each other – the thin white base, the green fleece, the orange shell outside
  'frilv.lager-på-lager': ((): Svg => {
    // one garment: body + sleeves, `w` = thickness (wider outline), optional hood and zip
    const top = (x: number, y: number, s: number, col: string, w: number, hood = false, zip = false): Svg => at(x, y, s,
      hood ? path('M-9 -24 C-12 -36 12 -36 9 -24 Z', col, C.ink, 1.4) : '',
      path(`M${-10 - w} -24 L${10 + w} -24 L${22 + w} 2 L${14 + w} 6 L${8 + w} -8 L${8 + w} 22 L${-8 - w} 22 L${-8 - w} -8 L${-14 - w} 6 L${-22 - w} 2 Z`, col, C.ink, 1.6),
      path('M-5 -24 C-3 -19 3 -19 5 -24', 'none', C.ink, 1.2), zip ? line('M0 -22 L0 22', C.ink, 1.4) : '', w > 2 ? line(`M${-6 - w} 0 L${6 + w} 0 M${-6 - w} 10 L${6 + w} 10`, 'rgba(0,0,0,0.15)', 1.4, '2 2') : '');
    // the hiker in the middle wears all three: shell open over fleece, fleece open over the white base layer
    const worn = at(60, 84, 1,
      appear('fl-lag3', 60, path('M-20 -22 L20 -22 L34 6 L25 11 L17 -4 L17 26 L-17 26 L-17 -4 L-25 11 L-34 6 Z', HL, C.ink, 1.8), path('M-8 -32 C-12 -44 12 -44 8 -32', 'none', C.ink, 1.4)),
      appear('fl-lag2', 35, path('M-15 -22 L15 -22 L27 4 L20 8 L13 -4 L13 26 L-13 26 L-13 -4 L-20 8 L-27 4 Z', C.green, C.ink, 1.6)),
      path('M-10 -22 L10 -22 L20 2 L15 5 L9 -4 L9 26 L-9 26 L-9 -4 L-15 5 L-20 2 Z', '#f6f3ec', C.ink, 1.4),
      appear('fl-lag2b', 35, path('M-15 -22 L-4 -22 L-4 26 L-13 26 Z M15 -22 L4 -22 L4 26 L13 26 Z', C.green, C.ink, 1.4)),
      appear('fl-lag3b', 60, path('M-20 -22 L-9 -22 L-9 26 L-17 26 Z M20 -22 L9 -22 L9 26 L17 26 Z', HL, C.ink, 1.6)),
      circle(0, -32, 9, C.skin, C.ink, 1.6), path('M-9 -33 C-10 -44 10 -44 9 -33 C5 -38 -5 -38 -9 -33 Z', C.hair, C.ink, 1.1), circle(-3, -32, 1.1, C.ink, null), circle(3, -32, 1.1, C.ink, null), line('M-3 -28 Q0 -26 3 -28', C.ink, 1.2));
    return all(rect(4, 4, 112, 34, '#efe6d3', 4, null), top(20, 24, 0.5, '#f6f3ec', 0), num(40, 27, '+', 12), top(60, 24, 0.5, C.green, 4, false, true), num(80, 27, '+', 12), top(100, 24, 0.5, HL, 7, true, true),
      line('M60 40 L60 48', C.ink, 2), path('M55 46 L60 52 L65 46 Z', C.ink, null), worn, line('M4 112 L116 112', C.grey2, 2));
  })(),
  // vattenflaska: a full water bottle with a drop
  'frilv.vattenflaska': all(bottle(60, 104, 2.6, HL), path('M96 28 C96 36 104 36 104 28 C104 24 100 20 100 16 C100 20 96 24 96 28 Z', WATER, C.ink, 1.4), ground),
  // myggmedel: a spray on the forearm – the mosquitoes turn away, one crossed out
  'frilv.myggmedel': all(path('M0 90 L20 86 L24 104 L0 108 Z', C.sky, C.ink, 1.8), path('M20 88 L76 78 L80 94 L24 102 Z', C.skin, C.ink, 1.8), ellipse(82, 86, 8, 9, C.skin, C.ink, 1.8), at(92, 46, 1, rect(-8, -6, 16, 34, HL, 4, C.ink, 1.8), rect(-5, -14, 10, 8, C.white, 2, C.ink, 1.4), rect(-8, -16, 6, 4, C.dark, 1, C.ink, 1)),
    moving('fl-spray', '0%,10%{opacity:0;transform:translate(10px,-6px)}50%,100%{opacity:1;transform:translate(0,0)}', { dur: 2.6 }, ...[[70, 44], [62, 52], [58, 40], [66, 60], [54, 62]].map(([x, y]) => circle(x!, y!, 1.8, '#bfe3f5', C.ink, 0.6))),
    mosquito(26, 52, 1.6), cross(26, 52, 1.4), mosquito(18, 24, 1.2), line('M26 24 L36 20', C.grey, 1.2, '2 2'), mosquito(48, 18, 1.2), line('M54 16 L62 10', C.grey, 1.2, '2 2')),
};

// ── 4812 Leder och markeringar ──
const M2: Record<string, Svg> = {
  // led (väg i naturen): a long trail winding from the front to the far hills, orange marks along it
  'frilv.led-kropp.2': all(rect(0, 0, 120, 112, SKY, 0, null), path('M0 52 L36 30 L60 44 L90 24 L120 40 L120 112 L0 112 Z', '#b9d39c', C.ink, 1.4), rect(0, 64, 120, 48, GRASS, 0, null),
    path('M40 112 C44 96 86 92 76 80 C68 70 36 72 46 62 C54 54 82 54 84 44 C85 38 74 34 80 30', 'none', '#c8b38a', 7), path('M40 112 C44 96 86 92 76 80 C68 70 36 72 46 62 C54 54 82 54 84 44 C85 38 74 34 80 30', 'none', HL, 1.8, ),
    trunk(96, 100, 0.7), markBand(96, 88, 4.4, 3), trunk(24, 84, 0.6), markBand(24, 74, 4, 3), trunk(100, 64, 0.45), markBand(100, 57, 3, 2), trunk(30, 56, 0.4), markBand(30, 50, 3, 2), hiker(52, 104, 0.3, { top: C.purple, pack: C.green })),
  // ledmarkering: close-up of one trunk with a painted orange band; the path goes by behind it
  'frilv.ledmarkering': all(forestBg, path('M0 100 C30 92 60 96 120 88', 'none', '#c8b38a', 8), pine(14, 70, 0.6), pine(104, 66, 0.55), rect(46, 0, 28, 112, '#8d6a48', 0, C.ink, 2), line('M52 10 L52 30 M66 40 L66 62 M54 76 L54 96', '#6b4e33', 1.6),
    waPulse('fl-mark', rect(46, 38, 28, 14, HL, 1, C.ink, 1.8)), hiker(98, 106, 0.32, { top: C.sky, pack: C.green })),
  // röse (på fjället): on bare fell a heap of stones with an orange-painted top, the next cairn further up
  'frilv.röse.2': all(fellBg, path('M18 112 C36 98 60 96 76 74 C84 62 90 56 96 48', 'none', '#b7ab8c', 3, ), stone(48, 108, 16, 6), stone(46, 100, 13, 5), stone(50, 93, 10, 4.4), stone(47, 87, 7, 3.6), stone(49, 82, 5, 3, HL),
    at(94, 52, 0.35, stone(0, 0, 16, 6), stone(0, -8, 12, 5), stone(0, -15, 8, 4), stone(0, -21, 5, 3, HL)), line('M4 112 L116 112', C.grey2, 2)),
  // kryssled: snow, a row of poles with red crosses on top going away, ski tracks along them
  'frilv.kryssled': all(rect(0, 0, 120, 112, '#e5eef5', 0, null), path('M0 58 L40 34 L70 50 L100 30 L120 44 L120 112 L0 112 Z', SNOW, C.ink, 1.4),
    line('M18 112 C40 92 60 76 92 54 M28 112 C48 94 66 78 96 56', '#b9c8d6', 1.6), ...[[20, 104, 1], [52, 82, 0.75], [76, 66, 0.55], [94, 56, 0.4]].map(([x, y, s]) => at(x!, y!, s!, rect(-1.6, -40, 3.2, 40, '#6b4e33', 0.5, C.ink, 1), line('M-7 -46 L7 -32 M7 -46 L-7 -32', C.red, 4.2))), flake(108, 20), flake(30, 18, 0.8)),
  // följa (gå längs): the hiker walks on along the marked trail, past the orange marks
  'frilv.följa.6': all(forestBg, path('M0 104 C30 100 60 92 120 70', 'none', '#c8b38a', 9), trunk(30, 86, 0.6), markBand(30, 76, 4, 3), trunk(72, 76, 0.55), markBand(72, 66, 4, 3), trunk(108, 62, 0.45), markBand(108, 54, 3, 2),
    moving('fl-folj', '0%{transform:translate(-50px,14px)}70%,100%{transform:translate(0,0)}', { dur: 3.4 }, hiker(84, 88, 0.42, { top: HL, pack: C.green }, undefined, 6)), line('M96 78 L108 72', HL, 2), path('M106 69 L112 71 L107 76 Z', HL, null)),
  // gå fel: the marks go straight on, but the hiker has taken the unmarked side path – no marks there, a red cross, ?
  'frilv.gå-fel.2': all(forestBg, path('M0 102 C40 98 80 92 120 86', 'none', '#c8b38a', 9), trunk(40, 90, 0.55), markBand(40, 81, 4, 3), trunk(100, 82, 0.5), markBand(100, 74, 3.6, 2.6),
    path('M60 96 C58 80 40 66 30 50', 'none', '#d9ccae', 6), cross(26, 46, 1.2),
    moving('fl-fel', '0%,10%{transform:translate(18px,30px)}70%,100%{transform:translate(0,0)}', { dur: 3.4 }, hiker(42, 76, 0.36, { top: HL, pack: C.green, face: 'worry' })), circle(60, 40, 7, C.white, C.ink, 1.3), num(60, 44.5, '?', 10, C.navy)),
  // rasta: two hikers sit on a stone with the packs put down beside them, one drinks from a cup; the pack comes off
  'frilv.rasta': all(forestBg, stone(56, 104, 40, 9), pine(108, 76, 0.6), pine(12, 72, 0.5),
    at(38, 98, 1, rect(-10, -24, 20, 18, C.green, 2, C.ink, 1.6), line('M-6 -6 L-8 4 M6 -6 L8 4', C.navy, 4), g('translate(0 -32)', headOf({ face: 'smile' })), line('M6 -18 L12 -26', C.ink, 4.4), circle(12, -27, 2.4, C.skin, C.ink, 1), rect(10, -33, 6, 6, C.white, 1, C.ink, 1), line('M13 -36 L13 -40', C.grey, 1)),
    at(74, 98, 1, rect(-10, -24, 20, 18, C.purple, 2, C.ink, 1.6), line('M-6 -6 L-8 4 M6 -6 L8 4', C.navy, 4), g('translate(0 -32)', headOf({ face: 'smile', long: true }))),
    pack(14, 110, 0.6, C.red), moving('fl-rasta', '0%,10%{transform:translate(-8px,-30px)}60%,100%{transform:translate(0,0)}', { dur: 3 }, pack(100, 110, 0.6, HL)), ground),
  // rastplats: by the trail a table with two benches under the trees and a waste bin – nobody there
  'frilv.rastplats': all(forestBg, path('M0 100 C40 96 80 98 120 92', 'none', '#c8b38a', 7), pine(14, 70, 0.7), birch(104, 70, 0.8), pine(84, 60, 0.5),
    rect(34, 66, 52, 6, HL, 2, C.ink, 1.6), line('M40 72 L36 92 M80 72 L84 92', C.brown, 3), bench(60, 80, 64), rect(98, 76, 10, 14, C.green, 2, C.ink, 1.4), line('M98 80 L108 80', C.ink, 1)),
  // tillgänglighetsanpassad: a wide, flat boardwalk – a wheelchair rolls on it; the grey path beside has steps and stones
  'frilv.tillgänglighetsanpassad': all(forestBg, faded(path('M4 112 L4 96 L16 96 L16 84 L28 84 L28 72 L40 72 L40 112 Z', '#a7a39a', C.ink, 1.4), stone(14, 106, 5, 3), stone(32, 104, 4, 2.6)),
    path('M44 112 L54 84 L116 84 L116 112 Z', '#d9b98a', C.ink, 1.6), line('M50 98 L116 98 M47 106 L116 106 M52 90 L116 90', '#b8955f', 1),
    at(84, 84, 1, circle(-6, -6, 10, 'none', C.ink, 2.2), circle(-6, -6, 2, C.ink, null), rect(-12, -28, 14, 16, HL, 2, C.ink, 1.6), line('M-6 -14 L8 -14 L10 -4', C.navy, 4), g('translate(-4 -36)', headOf({ face: 'smile' })), line('M2 -24 L-2 -10', C.ink, 4), circle(-2, -10, 2.4, C.skin, C.ink, 1), line('M8 -2 L10 -2', C.ink, 2), circle(8, -2, 2, C.ink, null)),
    pine(100, 66, 0.5)),
};

// ── 4813 Tält och lägerplats ──
const M3: Record<string, Svg> = {
  // tält: one dome tent close up, nothing else
  'frilv.tält': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 90, 120, 22, GRASS, 0, null), tent(60, 100, 1.55, HL), ground),
  // tälta/slå upp: the tent rises on its poles while she pushes in the last peg
  'frilv.slå-upp.3': all(forestBg, moving('fl-upp', '0%,10%{transform:translate(0,30px) scale(1,.15)}65%,100%{transform:translate(0,0) scale(1,1)}', { dur: 3.2 }, g('translate(70 100)', tent(0, 0, 1, HL))),
    hiker(22, 110, 0.5, { top: C.green, long: true, pack: null }, [[16, -4], [10, -4]]), at(34, 106, 1, line('M0 -10 L0 4', C.grey, 2.2), line('M-3 -10 L3 -10', C.dark, 2)), ground),
  // tältpinne: close-up of a peg pushed into the ground, holding the tent line; two more pegs lie beside it
  'frilv.tältpinne': all(rect(0, 0, 120, 80, '#e9f2e1', 0, null), rect(0, 80, 120, 32, '#9c8a6e', 0, null), path('M0 10 L40 10 C50 40 70 60 64 80', 'none', HL, 3), line('M0 10 L40 10', HL, 3),
    moving('fl-pinne', '0%,10%{transform:translate(0,-18px)}60%,100%{transform:translate(0,0)}', { dur: 2.8 }, at(66, 80, 1, path('M-3 -12 L3 -12 L1 26 L-1 26 Z', HL, C.ink, 1.6), path('M-6 -12 L6 -12 L6 -16 L-6 -16 Z', HL, C.ink, 1.4))), line('M4 80 L116 80', C.ink, 1.8),
    turn(26, 76, 84, path('M-2 -14 L2 -14 L1 14 L-1 14 Z', C.grey, C.ink, 1.2)), turn(98, 76, 96, path('M-2 -14 L2 -14 L1 14 L-1 14 Z', C.grey, C.ink, 1.2))),
  // lägerplats: a wild site by the lake – a small tent among the trees, a ring of stones with a fire, evening sky
  'frilv.lägerplats': all(rect(0, 0, 120, 112, '#f4d9b0', 0, null), path('M0 60 L40 40 L70 56 L120 36 L120 112 L0 112 Z', '#9fbf88', C.ink, 1.4), ellipse(84, 74, 40, 10, WATER, C.ink, 1.4), rect(0, 82, 120, 30, GRASS, 0, null),
    tent(34, 100, 0.7, HL), stoneRing(76, 104, 18), fire(76, 102, 0.6), pine(8, 92, 0.7), pine(108, 96, 0.6), sunAt(100, 22, 6), ground),
  // campingplats: rows of tents and small cabins on cut grass, a service house with a shower head, a barrier at the gate
  'frilv.campingplats': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 50, 120, 62, '#bfe0a2', 0, null),
    ...[[18, 64], [42, 64], [66, 64]].map(([x, y]) => tent(x!, y!, 0.3, C.yellow)), ...[[18, 86], [42, 86], [66, 86]].map(([x, y]) => tent(x!, y!, 0.36, HL)),
    ...[[96, 62], [96, 84]].map(([x, y]) => at(x!, y!, 0.6, rect(-14, -14, 28, 14, C.brown, 1, C.ink, 1.4), path('M-17 -14 L0 -26 L17 -14 Z', C.red, C.ink, 1.4))),
    rect(6, 22, 44, 24, C.white, 2, C.ink, 1.6), path('M2 22 L28 10 L54 22 Z', C.dark, C.ink, 1.4), at(40, 32, 1, line('M0 -6 L0 0 L-4 0', C.ink, 1.4), path('M-7 0 L-1 0 L-2 2 L-6 2 Z', C.grey, C.ink, 0.8), line('M-6 4 L-6 7 M-4 4 L-4 7 M-2 4 L-2 7', C.sky, 1.2)),
    rect(16, 32, 10, 14, C.brown, 1, C.ink, 1.2), line('M74 108 L116 100', C.red, 3), line('M74 108 L116 100', C.white, 1.4, '4 4'), rect(70, 100, 6, 12, C.grey, 1, C.ink, 1.2), ground),
  // jämn (yta): perfectly flat ground – a ball lies still and the bubble of the level sits in the middle; grey bumpy ground beside
  'frilv.jämn.4': all(faded(path('M4 52 C14 36 22 58 32 44 C40 34 48 52 56 46 L56 60 L4 60 Z', '#9c8a6e', C.ink, 1.4), circle(30, 36, 5, C.grey, C.ink, 1.2), line('M24 28 L36 24', C.grey, 1.4)),
    rect(6, 92, 108, 20, '#9c8a6e', 0, null), line('M6 92 L114 92', C.ink, 2.4), circle(28, 84, 8, HL, C.ink, 1.6),
    rect(50, 80, 56, 12, C.yellow, 2, C.ink, 1.6), rect(70, 82, 16, 8, '#d7f0c8', 3, C.ink, 1.2), circle(78, 86, 2.8, C.white, C.ink, 1), line('M74 82 L74 90 M82 82 L82 90', C.ink, 1)),
  // ta ner (tältet): the tent folds down (the dashed outline sinks), the pegs come up and the tent goes into its bag
  'frilv.ta-ner.2': all(forestBg, g('translate(50 92)', `<g opacity="0.45">${line('M-30 0 C-28 -26 28 -26 30 0', HL, 2, '4 3')}</g>`),
    waIn('fl-ner', 0, -16, line('M50 62 L50 84', HL, 4), path('M42 80 L50 90 L58 80 Z', HL, C.ink, 1)),
    path('M14 96 C30 92 60 92 84 96 L84 100 L14 100 Z', HL, C.ink, 1.4), at(96, 104, 1, rect(-8, -22, 16, 24, HL, 7, C.ink, 1.6), line('M-8 -14 L8 -14', C.ink, 1.2), line('M0 -22 L0 -26', C.ink, 1.6)),
    hiker(26, 110, 0.4, { top: C.green, pack: null }, [[12, -18], [-10, -24]]), at(31, 102, 1, line('M0 -6 L0 6', C.grey, 2)), ground),
};

// ── 4814 Karta och kompass ──
const M4: Record<string, Svg> = {
  // orientera kartan: the map in the hands turns until its north arrow points the same way as the needle – the lake on the map lies like the real lake
  'frilv.orientera-kartan': all(rect(0, 0, 120, 52, SKY, 0, null), rect(0, 40, 120, 72, GRASS, 0, null), ellipse(96, 46, 20, 5, WATER, C.ink, 1.2), pine(20, 46, 0.4), pine(60, 44, 0.35),
    moving('fl-ork', '0%,10%{transform:rotate(70deg)}65%,100%{transform:rotate(0deg)}', { dur: 3.4, spin: true }, mapSheet(26, 58, 60, 44, ellipse(70, 66, 9, 3.4, WATER, C.ink, 1), line('M34 96 L34 64', HL, 2.4), path('M34 60 L30 68 L38 68 Z', HL, null), path('M40 92 C50 82 58 88 64 76', 'none', C.brown, 1, ))),
    handAt(26, 98), handAt(86, 98), compass(98, 92, 0.8, 0)),
  // ta ut riktningen: the compass on the map lies along the line from here (dot) to the goal (flag); the big arrow shows the way
  'frilv.ta-ut-riktningen': all(mapSheet(6, 8, 108, 100, path('M14 60 C30 52 40 70 58 62', 'none', '#7ab0d6', 3), path('M70 24 C80 30 90 22 102 30', 'none', C.brown, 1), path('M66 34 C78 40 92 32 106 40', 'none', C.brown, 1)),
    circle(30, 92, 4, C.red, C.ink, 1.2), at(92, 26, 1, line('M0 0 L0 -14', C.ink, 1.6), path('M0 -14 L10 -10 L0 -6 Z', C.red, C.ink, 1)), line('M30 92 L92 26', C.ink, 1.2, '3 3'),
    compass(52, 66, 1.3, 0, 43), waIn('fl-rikt', -14, 14, line('M70 52 L86 34', HL, 4), path('M90 30 L80 34 L86 40 Z', HL, C.ink, 1))),
  // riktmärke: the hiker picks out the tall tree on the far hill and walks straight toward it; the other trees are grey
  'frilv.riktmärke': all(rect(0, 0, 120, 112, SKY, 0, null), path('M0 70 C30 60 60 34 90 30 C104 28 116 40 120 44 L120 112 L0 112 Z', GRASS, C.ink, 1.4), faded(pine(30, 84, 0.5), pine(52, 72, 0.4), pine(110, 70, 0.45), pine(12, 92, 0.5)),
    waPulse('fl-rm', circle(92, 14, 16, 'rgba(228,87,46,0.18)', null)), pine(92, 32, 0.6, HL), line('M26 98 L88 34', HL, 1.6, '4 3'), hiker(26, 108, 0.36, { top: C.purple, pack: C.green }, [[-13, -26], [16, -44]])),
};

// ── 4815 Eldning och matlagning ute ──
const M5: Record<string, Svg> = {
  // tändsticka: an open box and one match that burns
  'frilv.tändsticka': all(at(46, 84, 1, rect(-30, -14, 60, 28, C.yellow, 2, C.ink, 1.8), rect(-30, -14, 60, 8, '#b08a3e', 1, C.ink, 1.2), ...[-20, -12, -4, 4, 12].map((x) => all(rect(x - 1.6, -24, 3.2, 14, C.tan, 1, C.ink, 0.8), circle(x, -24, 2.4, C.red, C.ink, 0.8)))),
    turn(92, 56, 30, rect(-2, -4, 4, 40, C.tan, 1, C.ink, 1.2), circle(0, -5, 3.4, '#3a2a20', null), waPulse('fl-flam', path('M0 -26 C5 -18 6 -12 3 -7 L-3 -7 C-6 -12 -4 -18 0 -26 Z', C.orange, C.ink, 1.2), path('M0 -18 C2 -14 2 -11 1 -8 L-1 -8 C-2 -11 -1 -14 0 -18 Z', C.yellow, null)))),
  // näver: a fallen birch log; a curl of the thin white bark with black marks comes off it
  'frilv.näver': all(rect(0, 0, 120, 112, '#eef3e6', 0, null), at(52, 84, 1, rect(-44, -14, 88, 28, C.white, 12, C.ink, 1.8), ellipse(44, 0, 6, 14, '#e8d6b8', C.ink, 1.6), line('M-30 -8 L-20 -8 M-6 4 L6 4 M14 -6 L22 -6 M-36 6 L-28 6', C.ink, 2)),
    path('M74 54 C88 40 108 42 110 56 C112 66 100 70 92 64 C86 58 92 52 98 56', HL, C.ink, 1.6), path('M74 54 C88 40 108 42 110 56 C112 66 100 70 92 64 C86 58 92 52 98 56', '#f8f4ec', C.ink, 1.6), line('M86 48 L92 47 M102 60 L106 59', C.ink, 1.6), ground),
  // grillplats: a ring of stones with a grate over it, a log pile and a bench by the trees
  'frilv.grillplats': all(forestBg, pine(14, 72, 0.6), birch(104, 72, 0.7), stoneRing(58, 98, 36), rect(40, 86, 36, 3, C.dark, 1, C.ink, 1), line('M44 86 L44 98 M72 86 L72 98', C.dark, 1.6), fire(58, 96, 0.55),
    at(100, 106, 1, ...[0, 1, 2].map((i) => all(rect(-12, -6 - i * 6, 24, 6, C.tan, 3, C.ink, 1.2), circle(12, -3 - i * 6, 3, '#e8d6b8', C.ink, 1)))), bench(20, 96, 22), ground),
  // göra upp eld: hands set the match to the bark and twigs; the fire grows
  'frilv.göra-upp-eld': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null), stoneRing(60, 104, 50), line('M42 100 L60 66 L78 100 M50 100 L60 70 M70 100 L60 70', C.brown, 3), path('M50 98 C56 92 64 92 70 98 Z', C.white, C.ink, 1.2),
    waGrow('fl-eld', path('M60 58 C70 70 76 80 72 96 L48 96 C44 82 50 70 60 58 Z', C.orange, C.ink, 1.4), path('M60 72 C64 78 66 84 64 94 L56 94 C54 86 56 78 60 72 Z', C.yellow, null)),
    handAt(26, 92), turn(30, 90, 60, rect(-1.4, -2, 2.8, 20, C.tan, 1, C.ink, 1), circle(0, 19, 2, '#3a2a20', null)), ground),
  // engångsgrill: a small foil tray grill with glowing coal on stones, two sausages on the grate
  'frilv.engångsgrill': all(rect(0, 0, 120, 112, '#eef3e6', 0, null), stone(30, 104, 14, 6), stone(90, 104, 14, 6), path('M18 80 L102 80 L94 98 L26 98 Z', '#c9ced4', C.ink, 1.8), line('M30 84 L90 84', '#9aa3ad', 1),
    ...[30, 42, 54, 66, 78, 90].map((x) => circle(x, 79, 4, '#3d3f4a', null)), ...[36, 60, 84].map((x) => circle(x, 78, 2, C.orange, null)), line('M20 74 L100 74 M20 74 L20 80 M100 74 L100 80', C.dark, 1.4), ...[30, 46, 62, 78, 94].map((x) => line(`M${x} 70 L${x} 78`, C.dark, 1)),
    rect(36, 66, 22, 6, '#c8553d', 3, C.ink, 1.2), rect(64, 66, 22, 6, '#c8553d', 3, C.ink, 1.2), ground),
  // stormkök: a camp stove with a windshield, a pot on it, the blue flame; the wind lines bend round it
  'frilv.stormkök': all(rect(0, 0, 120, 112, '#eef3e6', 0, null), path('M30 108 L90 108 L86 76 L34 76 Z', HL, C.ink, 1.8), ...[42, 52, 62, 72].map((x) => circle(x, 92, 2.4, '#c6431f', null)), rect(36, 56, 48, 22, C.silver, 4, C.ink, 1.8), rect(32, 54, 56, 5, C.grey, 2, C.ink, 1.4),
    path('M42 76 C46 70 50 74 52 70 C54 74 58 70 60 76 C62 70 66 74 68 70 C70 74 74 70 78 76', 'none', '#3a7bd5', 2), line('M54 48 C52 42 56 38 54 32 M66 48 C64 42 68 38 66 32', C.grey, 1.4),
    line('M4 70 C14 70 20 64 26 56 M4 86 C12 86 20 80 24 72 M116 70 C106 70 100 64 94 56', C.grey, 1.6, '3 3'), ground),
  // frystorkad: a light pouch with a snowflake on it; hot water from the kettle goes in, steam comes up
  'frilv.frystorkad': all(at(52, 108, 1, path('M-22 0 L-24 -54 C-24 -58 24 -58 24 -54 L22 0 Z', HL, C.ink, 1.8), line('M-24 -48 L24 -48', C.ink, 1.2), flake(0, -24, 2)),
    at(92, 40, 1, path('M-12 -8 L12 -8 L14 14 L-14 14 Z', C.silver, C.ink, 1.6), line('M-14 -2 L-24 -10', C.silver, 3), path('M12 -6 C20 -6 20 6 13 6', 'none', C.ink, 2)), moving('fl-vatten', '0%,10%{opacity:0}40%,100%{opacity:1}', { dur: 2.4 }, path('M68 32 C62 38 58 44 58 52', 'none', WATER, 3)),
    line('M44 44 C42 38 46 34 44 28 M58 44 C56 38 60 34 58 28', C.grey, 1.4), ground),
  // pinnbröd: a spiral of dough wound round a stick, held over the fire
  'frilv.pinnbröd': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null), stoneRing(64, 104, 46), fire(64, 102, 0.9), line('M6 40 L104 76', C.brown, 3.4), handAt(10, 42),
    ...[0, 1, 2, 3, 4].map((i) => turn(66 + i * 7, 62 + i * 2.6, 20, ellipse(0, 0, 4.4, 7, '#e9c98f', C.ink, 1.2))), ground),
};

// ── 4816 Allemansrätten ──
const M6: Record<string, Svg> = {
  // hemfridszon: the area round the house is tinted inside a dashed ring; the tent stands outside it, the grey one inside is crossed out
  'frilv.hemfridszon': all(forestBg, ellipse(42, 82, 40, 26, 'rgba(228,87,46,0.18)', HL, 2.2), house(42, 86, 1.1), faded(tent(62, 104, 0.3, C.grey)), cross(62, 98, 1),
    tent(100, 106, 0.45, C.green), pine(112, 80, 0.5), pine(88, 66, 0.4)),
  // förstöra (skada): a hand breaks a living branch – it snaps with a red crack and the leaves fall
  'frilv.förstöra': all(forestBg, rect(14, 10, 14, 102, C.brown, 2, C.ink, 1.8), line('M28 50 L52 44', C.brown, 5),
    moving('fl-bryt', '0%,15%{transform:rotate(0deg)}60%,100%{transform:rotate(38deg)}', { dur: 3 }, g('translate(52 44)', line('M0 0 L40 -8', C.brown, 4), ellipse(30, -14, 8, 5, C.green, C.ink, 1.2), ellipse(42, -4, 8, 5, C.green, C.ink, 1.2), handAt(20, -4))),
    path('M50 38 L54 44 L48 46 L54 52', 'none', C.red, 2.2), appear('fl-lov', 50, ellipse(76, 96, 5, 3, C.green, C.ink, 1), ellipse(90, 104, 5, 3, C.green, C.ink, 1)), ground),
  // fiskekort: the permit card (a fish and a tick on it) in front of a fishing rod by the lake
  'frilv.fiskekort': all(rect(0, 0, 120, 70, SKY, 0, null), rect(0, 60, 120, 52, WATER, 0, null), line('M100 112 L60 8', C.brown, 2.4), line('M60 8 L52 70', C.grey, 1), circle(52, 72, 2.4, C.red, C.ink, 1),
    at(48, 90, 1, rect(-38, -22, 76, 44, C.white, 4, C.ink, 2), rect(-38, -22, 76, 10, HL, 4, C.ink, 1.6), path('M-24 6 C-14 -6 6 -6 12 6 C6 18 -14 18 -24 6 Z M12 6 L22 -2 L22 14 Z', '#7ab0d6', C.ink, 1.4), circle(-14, 3, 1.4, C.ink, null), check(28, 10, 0.9))),
};

// ── 4817 Säkerhet på utflykt ──
const M7: Record<string, Svg> = {
  // gå vilse: among the trees the footprints go round in a loop; the hiker turns, a question mark over the head
  'frilv.gå-vilse': all(rect(0, 0, 120, 112, '#cfe2c8', 0, null), pine(12, 50, 0.7), pine(40, 40, 0.6), pine(92, 44, 0.7), pine(112, 60, 0.6), pine(20, 100, 0.6), pine(104, 104, 0.6),
    ...Array.from({ length: 12 }, (_, i) => { const a = (i / 12) * Math.PI * 2; return ellipse(+(60 + Math.cos(a) * 30).toFixed(1), +(84 + Math.sin(a) * 14).toFixed(1), 2.4, 1.6, '#6b4e33', null); }),
    waSway('fl-vilse', 12, hiker(60, 96, 0.5, { top: HL, pack: C.green, face: 'worry' })), circle(84, 30, 9, C.white, C.ink, 1.4), num(84, 35.5, '?', 13, C.navy), circle(36, 22, 6, C.white, C.ink, 1.2), num(36, 26, '?', 9, C.navy)),
  // färdplan (för en tur): the plan on paper – a route from the house up to the mountain flag and a clock for the time back – handed to someone at home
  'frilv.färdplan.2': all(rect(4, 6, 80, 76, '#f7f1dc', 3, C.ink, 1.8), house(18, 70, 0.4), path('M18 64 C30 52 40 60 50 44 C56 34 64 36 70 22', 'none', HL, 2.2, ), path('M60 30 L70 14 L80 30 Z', '#c7b8a0', C.ink, 1.2), line('M70 14 L70 6', C.ink, 1.2), path('M70 6 L78 9 L70 12 Z', C.red, null),
    clock(66, 64, 10, 150, 0), bust(102, 82, 0.8, { top: C.purple, long: true }), handAt(84, 72), line('M4 112 L116 112', C.grey2, 2)),
  // mobiltäckning: on the hill the phone shows full bars; the mast sends out waves
  'frilv.mobiltäckning': all(rect(0, 0, 120, 112, SKY, 0, null), path('M0 80 L40 56 L76 74 L120 50 L120 112 L0 112 Z', GRASS, C.ink, 1.4),
    at(102, 56, 1, path('M-6 0 L0 -40 L6 0 Z', 'none', C.ink, 1.6), line('M-4 -14 L4 -14 M-3 -26 L3 -26', C.ink, 1.2), circle(0, -42, 2.4, C.red, null)), waPulse('fl-mast', path('M90 10 C86 6 86 22 90 18 M114 10 C118 6 118 22 114 18', 'none', HL, 2), path('M84 6 C78 2 78 26 84 22 M120 6', 'none', HL, 2)),
    phone(40, 62, 1.3, bars(-8, 6, 4), circle(0, -8, 5, C.white, C.ink, 1))),
  // larmnummer: the phone keypad – the keys 1, 1 and 2 are lit
  'frilv.larmnummer': all(phone(60, 58, 2, ...[0, 1, 2, 3].flatMap((r) => [0, 1, 2].map((c) => { const k = r * 3 + c, label = k < 9 ? String(k + 1) : k === 10 ? '0' : '', lit = label === '1' || label === '2';
    return label ? all(circle(-6.4 + c * 6.4, -13 + r * 8.4, 3, lit ? HL : C.white, C.ink, 0.6), num(-6.4 + c * 6.4, -11.4 + r * 8.4, label, 4.4, lit ? C.white : C.ink)) : ''; })))),
};

export const OUTDOOR_MOTIFS: Record<string, Svg> = { ...M1, ...M2, ...M3, ...M4, ...M5, ...M6, ...M7 };
