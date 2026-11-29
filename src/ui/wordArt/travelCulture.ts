/**
 * Kultur & fritid → Naturupplevelser & reseliv → Resekultur & möten, 4861–4867 (0.66): politeness on a trip,
 * asking the people who live there, traditional markets, living with a host family, cultural differences,
 * telling about a trip and handling problems abroad.
 * No letters that give away the word (digits and simple signs are fine), no brands, no protected emblems.
 * Movement: `moving()`/`waIn()` move things with transform/opacity only; the base state is the poster frame.
 * The named part is orange (HL); grey is the reference.
 * Easily confused pairs get different kinds of picture: a heart that answers a favour (tacka) against coins that
 * drop on the bill tray (dricksa) and a camera with a question mark that gets a green tick (be om lov); one person
 * with a map pin in a thought cloud (känna till) against a light bulb that travels from one person to another
 * (tipsa) and a map, a signpost and an arm that shows the way (fråga om vägen); a hidden bench by the lake with
 * wild strawberries (smultronställe) against a gaudy restaurant that empties the wallet (turistfälla); used
 * things on trestle tables (loppmarknad) against red stalls in the snow (julmarknad); a tiny bottle with a huge price (ockerpris) against notes and coins (kontanter).
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, star, waBob, waGrow, waIn, waPulse, waShake, type Svg } from './kit';
import { HL } from './people';

type Pt = [number, number];
const at = (x: number, y: number, s: number, ...k: Svg[]) => g(`translate(${x} ${y}) scale(${s})`, ...k);
const turn = (x: number, y: number, deg: number, ...k: Svg[]) => g(`translate(${x} ${y}) rotate(${deg})`, ...k);
const faded = (...k: Svg[]): Svg => `<g opacity="0.45" style="filter:grayscale(1)">${k.join('')}</g>`;
const num = (x: number, y: number, s: string, size: number, fill: string = C.ink) => `<text x="${x}" y="${y}" font-family="system-ui,sans-serif" font-weight="900" font-size="${size}" text-anchor="middle" fill="${fill}">${s}</text>`;
const check = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, circle(0, 0, 9, col, C.ink, 1.4), line('M-4.5 0 L-1 4 L5 -4', C.white, 2.6));
const cross = (x: number, y: number, s = 1, col: string = C.red) => at(x, y, s, line('M-6 -6 L6 6 M6 -6 L-6 6', col, 3.2));
const ground = line('M4 112 L116 112', C.grey2, 2);
const SKY = '#dff0fa', GRASS = '#cfe6b8', WATER = '#8cc7e8', WALL = '#f3ead8', FLOOR = '#d9c6a5';
const appear = (name: string, delay: number, ...k: Svg[]) => moving(name, `0%,${delay}%{opacity:0}${delay + 12}%,100%{opacity:1}`, { dur: 3.4 }, ...k);
const heartAt = (x: number, y: number, s = 1, col: string = C.red) => at(x, y, s, path('M0 6 C-10 -1 -8 -9 -3 -9 C-1 -9 0 -7 0 -5 C0 -7 1 -9 3 -9 C8 -9 10 -1 0 6 Z', col, C.ink, 1.2));

// ── People ──
type Face = 'smile' | 'flat' | 'open' | 'o' | 'worry' | 'calm' | 'grin';
type Look = { top?: string; pants?: string; hair?: string; long?: boolean; face?: Face; grey?: boolean; old?: boolean; skirt?: boolean };
const mouth = (f: Face): Svg => f === 'smile' || f === 'calm' ? line('M-3 3.5 Q0 6 3 3.5', C.ink, 1.3) : f === 'grin' ? path('M-4 2.5 Q0 8 4 2.5 Z', C.white, C.ink, 1.2) : f === 'open' ? ellipse(0, 4.5, 2.4, 2.8, C.ink, null)
  : f === 'o' ? circle(0, 4.5, 1.8, C.ink, null) : f === 'worry' ? line('M-3 5.5 Q0 3 3 5.5', C.ink, 1.3) : line('M-2.6 4.5 L2.6 4.5', C.ink, 1.3);
/** Head at (0,0), r 8. */
function headOf(o: Look): Svg {
  const skin = o.grey ? C.grey2 : C.skin, hair = o.grey ? '#8b9199' : o.old ? '#d8d8d8' : (o.hair ?? C.hair), f = o.face ?? 'smile';
  const eyes = f === 'calm' ? line('M-5 -0.5 Q-3.5 1 -2 -0.5 M2 -0.5 Q3.5 1 5 -0.5', C.ink, 1.2) : all(circle(-3, -0.5, 1.1, C.ink, null), circle(3, -0.5, 1.1, C.ink, null));
  const brows = f === 'o' ? line('M-5 -5 L-1.5 -6 M1.5 -6 L5 -5', C.ink, 1) : f === 'worry' ? line('M-5 -4 L-1.5 -5 M1.5 -5 L5 -4', C.ink, 1) : '';
  return all(o.long ? path('M-8.5 -3 C-11 10 -6 12 0 11 C6 12 11 10 8.5 -3 Z', hair, C.ink, 1.1) : '', circle(0, 0, 8, skin, C.ink, 1.5),
    path('M-8 -1 C-9 -11 9 -11 8 -1 C5 -6 -5 -6 -8 -1 Z', hair, C.ink, 1.1), eyes, brows, mouth(f));
}
/** Standing person seen from the front, feet on (x, y); about 64·s tall. `hands` override the hand positions (local coords). */
function person(x: number, y: number, s: number, o: Look = {}, hands?: [Pt, Pt], stride = 4): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green), pants = o.grey ? '#8b9199' : (o.pants ?? C.navy), skin = o.grey ? C.grey2 : C.skin;
  const [l, r] = hands ?? [[-13, -26], [13, -26]];
  const armL = `M-8 -46 L${l[0]} ${l[1]}`, armR = `M8 -46 L${r[0]} ${r[1]}`;
  return at(x, y, s,
    o.skirt ? path(`M-9 -27 L9 -27 L13 -8 L-13 -8 Z`, pants, C.ink, 1.6) : '',
    line(`M-4 -26 L${-stride - 3} -2 M4 -26 L${stride + 3} -2`, C.ink, 7.4), line(`M-4 -26 L${-stride - 3} -2 M4 -26 L${stride + 3} -2`, o.skirt ? skin : pants, 5),
    o.skirt ? path(`M-9 -27 L9 -27 L13 -10 L-13 -10 Z`, pants, C.ink, 1.6) : '',
    ellipse(-stride - 4, -1.5, 5, 3, C.dark, C.ink, 1.3), ellipse(stride + 4, -1.5, 5, 3, C.dark, C.ink, 1.3),
    path('M-10 -50 L10 -50 L9 -25 L-9 -25 Z', top, C.ink, 1.8),
    line(armL, C.ink, 6.6), line(armL, top, 4.4), circle(l[0], l[1], 3, skin, C.ink, 1.2),
    line(armR, C.ink, 6.6), line(armR, top, 4.4), circle(r[0], r[1], 3, skin, C.ink, 1.2),
    g('translate(0 -59)', headOf(o)));
}
/** Seated person (side-on knees to the right), seat at (x, y). */
function sitter(x: number, y: number, s: number, o: Look = {}, hands?: [Pt, Pt]): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green), pants = o.grey ? '#8b9199' : (o.pants ?? C.navy), skin = o.grey ? C.grey2 : C.skin;
  const [l, r] = hands ?? [[10, -6], [14, -8]];
  return at(x, y, s, line('M-2 0 L16 0 L16 22', C.ink, 7.4), line('M-2 0 L16 0 L16 22', pants, 5), ellipse(19, 23, 5, 3, C.dark, C.ink, 1.2),
    path('M-9 -26 L9 -26 L8 2 L-8 2 Z', top, C.ink, 1.8),
    line(`M-6 -22 L${l[0]} ${l[1]}`, C.ink, 6.4), line(`M-6 -22 L${l[0]} ${l[1]}`, top, 4.2), circle(l[0], l[1], 3, skin, C.ink, 1.2),
    line(`M6 -22 L${r[0]} ${r[1]}`, C.ink, 6.4), line(`M6 -22 L${r[0]} ${r[1]}`, top, 4.2), circle(r[0], r[1], 3, skin, C.ink, 1.2),
    g('translate(0 -35)', headOf(o)));
}
/** Head-and-shoulders bust, (x, y) = centre of the head. */
function bust(x: number, y: number, s: number, o: Look = {}): Svg {
  const top = o.grey ? C.grey : (o.top ?? C.green);
  return at(x, y, s, path('M-15 30 C-15 16 -9 12 0 12 C9 12 15 16 15 30 Z', top, C.ink, 1.8), rect(-3, 7, 6, 7, o.grey ? C.grey2 : C.skin, 2, null), g('scale(1.2)', headOf(o)));
}
/** Speech bubble centred at (x, y); the tail points to (tx, ty). */
const say = (x: number, y: number, w: number, h: number, tx: number, ty: number, ...inner: Svg[]) => all(
  path(`M${x - 4} ${y + h / 2 - 1} L${tx} ${ty} L${x + 5} ${y + h / 2 - 1} Z`, C.white, C.ink, 1.4), rect(x - w / 2, y - h / 2, w, h, C.white, 7, C.ink, 1.6),
  rect(x - 5, y + h / 2 - 3, 11, 4, C.white, 0, null), ...inner);
