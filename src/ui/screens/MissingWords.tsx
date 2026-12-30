/**
 * 1.21 (förslag 5, produktägaren 30 december: "som i japanskan-appen"): Ord som saknas. Words that are not in the
 * dictionary are written down here, one per row. "Kopiera och radera" puts the list on the clipboard, with what to
 * do with it and the modules that are finished, and empties it. Pasted in the Claude project, the words are added
 * to the dictionary in a later version; the app then puts them in "Ord jag vill kunna".
 */
import { useEffect, useRef, useState } from 'react';
import { completedModuleIds, getMissingText, markMissingSent, missingLines, missingWordsMessage, MISSING_MAX, restoreMissing, setMissingText } from '../../learning/missingWords';
import { WANTED_LIST_NAME } from '../../modules/wordPractice';
import { goBack } from '../app/router';
import { PageHeader } from '../components/PageHeader';
import { PageSkeleton } from '../components/Skeleton';

export function MissingWordsScreen() {
  const [text, setText] = useState<string | null>(null);
  const [undo, setUndo] = useState<string[] | null>(null);
  const [error, setError] = useState(false);
  const dirty = useRef(false);
  useEffect(() => { void getMissingText().then(setText); }, []);
  // Saved a moment after the last key, and when the page is left.
  const latest = useRef('');
  latest.current = text ?? '';
  useEffect(() => {
    if (!dirty.current || text === null) return;
    const t = setTimeout(() => { dirty.current = false; void setMissingText(text); }, 500);
    return () => clearTimeout(t);
  }, [text]);
  useEffect(() => () => { if (dirty.current) void setMissingText(latest.current); }, []);
  if (text === null) return <PageSkeleton />;
  const words = missingLines(text);

  const copyAndClear = async () => {
    if (!words.length) return;
    try {
      await navigator.clipboard.writeText(missingWordsMessage(words, await completedModuleIds()));
    } catch {
      setError(true);
      return;
    }
    setError(false);
    dirty.current = false;
    await markMissingSent(words);
    setUndo(words);
    setText('');
  };

  return (
    <div className="stack">
      <PageHeader title="Ord som saknas" onBack={() => goBack({ name: 'dictionary' })} backLabel="Tillbaka till ordboken" />
      <p className="small muted" style={{ margin: 0 }}>
        Skriv upp ord som inte finns i ordboken, ett per rad. Tryck sedan på ”Kopiera och radera” och skicka texten till Jonathan.
        När orden har lagts in i ordboken hamnar de i {WANTED_LIST_NAME}. {words.length > 0 && <strong>{words.length} ord just nu.</strong>}
      </p>
      <textarea
        className="input note-input"
        rows={6}
        lang="sv"
        maxLength={MISSING_MAX}
        placeholder="Ett ord per rad. Svenska, japanska eller en kort beskrivning går bra."
        aria-label="Ord som saknas i ordboken"
        value={text}
        spellCheck={false}
        autoCapitalize="none"
        onChange={(e) => { dirty.current = true; setUndo(null); setText(e.target.value); }}
      />
      <button type="button" className="btn block" disabled={!words.length} onClick={() => void copyAndClear()}>Kopiera och radera</button>
      {error && <div className="card tint-warning small" role="alert">Det gick inte att kopiera. Listan är kvar: markera texten och kopiera den för hand.</div>}
      {undo && (
        <div className="card row small" role="status" style={{ gap: 8 }}>
          <span className="grow">Kopierat. Listan är tömd.</span>
          <button type="button" className="btn secondary small" onClick={async () => { await restoreMissing(undo); setText(undo.join('\n')); setUndo(null); }}>Ångra</button>
        </div>
      )}
    </div>
  );
}
