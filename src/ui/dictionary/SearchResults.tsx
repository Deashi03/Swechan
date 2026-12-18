import { getContent } from '../../content/repository';
import type { DictionaryHit } from '../../dictionary/searchIndex';
import { posSv } from '../../learning/exercises/generate';
import { Ja } from '../components/Ja';
import { Icon } from '../components/Icon';
import { useLiveQuery } from 'dexie-react-hooks';
import { getDb } from '../../storage/db';
import { queueForLearning } from '../../modules/savedWords';
import { excludedSet } from '../../learning/excluded';
import { toast } from '../components/Toast';

/** 1.5 (Q10): which of the shown senses can still be added to the review (not studied, queued or excluded). */
function useAddable(senseIds: string[]): Set<string> {
  const key = senseIds.join('|');
  return useLiveQuery(async () => {
    const db = getDb();
    const [cards, saved, excluded] = await Promise.all([db.cards.bulkGet(senseIds), db.savedWords.bulkGet(senseIds), excludedSet()]);
    return new Set(senseIds.filter((id, i) => !cards[i] && !saved[i]?.queuedForLearning && !excluded.has(id)));
  }, [key], new Set<string>());
}

/** 1.17 (del 3): with `selected`, a tap chooses the word (its matched sense) instead of opening it. */
export function SearchResults({ hits, onOpen, selected, onToggle }: { hits: DictionaryHit[]; onOpen: (entryId: string, senseId?: string) => void; selected?: string[]; onToggle?: (senseId: string) => void }) {
  const repo = getContent();
  const seen = new Set<string>();
  const rows = hits.filter((h) => { const k = h.senseId ?? h.entryId; if (seen.has(h.entryId)) return false; seen.add(h.entryId); return !!k; });
  const senseOf = (h: DictionaryHit) => (h.senseId && repo.getLex(h.senseId)?.sense) || repo.getLexEntry(h.entryId)!.senses[0]!;
  const addable = useAddable(rows.map((h) => senseOf(h).id));
  if (!rows.length) return (hits as { pending?: boolean }).pending ? null : <p className="muted small">Inga träffar.</p>;
  return (
    <ul className="list" aria-label="Sökresultat">
      {rows.map((h) => {
        const e = repo.getLexEntry(h.entryId)!;
        const sense = (h.senseId && repo.getLex(h.senseId)?.sense) || e.senses[0]!;
        return (
          <li key={h.entryId} className="hit-row">
            <button className="list-item" aria-pressed={selected ? selected.includes(sense.id) : undefined} onClick={() => (selected && onToggle ? onToggle(sense.id) : onOpen(h.entryId, h.senseId))}>
              {selected && <span className={`pick-mark${selected.includes(sense.id) ? ' on' : ''}`} aria-hidden>{selected.includes(sense.id) && <Icon name="check" size={14} />}</span>}
              <span className="grow">
                <strong>{e.lemma}</strong> <span className="xsmall muted">{posSv(e.pos)}</span>
                {h.kind === 'form' && <span className="xsmall faint"> ← {h.matchedKey}</span>}
                <br />
                <Ja text={sense.ja} className="small ja-gloss" />
                {e.senses.length > 1 && <span className="xsmall faint"> (+{e.senses.length - 1} betydelse{e.senses.length > 2 ? 'r' : ''})</span>}
              </span>
              {!selected && <Icon name="chevron" size={18} />}
            </button>
            {!selected && addable.has(sense.id) && (
              <button type="button" className="icon-btn" aria-label={`Lägg till ${e.lemma} i repetitionen`} onClick={async () => { await queueForLearning(sense.id); toast(`”${e.lemma}” introduceras först och kommer sedan i repetitionen`); }}>
                <Icon name="plus" size={18} />
              </button>
            )}
          </li>
        );
      })}
    </ul>
  );
}
