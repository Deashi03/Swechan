import { describe, expect, it } from 'vitest';
import { lazyMotifSource } from '../../content/tools/lazyMotifSource';
import { lazyMotifs, mergeMotifs } from './lazyMotifs';
import { loadAllMotifs, loadMotif, renderWordArt } from './render';
import { NONVERBAL_MOTIFS } from './nonverbal';
import { ADVENTURE_MOTIFS } from './adventures';

describe('lazy word motifs (1.19.x)', () => {
  it('draws a motif on first use and keeps it', () => {
    let calls = 0;
    const t = lazyMotifs({ a: () => { calls++; return '<a/>'; }, b: () => { calls++; return '<b/>'; } });
    expect(calls).toBe(0);
    expect(Object.keys(t)).toEqual(['a', 'b']);
    expect('a' in t).toBe(true);
    expect(calls).toBe(0);
    expect(t.a).toBe('<a/>');
    expect(t.a).toBe('<a/>');
    expect(calls).toBe(1);
    expect({ ...t }).toEqual({ a: '<a/>', b: '<b/>' });
    expect(calls).toBe(2);
  });

  it('merges tables without drawing, later tables first in line', () => {
    let calls = 0;
    const one = lazyMotifs({ a: () => { calls++; return '1a'; }, b: () => { calls++; return '1b'; } });
    const two = lazyMotifs({ b: () => { calls++; return '2b'; } });
    const m = mergeMotifs(one, two);
    expect(calls).toBe(0);
    expect(m.b).toBe('2b');
    expect(m.a).toBe('1a');
    expect(calls).toBe(2);
  });

  it('rewrites plain tables and spreads, and nothing else', () => {
    const src = [
      "import { rect, type Svg } from './kit';",
      "const M1: Record<string, Svg> = { 'x.a': rect(1, 2), b: `t${1}` };",
      'export const X: Record<string, Svg> = { ...M1, ...M2 };',
      'const other: Record<string, number> = { n: 1 };',
      'export const MIXED: Record<string, Svg> = { ...M1, c: rect(3, 4) };',
    ].join('\n');
    const out = lazyMotifSource(src, '/lazy')!;
    expect(out).toContain("const M1: Record<string, Svg> = __lazyMotifs({ 'x.a': () => (rect(1, 2)), b: () => (`t${1}`) });");
    expect(out).toContain('export const X: Record<string, Svg> = __mergeMotifs(M1, M2);');
    expect(out).toContain('const other: Record<string, number> = { n: 1 };');
    expect(out).toContain('export const MIXED: Record<string, Svg> = { ...M1, c: rect(3, 4) };');
    expect(out.split('\n').slice(0, 5).map((l) => l.length > 0)).toEqual([true, true, true, true, true]);
    expect(out.trimEnd().endsWith("from '/lazy';")).toBe(true);
  });

  it('leaves a file with a shared counter alone', () => {
    expect(lazyMotifSource("let uid = 0;\nexport const X: Record<string, Svg> = { a: draw(uid++) };", '/lazy')).toBeNull();
    expect(lazyMotifSource('export const n = 1;', '/lazy')).toBeNull();
  });

  it('is in use in the tests too: the real tables are lazy, and every motif still draws', async () => {
    const d = Object.getOwnPropertyDescriptor(NONVERBAL_MOTIFS, 'gest.mimik')!;
    expect(typeof d.get).toBe('function');
    expect(typeof Object.getOwnPropertyDescriptor(ADVENTURE_MOTIFS, Object.keys(ADVENTURE_MOTIFS)[0]!)!.get).toBe('function');
    await loadMotif('gest.mimik');
    expect(renderWordArt('gest.mimik')).toContain('<svg');
    await loadAllMotifs();
    for (const id of Object.keys(NONVERBAL_MOTIFS)) expect(renderWordArt(id)).toContain('<svg');
  });
});
