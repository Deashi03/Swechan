/**
 * Visual plan (0.12): which kind of visual every sense should get
 * (src/content/data/images/visualPlan.json, maintained with `npm run visuals:plan`).
 * Developer tooling only – the app reads the produced visuals (images.ts), not the plan.
 */
import { z } from 'zod';
import raw from './data/images/visualPlan.json';
import { allWordImages } from './images';

/**
 * `text` (etapp 5, docs/TRACKS_PLAN.md): a function word (adverb, conjunction, preposition, pronoun, fixed
 * phrase) that no picture can show without misleading – *däremot*, *således*, *när det gäller*. Its card carries
 * the meaning with the explanation in Swedish and Japanese and at least two examples instead of a picture.
 * Only for word classes other than noun, verb and adjective (`textWordProblem`).
 */
export const VISUAL_KINDS = ['animation', 'scene', 'symbol', 'none', 'text'] as const;
/** Word classes that may never be `text`: they always get a picture, an animation or a symbol. */
export const PICTURE_POS = ['noun', 'verb', 'adjective'] as const;
/** Why a sense cannot be a text word, or undefined when it qualifies. */
export function textWordProblem(pos: string, sense: { explanation?: { sv: string; ja: string }; examples: unknown[] }): string | undefined {
  if ((PICTURE_POS as readonly string[]).includes(pos)) return `ordklassen ${pos} ska ha bild, animation eller symbol – textord är bara för funktionsord och fasta uttryck`;
  if (!sense.explanation) return 'ett textord behöver en förklaring på svenska och japanska i stället för bilden';
  if (sense.examples.length < 2) return 'ett textord behöver minst två exempel i stället för bilden';
  return undefined;
}
export type VisualKind = (typeof VISUAL_KINDS)[number];
const PlanRow = z.object({
  kind: z.enum(VISUAL_KINDS),
  by: z.enum(['heuristic', 'manual']),
  /** Kvalitetsplanen A5: two test rounds failed – the picture is made by hand in the manual track. */
  status: z.enum(['manual']).optional(),
  /** Why the word gets a still picture although the plan says animation (required for a waiver). */
  waiver: z.string().min(10).optional(),
});
const PlanFile = z.object({ _comment: z.string().optional(), plan: z.record(z.string().regex(/^s\./), PlanRow) });
const parsed = PlanFile.parse(raw);

export function plannedVisual(senseId: string): z.infer<typeof PlanRow> | undefined { return parsed.plan[senseId]; }
export function allPlannedVisuals(): Readonly<Record<string, z.infer<typeof PlanRow>>> { return parsed.plan; }

/** Coverage of a set of senses: how many are planned per kind and how many already have a produced visual. */
export function visualCoverage(senseIds: readonly string[]): { planned: Record<VisualKind, number>; produced: number; missingPlan: number; total: number } {
  const planned = { animation: 0, scene: 0, symbol: 0, none: 0, text: 0 } as Record<VisualKind, number>;
  const produced = new Set(allWordImages().map((i) => i.senseId));
  let have = 0, missingPlan = 0;
  for (const id of senseIds) {
    const p = parsed.plan[id];
    if (p) planned[p.kind]++; else missingPlan++;
    if (produced.has(id) || p?.kind === 'none' || p?.kind === 'text') have++;
  }
  return { planned, produced: have, missingPlan, total: senseIds.length };
}
