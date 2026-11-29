/**
 * Kultur & fritid → Naturupplevelser & reseliv → Upplevelser & äventyr, 4851–4857 (0.66): canoe, kayak, climbing,
 * diving and snorkelling, riding, boat trips and the safety of adventure activities – seen by a visitor who tries them.
 * No letters that give away the word (digits and simple signs are fine), no brands, no protected emblems.
 * Movement: `moving()`/`waIn()` move things with transform/opacity only; the base state is the poster frame.
 * The named part is orange (HL); grey is the reference.
 * Easily confused pairs get different kinds of picture: an open canoe with a one-bladed paddle (paddla) against a
 * closed, low kayak with a two-bladed paddle (kajak); the empty cockpit seen from above (sittbrunn) against the
 * fabric cover stretched over it (kapell); a whole indoor hall with many walls and people (klätterhall) against a
 * close-up of one wall full of holds (klättervägg); a person who rises from the ground into the saddle (sitta upp)
 * against one who slides down to the ground (sitta av); the slow horse with three hooves down (skritt), the
 * bouncing horse with diagonal legs (trav) and the stretched horse in the air (galopp); the gasp the moment one falls
 * into icy water (köldchock) against the slow shivering afterwards with a falling thermometer (nedkylning).
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, waBob, waIn, waPulse, waShake, type Svg } from './kit';
import { HL } from './people';

type Pt = [number, number];
const at = (x: number, y: number, s: number, ...k: Svg[]) => g(`translate(${x} ${y}) scale(${s})`, ...k);
const turn = (x: number, y: number, deg: number, ...k: Svg[]) => g(`translate(${x} ${y}) rotate(${deg})`, ...k);
const faded = (...k: Svg[]): Svg => `<g opacity="0.45" style="filter:grayscale(1)">${k.join('')}</g>`;
const num = (x: number, y: number, s: string, size: number, fill: string = C.ink) => `<text x="${x}" y="${y}" font-family="system-ui,sans-serif" font-weight="900" font-size="${size}" text-anchor="middle" fill="${fill}">${s}</text>`;
const check = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, circle(0, 0, 9, col, C.ink, 1.4), line('M-4.5 0 L-1 4 L5 -4', C.white, 2.6));
const ground = line('M4 112 L116 112', C.grey2, 2);
const SKY = '#dff0fa', GRASS = '#cfe6b8', WATER = '#8cc7e8', SAND = '#e8d9b0', ROCK = '#a7a39a';
const sky = rect(0, 0, 120, 112, SKY, 0, null);
const waves = (y: number, col = '#5aa7d6') => line(`M6 ${y} q6 -3 12 0 t12 0 M48 ${y + 4} q6 -3 12 0 t12 0 M88 ${y} q6 -3 12 0 t12 0`, col, 1.4);
const lake = (y: number) => all(rect(0, y, 120, 112 - y, WATER, 0, null), waves(y + 8), waves(y + 20));
const handAt = (x: number, y: number) => circle(x, y, 3.4, C.skin, C.ink, 1.2);
const pine = (x: number, y: number, s = 1, col: string = C.green): Svg => at(x, y, s, rect(-2, -6, 4, 8, C.brown, 1, C.ink, 1.2), path('M0 -40 L-11 -18 L-6 -18 L-14 -4 L14 -4 L6 -18 L11 -18 Z', col, C.ink, 1.4));
const island = (x: number, y: number, w: number) => all(path(`M${x - w} ${y} C${x - w / 2} ${y - 14} ${x + w / 2} ${y - 14} ${x + w} ${y} Z`, '#9fbf88', C.ink, 1.4), pine(x - w / 4, y - 6, 0.4), pine(x + w / 5, y - 8, 0.5));
const arrowTo = (x1: number, y1: number, x2: number, y2: number, col: string = HL, sw = 3) => {
  const a = Math.atan2(y2 - y1, x2 - x1), h = 6;
  const p = (d: number) => `${(x2 - Math.cos(a + d) * h).toFixed(1)} ${(y2 - Math.sin(a + d) * h).toFixed(1)}`;
  return all(line(`M${x1} ${y1} L${x2} ${y2}`, col, sw), path(`M${x2} ${y2} L${p(0.5)} L${p(-0.5)} Z`, col, col, 1));
};

// ── People ──
type Face = 'smile' | 'flat' | 'open' | 'o' | 'worry' | 'gasp' | 'cold';
type Look = { top?: string; pants?: string; hair?: string; long?: boolean; face?: Face; grey?: boolean; hat?: string; vest?: boolean };
const mouth = (f: Face): Svg => f === 'smile' ? line('M-3 3.5 Q0 6 3 3.5', C.ink, 1.3) : f === 'open' ? ellipse(0, 4.5, 2.4, 2.8, C.ink, null) : f === 'o' ? circle(0, 4.5, 1.6, C.ink, null)
  : f === 'gasp' ? ellipse(0, 4.6, 2.8, 3.4, C.ink, null) : f === 'worry' || f === 'cold' ? line('M-3 5.5 Q0 3 3 5.5', C.ink, 1.3) : line('M-2.6 4.5 L2.6 4.5', C.ink, 1.3);
/** Head at (0,0), r 8. */
function headOf(o: Look = {}): Svg {
  const skin = o.grey ? C.grey2 : o.face === 'cold' ? '#cfe0f0' : C.skin, hair = o.grey ? '#8b9199' : (o.hair ?? C.hair), f = o.face ?? 'smile';
  const eyes = f === 'gasp' ? all(circle(-3, -0.8, 1.8, C.white, C.ink, 0.8), circle(3, -0.8, 1.8, C.white, C.ink, 0.8), circle(-3, -0.8, 0.8, C.ink, null), circle(3, -0.8, 0.8, C.ink, null)) : all(circle(-3, -0.5, 1.1, C.ink, null), circle(3, -0.5, 1.1, C.ink, null));
  return all(o.long ? path('M-8.5 -3 C-11 10 -6 12 0 11 C6 12 11 10 8.5 -3 Z', hair, C.ink, 1.1) : '', circle(0, 0, 8, skin, C.ink, 1.5),
    o.hat ? path('M-9 -2 C-9 -13 9 -13 9 -2 Z', o.hat, C.ink, 1.3) : path('M-8 -1 C-9 -11 9 -11 8 -1 C5 -6 -5 -6 -8 -1 Z', hair, C.ink, 1.1), eyes, mouth(f));
}
/** Standing person seen from the front, feet on (x, y); about 64·s tall. */
function person(x: number, y: number, s: number, o: Look = {}, hands?: [Pt, Pt], stride = 4): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green), pants = o.grey ? '#8b9199' : (o.pants ?? C.navy), skin = o.grey ? C.grey2 : C.skin;
  const [l, r] = hands ?? [[-13, -26], [13, -26]];
  const armL = `M-8 -46 L${l[0]} ${l[1]}`, armR = `M8 -46 L${r[0]} ${r[1]}`;
  return at(x, y, s,
    line(`M-4 -26 L${-stride - 3} -2 M4 -26 L${stride + 3} -2`, C.ink, 7.4), line(`M-4 -26 L${-stride - 3} -2 M4 -26 L${stride + 3} -2`, pants, 5),
    ellipse(-stride - 4, -1.5, 5, 3, C.dark, C.ink, 1.3), ellipse(stride + 4, -1.5, 5, 3, C.dark, C.ink, 1.3),
    path('M-10 -50 L10 -50 L9 -25 L-9 -25 Z', top, C.ink, 1.8),
    o.vest ? path('M-10 -50 L-3 -50 L-3 -32 L-10 -32 Z M3 -50 L10 -50 L10 -32 L3 -32 Z', HL, C.ink, 1.2) : '',
    line(armL, C.ink, 6.6), line(armL, top, 4.4), circle(l[0], l[1], 3, skin, C.ink, 1.2),
    line(armR, C.ink, 6.6), line(armR, top, 4.4), circle(r[0], r[1], 3, skin, C.ink, 1.2),
    g('translate(0 -59)', headOf(o)));
}
/** Upper body sitting in a boat: hips at (0,0); arms to the given hands (local). */
function sitter(o: Look, l: Pt, r: Pt): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green);
  return all(path('M-9 0 L-9 -22 L9 -22 L9 0 Z', top, C.ink, 1.6), o.vest ? path('M-9 -22 L-3 -22 L-3 -6 L-9 -6 Z M3 -22 L9 -22 L9 -6 L3 -6 Z', HL, C.ink, 1.2) : '',
    line(`M-6 -19 L${l[0]} ${l[1]}`, C.ink, 6), line(`M-6 -19 L${l[0]} ${l[1]}`, top, 4), circle(l[0], l[1], 2.8, C.skin, C.ink, 1.1),
    line(`M6 -19 L${r[0]} ${r[1]}`, C.ink, 6), line(`M6 -19 L${r[0]} ${r[1]}`, top, 4), circle(r[0], r[1], 2.8, C.skin, C.ink, 1.1), g('translate(0 -31)', headOf(o)));
}

