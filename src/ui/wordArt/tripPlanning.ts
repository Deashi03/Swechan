/**
 * Kultur & fritid → Naturupplevelser & reseliv → Reseplanering, 4841–4847 (0.66): travel budget, booking transport,
 * comparing accommodation, packing list, travel insurance, local transport at the destination and planning a route.
 * No letters that give away the word (digits and simple signs are fine), no brands, no protected emblems (care = green cross).
 * Movement: `moving()`/`waIn()` move things with transform/opacity only; the base state is the poster frame.
 * The named part is orange (HL); grey is the reference.
 * Easily confused pairs get different kinds of picture: few people and a falling price (lågsäsong) against a crowded beach
 * and a rising price (högsäsong); a sheet of the whole trip (resebudget) against a strip of seven equal days (dagsbudget);
 * a price tag with a small "+" tag (extrakostnad) against a jar set aside behind a line (buffert); a private bathroom
 * inside the room outline (eget badrum) against three doors sharing one bathroom (delat badrum); a dotted route with
 * numbered stops (resrutt) against a loop back to the house (rundresa) and a plane that lands half-way (mellanlandning).
 */
import { C, all, circle, ellipse, g, line, moving, path, rect, waIn, type Svg } from './kit';
import { HL } from './people';
import { figure } from './figures';

type Pt = [number, number];
const at = (x: number, y: number, s: number, ...k: Svg[]) => g(`translate(${x} ${y}) scale(${s})`, ...k);
const turn = (x: number, y: number, deg: number, ...k: Svg[]) => g(`translate(${x} ${y}) rotate(${deg})`, ...k);
const faded = (...k: Svg[]): Svg => `<g opacity="0.45" style="filter:grayscale(1)">${k.join('')}</g>`;
const num = (x: number, y: number, s: string, size: number, fill: string = C.ink) => `<text x="${x}" y="${y}" font-family="system-ui,sans-serif" font-weight="900" font-size="${size}" text-anchor="middle" fill="${fill}">${s}</text>`;
const check = (x: number, y: number, s = 1, col: string = C.green) => at(x, y, s, circle(0, 0, 9, col, C.ink, 1.4), line('M-4.5 0 L-1 4 L5 -4', C.white, 2.6));
const cross = (x: number, y: number, s = 1, col: string = C.red) => at(x, y, s, line('M-6 -6 L6 6 M6 -6 L-6 6', col, 3.4));
const ground = line('M4 112 L116 112', C.grey2, 2);
const appear = (name: string, delay: number, ...k: Svg[]) => moving(name, `0%,${delay}%{opacity:0}${delay + 12}%,100%{opacity:1}`, { dur: 3.2 }, ...k);
const slide = (name: string, dx: number, dy: number, dur: number, ...k: Svg[]) => moving(name, `0%,12%{transform:translate(${dx}px,${dy}px)}60%,100%{transform:translate(0,0)}`, { dur }, ...k);

// ── People ──
type Face = 'smile' | 'flat' | 'sad' | 'open' | 'sleep';
type Look = { top?: string; hair?: string; hs?: 'short' | 'long' | 'bun'; face?: Face; grey?: boolean; look?: number };
/** Head and shoulders; (x, y) = centre of the head, the bust ends at y + 30·s. */
function bust(x: number, y: number, s: number, o: Look = {}): Svg {
  const skin = o.grey ? C.grey2 : C.skin, top = o.grey ? C.grey : (o.top ?? C.sky), hair = o.grey ? '#8b9199' : (o.hair ?? C.hair), lk = o.look ?? 0, f = o.face ?? 'smile';
  const mouth = f === 'smile' ? line('M-3.5 4 Q0 7 3.5 4', C.ink, 1.4) : f === 'flat' ? line('M-3 5 L3 5', C.ink, 1.4) : f === 'sad' ? line('M-3.5 6 Q0 3 3.5 6', C.ink, 1.4) : f === 'open' ? ellipse(0, 5, 2.8, 3.2, C.ink, null) : line('M-2 5 L2 5', C.ink, 1.2);
  const eyes = f === 'sleep' ? line(`M${-5.6 + lk} -0.5 Q${-3.6 + lk} 1.5 ${-1.6 + lk} -0.5 M${1.6 + lk} -0.5 Q${3.6 + lk} 1.5 ${5.6 + lk} -0.5`, C.ink, 1.3) : all(circle(-3.6 + lk, -0.5, 1.3, C.ink, null), circle(3.6 + lk, -0.5, 1.3, C.ink, null));
  return at(x, y, s,
    o.hs === 'long' ? path('M-10 -4 C-13 14 -8 16 0 15 C8 16 13 14 10 -4 Z', hair, C.ink, 1.2) : '',
    path('M-15 30 C-15 16 -9 12 0 12 C9 12 15 16 15 30 Z', top, C.ink, 1.8),
    rect(-3, 7, 6, 7, skin, 2, null), circle(0, 0, 10, skin, C.ink, 1.6),
    o.hs === 'bun' ? circle(0, -11.5, 4, hair, C.ink, 1.2) : '',
    path('M-10 -1 C-11 -14 11 -14 10 -1 C6 -7 -6 -7 -10 -1 Z', hair, C.ink, 1.2), eyes, mouth);
}
const arm = (a: Pt, b: Pt, col: string = C.sky, mid?: Pt): Svg => {
  const d = `M${a[0]} ${a[1]} ${mid ? `L${mid[0]} ${mid[1]} ` : ''}L${b[0]} ${b[1]}`;
  return all(line(d, C.ink, 7.6), line(d, col, 5.2), circle(b[0], b[1], 3.8, C.skin, C.ink, 1.3));
};
/** Small round head seen from the front, for crowds. */
const head = (x: number, y: number, col: string, hair: string = C.hair, s = 1): Svg => at(x, y, s, path('M-8 12 C-8 5 -4 3 0 3 C4 3 8 5 8 12 Z', col, C.ink, 1.3), circle(0, -2, 5.4, C.skin, C.ink, 1.2), path('M-5.4 -3 C-5.6 -9 5.6 -9 5.4 -3 C3 -6 -3 -6 -5.4 -3 Z', hair, C.ink, 1));

