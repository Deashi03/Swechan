import { useDeferredValue, useEffect, useMemo, useState } from 'react';
import { onDictionaryIndexReady, quickSearch, readyDictionaryIndex } from '../../dictionary/dictionaryService';
import type { DictionaryHit } from '../../dictionary/searchIndex';

/** 1.2: dictionary hits for `q` without waiting for the search index (see quickSearch). */
/** Hits, marked `pending` while the newest letters are still being searched (nothing to say "no hits" about yet). */
export type QuickHits = DictionaryHit[] & { pending?: boolean };
export function useQuickSearch(q: string, limit: number): QuickHits {
  const [ready, setReady] = useState(() => !!readyDictionaryIndex());
  useEffect(() => { onDictionaryIndexReady(() => setReady(true)); }, []);
  // 1.18.3 (system 4): the letters in the box are drawn at once; the hits follow in a render React may
  // interrupt, so typing never waits for the search. An emptied box empties the hits at once.
  const deferred = useDeferredValue(q);
  const query = q.trim() ? deferred : '';
  const hits: QuickHits = useMemo(() => (query.trim() ? quickSearch(query, limit) : []), [query, limit, ready]); // eslint-disable-line react-hooks/exhaustive-deps
  return q === deferred ? hits : Object.assign([...hits], { pending: true });
}