// ── Boats ──
/** Open canoe seen from the side, waterline at (0,0), about 100 wide at s=1. */
const canoe = (col: string = C.red) => all(path('M-50 -10 C-44 4 44 4 50 -10 C40 -6 -40 -6 -50 -10 Z', col, C.ink, 1.8), line('M-46 -9 C-30 -5 30 -5 46 -9', C.ink, 1));
/** Closed sea kayak from the side, waterline (0,0), about 110 wide: low and pointed, a deck on top. */
const kayakSide = (col: string = C.yellow) => all(path('M-56 -6 C-40 4 40 4 56 -6 C40 -9 -40 -9 -56 -6 Z', col, C.ink, 1.8), line('M-50 -7 L50 -7', C.ink, 0.9, '2 2'), ellipse(0, -8, 12, 2.6, C.dark, C.ink, 1.2));
/** A canoe paddle: one blade (local: grip at (0,0), blade at the end of the shaft). */
const paddle1 = (len = 40, col: string = HL) => all(line(`M0 0 L0 ${len}`, C.brown, 2.6), rect(-3, -2, 6, 3, C.brown, 1, C.ink, 0.8), path(`M-4 ${len - 2} L4 ${len - 2} L5 ${len + 12} C3 ${len + 16} -3 ${len + 16} -5 ${len + 12} Z`, col, C.ink, 1.2));
/** A kayak paddle: a blade at each end, centred on (0,0), horizontal before rotation. */
const paddle2 = (half = 30, col: string = HL) => all(line(`M${-half} 0 L${half} 0`, C.dark, 2.4), path(`M${half - 2} -4 L${half + 12} -5 C${half + 15} -3 ${half + 15} 3 ${half + 12} 5 L${half - 2} 4 Z`, col, C.ink, 1.1), path(`M${-half + 2} -4 L${-half - 12} -5 C${-half - 15} -3 ${-half - 15} 3 ${-half - 12} 5 L${-half + 2} 4 Z`, col, C.ink, 1.1));
const vest = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, path('M-12 -16 L-5 -18 C-3 -12 3 -12 5 -18 L12 -16 L13 14 L-13 14 Z', col, C.ink, 1.6), line('M0 -12 L0 14', C.ink, 1.2), line('M-12 0 L12 0', C.dark, 2.2), rect(-3, -2, 6, 4, C.dark, 1, null));
const helmet = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, path('M-14 4 C-14 -14 14 -14 14 4 Z', col, C.ink, 1.6), line('M-6 -10 L-4 2 M6 -10 L4 2', C.ink, 1), line('M-12 4 C-8 12 8 12 12 4', C.dark, 1.4));
const motorboat = (col: string = C.white, stripe: string = HL) => all(path('M-40 -12 L36 -12 L46 -18 L40 2 L-36 2 Z', col, C.ink, 1.8), line('M-38 -6 L42 -6', stripe, 3), path('M-10 -12 L-4 -24 L14 -24 L16 -12 Z', '#bfe3f5', C.ink, 1.4), rect(-46, -16, 8, 18, C.dark, 2, C.ink, 1.2));
const sailboat = (sail: string = C.white, hull: string = C.navy) => all(path('M-34 -8 L34 -8 L28 4 L-28 4 Z', hull, C.ink, 1.8), line('M0 -8 L0 -76', C.dark, 2.2), path('M2 -74 L32 -12 L2 -12 Z', sail, C.ink, 1.6), path('M-2 -66 L-26 -12 L-2 -12 Z', sail, C.ink, 1.6));
const seal = (x: number, y: number, s = 1, col = '#7d8794') => at(x, y, s, path('M-14 0 C-14 -8 4 -10 10 -6 C14 -4 16 -10 18 -8 C20 -4 16 0 12 0 Z', col, C.ink, 1.3), circle(14, -8, 0.9, C.ink, null), line('M-14 0 L-20 -4 M-14 0 L-20 3', C.ink, 1.2));

// ── Horse ──
type Gait = 'stand' | 'walk' | 'trot' | 'gallop';
/** Horse from the side facing right, hooves on (0,0); about 70 long, 60 high at s=1. */
function horse(gait: Gait = 'stand', col = '#a8693f', mane = '#4a3020'): Svg {
  const lift = gait === 'gallop' ? -8 : gait === 'trot' ? -3 : 0;
  const legs: [Pt, Pt][] = gait === 'gallop' ? [[[16, -26], [36, -10]], [[12, -26], [28, -4]], [[-18, -26], [-38, -10]], [[-14, -26], [-32, -4]]]
    : gait === 'trot' ? [[[16, -26], [26, -10]], [[12, -26], [10, 0]], [[-18, -26], [-16, 0]], [[-14, -26], [-28, -10]]]
    : gait === 'walk' ? [[[16, -26], [24, -6]], [[12, -26], [12, 0]], [[-18, -26], [-20, 0]], [[-14, -26], [-12, 0]]]
    : [[[16, -26], [17, 0]], [[12, -26], [11, 0]], [[-18, -26], [-19, 0]], [[-14, -26], [-13, 0]]];
  const leg = ([[sx, sy], [hx, hy]]: [Pt, Pt], back: boolean) => all(line(`M${sx} ${sy + lift} L${(sx + hx) / 2} ${(sy + lift + hy) / 2 + 1} L${hx} ${hy}`, C.ink, 6.4), line(`M${sx} ${sy + lift} L${(sx + hx) / 2} ${(sy + lift + hy) / 2 + 1} L${hx} ${hy}`, back ? '#8a5532' : col, 4.4), rect(hx - 3, hy - 3, 6, 3.4, C.dark, 1, null));
  return all(leg(legs[1]!, true), leg(legs[3]!, true),
    path(`M-28 ${-36 + lift} C-38 ${-30 + lift} -40 ${-18 + lift} -36 ${-12 + lift} C-34 ${-22 + lift} -32 ${-28 + lift} -26 ${-32 + lift} Z`, mane, C.ink, 1.2),
    ellipse(-2, -34 + lift, 28, 12, col, C.ink, 1.8),
    path(`M16 ${-42 + lift} L30 ${-62 + lift} L40 ${-60 + lift} L28 ${-34 + lift} Z`, col, C.ink, 1.8),
    path(`M28 ${-68 + lift} C38 ${-68 + lift} 46 ${-60 + lift} 46 ${-54 + lift} C44 ${-50 + lift} 38 ${-52 + lift} 32 ${-56 + lift} Z`, col, C.ink, 1.8),
    path(`M29 ${-67 + lift} L30 ${-74 + lift} L34 ${-67 + lift} Z`, col, C.ink, 1.2), circle(36, -61 + lift, 1.2, C.ink, null),
    path(`M18 ${-44 + lift} L29 ${-66 + lift} L25 ${-66 + lift} L14 ${-44 + lift} Z`, mane, null),
    leg(legs[0]!, false), leg(legs[2]!, false));
}
/** Rider sitting on the horse drawn by horse() (same local coords). */
function rider(o: Look = {}, gait: Gait = 'stand', reins = true): Svg {
  const lift = gait === 'gallop' ? -8 : gait === 'trot' ? -3 : 0, top = o.top ?? C.purple;
  return all(line(`M-4 ${-40 + lift} L2 ${-28 + lift} L0 ${-16 + lift}`, C.ink, 6.6), line(`M-4 ${-40 + lift} L2 ${-28 + lift} L0 ${-16 + lift}`, o.pants ?? C.navy, 4.4), ellipse(1, -15 + lift, 4, 2.4, C.dark, null),
    path(`M-10 ${-42 + lift} L2 ${-42 + lift} L2 ${-64 + lift} L-8 ${-64 + lift} Z`, top, C.ink, 1.6),
    reins ? all(line(`M0 ${-60 + lift} L12 ${-50 + lift}`, C.ink, 5.6), line(`M0 ${-60 + lift} L12 ${-50 + lift}`, top, 3.6), circle(12, -50 + lift, 2.6, C.skin, C.ink, 1), line(`M12 ${-50 + lift} L36 ${-56 + lift}`, C.dark, 1.2)) : '',
    g(`translate(-3 ${-73 + lift})`, headOf({ ...o, hat: o.hat ?? C.dark })));
}
const saddleShape = (col: string = '#7a4a2a') => all(path('M-16 -4 C-14 -12 -6 -8 0 -8 C6 -8 14 -14 18 -6 L16 0 L-14 0 Z', col, C.ink, 1.6), line('M0 0 L0 14', C.ink, 1), rect(-3, 13, 6, 4, C.silver, 1, C.ink, 1));