// ── Things ──
const coin = (x: number, y: number, r = 6): Svg => all(circle(x, y, r, C.gold, C.ink, 1.4), circle(x, y, r * 0.6, 'none', '#b88a1e', 1));
const stack = (x: number, y: number, n: number, r = 6): Svg => all(...Array.from({ length: n }, (_, i) => all(ellipse(x, y - i * 3.4, r, r * 0.45, C.gold, C.ink, 1.2))));
const bill = (x: number, y: number, deg = 0): Svg => turn(x, y, deg, rect(-12, -7, 24, 14, '#9fd3a8', 2, C.ink, 1.4), circle(0, 0, 3.6, 'none', C.green, 1.2));
const tag = (x: number, y: number, s: number, col: string, inner: Svg = ''): Svg => at(x, y, s, path('M-14 -10 L10 -10 L18 0 L10 10 L-14 10 Z', col, C.ink, 1.8), circle(10, 0, 2.6, C.white, C.ink, 1.2), inner);
const suitcase = (x: number, y: number, s: number, col: string = C.red): Svg => at(x, y, s, rect(-16, -14, 32, 28, col, 4, C.ink, 1.8), path('M-6 -14 L-6 -19 L6 -19 L6 -14', 'none', C.ink, 2), line('M-8 -14 L-8 14 M8 -14 L8 14', C.ink, 1), circle(-10, 16, 2.4, C.dark, null), circle(10, 16, 2.4, C.dark, null));
const plane = (x: number, y: number, s = 1, rot = 0, col: string = C.white): Svg => g(`translate(${x} ${y}) rotate(${rot}) scale(${s})`, path('M-16 0 C-16 -3 10 -4 16 0 C10 4 -16 3 -16 0 Z', col, C.ink, 1.4), path('M-2 -1 L-9 -12 L-4 -12 L6 -1 Z M-2 1 L-9 12 L-4 12 L6 1 Z', col, C.ink, 1.2), path('M-15 -1 L-18 -7 L-14 -7 L-11 -1 Z', col, C.ink, 1.1));
const train = (x: number, y: number, s = 1, col: string = C.sky): Svg => at(x, y, s, rect(-18, -12, 36, 22, col, 6, C.ink, 1.8), rect(-14, -8, 12, 8, C.white, 2, C.ink, 1), rect(2, -8, 12, 8, C.white, 2, C.ink, 1), circle(-10, 12, 3, C.dark, null), circle(10, 12, 3, C.dark, null));
const bus = (x: number, y: number, s = 1, col: string = C.yellow, n = ''): Svg => at(x, y, s, rect(-20, -14, 40, 26, col, 4, C.ink, 1.8), rect(-16, -10, 9, 9, C.white, 1, C.ink, 1), rect(-4, -10, 9, 9, C.white, 1, C.ink, 1), rect(8, -10, 9, 9, C.white, 1, C.ink, 1), circle(-11, 13, 3.6, C.dark, null), circle(11, 13, 3.6, C.dark, null), n ? all(rect(-6, -22, 12, 8, C.dark, 1, C.ink, 1), num(0, -15.6, n, 7, C.yellow)) : '');
const tram = (x: number, y: number, s = 1, col: string = C.red, n = ''): Svg => at(x, y, s, line('M0 -22 L-6 -30 M0 -22 L6 -30', C.ink, 1.4), rect(-22, -22, 44, 32, col, 5, C.ink, 1.8), rect(-18, -17, 10, 11, C.white, 1, C.ink, 1), rect(-5, -17, 10, 11, C.white, 1, C.ink, 1), rect(8, -17, 10, 11, C.white, 1, C.ink, 1), circle(-12, 12, 3, C.dark, null), circle(12, 12, 3, C.dark, null), n ? all(rect(-5, -4, 10, 8, C.dark, 1, null), num(0, 2.6, n, 7, C.yellow)) : '');
const ticket = (x: number, y: number, s: number, col: string = C.beige, inner: Svg = ''): Svg => at(x, y, s, path('M-22 -12 L22 -12 L22 -4 C18 -4 18 4 22 4 L22 12 L-22 12 L-22 4 C-18 4 -18 -4 -22 -4 Z', col, C.ink, 1.8), line('M8 -12 L8 12', C.ink, 1, '2 2'), inner);
const phone = (x: number, y: number, s = 1, screen: Svg = ''): Svg => at(x, y, s, rect(-12, -22, 24, 44, C.dark, 4, C.ink, 1.8), rect(-10, -18, 20, 34, '#dff0fa', 1, null), screen, circle(0, 19, 1.6, C.grey, null));
const laptop = (x: number, y: number, s: number, screen: Svg = ''): Svg => at(x, y, s, rect(-30, -38, 60, 38, C.dark, 3, C.ink, 1.8), rect(-27, -35, 54, 32, '#dff0fa', 1, null), screen, path('M-36 0 L36 0 L32 6 L-32 6 Z', C.grey, C.ink, 1.6));
const card = (x: number, y: number, s: number, col: string, inner: Svg = ''): Svg => at(x, y, s, rect(-20, -13, 40, 26, col, 4, C.ink, 1.8), inner);
const chip = (x: number, y: number) => all(rect(x - 4, y - 3, 8, 6, C.gold, 1, C.ink, 0.9), line(`M${x - 4} ${y} L${x + 4} ${y} M${x} ${y - 3} L${x} ${y + 3}`, C.ink, 0.6));
const wave = (x: number, y: number, col: string = C.ink) => line(`M${x} ${y - 4} Q${x + 3} ${y} ${x} ${y + 4} M${x + 4} ${y - 7} Q${x + 9} ${y} ${x + 4} ${y + 7}`, col, 1.4);
const greenCross = (x: number, y: number, s = 1) => at(x, y, s, path('M-3 -8 L3 -8 L3 -3 L8 -3 L8 3 L3 3 L3 8 L-3 8 L-3 3 L-8 3 L-8 -3 L-3 -3 Z', C.green, C.ink, 1));
const shield = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, path('M0 -16 L14 -11 C14 4 8 12 0 17 C-8 12 -14 4 -14 -11 Z', col, C.ink, 1.8));
const house = (x: number, y: number, s = 1, col: string = C.beige, roof: string = C.red) => at(x, y, s, rect(-14, -6, 28, 22, col, 1, C.ink, 1.6), path('M-18 -5 L0 -20 L18 -5 Z', roof, C.ink, 1.6), rect(-4, 4, 8, 12, C.brown, 1, C.ink, 1.2));
const bed = (x: number, y: number, s = 1, col: string = C.sky) => at(x, y, s, rect(-18, -6, 36, 10, col, 2, C.ink, 1.6), rect(-18, -14, 6, 18, C.brown, 1, C.ink, 1.4), rect(-12, -10, 9, 5, C.white, 2, C.ink, 1), line('M-16 4 L-16 9 M16 4 L16 9', C.brown, 2.4));
const toilet = (x: number, y: number, s = 1) => at(x, y, s, rect(-6, -18, 12, 9, C.white, 2, C.ink, 1.4), path('M-9 -9 L9 -9 C9 0 4 4 2 4 L2 10 L-2 10 L-2 4 C-4 4 -9 0 -9 -9 Z', C.white, C.ink, 1.4));
const shower = (x: number, y: number, s = 1) => at(x, y, s, line('M0 18 L0 -14 L8 -14', C.grey, 2), path('M5 -14 L11 -14 L13 -10 L3 -10 Z', C.grey, C.ink, 1.2), line('M4 -7 l-1 4 M8 -7 l0 4 M12 -7 l1 4', C.sky, 1.4));
const door = (x: number, y: number, h: number, col: string = C.brown, n = ''): Svg => all(rect(x - 8, y - h, 16, h, col, 1, C.ink, 1.6), circle(x + 4, y - h / 2, 1.4, C.gold, null), n ? num(x, y - h + 9, n, 7, C.white) : '');
const pin = (x: number, y: number, col: string = HL, n = ''): Svg => all(path(`M${x} ${y} C${x - 3} ${y - 6} ${x - 7} ${y - 9} ${x - 7} ${y - 13} C${x - 7} ${y - 18} ${x + 7} ${y - 18} ${x + 7} ${y - 13} C${x + 7} ${y - 9} ${x + 3} ${y - 6} ${x} ${y} Z`, col, C.ink, 1.4), n ? num(x, y - 10.4, n, 7.5, C.white) : circle(x, y - 13, 2.4, C.white, null));
const mapBg = all(rect(6, 8, 108, 100, '#e8f1df', 6, C.ink, 1.8), path('M6 70 C30 60 40 84 64 76 C84 70 96 86 114 80 L114 108 L6 108 Z', '#cfe6f2', null), line('M20 8 L28 108 M6 40 L114 34', '#d6dccb', 1.4));
const clock = (x: number, y: number, r: number, hDeg: number, mDeg = 0, face: string = C.white): Svg => all(circle(x, y, r, face, C.ink, 1.6),
  line(`M${x} ${y} L${(x + Math.sin((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} ${(y - Math.cos((hDeg * Math.PI) / 180) * r * 0.5).toFixed(1)} M${x} ${y} L${(x + Math.sin((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)} ${(y - Math.cos((mDeg * Math.PI) / 180) * r * 0.8).toFixed(1)}`, C.ink, 1.8), circle(x, y, 1.4, C.ink, null));
