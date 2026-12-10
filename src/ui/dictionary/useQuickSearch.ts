import { useEffect, useState } from 'react';
import { onDictionaryIndexReady, quickSearch, readyDictionaryIndex } from '../../dictionary/dictionaryService';
import type { DictionaryHit } from '../../dictionary/searchIndex';

/** 1.2: dictionary hits for `q` without waiting for the search index (see quickSearch). */
export function useQuickSearch(q: string, limit: number): DictionaryHit[] {
  const [, setReady] = useState(() => !!readyDictionaryIndex());
  useEffect(() => { onDictionaryIndexReady(() => setReady(true)); }, []);
  return q.trim() ? quickSearch(q, limit) : [];
}