// ── 4851 Paddla kanot ──
const M1: Record<string, Svg> = {
  // paddel: one canoe paddle with a single wide orange blade, drops falling from the blade
  'advnt.paddel': all(sky, lake(92), turn(34, 14, -28, g('scale(1.7)', paddle1(36))), line('M88 96 l-1 5 M94 92 l-1 5 M100 97 l-1 5', '#2f7fb8', 1.6)),
  // paddla: two people in an open canoe; the paddle sweeps back through the water and the canoe moves on
  'advnt.paddla.1': all(sky, lake(78), island(100, 60, 18),
    moving('ad-padd', '0%{transform:translate(-14px,0)}100%{transform:translate(6px,0)}', { dur: 3 },
      g('translate(54 84)', canoe(C.red), g('translate(-22 -6)', sitter({ top: C.green, vest: true }, [-2, -14], [8, -10])), g('translate(18 -6)', sitter({ top: C.purple, long: true, vest: true }, [10, -14], [20, -8]))),
      g('translate(84 62)', moving('ad-padd2', '0%,100%{transform:rotate(-30deg)}50%{transform:rotate(25deg)}', { dur: 1.5 }, g('rotate(20)', paddle1(26))))),
    line('M8 86 L22 86 M4 92 L18 92', C.white, 1.6)),
  // kanotcentral: a red house by the lake with a rack of canoes, vests on hooks, a jetty with two canoes ready
  'advnt.kanotcentral': all(sky, lake(80), rect(0, 66, 120, 16, GRASS, 0, null),
    at(30, 70, 1, rect(-22, -26, 44, 26, C.red, 1, C.ink, 1.6), path('M-26 -26 L0 -42 L26 -26 Z', C.dark, C.ink, 1.6), rect(-5, -16, 10, 16, C.white, 1, C.ink, 1.2), rect(-18, -20, 8, 7, '#bfe3f5', 1, C.ink, 1)),
    at(84, 70, 1, line('M-26 0 L-26 -26 M26 0 L26 -26 M-28 -10 L28 -10 M-28 -22 L28 -22', C.brown, 2.4), at(0, -12, 0.5, canoe(C.yellow)), at(0, -24, 0.5, canoe(C.green))),
    vest(16, 54, 0.4), vest(44, 54, 0.4, C.yellow),
    rect(40, 82, 50, 5, C.tan, 1, C.ink, 1.2), at(66, 98, 0.55, canoe(HL)), at(64, 108, 0.5, canoe(C.red))),
  // kanotled: from above – lakes joined by a river, the dashed orange route goes through them with tent spots and a canoe
  'advnt.kanotled': all(rect(0, 0, 120, 112, '#cfe6b8', 0, null),
    path('M8 20 C20 6 46 10 44 26 C42 40 18 42 8 30 Z', WATER, C.ink, 1.4), path('M40 34 C50 46 58 50 66 58', 'none', WATER, 6), path('M58 50 C76 40 104 50 108 70 C112 92 82 100 66 88 C56 80 56 64 58 50 Z', WATER, C.ink, 1.4),
    path('M70 92 C66 100 60 104 52 110', 'none', WATER, 6),
    line('M16 24 C28 20 36 26 42 32 C50 44 58 52 66 60 C78 66 92 70 96 80 C92 90 80 92 70 92 C64 100 58 104 54 108', HL, 2.2, '4 3'),
    ...[[30, 40], [100, 86]].map(([x, y]) => at(x!, y!, 0.3, path('M-20 0 C-18 -18 18 -18 20 0 Z', C.yellow, C.ink, 3))),
    turn(84, 66, 20, at(0, 0, 0.32, canoe(C.red))), pine(14, 64, 0.45), pine(30, 76, 0.4), pine(100, 30, 0.45), pine(20, 104, 0.4)),
  // kliva i: from the jetty a foot goes down into the middle of the canoe, both hands on the sides
  'advnt.kliva-i': all(sky, lake(84), rect(0, 70, 46, 8, C.tan, 1, C.ink, 1.4), line('M10 78 L10 112 M38 78 L38 112', C.brown, 3),
    g('translate(76 92)', canoe(C.green)),
    moving('ad-kliv', '0%,15%{transform:translate(-26px,-12px)}65%,100%{transform:translate(0,0)}', { dur: 3 }, person(70, 86, 0.5, { top: C.purple, vest: true }, [[-16, -18], [16, -18]], 6)),
    line('M40 62 C50 50 60 60 64 74', HL, 2.4, '3 3'), path('M64 80 L60 72 L68 72 Z', HL, null)),
  // kapsejsa: the canoe turns over – keel up – and the paddler holds on to it in the water, the paddle beside
  'advnt.kapsejsa': all(sky, lake(70),
    g('translate(58 74)', moving('ad-kaps', '0%,10%{transform:rotate(-180deg)}55%,100%{transform:rotate(0deg)}', { dur: 3.4 }, g('rotate(180)', canoe(C.red)))),
    g('translate(28 82)', circle(0, 0, 9, HL, C.ink, 1.4), g('translate(0 -8)', headOf({ face: 'worry' }))), handAt(36, 72), line('M36 72 L40 72', C.ink, 1),
    turn(94, 86, 70, paddle1(26)), line('M10 76 q6 -4 12 0 M90 74 q6 -4 12 0', C.white, 1.6)),
};

// ── 4852 Kajakpaddling ──
const M2: Record<string, Svg> = {
  // kajak: a long, low closed kayak with one paddler and a paddle with a blade at each end
  'advnt.kajak': all(sky, lake(80), island(18, 64, 16),
    g('translate(62 86)', kayakSide(C.yellow), g('translate(0 -8)', sitter({ top: C.sky, vest: true }, [-12, -14], [12, -18]))), turn(62, 62, -22, paddle2(30))),
  // sittbrunn: the kayak from above; the empty oval hole with the seat inside is orange-rimmed
  'advnt.sittbrunn': all(rect(0, 0, 120, 112, WATER, 0, null), waves(14), waves(98),
    path('M60 6 C78 30 80 82 60 106 C40 82 42 30 60 6 Z', C.yellow, C.ink, 2), line('M60 10 L60 40 M60 76 L60 102', C.ink, 1, '2 2'),
    waPulse('ad-sitt', ellipse(60, 58, 11, 17, 'none', HL, 4)), ellipse(60, 58, 9, 15, C.dark, C.ink, 1.2), path('M53 64 C53 56 67 56 67 64 L66 70 L54 70 Z', '#6b6f7a', C.ink, 1)),
  // kapell: the cover stretched tight over the cockpit round the paddler's waist – water splashes and runs off it
  'advnt.kapell.2': all(rect(0, 0, 120, 112, WATER, 0, null), waves(16),
    path('M60 -2 C82 30 84 90 60 120 C36 90 38 30 60 -2 Z', C.yellow, C.ink, 2), ellipse(60, 66, 20, 26, HL, C.ink, 2), line('M44 60 C52 70 68 70 76 60 M46 76 C54 84 66 84 74 76', '#c6431f', 1.2),
    circle(60, 50, 10, C.sky, C.ink, 1.6), circle(60, 50, 6, C.skin, C.ink, 1.2), path('M54 46 C56 42 64 42 66 46', C.hair, null),
    waIn('ad-stank', -18, -18, line('M40 40 l-4 -4 M38 54 l-6 -2 M82 44 l6 -4 M84 70 l6 2', '#2f7fb8', 1.8))),
  // luta: she leans her shoulder against the wall – the body tilts from straight to slanting; her bike leans too
  'advnt.luta.1': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null), rect(92, 0, 28, 112, '#c9b79a', 0, C.ink, 1.6), line('M92 30 L120 30 M92 60 L120 60 M92 90 L120 90 M104 0 L104 30 M110 30 L110 60 M100 60 L100 90', '#a8946f', 1.2),
    faded(line('M66 110 L66 46', C.grey, 1.4, '3 3')),
    g('translate(66 110)', moving('ad-luta', '0%,10%{transform:rotate(-18deg)}60%,100%{transform:rotate(0deg)}', { dur: 3 }, g('rotate(18)', person(0, 0, 0.9, { top: HL }, [[-12, -26], [13, -40]])))),
    turn(30, 110, 12, circle(-12, -8, 8, 'none', C.ink, 1.8), circle(14, -8, 8, 'none', C.ink, 1.8), line('M-12 -8 L0 -24 L14 -8 M0 -24 L-6 -30', C.sky, 2.4)), line('M4 110 L116 110', C.ink, 1.6)),
  // kamraträddning: one kayak holds the overturned-and-emptied one steady side by side while the swimmer climbs back in
  'advnt.kamraträddning': all(sky, lake(66),
    g('translate(60 80)', kayakSide(C.red)), g('translate(60 98)', kayakSide(C.yellow)),
    g('translate(78 90)', sitter({ top: C.sky, vest: true }, [-26, -6], [-10, -6])),
    moving('ad-kamrat', '0%,10%{transform:translate(0,14px)}60%,100%{transform:translate(0,0)}', { dur: 3.2 }, g('translate(42 76)', path('M-8 0 L-8 -18 L8 -18 L8 0 Z', C.green, C.ink, 1.4), path('M-8 -18 L-3 -18 L-3 -4 L-8 -4 Z M3 -18 L8 -18 L8 -4 L3 -4 Z', HL, C.ink, 1), g('translate(0 -26)', headOf({ long: true, face: 'open' })))),
    arrowTo(26, 82, 26, 62, HL, 2.4)),
  // lä: the wind arrows hit one side of the island and make waves; behind it the water is flat and a kayak rests
  'advnt.lä': all(sky, rect(0, 60, 120, 52, WATER, 0, null), path('M44 64 C48 40 76 40 80 64 Z', '#9fbf88', C.ink, 1.6), pine(56, 54, 0.5), pine(68, 52, 0.45),
    ...[[6, 40], [6, 56], [6, 72]].map(([x, y], i) => waIn(`ad-la${i}`, -12, 0, arrowTo(x!, y!, x! + 30, y!, C.grey, 2.4))),
    line('M4 78 q5 -5 10 0 t10 0 t10 0 M4 92 q5 -5 10 0 t10 0 t10 0', '#2f7fb8', 1.6),
    rect(80, 62, 40, 50, 'rgba(228,87,46,0.12)', 0, null), line('M84 84 L116 84 M86 96 L114 96', '#bfe3f5', 1.4),
    at(100, 76, 0.42, kayakSide(C.yellow), g('translate(0 -8)', sitter({ top: C.sky, vest: true }, [-14, -10], [14, -10])))),
};