const sunDisk = (x: number, y: number, r = 6) => all(...Array.from({ length: 8 }, (_, i) => { const a = (i / 8) * Math.PI * 2; return line(`M${(x + Math.cos(a) * (r + 2)).toFixed(1)} ${(y + Math.sin(a) * (r + 2)).toFixed(1)} L${(x + Math.cos(a) * (r + 5)).toFixed(1)} ${(y + Math.sin(a) * (r + 5)).toFixed(1)}`, C.gold, 1.8); }), circle(x, y, r, C.yellow, C.ink, 1.4));
const cloud = (x: number, y: number, s = 1, fill: string = C.grey2): Svg => at(x, y, s, path('M-14 6 C-20 6 -20 -4 -13 -4 C-12 -12 -2 -14 2 -8 C6 -14 16 -10 14 -3 C20 -2 20 6 14 6 Z', fill, C.ink, 1.4));
const umbrella = (x: number, y: number, s = 1, col: string = HL) => at(x, y, s, path('M-16 0 C-16 -12 16 -12 16 0 C12 -3 8 -3 5 0 C2 -3 -2 -3 -5 0 C-8 -3 -12 -3 -16 0 Z', col, C.ink, 1.6), line('M0 0 L0 16 C0 20 -5 20 -5 16', C.ink, 1.8));
const arrowUp = (x: number, y: number, col: string) => all(line(`M${x} ${y + 9} L${x} ${y - 7}`, col, 3.4), path(`M${x - 6} ${y - 4} L${x} ${y - 11} L${x + 6} ${y - 4} Z`, col, null));
const arrowDown = (x: number, y: number, col: string) => all(line(`M${x} ${y - 9} L${x} ${y + 7}`, col, 3.4), path(`M${x - 6} ${y + 4} L${x} ${y + 11} L${x + 6} ${y + 4} Z`, col, null));
const deckchair = (x: number, y: number, col: string) => all(path(`M${x - 8} ${y} L${x - 2} ${y - 14} L${x + 8} ${y - 14} L${x + 2} ${y} Z`, col, C.ink, 1.2), line(`M${x - 8} ${y} L${x - 10} ${y + 6} M${x + 2} ${y} L${x + 4} ${y + 6}`, C.brown, 1.6));
const beach = all(rect(4, 6, 112, 64, '#d8eef8', 4, null), rect(4, 58, 112, 16, '#8cc7e8', 0, null), path('M4 72 C40 66 80 70 116 66 L116 112 L4 112 Z', '#f1dfb0', null), ground);
const listSheet = (x: number, y: number, w: number, h: number, rows: Svg[]): Svg => all(rect(x, y, w, h, C.white, 3, C.ink, 1.8), ...rows);

