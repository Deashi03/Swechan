/**
 * 1.17 (del 3, punkt 12): the bar above the tab bar while words are being chosen in the dictionary:
 * how many are chosen, "Öva på valda ord" and "Spara som lista" (or "Spara listan" when a saved list is edited).
 */
import { useState } from 'react';
import { createWordList, LIST_NAME_MAX, practiseNow, startWordPractice, suggestListName, updateWordList } from '../../modules/wordPractice';
import { navigate } from '../app/router';
import { BottomSheet } from '../components/BottomSheet';
import { toast } from '../components/Toast';
import { stopSelecting, useSelection } from './selection';

/** A sheet with one text field for the name of a list. */
export function ListNameSheet({ title, initial, okLabel, onSave, onClose }: { title: string; initial: string; okLabel: string; onSave: (name: string) => Promise<void> | void; onClose: () => void }) {
  const [name, setName] = useState(initial);
  return (
    <BottomSheet title={title} onClose={onClose}>
      <form className="stack" onSubmit={async (e) => { e.preventDefault(); await onSave(name); }}>
        <label className="stack-sm">
          <span className="small muted">Listans namn</span>
          <input className="input" value={name} maxLength={LIST_NAME_MAX} onChange={(e) => setName(e.target.value)} aria-label="Listans namn" autoFocus />
        </label>
        <button className="btn block" type="submit">{okLabel}</button>
      </form>
    </BottomSheet>
  );
}

export function SelectionBar() {
  const sel = useSelection();
  const [naming, setNaming] = useState<string | null>(null);
  if (!sel.active) return null;
  const n = sel.ids.length;
  const practise = async () => {
    // 1.21: words chosen without a list are collected in "Ord jag vill kunna".
    const wp = sel.listId ? await startWordPractice(sel.ids, sel.listId) : await practiseNow(sel.ids);
    if (!wp) { toast('Orden kan inte övas: de är borttagna ur repetitionen'); return; }
    stopSelecting();
    navigate({ name: 'wordPractice' });
  };
  const save = async () => {
    if (sel.listId) {
      await updateWordList(sel.listId, { senseIds: sel.ids });
      const id = sel.listId;
      stopSelecting();
      toast('Listan är sparad');
      navigate({ name: 'list', id });
      return;
    }
    setNaming(await suggestListName());
  };
  // The name sheet is drawn beside the bar, not inside it: the bar's layer is below the tab bar's.
  return (
    <>
    <div className="select-bar" role="region" aria-label="Valda ord">
      <div className="select-bar-row">
        <strong className="grow" aria-live="polite">{n === 0 ? 'Tryck på orden du vill välja' : `${n} ${n === 1 ? 'ord valt' : 'ord valda'}`}</strong>
        <button type="button" className="btn ghost small" onClick={stopSelecting}>Avbryt</button>
      </div>
      <div className="select-bar-row">
        <button type="button" className="btn small grow" disabled={n === 0} onClick={() => void practise()}>Öva på valda ord</button>
        <button type="button" className="btn secondary small grow" disabled={n === 0} onClick={() => void save()}>{sel.listId ? 'Spara listan' : 'Spara som lista'}</button>
      </div>
    </div>
      {naming !== null && (
        <ListNameSheet
          title="Spara som lista"
          initial={naming}
          okLabel="Spara i Mina listor"
          onClose={() => setNaming(null)}
          onSave={async (name) => {
            const list = await createWordList(name, sel.ids);
            setNaming(null);
            stopSelecting();
            toast(`”${list.name}” finns nu under Mina listor`);
            navigate({ name: 'list', id: list.id });
          }}
        />
      )}
    </>
  );
}