/** Thought cloud centred at (x, y) with bubbles down to (tx, ty). */
const think = (x: number, y: number, rx: number, ry: number, tx: number, ty: number, ...inner: Svg[]) => all(
  circle(tx, ty, 2, C.white, C.ink, 1.2), circle((tx * 2 + x) / 3, (ty * 2 + y + ry) / 3, 3, C.white, C.ink, 1.2), ellipse(x, y, rx, ry, C.white, C.ink, 1.6), ...inner);

// ── Things ──
const camera = (x: number, y: number, s = 1, col: string = C.dark) => at(x, y, s, rect(-10, -6, 20, 13, col, 2, C.ink, 1.4), rect(-4, -9, 8, 4, col, 1, C.ink, 1.2), circle(0, 0.5, 4, '#9fc7e6', C.ink, 1.2));
const coin = (x: number, y: number, r = 4, col: string = C.gold) => all(circle(x, y, r, col, C.ink, 1.2), circle(x, y, r * 0.55, 'none', '#b8862a', 0.9));
const note = (x: number, y: number, s = 1, col = '#9fd0a8', deg = 0) => turn(x, y, deg, g(`scale(${s})`, rect(-16, -8, 32, 16, col, 2, C.ink, 1.3), circle(0, 0, 4.5, 'none', '#3d7a4e', 1.2), rect(-13, -5, 4, 10, 'none', 2, '#3d7a4e', 0.8)));
const table = (x: number, y: number, w: number, col: string = C.brown) => all(rect(x - w / 2, y, w, 5, col, 1, C.ink, 1.4), line(`M${x - w / 2 + 4} ${y + 5} L${x - w / 2 + 4} 112 M${x + w / 2 - 4} ${y + 5} L${x + w / 2 - 4} 112`, col, 3));
const bowl = (x: number, y: number, s = 1, col: string = C.white) => at(x, y, s, path('M-10 -2 C-10 8 10 8 10 -2 Z', col, C.ink, 1.4), path('M-6 -3 C-4 -8 4 -8 6 -3', 'none', '#b2794b', 1.6), line('M6 -12 L12 -2 M9 -13 L14 -3', C.brown, 1.4));
const pin = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, path('M0 10 C-8 0 -8 -10 0 -10 C8 -10 8 0 0 10 Z', col, C.ink, 1.4), circle(0, -3, 3, C.white, null));
const bulb = (x: number, y: number, s = 1) => at(x, y, s, circle(0, -2, 7, C.yellow, C.ink, 1.4), rect(-3.5, 4, 7, 5, C.grey, 1, C.ink, 1.1), line('M-11 -8 L-14 -10 M11 -8 L14 -10 M0 -12 L0 -16', C.gold, 1.6));
const suitcase = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, rect(-12, -18, 24, 18, col, 3, C.ink, 1.6), path('M-5 -18 L-5 -22 L5 -22 L5 -18', 'none', C.ink, 1.6), line('M-6 -18 L-6 0 M6 -18 L6 0', C.ink, 0.9), circle(-8, 1, 2, C.dark, null), circle(8, 1, 2, C.dark, null));
const pine = (x: number, y: number, s = 1, col: string = C.green): Svg => at(x, y, s, rect(-2, -6, 4, 8, C.brown, 1, C.ink, 1.2), path('M0 -40 L-11 -18 L-6 -18 L-14 -4 L14 -4 L6 -18 L11 -18 Z', col, C.ink, 1.4));
const shoes = (x: number, y: number, s = 1, col: string = C.dark) => at(x, y, s, path('M-12 0 L-12 -5 C-8 -7 -4 -6 -2 -3 L-1 0 Z', col, C.ink, 1.2), path('M1 0 L1 -5 C5 -7 9 -6 11 -3 L12 0 Z', col, C.ink, 1.2));
const clock = (x: number, y: number, r: number, hDeg: number, mDeg = 0) => all(circle(x, y, r, C.white, C.ink, 1.6),
  line(`M${x} ${y} L${(x + Math.sin((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} ${(y - Math.cos((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} M${x} ${y} L${(x + Math.sin((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)} ${(y - Math.cos((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)}`, C.ink, 1.8));
const cup = (x: number, y: number, s = 1, col: string = C.white) => at(x, y, s, path('M-7 -6 L7 -6 L6 6 C6 9 -6 9 -6 6 Z', col, C.ink, 1.4), path('M7 -3 C12 -3 12 4 6 4', 'none', C.ink, 1.4), line('M-2 -10 C-4 -13 0 -14 -2 -17 M3 -10 C1 -13 5 -14 3 -17', C.grey, 1.1));
const bun = (x: number, y: number, s = 1) => at(x, y, s, ellipse(0, 0, 8, 5, '#d39a5b', C.ink, 1.3), path('M-5 -1 C-2 -4 2 2 5 -1', 'none', '#8a5a2b', 1.3));
const chopsticks = (x: number, y: number, s = 1) => at(x, y, s, line('M-10 6 L10 -8 M-8 8 L12 -5', C.brown, 2));
const sunAt = (x: number, y: number, r = 7) => all(...Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2; return line(`M${(x + Math.cos(a) * (r + 2)).toFixed(1)} ${(y + Math.sin(a) * (r + 2)).toFixed(1)} L${(x + Math.cos(a) * (r + 5)).toFixed(1)} ${(y + Math.sin(a) * (r + 5)).toFixed(1)}`, C.gold, 1.8); }), circle(x, y, r, C.yellow, C.ink, 1.4));
const plane = (x: number, y: number, s = 1, deg = 0) => turn(x, y, deg, g(`scale(${s})`, path('M-14 0 C-14 -2 10 -3 14 0 C10 3 -14 2 -14 0 Z', C.white, C.ink, 1.3), path('M-2 -1 L-8 -10 L-4 -10 L5 -1 Z M-2 1 L-8 10 L-4 10 L5 1 Z', C.sky, C.ink, 1.1), path('M-12 -1 L-15 -6 L-12 -6 L-9 -1 Z', C.sky, C.ink, 1)));
const mountain = (x: number, y: number, s = 1) => at(x, y, s, path('M-18 0 L-4 -22 L4 -12 L10 -18 L20 0 Z', '#9bb7c9', C.ink, 1.4), path('M-8 -16 L-4 -22 L0 -16 Z', C.white, null));
const temple = (x: number, y: number, s = 1) => at(x, y, s, path('M-16 -14 L16 -14 L11 -20 L-11 -20 Z', C.red, C.ink, 1.3), rect(-11, -14, 22, 14, '#f1d9b0', 1, C.ink, 1.3), path('M-13 -24 L13 -24 L9 -29 L-9 -29 Z', C.red, C.ink, 1.3), rect(-8, -24, 16, 4, '#f1d9b0', 0, C.ink, 1), rect(-3, -8, 6, 8, C.brown, 0, C.ink, 1));
const strawberry = (x: number, y: number, s = 1) => at(x, y, s, path('M0 6 C-5 2 -4 -3 0 -3 C4 -3 5 2 0 6 Z', C.red, C.ink, 0.9), path('M-3 -3 L0 -6 L3 -3 Z', C.green, null));
const tag = (x: number, y: number, w: number, h: number, txt: string, size: number, col: string = HL) => all(path(`M${x} ${y} L${x + 8} ${y - h / 2} L${x + w} ${y - h / 2} L${x + w} ${y + h / 2} L${x + 8} ${y + h / 2} Z`, col, C.ink, 1.5), circle(x + 7, y, 1.8, C.white, C.ink, 0.8), num(x + 8 + (w - 8) / 2, y + size * 0.36, txt, size, C.white));
const stall = (x: number, y: number, w: number, roof: string, ...goods: Svg[]) => all(rect(x - w / 2 + 2, y - 30, 3, 30, C.brown, 0, C.ink, 1), rect(x + w / 2 - 5, y - 30, 3, 30, C.brown, 0, C.ink, 1),
  path(`M${x - w / 2 - 3} ${y - 30} L${x + w / 2 + 3} ${y - 30} L${x + w / 2} ${y - 42} L${x - w / 2} ${y - 42} Z`, roof, C.ink, 1.4), ...Array.from({ length: Math.floor(w / 8) }, (_, i) => path(`M${x - w / 2 - 3 + i * 8} ${y - 30} q4 5 8 0`, roof, C.ink, 1)),
  rect(x - w / 2, y - 10, w, 10, C.tan, 1, C.ink, 1.4), ...goods);
