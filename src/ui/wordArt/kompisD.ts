/**
 * Småord & sambandsord (etapp 7): almost every word is a text word (the card carries the meaning). The few
 * that are verbs, nouns or adjectives get a small symbolic scene here. No letters that give the word away.
 */
import { C, all, circle, g, line, path, rect, moving, type Svg } from './kit';
import { P } from './blindFix';
import { cup, sun } from './people';

const HL = C.accent;
const ground = line('M4 112 L116 112', C.grey2, 2);
/** A small day card: a sun (morning) and the same cup every day. */
const day = (x: number, y: number) => all(rect(x - 9, y - 12, 18, 24, C.white, 2, C.ink, 1.3), rect(x - 9, y - 12, 18, 5, C.red, 2, C.ink, 1.1),
  circle(x - 4, y - 2, 2.2, C.yellow, C.ink, 0.8), g(`translate(${x + 1} ${y + 6}) scale(0.5)`, cup(0, 0, C.white)));

export const KOMPISD: Record<string, Svg> = {
  /** A habit: five day cards that all show the same morning cup, a marker that walks along them day after day,
   *  and the person with that cup in the hand this morning too. */
  'kmd.bruka': all(ground,
    ...[0, 1, 2, 3, 4].map((i) => day(16 + i * 22, 22)),
    moving('kmd-bruka-a', '0%,15%{transform:translate(0,0)}20%,35%{transform:translate(22px,0)}40%,55%{transform:translate(44px,0)}60%,75%{transform:translate(66px,0)}80%,100%{transform:translate(88px,0)}', { dur: 5 },
      rect(5, 8, 22, 28, 'none', 3, HL, 2.4)),
    path('M14 42 C40 52 80 52 106 42', 'none', C.grey, 1.6), path('M102 38 L106 42 L101 45', 'none', C.grey, 1.6),
    P({ x: 52, top: C.green, mood: 'calm', h: 0.72 }),
    sun(96, 66, 6),
    g('translate(70 84)', cup(0, 0, C.white))),
};
