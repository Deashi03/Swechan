/**
 * Swedish text where every word that exists in the dictionary can be tapped
 * to look it up (e.g. words from earlier modules used in a definition).
 * Words not in the dictionary are plain text.
 */
import { useEffect, useMemo, useState } from 'react';
import { onDictionaryIndexReady, readyDictionaryIndex } from '../../dictionary/dictionaryService';
import { segmentText } from '../../dictionary/segmentText';
import { useDictionarySheet } from '../dictionary/DictionarySheet';

type Props = {
  text: string;
  className?: string;
  /** Entry ids that should NOT be links (typically the word being taught). */
  exclude?: string[];
  /** Custom handler (inside the dictionary sheet: push instead of replace). */
  onOpen?: (entryId: string) => void;
};

export function SvText({ text, className, exclude = [], onOpen }: Props) {
  const dict = useDictionarySheet();
  // 1.2: never build the search index in the middle of a word card; until it is ready the text is plain.
  const [index, setIndex] = useState(readyDictionaryIndex);
  useEffect(() => { if (!index) onDictionaryIndexReady(() => setIndex(readyDictionaryIndex())); }, [index]);
  const spans = useMemo(() => (index ? segmentText(text, index) : [{ text, isWord: false, entryIds: [] as string[] }]), [text, index]);
  return (
    <span lang="sv" className={className}>
      {spans.map((s, i) => {
        const id = s.entryIds[0];
        if (!s.isWord || !id || s.entryIds.some((x) => exclude.includes(x))) return <span key={i}>{s.text}</span>;
        // 1.17 (punkt 7): a form of several headwords is not guessed; the sheet lists them all.
        const many = s.entryIds.length > 1;
        return (
          <button key={i} type="button" className="word-link lookup" onClick={() => (many ? dict.open({ choices: { text: s.text, entryIds: s.entryIds } }) : onOpen ? onOpen(id) : dict.open({ entryId: id }))} aria-label={`${s.text} – slå upp`}>
            {s.text}
          </button>
        );
      })}
    </span>
  );
}
