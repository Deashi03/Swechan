/**
 * Studiesvenska, ämnesgrupp T02 "Samband och jämförelser" (etapp 5). Akademiska ord som symboliska
 * minischener i studiemiljö: papper, anslagstavla, diagram, kort och studenter. Orange visar det ordet
 * betyder, grått det som ordet inte är. Verb och processord rör sig (waIn, waGrow, moving). Bara tecken
 * och siffror; inga ord.
 */
import { C, all, arrow, circle, ellipse, g, line, moving, path, rect, waGrow, waIn, waPulse, type Svg } from './kit';
import { HL, T, balloon } from './people';
import { figure } from './figures';
import { SOFT, bust, check } from './manualPhilosophy';
import { greyed } from './blindFix';

const GR = C.grey;
const BLUEW = '#5aa7e8';
const range = (n: number) => Array.from({ length: n }, (_, i) => i);
/** A sheet of paper with a heading bar and text lines. */
const sheet = (x: number, y: number, w: number, h: number, col: string = C.ink) => all(rect(x, y, w, h, C.white, 2, col, 1.6), rect(x + 4, y + 4, w - 8, 5, col === C.ink ? C.ink : col, 1, null), ...range(Math.max(0, Math.floor((h - 14) / 6))).map((i) => line(`M${x + 4} ${y + 14 + i * 6} L${x + w - 4} ${y + 14 + i * 6}`, C.grey2, 1.3)));
/** A small card pinned to a board, with an icon inside. */
const card = (x: number, y: number, icon: Svg, on = true) => all(rect(x - 14, y - 12, 28, 24, on ? C.white : '#eceef0', 3, on ? C.ink : GR, 1.6), circle(x, y - 12, 2.4, on ? C.red : GR, C.ink, 1), icon);
const coin = (x: number, y: number, r = 6, col: string = C.gold) => all(circle(x, y, r, col, C.ink, 1.3), circle(x, y, r * 0.55, 'none', '#b88a20', 1));
const clock = (x: number, y: number, r = 9, h = -60, m = 90, col: string = C.white) => {
  const p = (deg: number, l: number) => `${(x + Math.cos((deg * Math.PI) / 180) * l).toFixed(1)} ${(y + Math.sin((deg * Math.PI) / 180) * l).toFixed(1)}`;
  return all(circle(x, y, r, col, C.ink, 1.6), line(`M${x} ${y} L${p(h, r * 0.5)} M${x} ${y} L${p(m, r * 0.78)}`, C.ink, 1.4));
};
const sunIcon = (x: number, y: number, r = 5, col: string = C.yellow) => all(...range(8).map((i) => { const a = (i / 8) * Math.PI * 2; return line(`M${(x + Math.cos(a) * (r + 2)).toFixed(1)} ${(y + Math.sin(a) * (r + 2)).toFixed(1)} L${(x + Math.cos(a) * (r + 5)).toFixed(1)} ${(y + Math.sin(a) * (r + 5)).toFixed(1)}`, col === C.yellow ? C.gold : col, 1.6); }), circle(x, y, r, col, C.ink, 1.3));
const moon = (x: number, y: number, s = 1, col: string = C.yellow) => g(`translate(${x} ${y}) scale(${s})`, path('M3 -8 C-6 -8 -8 4 -2 8 C4 11 9 6 9 3 C4 6 -2 2 3 -8 Z', col, C.ink, 1.3));
const tiredFace = (x: number, y: number, col: string = C.yellow) => all(circle(x, y, 8, col, C.ink, 1.3), line(`M${x - 5} ${y - 1} L${x - 1} ${y - 1} M${x + 1} ${y - 1} L${x + 5} ${y - 1} M${x - 3} ${y + 4} L${x + 3} ${y + 4}`, C.ink, 1.3));
const plant = (x: number, y: number, s: number, col: string = C.green) => g(`translate(${x} ${y}) scale(${s})`, line('M0 0 L0 -22', C.brown, 2.4), path('M0 -10 C-10 -12 -12 -20 -10 -24 C-2 -22 0 -16 0 -10 Z', col, C.ink, 1.2), path('M0 -16 C8 -18 12 -26 10 -30 C2 -28 0 -22 0 -16 Z', col, C.ink, 1.2), circle(0, -24, 4, col, C.ink, 1.2));
const house = (x: number, y: number, s = 1, col: string = C.tan) => g(`translate(${x} ${y}) scale(${s})`, path('M-10 0 L-10 -14 L0 -22 L10 -14 L10 0 Z', col, C.ink, 1.4), rect(-3, -8, 6, 8, C.brown, 1, null));
const tower = (x: number, y: number, w: number, h: number, col: string = C.sky) => all(rect(x - w / 2, y - h, w, h, col, 1, C.ink, 1.4), ...range(Math.floor(h / 10)).map((i) => rect(x - w / 4 - 1, y - h + 4 + i * 10, w / 2 + 2, 4, C.white, 1, null)));
const bird = (x: number, y: number, beak: string, col: string = C.sky) => all(ellipse(x, y, 13, 9, col, C.ink, 1.6), circle(x + 10, y - 8, 6, col, C.ink, 1.6), circle(x + 12, y - 9, 1.2, C.ink, null), path(`M${x + 15} ${y - 8} L${x + 22} ${y - 6} L${x + 15} ${y - 5} Z`, beak, C.ink, 1), path(`M${x - 11} ${y - 2} L${x - 20} ${y - 8} L${x - 18} ${y + 2} Z`, col, C.ink, 1.2), line(`M${x - 2} ${y + 9} L${x - 3} ${y + 15} M${x + 3} ${y + 9} L${x + 4} ${y + 15}`, C.ink, 1.4));
const magnifier = (x: number, y: number, r = 11) => all(circle(x, y, r, 'rgba(255,255,255,0.55)', C.ink, 3), line(`M${x + r * 0.7} ${y + r * 0.7} L${x + r * 1.6} ${y + r * 1.6}`, C.ink, 4.4));
const pill = (x: number, y: number) => g(`translate(${x} ${y}) rotate(-30)`, rect(-10, -4.5, 20, 9, C.white, 4.5, C.ink, 1.4), path('M0 -4.5 L5.5 -4.5 C8 -4.5 10 -2 10 0 C10 2 8 4.5 5.5 4.5 L0 4.5 Z', C.red, null), rect(-10, -4.5, 20, 9, 'none', 4.5, C.ink, 1.4));
const tie = (x: number, y: number) => path(`M${x - 2} ${y} L${x + 2} ${y} L${x + 3} ${y + 12} L${x} ${y + 15} L${x - 3} ${y + 12} Z`, C.red, C.ink, 0.9);
const house2 = (x: number, y: number, col: string) => all(rect(x - 9, y - 12, 18, 12, col, 1, C.ink, 1.3), path(`M${x - 11} ${y - 12} L${x} ${y - 20} L${x + 11} ${y - 12} Z`, C.red, C.ink, 1.3));

