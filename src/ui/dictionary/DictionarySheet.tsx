import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import { getContent } from '../../content/repository';
import { warmDictionaryIndex } from '../../dictionary/dictionaryService';
import { useQuickSearch } from './useQuickSearch';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { EntryView } from './EntryView';
import { EntryGate } from '../app/useSenses';
import { SearchResults } from './SearchResults';

/** 1.17 (punkt 7): `choices` = a text form of several headwords; the sheet lists them instead of guessing one. */
type OpenArg = { senseId?: string; entryId?: string; query?: string; choices?: { text: string; entryIds: string[] } };
type Ctx = { open: (arg?: OpenArg) => void };
const DictCtx = createContext<Ctx>({ open: () => {} });
export const useDictionarySheet = () => useContext(DictCtx);

/**
 * Global dictionary overlay. Opening it never navigates away: the current
 * screen (exercise, reading text) stays mounted underneath with all state.
 */
export function DictionarySheetProvider({ children }: { children: ReactNode }) {
  const [stack, setStack] = useState<OpenArg[] | null>(null);
  const open = useCallback((arg: OpenArg = {}) => setStack([arg]), []);
  const close = useCallback(() => setStack(null), []);
  const value = useMemo(() => ({ open }), [open]);
  const top = stack?.[stack.length - 1];
  return (
    <DictCtx.Provider value={value}>
      {children}
      {stack && top && (
        <BottomSheet
          title="Ordbok"
          onClose={close}
          headerExtra={stack.length > 1 ? <button className="icon-btn" aria-label="Tillbaka" onClick={() => setStack((s) => (s && s.length > 1 ? s.slice(0, -1) : s))}><Icon name="back" /></button> : null}
        >
          <SheetContent arg={top} push={(a) => setStack((s) => [...(s ?? []), a])} />
        </BottomSheet>
      )}
    </DictCtx.Provider>
  );
}

function SheetContent({ arg, push }: { arg: OpenArg; push: (a: OpenArg) => void }) {
  const repo = getContent();
  const [q, setQ] = useState(arg.query ?? '');
  useEffect(() => { warmDictionaryIndex(); }, []);
  const hits = useQuickSearch(q, 30);
  // Kvalitetsplanen A4b: the full entry is loaded on demand.
  const entryId = arg.entryId ?? (arg.senseId ? repo.getLex(arg.senseId)?.entry.id : undefined);
  if (entryId && repo.getLexEntry(entryId)) {
    return <EntryGate entryId={entryId}>{(entry) => <EntryView entry={entry} focusSenseId={arg.senseId} onOpenSense={(senseId) => push({ senseId })} inSheet />}</EntryGate>;
  }
  if (arg.choices) {
    const hits = arg.choices.entryIds.map((id) => ({ entryId: id, kind: 'form' as const, matchedKey: arg.choices!.text.toLowerCase(), quality: 0 as const }));
    return (
      <div className="stack">
        <p className="small muted" style={{ margin: 0 }}>”{arg.choices.text}” kan vara flera ord. Välj det som passar i meningen.</p>
        <SearchResults hits={hits} onOpen={(entryId, senseId) => push({ entryId, senseId })} />
      </div>
    );
  }
  return (
    <div className="stack">
      <input className="input search" placeholder="Sök på svenska eller japanska" value={q} onChange={(e) => setQ(e.target.value)} autoFocus aria-label="Sök i ordboken" autoCapitalize="off" autoCorrect="off" spellCheck={false} />
      {q.trim() && <SearchResults hits={hits} onOpen={(entryId, senseId) => push({ entryId, senseId })} />}
      {arg.query && !hits.length && <p className="muted small">Ordet finns ännu inte i Swechans ordbok.</p>}
    </div>
  );
}
