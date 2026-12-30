import { getContent } from '../../content/repository';
import type { DictionaryHit } from '../../dictionary/searchIndex';
import { posSv } from '../../learning/exercises/generate';
import { Ja } from '../components/Ja';
import { Icon } from '../components/Icon';
import { useLiveQuery } from 'dexie-react-hooks';
import { getDb } from '../../storage/db';
import { excludedSet } from '../../learning/excluded';
import { addMissingWord } from '../../learning/missingWords';
import { toast } from '../components/Toast';
import { useState } from 'react';
import type { LexEntry } from '../../content/repository';
import { LearnNowSheet, SensePickSheet } from './SenseSheet';

/** 1.21: the entries with at least one sense that can still be learned (no review card, not taken out). */
function useAddable(entries: LexEntry[]): Set<string> {
  const key = entries.map((e) => e.id).join('|');
  return useLiveQuery(async () => {
    const ids = entries.flatMap((e) => e.senses.map((s) => s.id));
    const [cards, excluded] = await Promise.all([getDb().cards.bulkGet(ids), excludedSet()]);
    const free = new Set(ids.filter((id, i) => !cards[i] && !excluded.has(id)));
    return new Set(entries.filter((e) => e.senses.some((s) => free.has(s.id))).map((e) => e.id));
  }, [key], new Set<string>());
}

/** 1.21 (förslag 5): nothing found. The word can be written down among the words that are missing. */
function NoHits({ query }: { query?: string }) {
  const q = (query ?? '').trim();
  return (
    <div className="stack-sm">
      <p className="muted small" style={{ margin: 0 }}>Inga träffar.</p>
      {q && (
        <button type="button" className="btn secondary small" onClick={async () => { const added = await addMissingWord(q); toast(added ? `”${q}” står nu bland Ord som saknas` : `”${q}” står redan bland Ord som saknas`); }}>
          <Icon name="plus" size={16} /> Skriv upp ”{q}” som ett ord som saknas
        </button>
      )}
    </div>
  );
}

/** 1.17 (del 3): with `selected`, a tap chooses the word (its matched sense) instead of opening it. */
export function SearchResults({ hits, onOpen, selected, onToggle, query }: { hits: DictionaryHit[]; onOpen: (entryId: string, senseId?: string) => void; selected?: string[]; onToggle?: (senseId: string) => void; /** 1.21: what was searched for, offered as a missing word when nothing is found. */ query?: string }) {
  const repo = getContent();
  const seen = new Set<string>();
  const rows = hits.filter((h) => { const k = h.senseId ?? h.entryId; if (seen.has(h.entryId)) return false; seen.add(h.entryId); return !!k; });
  const addable = useAddable(rows.map((h) => repo.getLexEntry(h.entryId)!));
  const [sheet, setSheet] = useState<{ entry: LexEntry; senseId?: string; pick?: boolean } | null>(null);
  if (!rows.length) return (hits as { pending?: boolean }).pending ? null : <NoHits query={query} />;
  return (
    <>
    <ul className="list" aria-label="Sökresultat">
      {rows.map((h) => {
        const e = repo.getLexEntry(h.entryId)!;
        const sense = (h.senseId && repo.getLex(h.senseId)?.sense) || e.senses[0]!;
        return (
          <li key={h.entryId} className="hit-row">
            <button className="list-item" aria-pressed={selected ? e.senses.some((s) => selected.includes(s.id)) : undefined} onClick={() => (selected && onToggle ? (e.senses.length > 1 ? setSheet({ entry: e, pick: true }) : onToggle(sense.id)) : onOpen(h.entryId, h.senseId))}>
              {selected && <span className={`pick-mark${e.senses.some((s) => selected.includes(s.id)) ? ' on' : ''}`} aria-hidden>{e.senses.some((s) => selected.includes(s.id)) && <Icon name="check" size={14} />}</span>}
              <span className="grow">
                <strong>{e.lemma}</strong> <span className="xsmall muted">{posSv(e.pos)}</span>
                {h.kind === 'form' && <span className="xsmall faint"> ← {h.matchedKey}</span>}
                <br />
                <Ja text={sense.ja} className="small ja-gloss" />
                {e.senses.length > 1 && <span className="xsmall faint"> (+{e.senses.length - 1} betydelse{e.senses.length > 2 ? 'r' : ''})</span>}
              </span>
              {!selected && <Icon name="chevron" size={18} />}
            </button>
            {!selected && addable.has(e.id) && (
              <button type="button" className="icon-btn" aria-label={`Lär dig ${e.lemma}`} onClick={() => setSheet({ entry: e, senseId: sense.id })}>
                <Icon name="plus" size={18} />
              </button>
            )}
          </li>
        );
      })}
    </ul>
    {sheet && (sheet.pick ? <SensePickSheet entry={sheet.entry} onClose={() => setSheet(null)} /> : <LearnNowSheet entry={sheet.entry} senseId={sheet.senseId} onClose={() => setSheet(null)} />)}
    </>
  );
}
