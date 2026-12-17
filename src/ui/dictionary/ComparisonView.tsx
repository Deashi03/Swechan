import type { Comparison } from '../../content/schema';
import { getContent } from '../../content/repository';
import { Ja } from '../components/Ja';

const FORMALITY_SV = { informal: 'vardagligt', neutral: 'neutralt', formal: 'formellt' } as const;

/** The title and summary of a comparison. */
export function ComparisonHead({ cmp }: { cmp: Comparison }) {
  return (
    <>
      <h3>{cmp.titleSv}</h3>
      <Ja text={cmp.titleJa} className="small muted" as="div" />
      <p className="small">{cmp.summarySv}</p>
      <Ja text={cmp.summaryJa} as="p" className="ja-word" />
    </>
  );
}

/** One word of a comparison: the word, its strength and register, a note and an example. */
export function ComparisonItem({ item: it, onOpenSense, highlight }: { item: Comparison['items'][number]; onOpenSense?: (senseId: string) => void; highlight?: string }) {
  const ref = getContent().getLex(it.senseId)!;
  return (
    <div className="stack-sm" style={{ padding: '10px 0', background: highlight === it.senseId ? 'var(--c-highlight)' : undefined, borderRadius: 8 }}>
      <div className="row between wrap">
        {onOpenSense ? (
          <button className="btn ghost small" style={{ paddingLeft: 0 }} onClick={() => onOpenSense(it.senseId)}><strong>{ref.entry.lemma}</strong></button>
        ) : <strong>{ref.entry.lemma}</strong>}
        <span className="row" style={{ gap: 6 }}>
          {it.intensity && <span className="badge" aria-label={`Styrka ${it.intensity} av 5`}>{'●'.repeat(it.intensity)}{'○'.repeat(5 - it.intensity)}</span>}
          {it.formality && <span className="badge">{FORMALITY_SV[it.formality]}</span>}
        </span>
      </div>
      <div className="small">{it.noteSv}</div>
      <Ja text={it.noteJa} as="div" className="ja-word" />
      <div className="small faint">”{it.exampleSv}”</div>
    </div>
  );
}

/** Reusable synonym/near-synonym comparison (used in the dictionary and in exercises). */
export function ComparisonView({ cmp, onOpenSense, highlight }: { cmp: Comparison; onOpenSense?: (senseId: string) => void; highlight?: string }) {
  return (
    <div className="card stack-sm">
      <ComparisonHead cmp={cmp} />
      <ul className="list">
        {cmp.items.map((it) => (
          <li key={it.senseId}><ComparisonItem item={it} onOpenSense={onOpenSense} highlight={highlight} /></li>
        ))}
      </ul>
    </div>
  );
}