// ── 4853 Klättring ──
const holds = (x: number, y: number, w: number, h: number, n: number, seed = 1) => all(...Array.from({ length: n }, (_, i) => {
  const r = ((i * 37 + seed * 11) % 97) / 97, q = ((i * 53 + seed * 7) % 89) / 89, cols = [HL, C.yellow, C.green, C.purple, C.sky, C.red];
  return ellipse(+(x + r * w).toFixed(1), +(y + q * h).toFixed(1), 3 + (i % 3), 2.4 + (i % 2), cols[i % cols.length]!, C.ink, 1);
}));
const climber = (x: number, y: number, s: number, o: Look = {}) => at(x, y, s,
  line('M-4 0 L-10 14 L-6 24 M4 0 L10 12 L14 20', C.ink, 6.4), line('M-4 0 L-10 14 L-6 24 M4 0 L10 12 L14 20', o.pants ?? C.navy, 4.4),
  path('M-8 -22 L8 -22 L7 2 L-7 2 Z', o.top ?? C.green, C.ink, 1.6), rect(-8, -2, 16, 5, HL, 1, C.ink, 1),
  line('M-6 -20 L-14 -34 M6 -20 L12 -36', C.ink, 6), line('M-6 -20 L-14 -34 M6 -20 L12 -36', o.top ?? C.green, 4), handAt(-14, -35), handAt(12, -37), g('translate(0 -30)', headOf(o)));
const M3: Record<string, Svg> = {
  // klätterhall: inside a big hall with a roof of beams – several tall walls with holds, small climbers on ropes, mats on the floor
  'advnt.klätterhall': all(rect(0, 0, 120, 112, '#e9e6df', 0, null), path('M0 14 L60 2 L120 14', 'none', C.dark, 2), line('M20 10 L20 14 M40 6 L40 14 M80 6 L80 14 M100 10 L100 14', C.dark, 1.4),
    rect(4, 16, 34, 88, '#c5d3e0', 1, C.ink, 1.4), rect(42, 16, 36, 88, '#d9c9b5', 1, C.ink, 1.4), rect(82, 16, 34, 88, '#c5d3e0', 1, C.ink, 1.4),
    holds(6, 20, 30, 80, 14, 1), holds(44, 20, 32, 80, 14, 2), holds(84, 20, 30, 80, 14, 3),
    line('M20 16 L20 52 M60 16 L60 36 M98 16 L98 70', C.dark, 1), climber(20, 56, 0.4, { top: HL }), climber(60, 40, 0.4, { top: C.purple, long: true }), climber(98, 74, 0.4, { top: C.green }),
    rect(0, 104, 120, 8, C.navy, 0, C.ink, 1)),
  // klättervägg: close-up of one wall leaning out a little, full of coloured holds of different shapes – nobody on it
  'advnt.klättervägg': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null), path('M14 0 L106 0 L114 112 L6 112 Z', '#c5d3e0', C.ink, 1.8), line('M10 37 L110 37 M8 74 L112 74 M60 0 L60 112', '#a9b8c6', 1),
    ...[[30, 12], [74, 18], [48, 30], [90, 40], [24, 52], [62, 58], [86, 70], [36, 82], [72, 92], [20, 100], [96, 98], [52, 104]].map(([x, y], i) => {
      const col = [HL, C.yellow, C.green, C.purple, C.red, C.sky][i % 6]!;
      return i % 3 === 0 ? path(`M${x! - 6} ${y! + 3} C${x! - 6} ${y! - 6} ${x! + 6} ${y! - 6} ${x! + 6} ${y! + 3} Z`, col, C.ink, 1.3) : i % 3 === 1 ? ellipse(x!, y!, 5, 3.6, col, C.ink, 1.3) : path(`M${x! - 5} ${y! + 4} L${x!} ${y! - 5} L${x! + 5} ${y! + 4} Z`, col, C.ink, 1.3);
    }), ...[[30, 12], [62, 58], [96, 98]].map(([x, y]) => circle(x!, y!, 1, C.ink, null))),
  // klättersko: one tight climbing shoe close-up – thin rubber sole that curves up at the toe, a strap – standing on a tiny hold
  'advnt.klättersko': all(rect(0, 0, 120, 112, '#c5d3e0', 0, null), path('M8 96 L116 92', 'none', '#a9b8c6', 1),
    ellipse(70, 90, 14, 5, C.yellow, C.ink, 1.4),
    at(54, 84, 1.1, path('M-40 0 C-42 -16 -30 -30 -12 -30 L4 -26 C16 -22 30 -14 40 -6 C46 -2 46 4 40 6 L-34 6 C-40 6 -40 3 -40 0 Z', HL, C.ink, 1.8),
      path('M-40 0 L-34 6 L40 6 C46 4 46 -2 40 -6 C34 0 0 2 -40 0 Z', C.dark, C.ink, 1.4), rect(-14, -26, 10, 22, C.dark, 2, C.ink, 1.2), rect(-2, -22, 10, 18, C.dark, 2, C.ink, 1.2), line('M-30 -24 L-30 -4', '#c6431f', 1))),
  // sele (klättersele): the harness alone – a padded waist belt, two leg loops, the loop in front with a buckle
  'advnt.sele.2': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null),
    ellipse(60, 38, 40, 14, 'none', HL, 9), ellipse(60, 38, 40, 14, 'none', C.ink, 1.2), ellipse(60, 38, 31, 9, 'none', C.ink, 1.2),
    ellipse(40, 76, 14, 22, 'none', HL, 7), ellipse(80, 76, 14, 22, 'none', HL, 7), ellipse(40, 76, 14, 22, 'none', C.ink, 1), ellipse(80, 76, 14, 22, 'none', C.ink, 1),
    line('M60 50 L60 62', C.navy, 5), ellipse(60, 58, 5, 7, 'none', C.navy, 3), rect(52, 46, 16, 8, C.silver, 2, C.ink, 1.4), line('M48 50 L40 56 M72 50 L80 56', C.navy, 3)),
  // rep: a long thick rope coiled into loops, one end hanging out
  'advnt.rep': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null), ...[0, 1, 2, 3].map((i) => ellipse(56 + i * 2, 66 - i * 3, 36 - i * 3, 22 - i * 2, 'none', C.ink, 7.4)),
    ...[0, 1, 2, 3].map((i) => ellipse(56 + i * 2, 66 - i * 3, 36 - i * 3, 22 - i * 2, 'none', HL, 5)),
    path('M92 66 C104 78 100 96 110 104', 'none', C.ink, 7.4), path('M92 66 C104 78 100 96 110 104', 'none', HL, 5), ground),
  // karbinhake: one big metal carabiner with the gate pushed open and a rope going into it
  'advnt.karbinhake': all(rect(0, 0, 120, 112, '#f1ebdf', 0, null),
    path('M44 18 C26 18 24 40 28 62 C32 86 40 98 58 98 C76 98 84 88 86 70 L78 34 C76 22 66 18 56 18 Z', 'none', C.ink, 11), path('M44 18 C26 18 24 40 28 62 C32 86 40 98 58 98 C76 98 84 88 86 70 L78 34 C76 22 66 18 56 18 Z', 'none', C.silver, 8),
    g('translate(78 34)', moving('ad-karb', '0%,20%{transform:rotate(0deg)}50%,70%{transform:rotate(-24deg)}100%{transform:rotate(0deg)}', { dur: 3 }, line('M0 0 L8 36', C.ink, 7), line('M0 0 L8 36', HL, 4.4))),
    path('M120 40 C100 44 90 60 72 64 C60 66 54 74 50 84', 'none', C.ink, 6), path('M120 40 C100 44 90 60 72 64 C60 66 54 74 50 84', 'none', C.green, 4)),
  // säkra (i klättring): on the floor she holds the rope with both hands at the brake on her harness; up the wall he climbs, the rope over the top
  'advnt.säkra.2': all(rect(0, 0, 120, 112, '#e9e6df', 0, null), rect(52, 2, 64, 104, '#c5d3e0', 1, C.ink, 1.4), holds(56, 8, 56, 92, 12, 4),
    line('M84 2 L84 6', C.dark, 3), line('M84 6 L80 36 M84 6 L40 70', HL, 1.8), climber(80, 44, 0.5, { top: C.green }),
    person(36, 108, 0.6, { top: C.purple, long: true }, [[0, -30], [8, -20]], 5), rect(34, 86, 6, 4, C.dark, 1, C.ink, 0.8),
    moving('ad-sakr', '0%,100%{transform:translate(0,0)}50%{transform:translate(0,6px)}', { dur: 2 }, line('M40 84 L42 104', HL, 1.8)), rect(0, 106, 120, 6, C.navy, 0, null)),
  // kamratkontroll: two climbers face each other; each looks at the other's knot and harness – green ticks by the knot, the buckle, the carabiner
  'advnt.kamratkontroll': all(rect(0, 0, 120, 112, '#e9e6df', 0, null), rect(0, 104, 120, 8, C.navy, 0, null),
    person(34, 106, 0.8, { top: C.green }, [[13, -30], [16, -24]]), person(86, 106, 0.8, { top: C.purple, long: true }, [[-16, -24], [-13, -30]]),
    rect(26, 80, 16, 4, HL, 1, C.ink, 1), rect(78, 80, 16, 4, HL, 1, C.ink, 1), line('M34 84 L60 70 L86 84', HL, 1.6), circle(86, 86, 3, 'none', C.dark, 2), circle(34, 86, 3, 'none', C.dark, 2),
    check(60, 22, 0.8), check(80, 22, 0.8), check(40, 22, 0.8)),
  // släppa: the hand opens and lets go – the ball falls down; the grey hand above still holds one
  'advnt.släppa.1': all(rect(0, 0, 120, 112, '#f6f2ea', 0, null), faded(at(28, 30, 1, path('M-12 -8 C-6 -14 6 -14 12 -8 L12 4 C6 10 -6 10 -12 4 Z', C.skin, C.ink, 1.4), circle(0, 10, 7, C.red, C.ink, 1.2))),
    at(76, 30, 1.2, line('M-20 -6 L-8 -6', C.ink, 9), line('M-20 -6 L-8 -6', C.skin, 6), path('M-8 -12 L8 -12 C12 -12 12 -8 8 -8 L-8 -8 Z M-8 -4 L10 2 C14 4 12 8 8 6 L-8 0 Z', C.skin, C.ink, 1.3), path('M-8 -14 C-4 -16 -2 -16 0 -12', 'none', C.ink, 1)),
    moving('ad-slapp', '0%,15%{transform:translate(0,-50px)}70%,100%{transform:translate(0,0)}', { dur: 2.6 }, circle(82, 96, 8, HL, C.ink, 1.4)), line('M78 56 L78 70 M86 56 L86 70', C.grey, 1.4, '3 3'), line('M4 106 L116 106', C.grey2, 2)),
};

