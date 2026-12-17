/**
 * Swedish text where every word that exists in the dictionary can be tapped
 * to look it up (e.g. words from earlier modules used in a definition).
 * Words not in the dictionary are plain text.
 */
import { useEffect, useMemo, useState } from 'react';
import { onDictionaryIndexReady, readyDictionaryIndex } from '../../dictionary/dictionaryService';
import { segmentText, type SenseLinks } from '../../dictionary/segmentText';
import { useDictionarySheet } from '../dictionary/DictionarySheet';

type Props = {
  text: string;
  className?: string;
  /** Entry ids that should NOT be links (typically the word being taught). */
  exclude?: string[];
  /** Custom handler (inside the dictionary sheet: push instead of replace). `senseId` is set for a noted word. */
  onOpen?: (entryId: string, senseId?: string) => void;
  /** 1.17 del 4: the text's sense notes (word number → sense id or "-"), see segmentText.ts. */
  links?: SenseLinks;
};

export function SvText({ text, className, exclude = [], onOpen, links }: Props) {
  const dict = useDictionarySheet();
  // 1.2: never build the search index in the middle of a word card; until it is ready the text is plain.
  const [index, setIndex] = useState(readyDictionaryIndex);
  useEffect(() => { if (!index) onDictionaryIndexReady(() => setIndex(readyDictionaryIndex())); }, [index]);
  const spans = useMemo(() => (index ? segmentText(text, index, links) : [{ text, isWord: false, entryIds: [] as string[] }]), [text, index, links]);
  return (
    <span lang="sv" className={className}>
      {spans.map((s, i) => {
        const id = s.entryIds[0];
        if (!s.isWord || !id || s.entryIds.some((x) => exclude.includes(x))) return <span key={i}>{s.text}</span>;
        // 1.17 (punkt 7): a form of several headwords is not guessed; the sheet lists them all.
        const many = s.entryIds.length > 1;
        const sense = s.senseId;
        const open = () => {
          if (many) dict.open({ choices: { text: s.text, entryIds: s.entryIds } });
          else if (onOpen) onOpen(id, sense);
          else dict.open(sense ? { senseId: sense } : { entryId: id });
        };
        return (
          <button key={i} type="button" className="word-link lookup" onClick={open} aria-label={`${s.text} – slå upp`}>
            {s.text}
          </button>
        );
      })}
    </span>
  );
}
