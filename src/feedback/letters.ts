/**
 * 1.18 (del 5, L6): letter by letter. A wrong typed answer is heard as a quick rising run where each right letter is
 * a marimba note and each wrong one a muted note, so the ear hears where the mistake is. Computed once when the
 * answer is checked (never while typing), so it cannot slow down fast typing.
 */

/** Marks each typed letter right (true) or wrong (false) against the closest answer (edit-distance alignment). */
export function letterMarks(typed: string, answers: readonly string[]): boolean[] {
  const t = [...typed.trim().toLowerCase()];
  if (!t.length || !answers.length) return [];
  let best: boolean[] | null = null;
  let bestCost = Infinity;
  for (const raw of answers) {
    const a = [...raw.trim().toLowerCase()];
    const n = t.length, m = a.length;
    const d: number[][] = Array.from({ length: n + 1 }, (_, i) => Array.from({ length: m + 1 }, (_, j) => (i === 0 ? j : j === 0 ? i : 0)));
    for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) {
      d[i]![j] = Math.min(d[i - 1]![j]! + 1, d[i]![j - 1]! + 1, d[i - 1]![j - 1]! + (t[i - 1] === a[j - 1] ? 0 : 1));
    }
    if (d[n]![m]! >= bestCost) continue;
    bestCost = d[n]![m]!;
    // Walk back: a typed letter is right when it is matched to the same letter.
    const marks = new Array<boolean>(n).fill(false);
    let i = n, j = m;
    while (i > 0 && j > 0) {
      const same = t[i - 1] === a[j - 1];
      if (d[i]![j] === d[i - 1]![j - 1]! + (same ? 0 : 1)) { marks[i - 1] = same; i--; j--; }
      else if (d[i]![j] === d[i - 1]![j]! + 1) { marks[i - 1] = false; i--; }
      else j--;
    }
    best = marks;
  }
  return best ?? [];
}

/** Words that may stand in front of a written answer without being wrong. */
const PREFIXES = ['att ', 'en ', 'ett '];

/**
 * 1.21.1: the written answer cut into right and wrong runs, for the answer box. att, en or ett in front is never
 * marked. An answer where less than half of the letters fit is another word, not a misspelling: nothing is marked.
 */
export function typedLetters(typed: string, answers: readonly string[]): { text: string; wrong: boolean }[] {
  const text = typed.trim().normalize('NFC');
  const accepted = answers.map((a) => a.normalize('NFC'));
  const prefix = PREFIXES.find((p) => text.toLowerCase().startsWith(p) && !accepted.some((a) => a.toLowerCase().startsWith(p))) ?? '';
  const letters = [...text.slice(prefix.length)];
  const marks = letterMarks(letters.join(''), accepted);
  const least = Math.max(letters.length, Math.min(...accepted.map((a) => [...a].length)));
  if (marks.length !== letters.length || marks.filter(Boolean).length * 2 < least) return [{ text, wrong: false }];
  const out: { text: string; wrong: boolean }[] = prefix ? [{ text: text.slice(0, prefix.length), wrong: false }] : [];
  letters.forEach((ch, i) => {
    const last = out[out.length - 1];
    if (last && last.wrong === !marks[i]) last.text += ch; else out.push({ text: ch, wrong: !marks[i] });
  });
  return out;
}

/** The time between notes: 30 ms, shorter for long answers so the run never takes more than 0.45 s. */
export const MAX_RUN_S = 0.45;
export function noteStep(letters: number): number {
  return Math.min(0.03, MAX_RUN_S / Math.max(1, letters));
}