export const STUDIESVENSKA2: Record<string, Svg> = {
  // ── Orsak och följd ───────────────────────────────────────────────────────
  // anledning: why is there a party? The reason (the occasion) is lit up – the diploma that was just received; the arrow goes from it to the party.
  'sv2.anledning': all(balloon(14, 28, C.red), balloon(36, 22, C.yellow), balloon(58, 30, C.sky),
    bust(24, 80, 0.8, C.green), bust(54, 84, 0.8, C.purple, true), ...[[24, 80], [54, 84]].map(([x, y]) => path(`M${x! - 3} ${y! + 4} Q${x} ${y! + 7.5} ${x! + 3} ${y! + 4}`, 'none', C.ink, 1.3)),
    ...[[8, 60, C.red], [44, 56, C.green], [70, 62, C.yellow], [30, 50, C.sky], [72, 86, C.red]].map(([x, y, c]) => g(`rotate(${(x as number) % 50} ${x} ${y})`, rect(x as number, y as number, 4, 2.6, c as string, 0.5, null))),
    waPulse('sv2-anledning', circle(92, 38, 24, SOFT, HL, 2.8)), g('translate(92 36) rotate(-24)', rect(-17, -6, 34, 12, C.white, 6, C.ink, 1.5), ellipse(-17, 0, 3, 6, '#eceef0', C.ink, 1.2), line('M-10 -6 L-10 6', C.red, 3)),
    path('M96 44 L92 58 L97 54 L101 58 L100 44 Z', C.red, C.ink, 1), coin(98, 44, 5.5),
    waIn('sv2-anledning-a', 12, -12, arrow(80, 62, 66, 76, HL, 3.2))),

  // ── Påverkan och samband ──────────────────────────────────────────────────
  // faktor: tre saker påverkar ett resultat (en planta); en av dem (solen) är markerad
  'sv2.faktor.2': all(rect(8, 10, 30, 28, SOFT, 5, HL, 2.4), sunIcon(23, 24, 6), rect(8, 46, 30, 28, '#eceef0', 5, GR, 1.4), g('translate(23 60)', path('M0 -9 C-6 -2 -6 4 0 7 C6 4 6 -2 0 -9 Z', C.sky, C.ink, 1.2)), rect(8, 82, 30, 28, '#eceef0', 5, GR, 1.4), coin(23, 96, 7),
    arrow(40, 26, 68, 52, HL, 3.2), arrow(40, 60, 66, 62, GR, 2.2), arrow(40, 96, 68, 74, GR, 2.2), rect(70, 40, 44, 50, C.white, 6, C.ink, 1.8), plant(92, 84, 1.3), path('M80 84 L104 84 L101 90 L83 90 Z', C.brown, C.ink, 1.2)),
  // effekt: medicinen → personen mår bra (det som händer på grund av något, ofta det man ville)
  'sv2.effekt.2': all(rect(6, 34, 26, 40, '#f4e7c8', 4, C.ink, 1.6), rect(10, 28, 18, 8, C.white, 2, C.ink, 1.4), pill(19, 56), arrow(36, 54, 58, 54, C.ink, 2.6),
    g('translate(0 0)', bust(86, 44, 1.1, C.green)), path('M80 50 Q86 56 92 50', 'none', C.ink, 1.4), waGrow('sv2-effekt', circle(86, 58, 34, 'none', HL, 3), ...[[56, 22], [116, 30], [60, 94], [114, 88]].map(([x, y]) => path(`M${x} ${y! - 6} L${x! + 2} ${y! - 2} L${x! + 6} ${y} L${x! + 2} ${y! + 2} L${x} ${y! + 6} L${x! - 2} ${y! + 2} L${x! - 6} ${y} L${x! - 2} ${y! - 2} Z`, C.yellow, C.ink, 1))),
    greyHint(14, 100)),
  // förhållande: hur två personer fungerar tillsammans – en dubbelpil mellan två studenter (grått: två som inte har något med varandra att göra)
  'sv2.förhållande.3': all(bust(26, 34, 0.95, C.green), bust(94, 34, 0.95, C.orange, true), path('M40 46 L80 46', 'none', HL, 4), path('M42 46 l8 -6 l0 12 Z M78 46 l-8 -6 l0 12 Z', HL, null), rect(46, 22, 28, 14, SOFT, 4, HL, 1.6), path('M52 29 l4 3 l8 -6', 'none', HL, 2),
    bust(30, 86, 0.6, C.grey, false, true), bust(90, 86, 0.6, C.grey, false, true), line('M50 96 L70 96', GR, 1.4, '2 4')),
  // koppling: two islands joined by an orange bridge – there is a link between them; a small grey island lies alone without one.
  'sv2.koppling.2': all(rect(4, 38, 112, 74, '#bfe3f5', 6, null), line('M14 92 q4 -3 8 0 q4 3 8 0 M76 102 q4 -3 8 0 q4 3 8 0 M86 46 q4 -3 8 0', '#8cc7e8', 1.6),
    ellipse(22, 66, 20, 9, '#9fd08a', C.ink, 1.6), rect(20, 50, 4, 12, C.brown, 1, C.ink, 1), circle(22, 46, 8, C.green, C.ink, 1.3),
    ellipse(98, 66, 20, 9, '#9fd08a', C.ink, 1.6), house2(98, 64, C.beige),
    path('M36 64 Q60 36 84 64', 'none', C.ink, 7), path('M36 64 Q60 36 84 64', 'none', HL, 4.4), line('M44 56 L44 46 M52 51 L52 40 M60 50 L60 38 M68 51 L68 40 M76 56 L76 46', HL, 1.6), path('M42 46 Q60 26 78 46', 'none', HL, 2),
    greyed(ellipse(56, 98, 14, 6, '#9fd08a', C.ink, 1.4), circle(56, 90, 5, C.green, C.ink, 1.2))),
  // koppla: the student stretches a red string from the sleep card to the tired card – she links them herself; the other cards stay apart.
  'sv2.koppla.2': all(rect(4, 4, 112, 62, '#d9b98a', 6, C.ink, 2), rect(10, 10, 100, 50, '#e8cfa6', 3, null),
    card(26, 30, all(moon(22, 30, 0.8), T(33, 35, 'z', 9, C.navy))), card(94, 30, tiredFace(94, 30)), card(60, 46, all(rect(52, 42, 16, 8, C.sky, 1, C.ink, 1)), false),
    moving('sv2-koppla', '0%{transform:scaleX(.15);opacity:.4}60%,100%{transform:scaleX(1);opacity:1}', { dur: 2.8 }, `<g style="transform-origin:26px 18px">${line('M26 18 C40 4 64 4 80 30', HL, 3)}</g>`),
    circle(26, 18, 3, HL, C.ink, 1), bust(84, 84, 0.85, C.green), line('M96 101 L82 36', C.ink, 7.4), line('M96 101 L82 36', C.green, 4.8), circle(81, 32, 3.6, C.skin, C.ink, 1.2),
    path('M78 86 Q84 90 90 86', 'none', C.ink, 1.3)),

  // ── Jämföra och skilja ────────────────────────────────────────────────────
  // liknande: två nästan likadana muggar (≈); en grå sak som inte liknar dem
  'sv2.liknande': all(g('translate(28 70)', path('M-14 -22 L14 -22 L12 14 C12 18 -12 18 -12 14 Z', C.sky, C.ink, 1.8), path('M14 -14 C24 -14 24 4 13 4', 'none', C.ink, 2), line('M-13 -10 L13 -10 M-12.5 0 L12.5 0', C.white, 3)),
    g('translate(78 70)', path('M-14 -22 L14 -22 L12 14 C12 18 -12 18 -12 14 Z', C.sky, C.ink, 1.8), path('M14 -14 C24 -14 24 4 13 4', 'none', C.ink, 2), line('M-13 -10 L13 -10 M-12.5 2 L12.5 2', C.white, 3)),
    T(53, 72, '≈', 22, HL), rect(4, 38, 104, 60, 'none', 10, HL, 2.4), g('translate(106 22)', rect(-5, -14, 10, 26, '#eceef0', 2, GR, 1.4), rect(-3, -18, 6, 5, GR, 1, null)), line('M4 108 L116 108', C.grey2, 2)),
  // skilja: förstoringsglaset går mellan två nästan likadana fåglar och hittar skillnaden (näbben)
  'sv2.skilja.2': all(bird(30, 78, C.yellow), bird(84, 78, HL), circle(102, 70, 9, 'none', HL, 2.2), line('M6 98 L114 98', C.grey2, 2), line('M58 54 L58 100', GR, 1.6, '3 3'),
    moving('sv2-skilja', '0%,100%{transform:translate(-56px,4px)}45%,80%{transform:translate(0,0)}', { dur: 3.4 }, magnifier(98, 34, 11))),
  // särskilja: nästan likadana kulor sorteras en och en till två olika skålar
  'sv2.särskilja': all(...[[30, 24], [42, 20], [54, 26], [38, 32], [50, 34], [62, 30]].map(([x, y], i) => i % 2 ? circle(x!, y!, 5, C.sky, C.ink, 1.3) : path(`M${x! - 5} ${y! - 2} L${x! - 2} ${y! - 5} L${x! + 2} ${y! - 5} L${x! + 5} ${y! - 2} L${x! + 5} ${y! + 2} L${x! + 2} ${y! + 5} L${x! - 2} ${y! + 5} L${x! - 5} ${y! + 2} Z`, C.sky, C.ink, 1.3)),
    path('M22 44 L70 44 L60 56 L32 56 Z', '#eceef0', GR, 1.4), line('M60 104 L60 64', HL, 3), path('M6 86 C6 104 54 104 54 86 Z', SOFT, HL, 2.4), path('M66 86 C66 104 114 104 114 86 Z', SOFT, HL, 2.4),
    circle(20, 90, 5, C.sky, C.ink, 1.3), circle(32, 92, 5, C.sky, C.ink, 1.3), ...[88, 100].map((x) => path(`M${x - 5} 89 L${x - 2} 86 L${x + 2} 86 L${x + 5} 89 L${x + 5} 93 L${x + 2} 96 L${x - 2} 96 L${x - 5} 93 Z`, C.sky, C.ink, 1.3)),
    moving('sv2-sarskilja', '0%{transform:translate(-36px,-28px);opacity:.4}60%,100%{transform:translate(0,0);opacity:1}', { dur: 2.6 }, path('M83 79 L86 76 L90 76 L93 79 L93 83 L90 86 L86 86 L83 83 Z', C.sky, HL, 1.8)),
    moving('sv2-sarskilja-b', '0%{transform:translate(18px,-28px);opacity:.4}60%,100%{transform:translate(0,0);opacity:1}', { dur: 2.6, delay: 1.3 }, circle(26, 80, 5, C.sky, HL, 1.8))),

  // ── Förändring och utveckling ─────────────────────────────────────────────
  // utveckling: ett frö blir steg för steg en stor planta längs en orange pil
  'sv2.utveckling': all(line('M6 100 L114 100', C.grey2, 2), ellipse(14, 96, 4, 3, C.brown, C.ink, 1.2), plant(38, 98, 0.5), plant(64, 98, 0.9), waGrow('sv2-utveckling', plant(96, 98, 1.6)), arrow(8, 110, 112, 110, HL, 3)),
  // utvecklas: en by växer till en stad (husen reser sig)
  'sv2.utvecklas': all(line('M4 104 L116 104', C.grey2, 2), house(16, 104, 0.8, C.beige), house(32, 104, 0.6, C.beige), arrow(44, 84, 56, 84, HL, 3),
    waGrow('sv2-utvecklas', tower(70, 104, 14, 40, C.sky), tower(86, 104, 14, 62, SOFT), tower(102, 104, 14, 50, C.sky)), rect(80, 42, 14, 62, 'none', 1, HL, 2.2), sunIcon(28, 26, 7)),
  // ske: en dag i kalendern och en klocka; det som händer slår ut som en stjärna
  'sv2.ske': all(rect(8, 18, 66, 70, C.white, 4, C.ink, 1.8), rect(8, 18, 66, 14, C.red, 4, C.ink, 1.8), ...range(12).map((i) => rect(13 + (i % 4) * 15, 37 + Math.floor(i / 4) * 16, 11, 11, i === 6 ? SOFT : '#eceef0', 2, i === 6 ? HL : GR, i === 6 ? 2 : 1)),
    clock(94, 30, 14, -100, 0), line('M66 74 L80 82', HL, 2), waGrow('sv2-ske', path('M94 64 L98 76 L110 76 L100 84 L104 96 L94 88 L84 96 L88 84 L78 76 L90 76 Z', C.yellow, HL, 2))),
  // tendens: the path forks; most walkers take the right branch (orange), only one goes left – the way things tend to go.
  'sv2.tendens.2': all(line('M60 112 L60 76 L16 24 M60 76 L104 24', C.ink, 19), line('M60 112 L60 76 L16 24 M60 76 L104 24', '#ecdcc0', 16), line('M60 100 L60 78 L98 32', HL, 2.4, '6 4'), path('M104 25 L92 30 L99 37 Z', HL, null),
    greyed(g('translate(0 -60)', figure({ x: 34, h: 0.3, top: C.grey }))),
    waIn('sv2-tendens', -14, 16, ...[[70, 66, C.green], [80, 54, C.purple], [90, 42, C.orange], [60, 92, C.sky]].map(([x, y, c]) => g(`translate(0 ${(y as number) - 112})`, figure({ x: x as number, h: 0.3, top: c as string }))))),

  // ── Sammanhang och ramar ──────────────────────────────────────────────────
  // sammanhang: four puzzle pieces whose river runs on from one piece to the next – they hang together; a grey piece does not fit in.
  'sv2.sammanhang': all(...[[24, 36], [64.8, 36], [24, 76.8], [64.8, 76.8]].map(([x, y]) => g(`translate(${x} ${y}) scale(1.7)`, path('M-12 -12 L-3 -12 C-4 -18 4 -18 3 -12 L12 -12 L12 -3 C18 -4 18 4 12 3 L12 12 L3 12 C4 6 -4 6 -3 12 L-12 12 Z', '#d6ebc2', C.ink, 1))),
    sunIcon(76, 24, 6), circle(18, 74, 6, C.green, C.ink, 1.2), rect(16.5, 79, 3, 6, C.brown, 1, null),
    path('M6 40 C22 34 34 52 44 58 C56 66 62 70 70 76 C78 82 80 90 84 96', 'none', C.ink, 8), path('M6 40 C22 34 34 52 44 58 C56 66 62 70 70 76 C78 82 80 90 84 96', 'none', BLUEW, 5.4),
    rect(4, 14, 82, 86, 'none', 6, HL, 2.6), greyed(g('translate(106 102) rotate(18) scale(0.7)', path('M-12 -12 L-3 -12 C-4 -18 4 -18 3 -12 L12 -12 L12 -3 C18 -4 18 4 12 3 L12 12 L3 12 C4 6 -4 6 -3 12 L-12 12 Z', '#eceef0', C.ink, 1.6), line('M-8 -6 L8 6', C.ink, 3)))),
  // ram: uppgiften har ramar – högst 6 sidor och en tid; studenten rör sig fritt innanför
  'sv2.ram.3': all(rect(16, 14, 88, 92, 'none', 4, HL, 3.4), ...[[16, 14], [104, 14], [16, 106], [104, 106]].map(([x, y]) => circle(x!, y!, 3.6, HL, C.ink, 1)), sheet(26, 24, 30, 38), T(42, 82, '≤ 6', 14, HL), clock(84, 36, 12, -90, -10), g('translate(0 0)', figure({ x: 76, h: 0.6, top: C.green })),
    line('M4 60 L12 60 M108 60 L116 60', GR, 2, '2 3')),
  // dimension: en fråga (?) har flera sidor; en sida är markerad
  'sv2.dimension.2': all(path('M30 50 L66 36 L102 50 L66 64 Z', '#eceef0', C.ink, 1.8), path('M30 50 L66 64 L66 106 L30 92 Z', SOFT, HL, 2.6), path('M66 64 L102 50 L102 92 L66 106 Z', '#e3e6ea', C.ink, 1.8),
    coin(48, 80, 7), g('translate(84 78)', path('M-8 -6 L8 -6 M0 -10 L0 8 M-8 -6 L-11 2 L-5 2 Z M8 -6 L5 2 L11 2 Z', 'none', GR, 1.4)), g('translate(66 50) scale(1 .45)', circle(0, 0, 8, 'none', GR, 1.4)), T(66, 26, '?', 22, C.ink)),
  // position: en trappa i ett företag; personen högst upp har en hög position
  'sv2.position.2': all(path('M8 108 L8 88 L38 88 L38 68 L68 68 L68 48 L98 48 L98 108 Z', '#eceef0', C.ink, 1.6), rect(70, 46, 26, 4, HL, 1, null),
    bust(22, 70, 0.5, C.grey, false, true), bust(52, 50, 0.5, C.grey, false, true), bust(83, 24, 0.7, C.navy), tie(83, 32), path('M74 8 L77 14 L83 10 L89 14 L92 8 L92 2 L74 2 Z', C.yellow, C.ink, 1.2), circle(83, 30, 24, 'none', HL, 2.4)),
  // utrymme: studenten står mitt i ett öppet fält och kan välja åt flera håll
  'sv2.utrymme.2': all(rect(6, 6, 108, 108, SOFT, 10, HL, 2.4), bust(60, 52, 0.85, C.green), arrow(42, 52, 22, 32, HL, 3), arrow(78, 52, 98, 32, HL, 3), arrow(40, 74, 20, 94, HL, 3), arrow(80, 74, 100, 94, HL, 3),
    g('translate(16 22)', rect(-7, -6, 14, 11, C.sky, 1, C.ink, 1.2)), sunIcon(104, 22, 4), g('translate(14 102)', circle(0, 0, 5, C.mint, C.ink, 1.2)), g('translate(106 100)', path('M-3 4 L-3 -6 L4 -8 L4 2', 'none', C.navy, 1.6), circle(-5, 4, 2.2, C.navy, null), circle(2, 2, 2.2, C.navy, null))),
  // roll: en grupp runt ett bord; var och en har en uppgift, en roll är markerad (den som skriver)
  'sv2.roll.1': all(ellipse(60, 92, 50, 14, C.tan, C.ink, 1.8), bust(24, 52, 0.7, C.sky), bust(60, 40, 0.7, C.orange, true), bust(96, 52, 0.7, C.purple),
    rect(48, 10, 24, 14, SOFT, 4, HL, 2), g('translate(60 17) rotate(-40)', rect(-2.5, -8, 5, 14, C.yellow, 1, C.ink, 1), path('M-2.5 6 L0 10 L2.5 6 Z', C.tan, C.ink, 0.8)), circle(60, 50, 22, 'none', HL, 2.4),
    clock(24, 82, 6), sheet(52, 82, 16, 12), magnifier(94, 80, 5)),
  // betrakta som: studenten tittar på boken och tänker att den är en klassiker (en stjärna i tankebubblan)
  'sv2.betrakta.2': all(bust(32, 64, 1.1, C.green), rect(70, 78, 34, 26, C.red, 2, C.ink, 1.6), line('M75 78 L75 104', C.ink, 1), line('M44 62 L70 84', GR, 1.2, '2 3'),
    waGrow('sv2-betrakta', ellipse(80, 30, 30, 20, C.white, C.ink, 1.6), path('M80 16 L84 26 L94 26 L86 32 L89 42 L80 36 L71 42 L74 32 L66 26 L76 26 Z', C.yellow, HL, 1.8)), circle(52, 46, 3, C.white, C.ink, 1.2), circle(46, 52, 2, C.white, C.ink, 1)),

  // ── Individ och samhälle ──────────────────────────────────────────────────
  // social: en stad där människor och hus är förbundna (samhället); grått: en ensam person utanför
  'sv2.social.2': all(line('M4 104 L116 104', C.grey2, 2), house2(22, 104, C.beige), house2(98, 104, C.beige), rect(48, 70, 24, 34, '#f4e7c8', 1, C.ink, 1.4), path('M44 70 L60 58 L76 70 Z', C.navy, C.ink, 1.4), circle(60, 66, 3, C.white, C.ink, 1),
    ...[[22, 40], [60, 24], [98, 40]].map(([x, y]) => bust(x!, y!, 0.45, [C.green, C.orange, C.sky][x! % 3]!)), line('M30 46 L52 32 M68 32 L90 46 M30 52 L90 52', HL, 2.4), waPulse('sv2-social', ellipse(60, 42, 54, 32, 'none', HL, 1.6)), bust(110, 82, 0.3, C.grey, false, true)),
  // ekonomisk: plånbok, mynt och ett stapeldiagram – det som har med pengar att göra
  'sv2.ekonomisk': all(rect(8, 58, 46, 32, C.brown, 6, C.ink, 1.8), rect(30, 66, 24, 16, '#8a5530', 4, C.ink, 1.4), circle(38, 74, 2.4, C.gold, C.ink, 1), coin(22, 100, 7), coin(38, 102, 7), coin(30, 48, 7),
    arrow(66, 104, 114, 104, C.ink, 2), arrow(66, 104, 66, 14, C.ink, 2), ...[[74, 24], [86, 40], [98, 56]].map(([x, h]) => rect(x!, 104 - h!, 9, h!, SOFT, 1, HL, 1.8)), coin(102, 30, 6), check(80, 22, C.green, 0.8)),
};

/** A small grey "before" face (the reference) in a corner. */
function greyHint(x: number, y: number): Svg { return all(circle(x, y, 7, '#e3e6ea', GR, 1.2), line(`M${x - 3} ${y + 3} Q${x} ${y} ${x + 3} ${y + 3}`, GR, 1.2), circle(x - 2.4, y - 2, 0.9, GR, null), circle(x + 2.4, y - 2, 0.9, GR, null)); }