const passport = (x: number, y: number, s = 1, col: string = C.navy) => at(x, y, s, rect(-10, -14, 20, 28, col, 2, C.ink, 1.5), circle(0, -2, 5, 'none', C.gold, 1.2));
const phone = (x: number, y: number, s = 1, ...k: Svg[]) => at(x, y, s, rect(-9, -16, 18, 32, C.dark, 3, C.ink, 1.6), rect(-7, -12, 14, 22, '#bfe3f5', 1, null), ...k);
const bolt = (x: number, y: number, s = 1) => at(x, y, s, path('M2 -12 L-7 2 L-1 2 L-4 13 L7 -3 L1 -3 Z', C.yellow, C.ink, 1.3));

// ── 4861 Artighetsnormer på resa ──
const M1: Record<string, Svg> = {
  // tacka: the woman hands the traveller his lost scarf; he answers with a small bow and a heart comes up in his bubble
  'rkult.tacka': all(rect(0, 0, 120, 112, WALL, 0, null), person(36, 108, 0.82, { top: C.purple, long: true, skirt: true, pants: C.navy }, [[18, -30], [13, -26]]),
    path('M47 84 C56 82 62 88 70 84', 'none', C.red, 5), moving('rk-bow', '0%,30%{transform:rotate(0)}55%,100%{transform:rotate(-12deg)}', { dur: 3.4 }, g('translate(84 108)', g('rotate(-12)', person(0, 0, 0.82, { top: HL }, [[-16, -30], [12, -26]])))),
    appear('rk-tack', 40, say(96, 22, 30, 22, 90, 40, heartAt(96, 23, 1.1)))),
  // dricksa: at the café table a hand drops two coins onto the small tray with the bill
  'rkult.dricksa': all(rect(0, 0, 120, 112, WALL, 0, null), bust(84, 36, 0.9, { top: C.dark, face: 'smile' }), table(56, 74, 100),
    cup(26, 66, 1), rect(48, 66, 34, 8, C.silver, 3, C.ink, 1.4), rect(54, 58, 22, 10, C.white, 1, C.ink, 1.1), line('M58 61 L72 61 M58 64 L68 64', C.grey, 1),
    coin(62, 63, 4), waIn('rk-coin', 0, -26, coin(70, 64, 4.2), coin(76, 62, 4.2)), line('M120 56 L86 48', C.ink, 7), line('M120 56 L86 48', C.sky, 5), ellipse(82, 47, 5, 4, C.skin, C.ink, 1.3)),
  // be om lov: the traveller lowers the camera and asks (camera + question mark); the parent nods and a green tick appears
  'rkult.be-om-lov': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 80, 120, 32, GRASS, 0, null), person(30, 108, 0.8, { top: HL }, [[0, -28], [6, -26]]), camera(30, 85, 0.9),
    say(32, 22, 34, 24, 34, 40, camera(26, 22, 0.7, C.grey), num(41, 27, '?', 13, C.navy)), person(86, 108, 0.82, { top: C.green, long: true }), person(104, 108, 0.48, { top: C.yellow, hair: '#6b4a2b' }),
    appear('rk-lov', 45, check(98, 26, 1.1))),
  // belevad (manual track): two panels of the same dinner. Left: when the hostess brings the dish, the guest stands up and bows a little – green tick. Right (grey): another guest stays seated with his elbows on the table and has already started eating – red cross
  'rkult.belevad': all(rect(0, 0, 120, 112, C.white, 0, null),
    rect(2, 6, 56, 100, '#fff3e0', 4, HL, 2.6), line('M40 8 L40 22', C.ink, 1.2), path('M33 30 L47 30 L43 22 L37 22 Z', C.yellow, C.ink, 1.2),
    rect(26, 70, 30, 4, C.brown, 1, C.ink, 1.2), line('M29 74 L29 104 M53 74 L53 104', C.brown, 2), ellipse(46, 68, 7, 2.4, C.white, C.ink, 1),
    person(14, 104, 0.72, { top: C.purple, long: true, skirt: true }, [[12, -34], [16, -34]]), ellipse(25, 80, 8, 2.6, C.white, C.ink, 1), path('M19 79 C21 74 29 74 31 79 Z', '#e0853a', C.ink, 0.8),
    g('translate(42 104) rotate(-12)', person(0, 0, 0.74, { top: C.navy, face: 'smile' }, [[-6, -28], [6, -28]])), check(46, 46, 0.8),
    faded(rect(62, 6, 56, 100, '#f2f2f2', 4, C.ink, 1.8), line('M100 8 L100 22', C.ink, 1.2), path('M93 30 L107 30 L103 22 L97 22 Z', C.yellow, C.ink, 1.2),
      rect(96, 86, 18, 3, C.brown, 1, C.ink, 1), line('M98 89 L98 104 M112 89 L112 104', C.brown, 2), sitter(104, 86, 0.62, { face: 'open' }, [[-8, -16], [8, -16]]),
      rect(84, 70, 32, 4, C.brown, 1, C.ink, 1.2), line('M87 74 L87 104 M113 74 L113 104', C.brown, 2), ellipse(104, 68, 7, 2.4, C.white, C.ink, 1),
      person(72, 104, 0.72, { long: true, skirt: true }, [[12, -34], [16, -34]]), ellipse(83, 80, 8, 2.6, C.white, C.ink, 1)), cross(104, 46, 1.1)),
  // oskick: on the bus one passenger has his shoes up on the seat opposite – red cross; the grey neighbour frowns
  'rkult.oskick': all(rect(0, 0, 120, 112, '#e9eef2', 0, null), rect(8, 10, 104, 30, '#bfe3f5', 3, C.ink, 1.4), line('M60 10 L60 40', C.ink, 1.4),
    path('M10 60 L30 60 L30 100 L10 100 Z', C.navy, C.ink, 1.5), path('M86 60 L106 60 L106 100 L86 100 Z', C.navy, C.ink, 1.5), sitter(22, 98, 1, { top: HL, face: 'flat' }, [[8, -10], [12, -12]]),
    line('M42 98 L80 82', C.ink, 7.4), line('M42 98 L80 82', C.navy, 5), ellipse(84, 80, 6, 3.4, C.dark, C.ink, 1.3), cross(84, 74, 1.3), faded(bust(98, 46, 0.6, { face: 'worry' }))),
};