// ── 4854 Dykning och snorkling ──
const UW = all(rect(0, 0, 120, 112, '#5fa8d6', 0, null), rect(0, 0, 120, 12, '#9fd3f0', 0, null), line('M0 12 q10 -4 20 0 t20 0 t20 0 t20 0 t20 0 t20 0', '#e8f6ff', 1.6), path('M0 104 C30 98 70 108 120 100 L120 112 L0 112 Z', SAND, null));
const fish = (x: number, y: number, s = 1, col: string = C.yellow) => at(x, y, s, path('M-8 0 C-4 -6 6 -6 8 0 C6 6 -4 6 -8 0 Z M-8 0 L-14 -5 L-14 5 Z', col, C.ink, 1), circle(4, -1, 0.9, C.ink, null));
const tank = (col: string = C.silver) => all(rect(-5, -14, 10, 28, col, 5, C.ink, 1.4), rect(-2, -18, 4, 5, C.dark, 1, null));
/** Diver lying horizontally, head to the right at (0,0); fins to the left. */
const diver = (o: Look = {}, finCol: string = HL) => all(g('translate(-12 -9) rotate(90)', tank()), path('M-24 -6 L4 -6 L4 6 L-24 6 Z', o.top ?? C.dark, C.ink, 1.4), line('M-24 -2 L-40 -6 M-24 2 L-40 6', C.ink, 6), line('M-24 -2 L-40 -6 M-24 2 L-40 6', o.top ?? C.dark, 4),
  path('M-40 -6 L-54 -12 L-52 -2 Z M-40 6 L-54 2 L-52 12 Z', finCol, C.ink, 1), line('M0 4 L12 12', C.ink, 5), line('M0 4 L12 12', o.top ?? C.dark, 3), circle(12, 12, 2.4, C.skin, C.ink, 1),
  circle(10, -2, 7, C.skin, C.ink, 1.4), rect(10, -7, 8, 6, '#bfe3f5', 2, C.ink, 1.2), circle(12, 3, 2, C.dark, null));
