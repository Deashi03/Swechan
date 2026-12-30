/**
 * 1.21 (förslag 3 och 4): the sheet behind the plus of a search hit, and behind a word with several meanings while
 * words are chosen. It shows the meanings of the word, so that the right one is practised (until 1.21 the first
 * meaning was taken), and starts the practice at once: produktägaren 30 december, "orden ska som huvudregel övas
 * så fort hon lägger till dem".
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import type { LexEntry } from '../../content/repository';
import { excludedSet } from '../../learning/excluded';
import { addToWanted, practiseNow, WANTED_LIST_NAME } from '../../modules/wordPractice';
import { getDb } from '../../storage/db';
import { navigate } from '../app/router';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { toast } from '../components/Toast';
import { toggleSelected, useSelection } from './selection';

/** Starts the practice of the senses now; they are put in the standing list first. */
export async function learnNow(senseIds: string[]): Promise<void> {
  const wp = await practiseNow(senseIds);
  if (!wp) { toast('Ordet kan inte övas: det är borttaget ur repetitionen'); return; }
  navigate({ name: 'wordPractice' });
}

function SenseRows({ entry, picked, toggle, known }: { entry: LexEntry; picked: string[]; toggle: (id: string) => void; known: Set<string> }) {
  return (
    <ul className="list card" style={{ padding: '0 12px' }} aria-label={`Betydelser av ${entry.lemma}`}>
      {entry.senses.map((s, i) => {
        const on = picked.includes(s.id);
        return (
          <li key={s.id}>
            <button type="button" className="list-item" aria-pressed={on} onClick={() => toggle(s.id)}>
              <span className={`pick-mark${on ? ' on' : ''}`} aria-hidden>{on && <Icon name="check" size={14} />}</span>
              <span className="grow" style={{ textAlign: 'left' }}>
                {entry.senses.length > 1 && <span className="xsmall muted">{i + 1}. {s.labelSv ?? ''} </span>}
                <Ja text={s.ja} className="ja-gloss" />
              </span>
              {known.has(s.id) && <span className="badge">i repetition</span>}
            </button>
          </li>
        );
      })}
    </ul>
  );
}

/** Which of the senses already have a review card. */
function useKnown(entry: LexEntry): Set<string> {
  const ids = entry.senses.map((s) => s.id);
  return useLiveQuery(async () => {
    const cards = await getDb().cards.bulkGet(ids);
    return new Set(ids.filter((_, i) => !!cards[i]));
  }, [entry.id], new Set<string>());
}

/** The plus of a search hit: choose the meaning, then "Lär dig ordet nu" (or only put it in the list). */
export function LearnNowSheet({ entry, senseId, onClose }: { entry: LexEntry; senseId?: string; onClose: () => void }) {
  const known = useKnown(entry);
  const excluded = useLiveQuery(() => excludedSet(), [], new Set<string>());
  const [picked, setPicked] = useState<string[]>([senseId ?? entry.senses[0]!.id]);
  const toggle = (id: string) => setPicked((p) => (p.includes(id) ? p.filter((x) => x !== id) : [...p, id]));
  const usable = picked.filter((id) => !excluded.has(id));
  return (
    <BottomSheet title={entry.lemma} onClose={onClose}>
      <div className="stack">
        {entry.senses.length > 1 && <p className="small muted" style={{ margin: 0 }}>Ordet har {entry.senses.length} betydelser. Välj den du vill kunna.</p>}
        <SenseRows entry={entry} picked={picked} toggle={toggle} known={known} />
        <button type="button" className="btn block" disabled={!usable.length} onClick={async () => { onClose(); await learnNow(usable); }}>Lär dig ordet nu</button>
        <button type="button" className="btn secondary block" disabled={!usable.length} onClick={async () => { await addToWanted(usable); onClose(); toast(`”${entry.lemma}” finns nu i ${WANTED_LIST_NAME}`); }}>Lägg bara till i listan</button>
      </div>
    </BottomSheet>
  );
}

/** While words are chosen ("Välj"): the meanings of a word with several, each chosen on its own. */
export function SensePickSheet({ entry, onClose }: { entry: LexEntry; onClose: () => void }) {
  const sel = useSelection();
  const known = useKnown(entry);
  return (
    <BottomSheet title={entry.lemma} onClose={onClose}>
      <div className="stack">
        <p className="small muted" style={{ margin: 0 }}>Ordet har {entry.senses.length} betydelser. Välj dem du vill öva på.</p>
        <SenseRows entry={entry} picked={sel.ids} toggle={toggleSelected} known={known} />
        <button type="button" className="btn block" onClick={onClose}>Klar</button>
      </div>
    </BottomSheet>
  );
}
