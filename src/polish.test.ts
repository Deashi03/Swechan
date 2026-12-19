/**
 * 1.19: guards from the polish round.
 * - Every class in the style sheets is used somewhere in the code. A class built from a value at run time
 *   (`tone-${id}`, `trk-${id}`, `n${count}`) is listed in DYNAMIC with the place that builds it.
 */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';

/** Prefixes of classes that are built at run time. */
const DYNAMIC = [
  'tone-', // StigView/PathView, Courses, Rewards: the stig's or the reward's colour
  'trk-',  // MixedPanel.mixedClasses: the track's colour
  'n3',    // Home: `review-fan n${cards}`
  'grade-', // SubjectTest: the grade's colour (A–F)
];

function files(dir: string, out: string[] = []): string[] {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) { if (!p.includes(join('content', 'data'))) files(p, out); }
    else if (/\.(ts|tsx)$/.test(name)) out.push(p);
  }
  return out;
}

describe('1.19: the style sheets', () => {
  it('have no class that the code never uses', () => {
    const dir = join('src', 'ui', 'styles');
    const css = readdirSync(dir).filter((f) => f.endsWith('.css')).map((f) => readFileSync(join(dir, f), 'utf8')).join('\n')
      .replace(/\/\*[\s\S]*?\*\//g, '').replace(/\{[^{}]*\}/g, '{}');
    const classes = new Set([...css.matchAll(/\.(-?[a-zA-Z_][\w-]*)/g)].map((m) => m[1]!));
    const code = files('src').map((f) => readFileSync(f, 'utf8')).join('\n') + readFileSync('index.html', 'utf8');
    const words = new Set(code.match(/[\w-]+/g));
    const unused = [...classes].filter((c) => !words.has(c) && !DYNAMIC.some((d) => c.startsWith(d))).sort();
    expect(unused).toEqual([]);
  });
});
