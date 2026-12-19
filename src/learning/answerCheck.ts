/**
 * Typed-answer checking.
 * Accepted as equal: surrounding/duplicate whitespace, letter case, Unicode
 * normalisation form, and (where the exercise allows it) "att"/"en"/"ett" in front. NOT accepted: missing/wrong å, ä, ö (reported as a
 * specific near miss so the feedback can point it out).
 */
export type NearMiss = 'diacritics' | 'typo' | 'other-form' | null;
export type CheckResult = { correct: boolean; nearMiss: NearMiss; normalized: string };

export function normalizeAnswer(s: string): string {
  return s.normalize('NFC').trim().replace(/\s+/g, ' ').toLowerCase();
}

function foldDiacritics(s: string): string {
  return s.replace(/[åä]/g, 'a').replace(/ö/g, 'o').replace(/é/g, 'e');
}

export function levenshtein(a: string, b: string): number {
  const dp = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    let prev = dp[0]!;
    dp[0] = i;
    for (let j = 1; j <= b.length; j++) {
      const tmp = dp[j]!;
      dp[j] = Math.min(dp[j]! + 1, dp[j - 1]! + 1, prev + (a[i - 1] === b[j - 1] ? 0 : 1));
      prev = tmp;
    }
  }
  return dp[b.length]!;
}

/**
 * @param accepted correct answers
 * @param otherForms forms of the right word that are not what was asked (e.g. inflected form when the base form was asked)
 * @param optionalPrefixes words that may stand in front of the answer without making it wrong (1.4.1: att, en, ett)
 */
/**
 * Plan 19 december (B11): Japanese answers. Width (NFKC), katakana vs hiragana, spaces, ・ and 〜, and a final
 * だ, な, する or の (an adjective or verb gloss written as a dictionary form or as a noun) do not matter.
 */
export function normalizeJa(s: string): string {
  return s.normalize('NFKC').replace(/[\s・〜~。！？!?]/g, '').replace(/[\u30a1-\u30f6]/g, (c) => String.fromCharCode(c.charCodeAt(0) - 0x60)).replace(/(する|だ|な|の)$/, '');
}

export function checkJapaneseAnswer(input: string, accepted: string[]): CheckResult {
  const n = normalizeJa(input);
  const ok = n.length > 0 && accepted.some((a) => normalizeJa(a) === n);
  return { correct: ok, nearMiss: null, normalized: input.trim() };
}

export function checkTypedAnswer(input: string, accepted: string[], otherForms: string[] = [], optionalPrefixes: string[] = []): CheckResult {
  const full = normalizeAnswer(input);
  const acc = accepted.map(normalizeAnswer);
  if (acc.includes(full)) return { correct: true, nearMiss: null, normalized: full };
  // 1.4.1: "att", "en" or "ett" in front of the word is never an error (e.g. "att springa", "ett bil").
  const prefix = optionalPrefixes.map(normalizeAnswer).find((p) => full.startsWith(`${p} `) && full.length > p.length + 1);
  const n = prefix ? full.slice(prefix.length + 1) : full;
  if (acc.includes(n)) return { correct: true, nearMiss: null, normalized: full };
  if (acc.some((a) => foldDiacritics(a) === foldDiacritics(n))) return { correct: false, nearMiss: 'diacritics', normalized: full };
  if (otherForms.map(normalizeAnswer).includes(n)) return { correct: false, nearMiss: 'other-form', normalized: full };
  if (n.length >= 4 && acc.some((a) => levenshtein(a, n) === 1)) return { correct: false, nearMiss: 'typo', normalized: full };
  return { correct: false, nearMiss: null, normalized: full };
}