// ── 4862 Fråga lokalbefolkningen ──
const M2: Record<string, Svg> = {
  // ursäkta att jag stör (manual track): three panels. 1: a woman deep in her book, concentration lines. 2: a man comes up carefully, bent forward, hand on his chest, apologetic face and a small bubble. 3: she looks up from the book
  'rkult.ursäkta-att-jag-stör': all(rect(0, 0, 120, 112, C.white, 0, null), ...[1, 41, 81].map((x) => rect(x, 20, 38, 76, '#f3ead8', 3, C.ink, 1.6)),
    num(8, 32, '1', 8, C.grey), num(48, 32, '2', 8, C.grey), num(88, 32, '3', 8, C.grey),
    bust(20, 62, 0.7, { top: C.purple, long: true, face: 'flat' }), rect(12, 74, 16, 12, C.white, 1, C.ink, 1.2), line('M20 74 L20 86', C.ink, 1), line('M8 50 L4 46 M32 50 L36 46 M20 44 L20 39', C.grey, 1.4),
    g('translate(46 96) rotate(16)', person(0, 0, 0.62, { top: HL, face: 'worry' }, [[2, -40], [14, -30]])),
    say(66, 30, 18, 12, 60, 40, num(66, 33, '…', 9, C.navy)),
    bust(106, 62, 0.7, { top: C.purple, long: true, face: 'o' }), rect(98, 80, 16, 10, C.white, 1, C.ink, 1.2), line('M106 80 L106 90', C.ink, 1), g('translate(88 96) rotate(10)', person(0, 0, 0.42, { top: HL, face: 'smile' }))),
  // fråga om vägen: the traveller with a map asks (signpost + question mark); the local shows the way with her whole arm and the arrows come in
  'rkult.fråga-om-vägen': all(rect(0, 0, 120, 112, '#ece6db', 0, null), rect(0, 96, 120, 16, '#c9c2b4', 0, null), person(30, 106, 0.8, { top: HL }, [[-4, -30], [10, -30]]), rect(18, 78, 24, 16, '#f7f1dc', 1, C.ink, 1.2), line('M24 84 L36 88', HL, 1.2, '2 2'),
    say(28, 20, 32, 24, 30, 40, line('M24 30 L24 12', C.brown, 2), path('M24 13 L36 13 L39 17 L36 21 L24 21 Z', C.green, C.ink, 1), num(38, 30, '?', 11, C.navy)), person(80, 106, 0.82, { top: C.green, long: true }, [[34, -50], [12, -26]]),
    waIn('rk-väg', -14, 0, line('M86 18 L112 18', HL, 3), path('M110 12 L118 18 L110 24 Z', HL, null))),
  // känna till: one woman thinks of a place she knows – a map with a pin at a bowl of food appears in her cloud, with a green tick
  'rkult.känna-till': all(rect(0, 0, 120, 112, WALL, 0, null), person(32, 108, 0.86, { top: C.purple, long: true, face: 'smile' }, [[-12, -26], [6, -56]]),
    waGrow('rk-känna', think(80, 36, 36, 26, 46, 58, rect(54, 20, 52, 32, '#f7f1dc', 2, C.ink, 1.2), line('M54 36 L106 30 M70 20 L76 52', C.grey2, 2), bowl(90, 42, 0.7), pin(90, 28, 0.9), check(62, 46, 0.6)))),
  // tipsa: the local leans to the traveller; a light bulb (a good tip) travels from her bubble to him
  'rkult.tipsa': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 88, 120, 24, GRASS, 0, null), person(30, 108, 0.82, { top: C.green, long: true, face: 'grin' }, [[16, -40], [12, -26]]), person(90, 108, 0.82, { top: HL, face: 'o' }),
    say(32, 22, 26, 22, 30, 40, bulb(32, 24, 0.8)), moving('rk-tips', '0%,20%{transform:translate(-56px,0);opacity:.3}65%,100%{transform:translate(0,0);opacity:1}', { dur: 3 }, bulb(88, 26, 1)), ground),
  // rekommendation (manual track): a guidebook page / list of places – four rows with small pictures and grey lines; one row is marked orange with a big star and a thumbs-up badge: the recommended one
  'rkult.rekommendation': all(rect(0, 0, 120, 112, '#e9e2d4', 0, null), rect(18, 4, 84, 106, C.white, 5, C.ink, 2), rect(18, 4, 84, 12, C.navy, 5, C.ink, 2),
    ...[24, 46, 68, 90].map((y, i) => all(i === 1 ? rect(22, y - 2, 76, 20, '#ffe1d3', 3, HL, 2.2) : '', rect(26, y, 16, 16, ['#9fc7e6', '#f6e3b0', '#cfe6b8', '#e6c9e0'][i]!, 2, C.ink, 1.1), line(`M48 ${y + 5} L${i === 1 ? 76 : 90} ${y + 5} M48 ${y + 11} L${i === 1 ? 70 : 80} ${y + 11}`, C.grey, 2))),
    bowl(34, 54, 0.6), star(88, 54, 10, HL), at(102, 34, 0.5, circle(0, 16, 22, C.white, C.ink, 2), g('translate(-6 0) scale(0.8)', path('M-14 6 L-4 6 L-4 34 L-14 34 Z', C.skin, C.ink, 2.4), path('M-4 8 C2 0 3 -10 6 -16 C10 -21 17 -17 14 -9 L12 2 L26 2 C32 2 33 9 29 12 C33 15 30 20 26 20 C30 23 27 28 23 28 C26 31 23 35 19 35 L-4 34 Z', C.skin, C.ink, 2.4)))),
  // smultronställe: a hidden bench by a little lake behind the trees, wild strawberries in front and a heart above
  'rkult.smultronställe': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 60, 120, 52, GRASS, 0, null), ellipse(70, 70, 34, 9, WATER, C.ink, 1.4), pine(12, 92, 0.9), pine(30, 76, 0.7), pine(110, 90, 0.8), pine(96, 66, 0.5),
    rect(56, 80, 30, 4, C.brown, 1, C.ink, 1.3), line('M60 84 L60 92 M82 84 L82 92', C.brown, 2.4), heartAt(71, 36, 1.4, HL), ...[[44, 104], [54, 100], [64, 106], [76, 102], [88, 106]].map(([x, y]) => strawberry(x!, y!, 1.1))),
  // turistfälla: a gaudy restaurant with a huge sign full of stars; tourists with cameras go in, coins fly out of a wallet
  'rkult.turistfälla': all(rect(0, 0, 120, 112, '#ece6db', 0, null), rect(8, 34, 70, 78, '#f6d3c4', 1, C.ink, 1.6), rect(4, 14, 78, 22, HL, 3, C.ink, 1.8), ...[16, 30, 44, 58, 72].map((x) => star(x, 25, 5, C.yellow)), rect(30, 74, 24, 38, C.dark, 1, C.ink, 1.4),
    rect(10, 44, 18, 24, C.white, 1, C.ink, 1.2), num(19, 54, '€€', 8, C.red), num(19, 64, '€€', 8, C.red), person(66, 110, 0.6, { top: C.sky }), camera(66, 86, 0.6), person(86, 110, 0.6, { top: C.yellow, long: true }), at(104, 62, 1, rect(-10, -6, 20, 14, C.brown, 3, C.ink, 1.4)),
    waIn('rk-fall', -6, 10, coin(100, 46, 3.6), coin(110, 38, 3.6), coin(102, 30, 3.6))),
};