const bubbles = (x: number, y: number, name: string) => moving(name, '0%{transform:translate(0,14px);opacity:0}30%{opacity:1}100%{transform:translate(0,-6px);opacity:.6}', { dur: 2.4 }, circle(x, y, 2.4, 'none', C.white, 1.2), circle(x + 3, y - 8, 1.8, 'none', C.white, 1.2), circle(x - 1, y - 16, 1.4, 'none', C.white, 1.2));
const M4: Record<string, Svg> = {
  // snorkel: the bent tube alone – the mouthpiece below, the long pipe up, the orange top
  'advnt.snorkel': all(rect(0, 0, 120, 112, '#eaf4fb', 0, null), path('M64 12 L64 82 C64 98 52 100 44 94', 'none', C.ink, 12), path('M64 12 L64 82 C64 98 52 100 44 94', 'none', C.sky, 9), rect(57, 6, 14, 16, HL, 4, C.ink, 1.6),
    path('M38 88 L48 88 L50 100 L36 100 Z', C.dark, C.ink, 1.4), rect(70, 40, 8, 8, C.dark, 2, C.ink, 1)),
  // cyklop (dykmask): one diving mask – the big glass, the soft frame round the nose, the strap behind
  'advnt.cyklop.1': all(rect(0, 0, 120, 112, '#eaf4fb', 0, null), path('M10 54 C10 30 110 30 110 54', 'none', C.dark, 5),
    path('M22 40 C22 32 98 32 98 40 L98 66 C98 74 76 76 70 72 L66 84 C64 88 56 88 54 84 L50 72 C44 76 22 74 22 66 Z', HL, C.ink, 2),
    path('M28 42 L56 42 L54 66 C46 70 30 68 28 64 Z M64 42 L92 42 L92 64 C90 68 74 70 66 66 Z', '#bfe3f5', C.ink, 1.4), line('M34 46 L40 58 M72 46 L78 58', C.white, 2)),
  // simfot (att simma med): a pair of long orange swimming fins with foot pockets
  'advnt.simfot.2': all(rect(0, 0, 120, 112, '#eaf4fb', 0, null),
    ...[38, 82].map((x, i) => turn(x, 60, i ? 8 : -8, path('M-10 -40 C-10 -48 10 -48 10 -40 L12 -14 L24 40 C14 46 -14 46 -24 40 L-12 -14 Z', HL, C.ink, 1.8), path('M-10 -40 C-10 -48 10 -48 10 -40 L11 -18 L-11 -18 Z', C.dark, C.ink, 1.4), line('M-4 -14 L-10 38 M4 -14 L10 38', '#c6431f', 1.4)))),
  // flyta: he lies on his back on the water and stays up, bobbing with the waves; a grey stone sinks to the bottom
  'advnt.flyta.1': all(sky, rect(0, 54, 120, 58, WATER, 0, null), rect(0, 104, 120, 8, SAND, 0, null),
    waBob('ad-flyt', 3, g('translate(56 56)', path('M-34 2 L22 2 L22 -6 L-34 -6 Z', HL, C.ink, 1.6), line('M-34 -2 L-50 0', C.ink, 6), line('M-34 -2 L-50 0', C.navy, 4), g('translate(30 -4) rotate(-90)', headOf({ face: 'smile' })), line('M0 -4 L4 -14 M-14 -4 L-18 -14', C.ink, 4)), line('M4 56 q6 -3 12 0 t12 0 M84 56 q6 -3 12 0 t12 0', '#2f7fb8', 1.4)),
    faded(circle(100, 96, 6, ROCK, C.ink, 1.2), line('M100 66 L100 84', C.grey, 1.4, '3 3'))),
  // dykare: under water a diver with the air bottle on the back swims along, bubbles rise
  'advnt.dykare': all(UW, fish(20, 30), fish(30, 40, 0.8, C.orange), g('translate(66 64)', diver({ top: C.dark })), bubbles(82, 50, 'ad-dyk'), path('M100 104 C98 90 104 84 102 74 M108 104 C110 92 106 86 110 78', 'none', C.green, 3)),
  // provdykning: in shallow water by the shore the instructor holds the beginner's hand; the beach and a ladder are close
  'advnt.provdykning': all(rect(0, 0, 120, 40, SKY, 0, null), path('M0 40 L36 40 L60 112 L0 112 Z', SAND, C.ink, 1.4), rect(36, 40, 84, 72, '#7cbde4', 0, null), path('M36 40 L60 112', 'none', C.ink, 1.4), line('M36 40 L120 40', '#e8f6ff', 2),
    line('M40 30 L40 60 M48 30 L48 60 M40 40 L48 40 M40 50 L48 50', C.silver, 2),
    g('translate(78 70) scale(0.7)', diver({ top: C.dark }, C.grey)), g('translate(84 94) scale(0.7)', diver({ top: C.sky })), line('M86 78 L88 86', C.ink, 2), bubbles(92, 60, 'ad-prov'), num(108, 60, '2 m', 7, C.navy)),
  // tryckutjämna: close-up of a diver who pinches the nose through the mask and blows – the pressure arrows at the ear go away
  'advnt.tryckutjämna': all(UW, circle(56, 58, 30, C.skin, C.ink, 2), path('M30 44 C30 22 82 22 82 44 L82 34 C76 18 36 18 30 34 Z', C.hair, C.ink, 1.4),
    path('M60 40 L96 40 L96 64 L60 64 Z', '#bfe3f5', C.ink, 2), path('M60 40 L96 40 L96 64 L60 64 Z', 'none', HL, 4), line('M30 46 L60 46', C.dark, 4),
    ellipse(26, 60, 6, 9, C.skin, C.ink, 1.6), path('M26 56 C29 58 29 62 26 64', 'none', C.ink, 1.2),
    moving('ad-tryck', '0%,30%{opacity:1}70%,100%{opacity:0}', { dur: 3 }, arrowTo(4, 50, 18, 56, C.red, 2.4), arrowTo(4, 70, 18, 64, C.red, 2.4)),
    line('M96 70 L86 66', C.ink, 7), line('M96 70 L86 66', C.dark, 5), path('M84 62 L90 62 L90 72 L84 72 Z', C.skin, C.ink, 1.2), path('M80 66 L84 64 L84 70 Z', C.skin, C.ink, 1), bubbles(76, 82, 'ad-tryck2')),
  // dykcertifikat: a plastic card with a diver drawing, a photo square and a big green tick
  'advnt.dykcertifikat': all(rect(0, 0, 120, 112, '#eaf4fb', 0, null), turn(60, 56, -6, rect(-50, -32, 100, 64, C.white, 6, C.ink, 2), rect(-50, -32, 100, 16, '#2f7fb8', 6, C.ink, 1.6),
    rect(-42, -10, 24, 30, '#d9dee4', 2, C.ink, 1.2), circle(-30, 0, 6, C.skin, C.ink, 1), path('M-40 18 C-40 8 -20 8 -20 18 Z', C.navy, null),
    g('translate(16 6) scale(0.55)', diver({ top: C.dark })), line('M-8 24 L40 24', C.grey2, 2), check(34, -22, 0.9))),
};

// ── 4855 Ridning och turridning ──
const M5: Record<string, Svg> = {
  // häst: one brown horse standing in the field, side view
  'advnt.häst.1': all(sky, rect(0, 80, 120, 32, GRASS, 0, null), g('translate(56 104) scale(1.15)', horse('stand')), ground),
  // rida: she rides the horse forward along the path – horse and rider move on together
  'advnt.rida': all(sky, rect(0, 76, 120, 36, GRASS, 0, null), path('M0 104 L120 100', 'none', '#c8b38a', 10), pine(108, 76, 0.6),
    moving('ad-rida', '0%{transform:translate(-20px,0)}50%{transform:translate(0,-2px)}100%{transform:translate(10px,0)}', { dur: 3.2 }, g('translate(52 106)', horse('walk'), rider({ top: HL, long: true }, 'walk'))), ground),
  // ridskola: a fenced riding arena with the stable behind; the teacher stands in the middle and three pupils ride round
  'advnt.ridskola': all(sky, rect(0, 40, 120, 72, SAND, 0, null), at(26, 42, 1, rect(-22, -16, 44, 16, C.red, 1, C.ink, 1.4), path('M-26 -16 L0 -30 L26 -16 Z', C.dark, C.ink, 1.4), rect(-6, -12, 12, 12, C.white, 1, C.ink, 1)),
    ellipse(66, 80, 50, 22, 'none', C.white, 3), ellipse(66, 80, 50, 22, 'none', C.ink, 0.8),
    g('translate(28 86) scale(0.36)', horse('walk', '#7a5a3a'), rider({ top: C.green }, 'walk')), g('translate(90 70) scale(0.32)', horse('walk', '#c9b08a'), rider({ top: C.purple, long: true }, 'walk')), g('translate(100 104) scale(0.36)', horse('walk'), rider({ top: HL }, 'walk')),
    person(64, 90, 0.42, { top: C.navy, hat: C.dark }, [[-14, -40], [13, -26]])),
  // ponny: a small round pony with a child on it next to a big grey horse
  'advnt.ponny': all(sky, rect(0, 80, 120, 32, GRASS, 0, null), faded(g('translate(34 108) scale(1)', horse('stand', '#8a8a8a'))), g('translate(86 108) scale(0.62)', horse('stand', '#d9b77a', '#f4efe3'), rider({ top: HL, long: true }, 'stand')), ground),
  // sadel (häst): one leather riding saddle on a wooden stand, the stirrups hanging down
  'advnt.sadel.2': all(rect(0, 0, 120, 112, '#efe6d3', 0, null), rect(16, 56, 88, 10, C.brown, 2, C.ink, 1.6), line('M24 66 L18 108 M96 66 L102 108 M30 66 L36 108 M90 66 L84 108', C.brown, 3.4),
    at(60, 56, 2.2, saddleShape(HL)), line('M28 64 L28 96 M92 64 L92 96', C.ink, 1.6), path('M22 96 L34 96 L32 102 L24 102 Z M86 96 L98 96 L96 102 L88 102 Z', C.silver, C.ink, 1.2), ground),
  // sitta upp: she stands at the horse's left side, one foot up in the stirrup, both hands on the saddle, and pushes herself up (up-arrow)
  'advnt.sitta-upp': all(sky, rect(0, 82, 120, 30, GRASS, 0, null), g('translate(66 108) scale(1)', horse('stand', '#a8693f')), at(64, 74, 0.9, saddleShape()),
    moving('ad-upp', '0%,10%{transform:translate(0,10px)}65%,100%{transform:translate(0,0)}', { dur: 3 }, g('translate(44 104)',
      line('M-3 -20 L-5 0 M3 -20 L12 -20 L14 -12', C.ink, 6.4), line('M-3 -20 L-5 0 M3 -20 L12 -20 L14 -12', C.navy, 4.4), ellipse(-6, 0, 4.4, 2.6, C.dark, null), path('M10 -12 L18 -12 L17 -8 L11 -8 Z', HL, C.ink, 1),
      path('M-8 -42 L8 -42 L7 -20 L-7 -20 Z', HL, C.ink, 1.6), line('M-6 -40 L10 -54 M6 -40 L22 -52', C.ink, 6), line('M-6 -40 L10 -54 M6 -40 L22 -52', HL, 4), handAt(10, -55), handAt(22, -53), g('translate(0 -50)', headOf({ long: true, hat: C.dark })))),
    arrowTo(22, 74, 22, 34, HL, 3.4), ground),
  // sitta av: she slides down from the saddle and lands on her feet beside the horse (down-arrow); the saddle is empty
  'advnt.sitta-av': all(sky, rect(0, 82, 120, 30, GRASS, 0, null), g('translate(54 108) scale(1)', horse('stand', '#6e4a30')), at(52, 72, 0.9, saddleShape()),
    moving('ad-av', '0%,10%{transform:translate(-8px,-40px)}65%,100%{transform:translate(0,0)}', { dur: 3.2 }, person(102, 108, 0.6, { top: HL, long: true, hat: C.dark }, [[-14, -28], [13, -26]])),
    arrowTo(102, 18, 102, 50, HL, 3.4), ground),
  // skritt: the horse walks slowly, three hooves on the ground; a person walks beside it at the same pace; the hoof prints are close together
  'advnt.skritt': all(sky, rect(0, 80, 120, 32, GRASS, 0, null), ...[10, 18, 26].map((x) => ellipse(x, 108, 2.4, 1.4, '#6b4e33', null)),
    moving('ad-skr', '0%{transform:translate(-6px,0)}100%{transform:translate(6px,0)}', { dur: 4 }, g('translate(58 106) scale(0.9)', horse('walk', '#b07a4a'), rider({ top: C.green }, 'walk')), person(102, 108, 0.52, { top: C.purple, long: true }, [[-13, -26], [13, -26]], 7)), ground),
  // trav: the horse trots with the diagonal legs together, two hooves in the air; the rider bounces up and down
  'advnt.trav.1': all(sky, rect(0, 80, 120, 32, GRASS, 0, null), line('M6 70 L18 70 M4 80 L14 80', C.grey, 1.6),
    g('translate(64 106) scale(0.95)', horse('trot', '#8a5a3a'), waBob('ad-trav', 4, rider({ top: HL }, 'trot'))), ground),
  // galopp: the horse stretches out in the air with all four legs off the ground, mane flying, long speed lines
  'advnt.galopp.1': all(sky, rect(0, 80, 120, 32, GRASS, 0, null), line('M2 56 L26 56 M6 66 L30 66 M2 76 L22 76', C.grey, 2),
    moving('ad-gal', '0%,100%{transform:translate(0,0)}50%{transform:translate(0,-4px)}', { dur: 0.7 }, g('translate(66 100) scale(0.95)', horse('gallop', '#5a3a26'), rider({ top: C.purple }, 'gallop'))),
    line('M30 110 l-4 -3 M40 111 l-4 -3', '#8a6a4a', 1.6), ground),
  // turridning: a line of riders on a forest track, the guide first, between the pines
  'advnt.turridning': all(sky, rect(0, 60, 120, 52, GRASS, 0, null), path('M0 108 C40 98 70 82 120 70', 'none', '#c8b38a', 10), pine(10, 70, 0.7), pine(112, 60, 0.6), pine(60, 56, 0.5),
    g('translate(94 84) scale(0.34)', horse('walk', '#c9b08a'), rider({ top: HL, hat: C.dark }, 'walk')), g('translate(64 94) scale(0.38)', horse('walk', '#7a5a3a'), rider({ top: C.green }, 'walk')),
    g('translate(30 106) scale(0.42)', horse('walk'), rider({ top: C.purple, long: true }, 'walk'))),
};