// ── 4841 Resebudget ──
const M1: Record<string, Svg> = {
  // resebudget: the whole trip on one sheet – train, bed and plate, each with its coins, and a total under the line; the suitcase beside it
  'rplan.resebudget': all(ground, suitcase(24, 92, 0.9, C.sky),
    listSheet(46, 10, 64, 96, [
      train(58, 25, 0.38), stack(96, 30, 3, 5),
      bed(58, 46, 0.42, C.sky), stack(96, 50, 4, 5),
      at(58, 64, 1, ellipse(0, 0, 8, 3.4, C.white, C.ink, 1.2), path('M-4 -1 C-2 -5 2 -5 4 -1', C.green, C.ink, 1)), stack(96, 68, 2, 5),
      line('M52 78 L104 78', C.ink, 2), rect(80, 82, 26, 18, HL, 3, C.ink, 1.6), stack(93, 96, 4, 6)])),
  // dagsbudget: a strip of seven days, each with the same little pile of coins; today is orange
  'rplan.dagsbudget': all(ground, rect(6, 24, 108, 72, C.white, 4, C.ink, 1.8), rect(6, 24, 108, 12, C.red, 4, C.ink, 1.8),
    ...Array.from({ length: 7 }, (_, i) => all(rect(10 + i * 15, 40, 13, 52, i === 2 ? '#fde3d6' : '#eef0f2', 2, i === 2 ? HL : null, 1.6), stack(16.5 + i * 15, 84, 3, 4.6))),
    line('M10 104 L112 104', C.grey2, 1.4)),
  // räkna med: she knows rain is coming – the cloud in her thought, and in goes the umbrella before she leaves
  'rplan.räkna-med': all(ground, at(78, 22, 1, ellipse(0, 0, 22, 14, C.white, C.ink, 1.6), cloud(0, -2, 0.8), line('M-6 8 l-2 4 M0 8 l-2 4 M6 8 l-2 4', C.sky, 1.6)), circle(58, 42, 2.4, C.white, C.ink, 1.2), circle(52, 48, 1.6, C.white, C.ink, 1.2),
    bust(38, 58, 1.2, { top: C.green, hs: 'long', face: 'smile', look: 2 }),
    suitcase(84, 96, 0.9, C.sky), moving('rp-rakna', '0%,10%{transform:translate(-34px,-26px) rotate(-30deg)}55%,100%{transform:translate(0,0) rotate(0)}', { dur: 3 }, turn(84, 78, 0, umbrella(0, 0, 0.8, HL))),
    arm([50, 78], [70, 82], C.green, [60, 90])),
  // extrakostnad (manual, picture series): 1 the planned money fills the wallet; 2 an unexpected bill turns up and the face is surprised; 3 the wallet is emptier than planned
  'rplan.extrakostnad': all(...[4, 42, 80].map((x) => rect(x, 8, 36, 104, C.white, 5, C.ink, 1.6)), path('M39 60 L43 56 L39 52 Z', C.ink, null), path('M77 60 L81 56 L77 52 Z', C.ink, null),
    bust(22, 30, 0.75, { top: C.green, face: 'smile' }), rect(10, 70, 24, 18, C.brown, 4, C.ink, 1.6), stack(22, 66, 5, 6), coin(14, 98, 4), coin(30, 98, 4),
    bust(60, 30, 0.75, { top: C.green, face: 'open' }), line('M50 18 L47 14 M70 18 L73 14 M60 15 L60 11', C.ink, 1.4), rect(48, 70, 24, 18, C.brown, 4, C.ink, 1.6), stack(60, 66, 3, 6),
    moving('rp-extra', '0%,15%{transform:translate(0,-26px);opacity:0}45%,100%{transform:translate(0,0);opacity:1}', { dur: 3 }, turn(60, 98, -8, rect(-11, -9, 22, 18, C.white, 2, C.ink, 1.4), rect(-11, -9, 22, 5, C.red, 2, C.ink, 1.2), line('M-7 0 L7 0 M-7 4 L3 4', C.grey, 1.2))),
    bust(98, 30, 0.75, { top: C.green, face: 'sad' }), rect(86, 70, 24, 18, C.brown, 4, C.ink, 1.6), ellipse(98, 68, 6, 2.7, C.gold, C.ink, 1.2), turn(98, 98, 6, rect(-11, -9, 22, 18, C.white, 2, C.ink, 1.4), rect(-11, -9, 22, 5, C.red, 2, C.ink, 1.2), line('M-7 0 L7 0 M-7 4 L3 4', C.grey, 1.2))),
  // buffert: money for the trip is spent (coins going out of the wallet), but one jar stands apart behind a dashed line, ready for a storm
  'rplan.buffert': all(ground, rect(10, 70, 34, 24, C.brown, 4, C.ink, 1.8), line('M10 78 L44 78', C.ink, 1), coin(26, 62, 5), coin(36, 54, 5), faded(arrowUp(30, 40, C.grey)),
    line('M58 20 L58 110', C.ink, 1.6, '4 4'),
    path('M76 62 L76 104 C76 110 106 110 106 104 L106 62 Z', '#e8f4fb', C.ink, 1.8), rect(74, 54, 34, 9, HL, 2, C.ink, 1.6), stack(91, 102, 7, 11), cloud(92, 26, 0.9), path('M92 34 L86 44 L91 44 L88 52', 'none', C.gold, 2)),
  // lågsäsong: an almost empty beach – one person, a row of empty chairs, the price arrow points down
  'rplan.lågsäsong': all(beach, cloud(30, 22, 0.9), deckchair(30, 96, C.grey2), deckchair(52, 96, C.grey2), deckchair(74, 96, C.grey2), head(98, 92, C.sky),
    tag(92, 26, 0.9, HL), arrowDown(108, 44, HL)),
  // högsäsong: the same beach full of people under a hot sun, the price arrow points up
  'rplan.högsäsong': all(beach, sunDisk(22, 22, 7),
    ...([[14, 84], [28, 88], [42, 82], [56, 88], [70, 84], [84, 88], [98, 84], [20, 100], [36, 102], [52, 100], [68, 102], [84, 100], [100, 102]] as Pt[]).map(([x, y], i) => head(x, y, [C.red, C.green, C.sky, C.yellow, C.purple][i % 5]!, C.hair, 0.9)),
    tag(84, 26, 0.9, HL), arrowUp(104, 30, HL)),
};