// ── 4863 Traditionella marknader ──
const M3: Record<string, Svg> = {
  // loppmarknad: outdoors, a trestle table full of old mixed things – a patched teddy, a taped vase, worn boots, a chipped cup, an old radio – with hand-written tags; the grey stall behind sells rows of new boxes
  'rkult.loppmarknad': all(rect(0, 0, 120, 112, SKY, 0, null), rect(0, 66, 120, 46, GRASS, 0, null),
    faded(stall(92, 62, 40, C.sky, ...[78, 88, 98, 108].map((x) => rect(x - 4, 44, 8, 8, C.white, 1, C.ink, 1)), ...[78, 88, 98, 108].map((x) => rect(x - 4, 36, 8, 8, C.white, 1, C.ink, 1)))),
    rect(4, 80, 92, 5, '#c9a46a', 1, C.ink, 1.4), line('M10 85 L4 112 M10 85 L16 112 M90 85 L84 112 M90 85 L96 112', C.brown, 2.4),
    circle(18, 66, 6, '#b5855a', C.ink, 1.2), circle(13, 60, 2.6, '#b5855a', C.ink, 1), circle(23, 60, 2.6, '#b5855a', C.ink, 1), ellipse(18, 76, 8, 5, '#b5855a', C.ink, 1.2), rect(14, 73, 7, 6, '#7aa6c9', 1, C.ink, 0.8), line('M14 74 L21 74 M14 77 L21 77', C.ink, 0.6, '1 1'),
    path('M34 80 L32 62 C32 58 42 58 42 62 L40 80 Z', '#8fb3a0', C.ink, 1.2), line('M33 64 L41 70', C.ink, 1), rect(33.5, 68, 8, 3, '#f1e3b0', 0.5, C.ink, 0.6),
    path('M48 80 L48 70 L54 70 L55 76 L60 77 L60 80 Z', '#7a5a3a', C.ink, 1.1), path('M55 80 L55 72 L61 72 L62 77 L66 78 L66 80 Z', '#7a5a3a', C.ink, 1.1), line('M50 73 L52 75', '#c9b08a', 1),
    path('M70 72 L80 72 L79 79 C79 81 71 81 71 79 Z', C.white, C.ink, 1.1), path('M75 72 L77 75 L79 72', C.white, C.ink, 0.9),
    rect(82, 64, 12, 16, '#9a7b5a', 1, C.ink, 1.1), circle(88, 70, 3, '#5d4630', null), line('M84 76 L92 76', C.ink, 0.8),
    tag(8, 94, 20, 10, '5', 7), tag(46, 94, 20, 10, '20', 7)),
  // julmarknad: red stalls with snow on the roofs, a string of lights, a Christmas tree and gingerbread hearts
  'rkult.julmarknad': all(rect(0, 0, 120, 112, '#2f3a5c', 0, null), rect(0, 96, 120, 16, '#f4f8fb', 0, null), ...[[10, 10], [40, 18], [80, 8], [104, 22], [60, 30]].map(([x, y]) => circle(x!, y!, 1.6, C.white, null)),
    stall(34, 96, 44, C.red, ...[18, 28, 38, 48].map((x) => heartAt(x, 78, 0.55, '#b5651d'))), path('M10 54 L58 54', 'none', C.white, 3), stall(92, 96, 34, C.red, ...[82, 92, 102].map((x) => circle(x, 82, 3, C.yellow, C.ink, 1))), path('M74 54 L112 54', 'none', C.white, 3),
    path('M0 44 Q30 52 60 44 Q90 52 120 44', 'none', C.ink, 1), ...[8, 20, 32, 44, 56, 68, 80, 92, 104, 116].map((x, i) => circle(x, 47 + (i % 2), 1.8, i % 2 ? C.yellow : HL, null)),
    path('M64 96 L52 96 L58 86 L54 86 L60 76 L57 76 L64 62 L71 76 L68 76 L74 86 L70 86 L76 96 Z', C.green, C.ink, 1.2), star(64, 60, 3, C.yellow)),
  // ockerpris: a tiny water bottle with a huge price tag, the shocked buyer; the grey bottle beside it has a small one
  'rkult.ockerpris': all(rect(0, 0, 120, 112, '#fdf3e7', 0, null), at(54, 100, 1.4, rect(-7, -26, 14, 28, '#bfe3f5', 4, C.ink, 1.6), rect(-4, -32, 8, 7, C.sky, 2, C.ink, 1.3)), tag(62, 46, 54, 24, '999', 14, C.red),
    faded(at(20, 100, 1.4, rect(-7, -26, 14, 28, '#bfe3f5', 4, C.ink, 1.6), rect(-4, -32, 8, 7, C.sky, 2, C.ink, 1.3)), tag(8, 40, 26, 14, '10', 8, C.grey)), bust(96, 90, 0.7, { top: HL, face: 'o' }), num(80, 76, '!', 14, C.red), line('M4 112 L116 112', C.grey2, 2)),
  // kontanter: banknotes and coins spread out on the table, a hand holding a fan of notes
  'rkult.kontanter': all(rect(0, 0, 120, 112, '#e9e2d4', 0, null), note(40, 78, 1.5, '#9fd0a8', -12), note(70, 86, 1.5, '#e6b9d2', 8), coin(22, 100, 6), coin(36, 104, 5), coin(96, 102, 6, C.silver), coin(108, 94, 5),
    at(72, 38, 1, note(-10, 0, 1.2, '#9fd0a8', -20), note(0, -4, 1.2, '#bcd9f0', 0), note(10, 0, 1.2, '#e6b9d2', 20))),
};