// ── 4856 Båtturer ──
const M6: Record<string, Svg> = {
  // båttur: a small tour boat full of people heading out among the islands, a white wake behind
  'advnt.båttur': all(sky, rect(0, 62, 120, 50, WATER, 0, null), island(20, 64, 18), island(102, 62, 14),
    moving('ad-btur', '0%{transform:translate(-14px,0)}100%{transform:translate(6px,0)}', { dur: 3.6 }, g('translate(64 92)', path('M-34 -10 L34 -10 L28 6 L-30 6 Z', C.white, C.ink, 1.8), rect(-22, -26, 30, 16, C.navy, 2, C.ink, 1.4), ...[-16, -8, 0].map((x) => rect(x - 2.6, -23, 5.2, 6, '#bfe3f5', 1, null)),
      ...[-28, -20, 14, 22].map((x, i) => g(`translate(${x} -14) scale(0.5)`, headOf({ long: i % 2 === 1 }))))),
    line('M2 96 L26 92 M4 102 L28 98', C.white, 2)),
  // motorbåt: a fast motor boat with an outboard engine lifts its bow and throws spray
  'advnt.motorbåt': all(sky, rect(0, 70, 120, 42, WATER, 0, null),
    moving('ad-mot', '0%{transform:translate(-12px,0)}100%{transform:translate(8px,0)}', { dur: 2.2 }, g('translate(62 82) rotate(-6)', motorboat(C.white, HL))),
    waIn('ad-mot2', 10, 0, line('M14 86 L4 80 M12 92 L2 92 M16 98 L6 104', C.white, 2.4)), line('M110 84 q-4 -6 -10 -4', C.white, 2)),
  // segelbåt: a sailing boat with two white sails filled by the wind, heeling a little
  'advnt.segelbåt': all(sky, rect(0, 80, 120, 32, WATER, 0, null), waves(94), turn(60, 90, 6, sailboat(C.white, HL)), line('M6 30 L22 30 M4 40 L18 40', C.grey, 1.6)),
  // sälsafari: from a boat two people look through binoculars at grey seals lying on a rock
  'advnt.sälsafari': all(sky, rect(0, 60, 120, 52, WATER, 0, null), path('M60 64 C66 46 104 44 116 64 Z', ROCK, C.ink, 1.6),
    seal(76, 56, 0.9), seal(100, 54, 0.8), seal(88, 62, 0.7),
    g('translate(34 94)', path('M-30 -8 L30 -8 L24 8 L-26 8 Z', HL, C.ink, 1.8), g('translate(-12 -8)', sitter({ top: C.sky, vest: true }, [2, -26], [10, -26])), g('translate(12 -8)', sitter({ top: C.green, long: true, vest: true }, [16, -26], [22, -24])),
      rect(-2, -39, 12, 6, C.dark, 2, C.ink, 1), rect(22, -37, 10, 5, C.dark, 2, C.ink, 1))),
  // nykter (symbol): left a clear, steady person standing straight with a glass of water, straight lines beside; right a grey person who sways, a bottle in the hand, spirals over the head
  'advnt.nykter': all(rect(0, 0, 120, 112, '#eef5fb', 0, null),
    line('M8 40 L8 104 M14 48 L14 104', HL, 2.4), person(36, 108, 0.9, { top: HL, face: 'smile' }, [[-13, -26], [16, -38]]),
    at(52, 70, 1, path('M-5 -9 L5 -9 L4 9 L-4 9 Z', '#dff0fa', C.ink, 1.3), rect(-4, -1, 8, 9, '#9fd3f0', 1, null)),
    faded(turn(80, 108, 12, person(0, 0, 0.85, { face: 'worry' }, [[-16, -20], [14, -28]], 7)),
      turn(98, 82, 30, rect(-4, -14, 8, 18, C.green, 3, C.ink, 1.2), rect(-2, -20, 4, 7, C.green, 1, C.ink, 1)),
      path('M88 18 C94 12 102 18 96 24 C90 28 86 20 92 18', 'none', C.ink, 1.6), path('M76 14 C80 10 86 14 82 18 C78 20 76 16 79 15', 'none', C.ink, 1.4),
      line('M64 60 q4 -3 0 -6 q-4 -3 0 -6 M112 60 q-4 -3 0 -6 q4 -3 0 -6', C.ink, 1.4)),
    line('M4 110 L116 110', C.grey2, 2)),
  // promillegräns: a tall gauge – the orange line at 0,2; the level stays under it (green); a boat wheel beside
  'advnt.promillegräns': all(rect(0, 0, 120, 112, '#f6f2ea', 0, null), rect(40, 10, 24, 92, C.white, 6, C.ink, 2), rect(44, 70, 16, 28, C.green, 3, null),
    line('M36 52 L68 52', HL, 3.4), num(86, 56, '0,2', 12, HL), num(86, 68, '‰', 9, HL), path('M20 30 C20 40 30 40 30 30 C30 24 25 18 25 14 C25 18 20 24 20 30 Z', C.red, C.ink, 1.4),
    at(94, 92, 0.8, circle(0, 0, 14, 'none', C.brown, 3.4), ...[0, 45, 90, 135].map((d) => turn(0, 0, d, line('M0 -20 L0 20', C.brown, 2.4))), circle(0, 0, 4, C.brown, C.ink, 1))),
};