// ── 4842 Boka transport ──
const M2: Record<string, Svg> = {
  // bokningssajt: a booking page on the laptop – rows with a train, a plane and a bed, the cursor clicks the orange button
  'rplan.bokningssajt': all(ground, laptop(60, 98, 1.5,
    all(rect(-24, -32, 48, 6, C.navy, 1, null), ...[0, 1, 2].map((i) => all(rect(-24, -23 + i * 7, 48, 6, C.white, 1, C.grey2, 0.8))), train(-18, -20, 0.16), plane(-18, -13, 0.22), bed(-18, -6.5, 0.17), line('M-10 -20 L6 -20 M-10 -13 L6 -13 M-10 -6 L6 -6', C.grey, 1), rect(10, -15, 12, 5, HL, 1.5, null))),
    path('M84 68 L84 80 L87 77 L90 83 L92 82 L89 76 L93 76 Z', C.white, C.ink, 1.2)),
  // biljettpris: a train ticket with a big orange price tag tied to it and coins beside
  'rplan.biljettpris': all(ticket(48, 50, 1.6, C.beige, train(-8, 0, 0.42)), line('M76 52 L84 62', C.ink, 1.4), tag(94, 76, 1.2, HL, num(-2, 4, '399', 9, C.white)), coin(28, 96, 7), coin(44, 98, 7), coin(36, 88, 7)),
  // e-biljett: the ticket lives in the phone – a code and a train on the screen; the paper ticket is crossed out
  'rplan.e-biljett': all(phone(76, 62, 1.9, all(train(0, -10, 0.3), rect(-6, -2, 12, 12, C.white, 0, C.ink, 0.8), rect(-4.5, -0.5, 3, 3, C.ink, 0, null), rect(1.5, -0.5, 3, 3, C.ink, 0, null), rect(-4.5, 5.5, 3, 3, C.ink, 0, null), rect(1, 4, 2, 2, C.ink, 0, null), rect(3, 6.5, 1.6, 1.6, C.ink, 0, null))),
    faded(ticket(28, 44, 0.8, C.beige)), cross(28, 44, 1.6)),
  // avbokningsskydd: the trip is cancelled (crossed ticket), but the orange shield sends the money back to the wallet
  'rplan.avbokningsskydd': all(ground, ticket(32, 34, 0.9, C.beige, plane(-6, 0, 0.5)), cross(32, 34, 1.4), shield(66, 62, 1.6),
    check(66, 62, 0.8, C.green),
    line('M40 52 C40 80 60 92 84 92', C.ink, 1.6, '3 3'), rect(84, 82, 26, 20, C.brown, 4, C.ink, 1.8), coin(96, 78, 5), coin(104, 72, 5)),
};

// ── 4843 Jämföra boenden ──
const M3: Record<string, Svg> = {
  // boende: all kinds of places to stay gathered in one frame under a bed sign – hotel, hostel bunks, a red cabin and an apartment block
  'rplan.boende': all(ground, rect(8, 30, 104, 80, '#fff4ea', 8, HL, 2.6), at(60, 24, 1, circle(0, 0, 13, HL, C.ink, 1.8), bed(0, 4, 0.5, C.white)),
    at(34, 66, 1, rect(-14, -24, 28, 34, C.sky, 1, C.ink, 1.4), ...[0, 1, 2].map((r) => all(rect(-10, -20 + r * 10, 7, 6, C.white, 1, null), rect(3, -20 + r * 10, 7, 6, C.white, 1, null)))),
    at(86, 66, 1, rect(-16, -14, 32, 24, C.beige, 1, C.ink, 1.4), path('M-19 -13 L0 -26 L19 -13 Z', C.green, C.ink, 1.4), line('M-8 -6 L-8 4 M-11 -6 L-11 4 M-5 -6 L-5 4 M0 -6 L0 4', C.ink, 1.2), rect(5, -4, 7, 14, C.brown, 1, null)),
    at(34, 100, 1, rect(-14, -12, 28, 20, C.red, 1, C.ink, 1.4), path('M-17 -11 L0 -22 L17 -11 Z', C.brown, C.ink, 1.4), rect(-4, -2, 8, 10, C.white, 1, C.ink, 1), rect(-11, -7, 5, 5, C.white, 1, null)),
    at(86, 100, 1, rect(-16, -14, 32, 22, C.grey2, 1, C.ink, 1.4), ...[0, 1, 2, 3].map((c) => rect(-13 + c * 7.5, -10, 5, 5, C.white, 1, null)), ...[0, 1, 2, 3].map((c) => rect(-13 + c * 7.5, -2, 5, 5, C.white, 1, null)))),
  // sovsal: one big room full of bunk beds, strangers asleep in every bed
  'rplan.sovsal': all(ground, rect(4, 8, 112, 104, '#eef3f7', 4, null),
    ...[22, 60, 98].map((x, i) => all(line(`M${x - 16} 112 L${x - 16} 30 M${x + 16} 112 L${x + 16} 30`, C.brown, 2.4), rect(x - 16, 52, 32, 7, C.sky, 2, C.ink, 1.4), rect(x - 16, 96, 32, 7, C.sky, 2, C.ink, 1.4),
      at(x - 8, 47, 0.55, bust(0, 0, 1, { face: 'sleep', top: [C.red, C.green, C.yellow][i]! })), at(x - 8, 91, 0.55, bust(0, 0, 1, { face: 'sleep', top: [C.purple, C.orange, C.navy][i]!, hs: i === 1 ? 'long' : 'short' })))),
    line('M30 20 l4 -4 m-2 6 l4 -4 M68 18 l4 -4', C.navy, 1.2)),
  // eget badrum: one room outlined in orange – the bed and, through its own inner door, a toilet and shower
  'rplan.eget-badrum': all(ground, rect(8, 22, 104, 90, C.white, 2, HL, 2.8), line('M64 22 L64 112', C.ink, 1.8), bed(34, 96, 1.1, C.sky), path('M64 112 L64 78 L76 82 L76 112 Z', C.brown, C.ink, 1.4), toilet(88, 98, 1), shower(100, 80, 1.1), at(34, 50, 1, circle(0, 0, 5, C.gold, C.ink, 1.4), line('M5 0 L14 0 M11 0 L11 4', C.gold, 2.2))),
  // delat badrum: a corridor with three room doors, and one bathroom at the end that everyone uses
  'rplan.delat-badrum': all(ground, rect(4, 24, 112, 88, '#f3eee4', 2, null), door(16, 112, 46, C.brown, '1'), door(40, 112, 46, C.brown, '2'), door(64, 112, 46, C.brown, '3'),
    rect(84, 50, 30, 62, '#e6f2fa', 2, HL, 2.6), toilet(99, 100, 0.9), shower(98, 80, 0.9),
    line('M16 60 C30 40 70 36 92 46', HL, 1.6, '3 3'), line('M40 60 C50 46 74 42 94 48', HL, 1.6, '3 3'), line('M64 60 C70 52 82 50 96 50', HL, 1.6, '3 3')),
  // självhushåll: in the cabin she cooks her own dinner on the little stove, the grocery bag on the bench
  'rplan.självhushåll': all(rect(4, 8, 112, 104, '#f4e9d8', 4, null), ground, rect(54, 70, 54, 42, C.white, 2, C.ink, 1.8), rect(58, 62, 46, 8, C.grey, 2, C.ink, 1.6), circle(70, 66, 3, C.dark, null), circle(92, 66, 3, C.dark, null),
    path('M60 58 L80 58 L78 50 L62 50 Z', C.dark, C.ink, 1.4), line('M80 54 L94 54', C.dark, 2.4), line('M66 46 Q64 40 66 34 M72 46 Q70 40 72 34', C.grey, 1.4),
    bust(32, 46, 1.2, { top: C.red, hs: 'bun', look: 2.4 }), arm([42, 66], [62, 54], C.red, [52, 70]), rect(14, 88, 22, 24, C.tan, 2, C.ink, 1.6), circle(20, 86, 4, C.green, C.ink, 1), circle(29, 85, 4, C.red, C.ink, 1)),
  // städavgift: broom and bucket after the stay – and the coins you pay for it
  'rplan.städavgift': all(ground, line('M30 22 L44 92', C.brown, 3.4), path('M36 90 L54 90 L58 108 L32 108 Z', HL, C.ink, 1.8), line('M38 94 L36 106 M44 94 L44 106 M50 94 L52 106', C.ink, 1),
    path('M66 78 L94 78 L90 110 L70 110 Z', C.sky, C.ink, 1.8), path('M66 78 C66 64 94 64 94 78', 'none', C.ink, 1.6), ellipse(80, 78, 14, 3, '#cfe6f2', C.ink, 1), stack(102, 104, 4, 6), coin(98, 70, 6)),
  // värd (som hyr ut): the host at the door hands over the key to the guest with a suitcase
  'rplan.värd.3': all(ground, rect(8, 18, 40, 94, '#e8dcc8', 2, C.ink, 1.6), rect(14, 40, 28, 72, C.brown, 2, C.ink, 1.8), circle(36, 78, 1.8, C.gold, null),
    figure({ x: 46, h: 0.8, top: HL, hairStyle: 'short' }), figure({ x: 88, h: 0.78, top: C.green, hairStyle: 'long' }), suitcase(108, 100, 0.55, C.sky),
    arm([55, 52], [64, 66], HL, [60, 62]), arm([79, 52], [72, 66], C.green, [76, 62]), at(68, 66, 1, circle(0, 0, 3.6, C.gold, C.ink, 1.2), line('M3.6 0 L10 0 M8 0 L8 3', C.gold, 2))),
};