// ── 4864 Bo hos värdfamilj ──
const M4: Record<string, Svg> = {
  // inackordering: a cut-away house – the family at the kitchen table downstairs, the young guest with her suitcase in the room upstairs
  'rkult.inackordering': all(rect(0, 0, 120, 112, SKY, 0, null), path('M10 44 L60 10 L110 44 Z', C.dark, C.ink, 1.8), rect(14, 44, 92, 68, WALL, 0, C.ink, 1.8), line('M14 76 L106 76', C.ink, 1.8),
    rect(50, 48, 52, 28, '#ffe6c2', 0, null), rect(74, 64, 26, 6, C.white, 2, C.ink, 1.2), line('M76 70 L76 76 M98 70 L98 76', C.brown, 2), sitter(84, 64, 0.5, { top: HL, long: true }), suitcase(60, 76, 0.6, HL),
    table(52, 98, 50, C.brown), person(34, 112, 0.42, { top: C.green }), person(52, 112, 0.3, { top: C.yellow }), person(70, 112, 0.42, { top: C.purple, long: true })),
  // husregel (i ett hem): a sheet on the fridge with three pictures – shoes off at the door, a short shower (clock), dishes with a turn-taking circle
  'rkult.husregel.2': all(rect(0, 0, 120, 112, WALL, 0, null), rect(20, 4, 80, 108, '#e8eef2', 6, C.ink, 1.8), line('M24 40 L96 40', C.ink, 1.2), rect(88, 14, 4, 18, C.grey, 1, null), rect(88, 50, 4, 24, C.grey, 1, null),
    rect(32, 46, 56, 62, C.white, 2, C.ink, 1.6), circle(60, 46, 3, HL, C.ink, 1),
    shoes(46, 62, 0.7), path('M58 60 L64 56', 'none', C.ink, 1.2), check(78, 58, 0.5),
    path('M40 74 C40 68 52 68 52 74 Z', C.grey, C.ink, 1.2), line('M42 77 L41 82 M46 77 L46 83 M50 77 L51 82', '#5aa7d6', 1.6), clock(70, 78, 6, 0, 60),
    ellipse(46, 98, 7, 3, C.white, C.ink, 1.2), ellipse(46, 95, 7, 3, C.white, C.ink, 1.2), path('M64 92 A7 7 0 1 1 64 104', 'none', HL, 1.6), path('M64 104 l-3 2 M64 104 l3 2', 'none', HL, 1.6), path('M76 104 A7 7 0 1 1 76 92', 'none', HL, 1.6)),
  // trivas: the guest sits relaxed in the family's armchair with a cup and smiles; hearts float up
  'rkult.trivas': all(rect(0, 0, 120, 112, WALL, 0, null), rect(0, 96, 120, 16, FLOOR, 0, null), rect(80, 30, 26, 34, '#bfe3f5', 2, C.ink, 1.4), path('M30 66 C30 50 70 50 70 66 L74 96 L26 96 Z', C.green, C.ink, 1.8), rect(22, 72, 10, 24, C.green, 4, C.ink, 1.6), rect(68, 72, 10, 24, C.green, 4, C.ink, 1.6),
    sitter(46, 86, 0.9, { top: HL, face: 'calm' }, [[14, -10], [18, -12]]), cup(64, 70, 0.6), waBob('rk-trivs', 6, heartAt(36, 34, 0.9, C.red), heartAt(54, 24, 1.1, HL), heartAt(72, 30, 0.8, C.red))),
  // hålla ordning: the guest puts the last things on the shelf – books, a folded sweater and a box slide in; the bed is made
  'rkult.hålla-ordning': all(rect(0, 0, 120, 112, WALL, 0, null), rect(0, 100, 120, 12, FLOOR, 0, null), rect(10, 22, 46, 6, C.brown, 1, C.ink, 1.3), rect(10, 50, 46, 6, C.brown, 1, C.ink, 1.3),
    ...[0, 1, 2, 3].map((i) => rect(14 + i * 6, 6, 5, 16, [C.red, C.navy, C.green, C.yellow][i]!, 1, C.ink, 1)), rect(64, 74, 50, 14, C.white, 3, C.ink, 1.6), rect(64, 70, 14, 8, '#dbe7f2', 3, C.ink, 1.2), rect(80, 70, 34, 6, HL, 2, C.ink, 1.2), line('M66 88 L66 100 M112 88 L112 100', C.brown, 3),
    person(40, 108, 0.66, { top: C.purple, long: true }, [[-6, -60], [10, -60]]),
    waIn('rk-ordn', 0, 30, rect(16, 38, 18, 12, HL, 2, C.ink, 1.2), line('M18 42 L32 42 M18 46 L32 46', '#c6431f', 1), rect(38, 36, 14, 14, C.tan, 1, C.ink, 1.2))),
  // vara till besvär: the guest's huge pile of bags blocks the hall; the host carries one, sweating, the guest looks worried
  'rkult.vara-till-besvär': all(rect(0, 0, 120, 112, WALL, 0, null), rect(0, 100, 120, 12, FLOOR, 0, null), rect(98, 20, 18, 80, '#b98a5a', 1, C.ink, 1.4),
    waShake('rk-besvär', suitcase(56, 100, 1.2, C.red), suitcase(54, 78, 1, C.sky), suitcase(60, 58, 0.8, C.yellow), suitcase(52, 42, 0.7, C.green)),
    person(86, 108, 0.74, { top: C.green, face: 'worry' }, [[-12, -50], [12, -50]]), suitcase(86, 70, 0.6, C.purple), waPulse('rk-svett', path('M98 52 C98 56 102 56 102 52 C102 50 100 48 100 46 C100 48 98 50 98 52 Z', '#5aa7d6', null)),
    person(22, 108, 0.74, { top: HL, face: 'worry' }, [[-6, -34], [6, -34]])),
  // kulturutbyte: two people swap things – chopsticks go one way, a cinnamon bun the other – between their two flags
  'rkult.kulturutbyte': all(rect(0, 0, 120, 112, WALL, 0, null), rect(10, 8, 30, 20, C.white, 1, C.ink, 1.3), circle(25, 18, 6, '#bc002d', null), rect(80, 8, 30, 20, '#006aa7', 1, C.ink, 1.3), rect(89, 8, 5, 20, '#fecc02', 0, null), rect(80, 16, 30, 5, '#fecc02', 0, null),
    person(24, 108, 0.76, { top: HL }, [[20, -44], [12, -26]]), person(96, 108, 0.76, { top: C.purple, long: true }, [[-20, -44], [-12, -26]]),
    path('M44 44 C54 34 66 34 76 44', 'none', C.ink, 1.6), path('M74 38 L77 45 L70 45 Z', C.ink, null), chopsticks(60, 32, 0.8), path('M76 60 C66 70 54 70 44 60', 'none', C.ink, 1.6), path('M46 66 L43 59 L50 59 Z', C.ink, null), bun(60, 72, 0.9)),
};