// ── 4857 Äventyrsaktiviteters säkerhet ──
const M7: Record<string, Svg> = {
  // säkerhetsgenomgång (före en aktivitet): the guide stands before a group in vests and shows a helmet and the vest's buckle; a board with drawings of the rules
  'advnt.säkerhetsgenomgång.2': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 80, 120, 32, GRASS, 0, null),
    rect(70, 14, 44, 34, C.white, 2, C.ink, 1.6), helmet(82, 28, 0.5), vest(102, 30, 0.45), check(82, 42, 0.5), check(102, 42, 0.5), line('M88 48 L88 70 M96 48 L96 70', C.brown, 2),
    person(58, 104, 0.6, { top: HL, hat: C.dark }, [[-14, -40], [14, -30]]), helmet(50, 82, 0.4),
    ...[[14, 108, C.green], [30, 110, C.purple], [44, 112, C.sky]].map(([x, y, c], i) => g(`translate(${x} ${y}) scale(0.4)`, person(0, 0, 1, { top: c as string, vest: true, long: i === 1 })))),
  // ansvarsfriskrivning: a sheet with lines, a warning triangle at the top, a signature line with a pen writing on it
  'advnt.ansvarsfriskrivning': all(rect(0, 0, 120, 112, '#efe6d3', 0, null), rect(22, 6, 70, 100, C.white, 2, C.ink, 1.8),
    path('M57 12 L69 32 L45 32 Z', C.yellow, C.ink, 1.6), line('M57 19 L57 26', C.ink, 2.2), circle(57, 29, 1, C.ink, null),
    ...[40, 48, 56, 64, 72].map((y) => line(`M30 ${y} L84 ${y}`, C.grey2, 2)), line('M30 92 L84 92', C.ink, 1.4),
    moving('ad-sign', '0%{opacity:0}60%,100%{opacity:1}', { dur: 3 }, path('M34 88 C38 80 42 92 46 84 C50 78 52 90 58 86 C62 84 64 88 68 86', 'none', C.navy, 1.8)),
    turn(84, 76, 30, rect(-3, -22, 6, 26, HL, 2, C.ink, 1.4), path('M-3 4 L3 4 L0 10 Z', C.dark, null))),
  // säkerhetsutrustning: the gear laid out together – helmet, life vest and climbing harness
  'advnt.säkerhetsutrustning': all(rect(0, 0, 120, 112, '#efe6d3', 0, null), vest(36, 62, 1.6), helmet(88, 40, 1.3, C.red), at(88, 86, 0.6, ellipse(0, -10, 26, 9, 'none', C.yellow, 7), ellipse(-14, 12, 9, 14, 'none', C.yellow, 5), ellipse(14, 12, 9, 14, 'none', C.yellow, 5), rect(-6, -4, 12, 6, C.silver, 2, C.ink, 1))),
  // köldchock: he has just fallen into icy water – eyes wide, mouth wide open, gasping, the splash goes up; ice floes around
  'advnt.köldchock': all(rect(0, 0, 120, 60, '#e5eef5', 0, null), rect(0, 56, 120, 56, '#6fa6cf', 0, null), path('M2 60 L26 58 L30 66 L4 68 Z M86 60 L118 58 L116 68 L90 68 Z', C.white, C.ink, 1.2),
    g('translate(58 78)', path('M-14 0 C-14 -10 14 -10 14 0 L14 20 L-14 20 Z', HL, C.ink, 1.6), g('translate(0 -14) scale(1.4)', headOf({ face: 'gasp' })), line('M-12 -4 L-26 -22 M12 -4 L26 -22', C.ink, 6), line('M-12 -4 L-26 -22 M12 -4 L26 -22', HL, 4), handAt(-26, -23), handAt(26, -23)),
    waIn('ad-chock', 0, 12, line('M30 46 L24 36 M40 40 L38 30 M78 40 L80 30 M88 46 L94 36', '#2f7fb8', 2)), line('M76 52 C82 48 86 52 92 48', C.grey, 1.4), line('M40 62 q6 -3 12 0 t12 0 t12 0', C.white, 1.6)),
  // nedkylning: wet and shivering in the wind, arms round the body, skin turning blue; the thermometer beside sinks
  'advnt.nedkylning': all(rect(0, 0, 120, 112, '#dbe7f0', 0, null), line('M4 20 L24 20 M6 30 L22 30', C.grey, 1.6),
    waShake('ad-ned', person(50, 108, 0.9, { top: '#6f8fae', face: 'cold' }, [[8, -40], [-8, -40]])), line('M30 64 l-2 6 M70 60 l-2 6', '#2f7fb8', 1.6),
    at(96, 58, 1, rect(-6, -40, 12, 70, C.white, 6, C.ink, 1.6), circle(0, 30, 10, '#2f7fb8', C.ink, 1.6), g('translate(0 28)', moving('ad-term', '0%,10%{transform:scale(1,2.6)}70%,100%{transform:scale(1,1)}', { dur: 3.2 }, rect(-3, -22, 6, 22, '#2f7fb8', 2, null))), line('M6 -30 L10 -30 M6 -16 L10 -16 M6 -2 L10 -2', C.ink, 1.2)), ground),
  // trygg (manual track): two panels, the same paddler in the same kayak on the lake. Left, grey: alone, tense – stiff
  // shoulders, worried mouth, sweat drops, a big heart that beats fast. Right, in colour: a friend paddles close beside her,
  // she breathes slowly, eyes soft, smiling, the heart small and calm.
  'advnt.trygg.1': all(rect(0, 0, 120, 112, '#f6f2ea', 0, null),
    faded(rect(2, 6, 56, 100, '#cfd6dc', 4, C.ink, 1.6), rect(3, 70, 54, 35, '#9aa8b4', 0, null), line('M6 80 q5 -4 10 0 t10 0 t10 0 t10 0 t10 0', C.ink, 1.2),
      at(30, 84, 1, path('M-26 -2 C-16 6 16 6 26 -2 C16 -6 -16 -6 -26 -2 Z', C.grey, C.ink, 1.6), path('M-12 -2 L-12 -26 L12 -26 L12 -2 Z', C.grey, C.ink, 1.6), line('M-12 -22 L-18 -8 M12 -22 L18 -8', C.ink, 4), g('translate(0 -38) scale(1.3)', headOf({ face: 'worry' })))),
    faded(path('M14 34 C12 38 16 38 15 34 L14.5 31 Z M46 32 C44 36 48 36 47 32 L46.5 29 Z', '#5aa7d6', C.ink, 0.6), line('M8 44 l-3 -2 M8 50 l-4 0 M52 44 l3 -2 M52 50 l4 0', C.ink, 1.2)),
    moving('ad-trygg', '0%,40%,100%{transform:scale(1)}20%,60%{transform:scale(1.25)}', { dur: 0.7, spin: true }, at(30, 18, 1, path('M0 8 C-12 0 -10 -10 -4 -10 C-1 -10 0 -8 0 -6 C0 -8 1 -10 4 -10 C10 -10 12 0 0 8 Z', '#8b9199', C.ink, 1.4))),
    rect(62, 6, 56, 100, '#dff0fa', 4, C.ink, 1.6), rect(63, 70, 54, 35, WATER, 0, null), line('M66 80 q5 -4 10 0 t10 0 t10 0 t10 0 t10 0', '#5aa7d6', 1.2),
    at(104, 78, 0.24, kayakSide(C.yellow), g('translate(0 -8)', sitter({ top: C.green, vest: true }, [-12, -14], [12, -16]))),
    at(80, 92, 0.85, path('M-26 -2 C-16 6 16 6 26 -2 C16 -6 -16 -6 -26 -2 Z', C.yellow, C.ink, 1.6), path('M-12 -2 L-12 -26 L12 -26 L12 -2 Z', HL, C.ink, 1.6), line('M-12 -22 L-20 -10 M12 -22 L20 -10', C.ink, 4), line('M-12 -22 L-20 -10 M12 -22 L20 -10', HL, 2.4),
      g('translate(0 -38) scale(1.3)', circle(0, 0, 8, C.skin, C.ink, 1.5), path('M-8 -1 C-9 -11 9 -11 8 -1 C5 -6 -5 -6 -8 -1 Z', C.hair, C.ink, 1.1), line('M-4.5 -0.5 Q-3 0.8 -1.5 -0.5 M1.5 -0.5 Q3 0.8 4.5 -0.5', C.ink, 1.2), line('M-3 3.5 Q0 6 3 3.5', C.ink, 1.3))),
    line('M100 34 C104 32 106 34 110 32 M100 40 C104 38 106 40 110 38', '#5aa7d6', 1.4),
    at(86, 18, 0.6, path('M0 8 C-12 0 -10 -10 -4 -10 C-1 -10 0 -8 0 -6 C0 -8 1 -10 4 -10 C10 -10 12 0 0 8 Z', C.red, C.ink, 1.6))),
};

export const ADVENTURE_MOTIFS: Record<string, Svg> = { ...M1, ...M2, ...M3, ...M4, ...M5, ...M6, ...M7 };