// ── 4844 Packningslista ──
const M4: Record<string, Svg> = {
  // packningslista: a clipboard list – shirt, toothbrush, charger – ticked one by one, beside the open suitcase
  'rplan.packningslista': all(ground, rect(10, 12, 56, 92, C.brown, 4, C.ink, 1.8), rect(14, 20, 48, 80, C.white, 2, C.ink, 1.4), rect(28, 8, 20, 9, C.grey, 2, C.ink, 1.4),
    ...[0, 1, 2, 3].map((i) => all(rect(18, 28 + i * 18, 9, 9, C.white, 1, C.ink, 1.2), i < 3 ? line(`M19.5 ${32 + i * 18} L22 ${35 + i * 18} L26 ${29 + i * 18}`, C.green, 2) : '', line(`M44 ${32.5 + i * 18} L58 ${32.5 + i * 18}`, C.grey, 1.4))),
    path('M33 29 L37 27 L41 29 L40 37 L34 37 Z', C.sky, C.ink, 1), line('M32 50 L42 50', C.navy, 2), rect(39, 48, 4, 4, C.white, 1, C.ink, 0.8), rect(33, 64, 7, 6, C.dark, 1, null), line('M40 67 L44 67', C.dark, 1.4),
    path('M74 112 L74 82 L114 82 L114 112 Z', HL, C.ink, 1.8), path('M74 82 L82 56 L114 60 L114 82', '#f7b08a', C.ink, 1.6), path('M80 84 L92 80 L104 84', 'none', C.sky, 3)),
  // toalettartikel: toothbrush, toothpaste, shampoo, soap and comb laid out together
  'rplan.toalettartikel': all(rect(8, 70, 104, 34, '#e6f2fa', 6, C.ink, 1.6), turn(30, 52, -60, rect(-3, -22, 6, 34, HL, 3, C.ink, 1.4), rect(-4, -30, 8, 9, C.white, 2, C.ink, 1.2)),
    path('M46 92 L46 40 C46 36 60 36 60 40 L60 92 Z', C.white, C.ink, 1.6), rect(49, 30, 8, 8, C.navy, 2, C.ink, 1.2), rect(48, 56, 10, 14, C.sky, 2, null),
    path('M70 92 L72 58 C72 52 92 52 92 58 L94 92 Z', C.green, C.ink, 1.6), rect(77, 44, 10, 10, C.white, 2, C.ink, 1.2), ellipse(100, 98, 10, 5, C.pink, C.ink, 1.4), rect(14, 94, 30, 5, C.dark, 2, null), line('M16 94 L16 90 M20 94 L20 90 M24 94 L24 90 M28 94 L28 90 M32 94 L32 90 M36 94 L36 90 M40 94 L40 90', C.dark, 1.2)),
  // resekudde: asleep in the train seat with an orange U-shaped pillow round the neck
  'rplan.resekudde': all(ground, rect(20, 16, 60, 96, C.navy, 10, C.ink, 2), rect(26, 70, 66, 16, C.navy, 6, C.ink, 1.8), rect(86, 30, 26, 30, '#dff0fa', 4, C.ink, 1.6),
    path('M30 84 C30 66 44 62 52 62 C60 62 74 66 74 84 Z', C.green, C.ink, 1.8), rect(48, 50, 8, 10, C.skin, 2, null), circle(52, 40, 12, C.skin, C.ink, 1.6), path('M40 38 C40 24 64 24 64 38 C58 32 46 32 40 38 Z', C.hair, C.ink, 1.2),
    line('M45 41 Q47.5 43 50 41 M54 41 Q56.5 43 59 41', C.ink, 1.3), line('M39 40 C36 62 68 62 65 40', C.ink, 11), line('M39 40 C36 62 68 62 65 40', HL, 8), num(76, 22, 'z', 9, C.navy), num(84, 14, 'z', 7, C.navy)),
};