// ── 4865 Kulturella skillnader ──
const M5: Record<string, Svg> = {
  // seder och bruk: four little customs in frames – shoes left at the door, two people bowing, a lantern, a cake with candles
  'rkult.seder-och-bruk': all(rect(0, 0, 120, 112, WALL, 0, null), ...[[6, 6], [62, 6], [6, 60], [62, 60]].map(([x, y]) => rect(x!, y!, 52, 46, C.white, 4, C.ink, 1.4)),
    rect(14, 14, 18, 30, '#b98a5a', 1, C.ink, 1.2), shoes(44, 44, 0.9, HL),
    g('translate(72 50) rotate(16)', person(0, 0, 0.5, { top: HL })), g('translate(108 50) rotate(-16)', person(0, 0, 0.5, { top: C.purple, long: true })),
    line('M32 64 L32 68', C.ink, 1.2), ellipse(32, 82, 11, 13, C.red, C.ink, 1.4), line('M22 82 L42 82 M24 76 L40 76 M24 88 L40 88', '#a33', 1), rect(28, 94, 8, 4, C.dark, 1, null),
    rect(74, 86, 28, 16, C.pink, 2, C.ink, 1.3), rect(74, 82, 28, 6, C.white, 2, C.ink, 1.1), ...[80, 88, 96].map((x) => all(rect(x - 1, 72, 2, 10, C.yellow, 0, C.ink, 0.6), path(`M${x} 66 C${x + 2} 69 ${x + 2} 71 ${x} 72 C${x - 2} 71 ${x - 2} 69 ${x} 66 Z`, HL, null)))),
  // annorlunda: a row of grey circles that are all the same – and one orange triangle that is not
  'rkult.annorlunda': all(rect(0, 0, 120, 112, '#f6f2ea', 0, null), ...[[22, 30], [50, 30], [78, 30], [22, 60], [50, 60], [22, 90], [50, 90], [78, 90], [104, 30], [104, 90], [104, 60]].map(([x, y]) => circle(x!, y!, 10, C.grey2, C.grey, 1.6)),
    path('M78 48 L91 70 L65 70 Z', HL, C.ink, 2)),
  // främmande (manual track): two panels of the same traveller. Left, in colour: she stares at a strange spiky fruit and an odd dish she has never seen, with big question marks. Right, in grey: she smiles at a bowl of rice she knows from home
  'rkult.främmande': all(rect(0, 0, 120, 112, C.white, 0, null), rect(2, 6, 70, 100, '#efe4f4', 4, HL, 2.6),
    bust(22, 52, 0.95, { top: HL, face: 'worry' }), num(12, 26, '?', 16, C.navy), num(34, 22, '?', 12, C.navy),
    rect(8, 82, 60, 5, C.tan, 1, C.ink, 1.2), at(50, 70, 1, path('M0 -14 L4 -8 L10 -10 L8 -3 L14 0 L8 3 L10 10 L4 8 L0 14 L-4 8 L-10 10 L-8 3 L-14 0 L-8 -3 L-10 -10 L-4 -8 Z', '#b04aa0', C.ink, 1.3), circle(0, 0, 5, '#7bc043', C.ink, 1)),
    path('M14 82 C14 74 28 74 28 82 Z', '#3e8a7a', C.ink, 1.1), circle(18, 77, 1.6, C.yellow, null), circle(24, 78, 1.6, C.red, null), num(60, 46, '?', 12, C.navy),
    faded(rect(76, 6, 42, 100, '#f0f0f0', 4, C.ink, 1.6), bust(97, 52, 0.7, { face: 'smile' }), rect(80, 82, 34, 4, C.tan, 1, C.ink, 1), path('M88 80 C88 90 106 90 106 80 Z', C.white, C.ink, 1.2), path('M90 80 C92 74 102 74 104 80 Z', C.white, C.ink, 1)), check(110, 22, 0.7, C.grey)),
  // förvånad: a big face with raised eyebrows, round eyes and an open mouth, an exclamation mark beside it
  'rkult.förvånad': all(rect(0, 0, 120, 112, '#fdf3e7', 0, null), circle(56, 62, 38, C.skin, C.ink, 2.2), path('M20 52 C18 18 94 18 92 52 C82 32 30 32 20 52 Z', C.hair, C.ink, 2),
    circle(42, 58, 6, C.white, C.ink, 1.6), circle(70, 58, 6, C.white, C.ink, 1.6), circle(42, 58, 2.6, C.ink, null), circle(70, 58, 2.6, C.ink, null),
    line('M32 44 Q42 36 50 42 M62 42 Q70 36 80 44', C.ink, 2.2), ellipse(56, 82, 7, 9, '#7a2e2e', C.ink, 1.8), num(104, 50, '!', 30, HL)),
  // vana (något man brukar göra): five days in a row, every afternoon the same cup of coffee at three o'clock – and a circle arrow that repeats
  'rkult.vana': all(rect(0, 0, 120, 112, WALL, 0, null), ...[0, 1, 2, 3, 4].map((i) => all(rect(6 + i * 22, 46, 20, 40, C.white, 2, C.ink, 1.3), rect(6 + i * 22, 46, 20, 7, HL, 2, C.ink, 1.1), cup(16 + i * 22, 74, 0.7), clock(16 + i * 22, 62, 4.5, 90, 0))),
    path('M30 30 C40 10 80 10 90 30', 'none', HL, 2.4), path('M86 22 L91 31 L82 31 Z', HL, null), path('M90 96 C80 108 40 108 30 96', 'none', HL, 2.4), path('M34 104 L29 95 L38 95 Z', HL, null)),
  // självklar: 1 + 1 = 2 on the board with a big tick; the person beside it opens her hands as if to say "of course"
  'rkult.självklar': all(rect(0, 0, 120, 112, WALL, 0, null), rect(6, 10, 76, 50, '#2f5a46', 3, C.ink, 1.8), num(44, 44, '1+1=2', 20, C.white), check(70, 58, 1.2),
    person(96, 108, 0.76, { top: HL, long: true, face: 'smile' }, [[-20, -36], [18, -36]]), path('M70 74 C72 70 76 70 78 74 M114 74 C116 70 120 70 122 74', 'none', C.ink, 0), ground),
  // direkt (manual track): top, in colour – one person says it straight out: a short, thick straight arrow from her mouth to the other's face. Below, in grey – a pair where the arrow winds round and round before it arrives
  'rkult.direkt.2': all(rect(0, 0, 120, 112, '#fdf3e7', 0, null), rect(2, 2, 116, 54, '#fff7ee', 4, HL, 2.4),
    bust(22, 24, 0.85, { top: HL, face: 'open' }), bust(98, 24, 0.85, { top: C.purple, long: true, face: 'o' }), line('M36 28 L78 28', HL, 5), path('M76 20 L88 28 L76 36 Z', HL, C.ink, 1.2), num(60, 18, '!', 12, C.red),
    faded(rect(2, 60, 116, 50, '#f0f0f0', 4, C.ink, 1.4), bust(22, 80, 0.75, { face: 'smile' }), bust(98, 80, 0.75, { long: true, face: 'flat' }),
      path('M34 84 C40 64 52 64 50 80 C48 98 64 102 66 84 C68 66 80 70 78 84 C76 96 84 96 86 86', 'none', C.ink, 2), path('M83 82 L88 88 L82 90 Z', C.ink, null))),
};

// ── 4866 Att beskriva en reseupplevelse ──
const M6: Record<string, Svg> = {
  // reseberättelse (manual track): a woman stands in front of three friends on a sofa and tells about her trip with wide arms and an open mouth; her bubble shows a plane, a mountain and a temple; the friends listen with round eyes – no book anywhere
  'rkult.reseberättelse': all(rect(0, 0, 120, 112, WALL, 0, null), rect(0, 100, 120, 12, FLOOR, 0, null), person(20, 108, 0.7, { top: HL, long: true, face: 'open' }, [[-14, -54], [18, -52]]), line('M30 60 L36 58 M30 64 L37 65', C.ink, 1.3),
    rect(50, 82, 66, 16, C.green, 5, C.ink, 1.6), rect(50, 74, 66, 10, C.green, 4, C.ink, 1.4),
    sitter(60, 86, 0.55, { top: C.yellow, face: 'o' }), sitter(80, 86, 0.55, { top: C.sky, long: true, face: 'o' }), sitter(100, 86, 0.55, { top: C.purple, face: 'smile' }),
    say(66, 26, 100, 44, 30, 52, plane(30, 16, 0.75, -15), mountain(62, 42, 1), temple(96, 44, 0.85))),
  // resedagbok (redrawn): an open notebook – two glued photos (a beach and a smiling face), a ticket stub with a barcode, many hand-written lines and a pen; nothing in the air above it
  'rkult.resedagbok': all(rect(0, 0, 120, 112, '#e7dcc8', 0, null), path('M6 20 L58 14 L58 104 L6 108 Z', '#fffaf0', C.ink, 1.6), path('M58 14 L114 20 L114 108 L58 104 Z', '#fffaf0', C.ink, 1.6), line('M58 14 L58 104', C.ink, 1.8),
    turn(28, 38, -6, rect(-16, -14, 32, 30, C.white, 1, C.ink, 1.2), rect(-13, -11, 26, 20, '#9fc7e6', 0, null), rect(-13, 1, 26, 8, '#f3e2b5', 0, null), circle(7, -6, 3, C.yellow, null), rect(-4, -18, 8, 6, 'rgba(240,220,160,0.8)', 0, null)),
    ...[64, 72, 80, 88, 96].map((y) => line(`M12 ${y} L52 ${y - 1}`, C.grey, 1.4)),
    turn(90, 38, 5, rect(-14, -14, 28, 28, C.white, 1, C.ink, 1.2), rect(-11, -11, 22, 18, '#f6d9c4', 0, null), circle(0, -3, 5, C.skin, C.ink, 0.9), path('M-3 -1 Q0 1.5 3 -1', 'none', C.ink, 0.8), rect(-4, -18, 8, 6, 'rgba(240,220,160,0.8)', 0, null)),
    turn(82, 68, -4, rect(-18, -7, 36, 14, HL, 2, C.ink, 1.3), line('M8 -7 L8 7', C.white, 1, '2 2'), ...[-14, -12, -9, -7, -4, -2, 1, 3].map((x) => line(`M${x} -4 L${x} 4`, C.ink, 1))),
    ...[84, 92, 100].map((y) => line(`M64 ${y} L108 ${y + 1}`, C.grey, 1.4)), turn(104, 96, -35, rect(-3, -22, 6, 30, C.navy, 1, C.ink, 1.2), path('M-3 8 L0 14 L3 8 Z', C.tan, C.ink, 1))),
  // fantastisk (manual track): the same dish judged twice. Left, grey: a flat face, a hand that wobbles, only two of five stars filled. Right, in colour: star eyes, a big thumbs up and five large gold stars
  'rkult.fantastisk': all(rect(0, 0, 120, 112, C.white, 0, null),
    faded(rect(2, 6, 44, 100, '#f0f0f0', 4, C.ink, 1.6), bust(24, 40, 0.75, { face: 'flat' }), ellipse(24, 88, 14, 4, C.white, C.ink, 1.2), path('M14 87 C16 81 32 81 34 87 Z', '#e0853a', C.ink, 0.8),
      ...[0, 1, 2, 3, 4].map((i) => star(8 + i * 8, 100, 3.4, i < 2 ? C.grey : C.white))),
    rect(50, 6, 68, 100, '#fff3e0', 4, HL, 2.6), g('translate(76 36) scale(1.05)', path('M-15 30 C-15 16 -9 12 0 12 C9 12 15 16 15 30 Z', C.purple, C.ink, 1.6), g('scale(1.2)', headOf({ face: 'grin' }),
      g('translate(-3 -0.5)', path('M0 -3.4 L1 -1 L3.4 0 L1 1 L0 3.4 L-1 1 L-3.4 0 L-1 -1 Z', HL, '#9c2f12', 0.5)), g('translate(3 -0.5)', path('M0 -3.4 L1 -1 L3.4 0 L1 1 L0 3.4 L-1 1 L-3.4 0 L-1 -1 Z', HL, '#9c2f12', 0.5)))),
    at(104, 46, 0.42, path('M-14 6 L-4 6 L-4 34 L-14 34 Z', C.skin, C.ink, 2.4), path('M-4 8 C2 0 3 -10 6 -16 C10 -21 17 -17 14 -9 L12 2 L26 2 C32 2 33 9 29 12 C33 15 30 20 26 20 C30 23 27 28 23 28 C26 31 23 35 19 35 L-4 34 Z', C.skin, C.ink, 2.4)), ellipse(78, 82, 16, 4.4, C.white, C.ink, 1.3), path('M66 81 C68 74 88 74 90 81 Z', '#e0853a', C.ink, 0.9),
    ...[0, 1, 2, 3, 4].map((i) => star(58 + i * 13, 98, 6, C.gold))),
  // minne (något man minns): an old man with a photo in his hands; in his cloud the same summer beach long ago
  'rkult.minne.3': all(rect(0, 0, 120, 112, WALL, 0, null), sitter(30, 92, 0.9, { top: C.purple, old: true, face: 'smile' }, [[16, -16], [20, -18]]), rect(40, 66, 16, 12, C.white, 1, C.ink, 1.2), rect(42, 68, 12, 8, '#9fc7e6', 0, null),
    think(80, 32, 34, 24, 44, 52, rect(50, 16, 60, 32, '#f3e2b5', 0, null), rect(50, 36, 60, 12, WATER, 0, null), sunAt(98, 22, 4), person(68, 40, 0.3, { top: HL }), person(80, 40, 0.22, { top: C.yellow })), line('M4 112 L116 112', C.grey2, 2)),
};

// ── 4867 Hantera problem utomlands ──
const M7: Record<string, Svg> = {
  // nödsituation: a car has crashed into a post with smoke; a person lies on the ground; someone phones with a flashing siren light
  'rkult.nödsituation': all(rect(0, 0, 120, 112, '#ece6db', 0, null), rect(0, 96, 120, 16, '#b8b2a6', 0, null), rect(70, 30, 6, 66, C.grey, 0, C.ink, 1.3),
    turn(56, 90, -8, path('M-26 0 L-26 -12 L-14 -14 L-6 -24 L14 -24 L22 -12 L26 -10 L26 0 Z', C.sky, C.ink, 1.6), circle(-16, 2, 5, C.dark, C.ink, 1.2), circle(16, 2, 5, C.dark, C.ink, 1.2)),
    ...[0, 1, 2].map((i) => circle(74 + i * 6, 22 - i * 8, 6 + i, C.grey2, null)), g('translate(98 104) rotate(-90)', person(0, 0, 0.4, { top: C.green })),
    person(22, 110, 0.6, { top: HL, face: 'worry' }, [[8, -58], [12, -26]]), phone(27, 75, 0.4), waPulse('rk-nöd', path('M98 20 L106 6 L114 20 Z', C.red, C.ink, 1.4), circle(106, 8, 2, C.yellow, null))),
  // behålla lugnet: chaos around (bolts, question marks shaking), but the woman in the middle sits still with closed eyes and breathes slowly
  'rkult.behålla-lugnet': all(rect(0, 0, 120, 112, '#e8eef2', 0, null), waShake('rk-kaos', bolt(18, 24, 1.2), bolt(102, 30, 1), num(20, 74, '?', 18, C.red), num(100, 84, '!', 18, C.red), num(96, 18, '?', 12, C.red)),
    moving('rk-andas', '0%,100%{transform:scale(1)}50%{transform:scale(1.03)}', { dur: 4, spin: true }, sitter(56, 92, 0.9, { top: HL, face: 'calm' }, [[-12, -4], [12, -6]])), rect(40, 92, 24, 20, C.tan, 3, C.ink, 1.4)),
  // ficktjuv: in the crowd a hand reaches into the front pocket of a backpack and pulls out the orange wallet
  'rkult.ficktjuv': all(rect(0, 0, 120, 112, '#ece6db', 0, null), faded(person(10, 112, 0.7), person(108, 112, 0.7, { long: true })), rect(36, 30, 40, 52, C.navy, 8, C.ink, 2), rect(42, 54, 28, 24, '#3d5a8a', 5, C.ink, 1.6), line('M42 56 L64 56', C.ink, 1.2, '2 2'),
    rect(56, 46, 16, 11, HL, 2, C.ink, 1.4), path('M68 50 L96 60', 'none', C.ink, 7), path('M68 50 L96 60', 'none', C.dark, 5), ellipse(66, 50, 5, 4, C.skin, C.ink, 1.3), line('M62 48 L60 44 M65 47 L64 43', C.ink, 1.2),
    bust(102, 40, 0.7, { top: C.dark, face: 'flat' })),
  // provisoriskt pass: a big A4 sheet with a photo, a round stamp and lines, next to a small grey passport that is crossed out; a plane points home
  'rkult.provisoriskt-pass': all(rect(0, 0, 120, 112, '#e7dcc8', 0, null), rect(40, 6, 64, 92, C.white, 2, C.ink, 1.8), rect(48, 16, 18, 22, '#dbe7f2', 1, C.ink, 1.2), circle(57, 24, 4, C.skin, C.ink, 0.8), path('M50 38 C52 30 62 30 64 38', C.green, C.ink, 0.8),
    ...[18, 26, 34].map((y) => line(`M72 ${y} L96 ${y}`, C.grey, 1.6)), ...[50, 58, 66, 74].map((y) => line(`M48 ${y} L96 ${y}`, C.grey, 1.4)), circle(86, 86, 8, 'none', HL, 2), circle(86, 86, 4, 'none', HL, 1.4),
    faded(passport(18, 74, 1.1)), cross(18, 74, 1.3), plane(22, 24, 0.8, -20)),
  // strandsatt: the departure board is full of red crosses; a traveller sleeps on her suitcase on the airport floor; the plane stays outside
  'rkult.strandsatt': all(rect(0, 0, 120, 112, '#e8eef2', 0, null), rect(0, 96, 120, 16, '#c9ced4', 0, null), rect(6, 8, 60, 44, C.dark, 3, C.ink, 1.6), ...[16, 26, 36, 46].map((y) => all(line(`M12 ${y} L44 ${y}`, '#8b9199', 2.4), cross(54, y, 0.5))),
    rect(72, 8, 42, 34, '#bfe3f5', 2, C.ink, 1.4), plane(93, 30, 0.8), suitcase(60, 98, 1.2, HL), g('translate(56 70) rotate(-70)', headOf({ face: 'calm', long: true })), path('M48 74 C56 70 70 72 72 78 L70 86 L48 86 Z', C.purple, C.ink, 1.4),
    line('M40 88 L22 96 M44 90 L28 98', C.ink, 4), num(30, 64, 'z', 10, C.navy), num(22, 56, 'z', 8, C.navy)),
};

export const TRAVELCULT_MOTIFS: Record<string, Svg> = { ...M1, ...M2, ...M3, ...M4, ...M5, ...M6, ...M7 };