// ── 4845 Reseförsäkring ──
const M5: Record<string, Svg> = {
  // reseskydd: the home (grey) sends its orange shield along – it covers the traveller and the suitcase by the plane
  'rplan.reseskydd': all(ground, faded(house(20, 92, 1)), line('M30 70 C44 40 60 34 70 38', HL, 1.8, '3 3'),
    path('M50 104 C50 50 112 50 112 104', '#fde3d6', HL, 2.6), figure({ x: 74, h: 0.62, top: C.green }), suitcase(96, 102, 0.5, C.sky), plane(92, 22, 1.1, -12), shield(64, 44, 0.8)),
  // försäkrad (manual, picture series): 1 the same accident for two people – both suitcases break; 2 at the insurance desk the insured one gets money back, the grey one stands empty-handed
  'rplan.försäkrad': all(rect(4, 8, 34, 104, C.white, 5, C.ink, 1.6), rect(42, 8, 74, 104, C.white, 5, C.ink, 1.6), path('M38.5 60 L41.5 56 L38.5 52 Z', C.ink, null),
    faded(bust(21, 26, 0.6, { face: 'sad' })), faded(suitcase(21, 56, 0.6, C.grey)), line('M12 50 L16 56 L21 51 L25 58 L30 53', C.ink, 2),
    bust(21, 72, 0.6, { top: C.green, face: 'sad' }), suitcase(21, 100, 0.6, C.red), line('M12 94 L16 100 L21 95 L25 102 L30 97', C.ink, 2),
    line('M80 38 L112 38', C.brown, 2.4), ...[0, 1, 2, 3, 4].map((i) => rect(82 + i * 6, 22, 5, 16, [C.red, C.sky, C.yellow, C.green, C.purple][i]!, 1, C.ink, 1)), bust(104, 56, 0.6, { top: C.navy, hs: 'bun', look: -2 }), rect(92, 74, 22, 7, C.tan, 2, C.ink, 1.6), rect(94, 81, 18, 28, C.beige, 2, C.ink, 1.4), stack(107, 72, 3, 4), arm([98, 68], [92, 78], C.navy),
    faded(figure({ x: 54, h: 0.55, face: 'neutral' })), figure({ x: 74, h: 0.6, top: C.green }), arm([81, 70], [84, 80], C.green), bill(88, 80, -6)),
  // täcka (betala): the hospital bill gets covered – coins fly from the shield to the bill until it is ticked
  'rplan.täcka.2': all(shield(26, 40, 1.5), rect(62, 22, 48, 66, C.white, 3, C.ink, 1.8), greenCross(76, 36, 0.9), line('M70 54 L102 54 M70 62 L98 62 M70 70 L94 70', C.grey, 1.6),
    waIn('rp-tacka', -40, -10, coin(86, 84, 6), coin(98, 80, 6)), appear('rp-tacka2', 60, check(100, 30, 0.9)), line('M38 56 C50 72 64 86 76 86', C.ink, 1.2, '3 3')),
  // drabbas: on holiday under the sun, and suddenly illness strikes – the bolt hits, the face turns sad, the thermometer shows fever
  'rplan.drabbas': all(ground, sunDisk(98, 20, 6), cloud(52, 18, 1.2, C.dark), waIn('rp-drabb', 0, -30, path('M52 28 L44 46 L52 46 L46 62', 'none', C.yellow, 3.6)),
    figure({ x: 48, h: 0.66, top: C.sky, face: 'neutral' }), at(48, 69, 0.66, line('M-4 -55 Q0 -59 4 -55', C.ink, 1.6)), suitcase(84, 100, 0.6, C.red),
    appear('rp-drabb2', 50, at(78, 54, 1, rect(-2.5, -14, 5, 22, C.white, 2.5, C.ink, 1.2), rect(-1, -6, 2, 12, C.red, 1, null), circle(0, 10, 4, C.red, C.ink, 1.2)))),
  // EU-kort: a blue health card – a ring of yellow dots and a green cross – shown at the doctor abroad
  'rplan.eu-kort': all(ground, card(44, 50, 1.7, '#2f5fb0', all(...Array.from({ length: 12 }, (_, i) => { const a = (i / 12) * Math.PI * 2; return circle(-8 + Math.cos(a) * 8, -1 + Math.sin(a) * 8, 1.3, C.yellow, null); }), greenCross(-8, -1, 0.45), line('M6 -6 L16 -6 M6 0 L16 0 M6 6 L13 6', C.white, 1.6))),
    figure({ x: 100, h: 0.6, top: C.white }), greenCross(100, 78, 0.5)),
  // hemtransport: the ambulance plane brings the patient home – it flies along the dotted arc from the palm to the house
  'rplan.hemtransport': all(ground, line('M18 112 L18 90', C.brown, 3), path('M18 90 C10 84 6 86 4 88 M18 90 C26 84 30 86 32 88 M18 90 C14 80 10 80 8 80 M18 90 C22 80 26 80 28 80', 'none', C.green, 2.4),
    house(98, 96, 1), line('M24 80 C40 20 80 20 96 70', C.ink, 1.4, '3 3'),
    moving('rp-hem', '0%,8%{transform:translate(-44px,24px) rotate(-30deg)}60%,100%{transform:translate(0,0) rotate(0)}', { dur: 3.2 }, at(64, 34, 1.5, plane(0, 0, 1, 0, C.white), greenCross(-6, 0, 0.3)))),
};

// ── 4846 Lokal transport på resmålet ──
const M6: Record<string, Svg> = {
  // ta sig: from the station across the bridge and up the hill to the hostel – the traveller walks the winding way
  'rplan.ta-sig': all(ground, rect(4, 70, 26, 42, C.grey2, 2, C.ink, 1.6), clock(17, 80, 6, 60, 0), house(100, 44, 0.9, C.beige, C.navy), bed(100, 50, 0.3),
    line('M30 108 C50 108 54 90 60 84 C70 74 92 80 98 60', HL, 2.4, '4 4'), rect(46, 96, 26, 4, C.brown, 1, C.ink, 1),
    moving('rp-tasig', '0%{transform:translate(-36px,24px)}70%,100%{transform:translate(0,0)}', { dur: 3.4 }, figure({ x: 76, h: 0.42, top: C.green }), suitcase(86, 104, 0.3, C.sky))),
  // dagskort: one ticket with a sun and "24" – and the same ticket rides the tram, the bus and the metro all day
  'rplan.dagskort': all(ticket(60, 34, 1.9, HL, all(sunDisk(-10, 0, 4.4), num(14, 4, '24', 9, C.white))), tram(22, 96, 0.5, C.red), bus(60, 98, 0.5, C.yellow), train(98, 96, 0.55, C.sky), ground, check(22, 72, 0.5), check(60, 72, 0.5), check(98, 72, 0.5)),
  // reskort: a plastic travel card with a chip and a tram on it; coins slide in and charge it
  'rplan.reskort': all(card(56, 66, 2.2, C.green, all(chip(-12, -2), tram(8, 2, 0.25, C.white), wave(14, -8, C.white))), waIn('rp-resk', -30, -30, coin(22, 24, 7), coin(36, 18, 7)), arrowDown(54, 26, HL)),
  // biljettautomat: the tall ticket machine at the stop – screen, card slot, and a ticket coming out
  'rplan.biljettautomat': all(ground, rect(34, 14, 50, 98, HL, 6, C.ink, 2), rect(40, 22, 38, 26, '#dff0fa', 2, C.ink, 1.4), tram(59, 38, 0.3, C.red), rect(42, 56, 16, 12, C.dark, 2, null), ...[0, 1, 2].map((i) => rect(62 + (i % 3) * 5, 56, 4, 4, C.white, 1, null)), rect(62, 62, 14, 4, C.white, 1, null),
    rect(44, 76, 30, 4, C.dark, 1, null), slide('rp-autom', 0, -12, 3, ticket(59, 88, 0.5, C.beige))),
  // linje (buss och tåg): one coloured line through the stops on the map, and the tram that runs on it shows the number
  'rplan.linje.2': all(rect(6, 8, 108, 68, C.white, 4, C.ink, 1.6), line('M14 60 L40 30 L80 30 L106 52', C.grey2, 3), line('M14 22 L44 50 L76 50 L106 22', HL, 4),
    ...([[14, 22], [44, 50], [76, 50], [106, 22]] as Pt[]).map(([x, y]) => circle(x, y, 4, C.white, C.ink, 1.6)), tram(60, 102, 0.75, HL, '4'), ground),
};

// ── 4847 Planera en resrutt ──
const M7: Record<string, Svg> = {
  // resrutt: on the map the route is drawn as a dotted line, stop 1 to stop 4 in order
  'rplan.resrutt': all(mapBg, line('M22 96 C30 70 40 64 46 56 C56 44 70 50 78 40 C86 30 92 26 98 22', HL, 2.6, '5 3'), pin(22, 96, HL, '1'), pin(46, 56, HL, '2'), pin(78, 40, HL, '3'), pin(98, 22, HL, '4')),
  // rundresa: the route leaves the house, goes round several pins and comes back to the same house
  'rplan.rundresa': all(mapBg, line('M60 92 C20 90 14 50 34 34 C52 20 84 18 96 40 C108 62 90 90 60 92', HL, 2.6, '5 3'), path('M92 32 L98 42 L88 42 Z', HL, null), path('M30 76 L22 66 L33 66 Z', HL, null),
    house(60, 92, 0.6), pin(22, 52, C.green), pin(52, 26, C.green), pin(100, 56, C.green)),
  // tidsmarginal: the first train arrives, the next leaves later – the orange gap between them is the spare time
  'rplan.tidsmarginal': all(line('M8 70 L112 70', C.ink, 2), train(22, 48, 0.6, C.sky), train(98, 48, 0.6, C.green), clock(22, 92, 9, 300, 0), clock(98, 92, 9, 330, 0),
    rect(36, 64, 48, 12, HL, 3, C.ink, 1.6), at(60, 34, 1, path('M-7 -10 L7 -10 L0 0 L7 10 L-7 10 L0 0 Z', '#fde3d6', C.ink, 1.6), path('M-4 7 L4 7 L0 3 Z', C.gold, null)), line('M22 76 L22 83 M98 76 L98 83', C.ink, 1.2)),
  // mellanlandning: from the first airport the plane lands at the one in the middle before it flies on to the last
  'rplan.mellanlandning': all(ground, rect(6, 102, 20, 10, C.grey2, 1, C.ink, 1.2), rect(94, 102, 20, 10, C.grey2, 1, C.ink, 1.2), rect(42, 104, 36, 8, '#5d6470', 1, C.ink, 1.2), line('M46 108 L74 108', C.white, 1, '3 3'),
    line('M16 100 C24 40 50 50 58 98', C.ink, 1.4, '3 3'), line('M62 98 C70 50 96 40 104 100', C.ink, 1.4, '3 3'), pin(16, 100, C.grey), pin(104, 100, C.grey),
    moving('rp-mell', '0%,5%{transform:translate(-36px,-50px) rotate(30deg)}55%,100%{transform:translate(0,0) rotate(0)}', { dur: 3.2 }, plane(60, 96, 1.2, 0, HL))),
  // stopp (att stanna): on the long road the car pulls in at a rest place – people out stretching, a pause sign over the car
  'rplan.stopp.2': all(rect(4, 8, 112, 104, '#dcefd0', 4, null), rect(4, 30, 112, 22, '#9aa3ad', 0, null), line('M4 41 L116 41', C.white, 2, '8 6'), path('M14 52 L56 52 L64 76 L8 76 Z', '#b8bfc6', null), ground,
    at(34, 66, 1, rect(-20, -10, 40, 14, C.sky, 4, C.ink, 1.6), path('M-12 -10 L-8 -20 L10 -20 L14 -10 Z', C.sky, C.ink, 1.4), circle(-11, 5, 4.4, C.dark, null), circle(11, 5, 4.4, C.dark, null)),
    at(34, 22, 1, rect(-7, -10, 14, 16, HL, 3, C.ink, 1.4), rect(-3.6, -6.5, 2.6, 9, C.white, 1, null), rect(1, -6.5, 2.6, 9, C.white, 1, null)),
    figure({ x: 82, h: 0.5, top: C.green }), line('M104 112 L104 74', C.grey, 2.4), at(104, 66, 0.8, rect(-10, -9, 20, 16, C.white, 2, C.ink, 1.2), rect(-5, -5, 8, 8, C.white, 1, C.ink, 1.2), path('M3 -3 C7 -3 7 2 3 2', 'none', C.ink, 1.2))),
};

export const TRIPPLAN_MOTIFS: Record<string, Svg> = { ...M1, ...M2, ...M3, ...M4, ...M5, ...M6, ...M7 };
