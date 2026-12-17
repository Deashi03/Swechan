/**
 * Etapp 11 (docs/TRACKS_PLAN_ETAPP11.md, avsnitt 4 och 6): fri studie. Any module can be opened and done. When a
 * module is not the day's recommended module the panel says "Utanför ordningen", and for every module with words
 * in its texts that she has not practised it lists "Rekommenderad före denna": the not-done modules that teach
 * those words, earliest on her path first, with "Gör den här nu".
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { foreWords, recommendedBefore, type BeforeModule, type ForeWord } from '../../content/newWords';
import { getContent } from '../../content/repository';
import { loadTrackPath } from '../../content/trackPathRuntime';
import { outsideOrder } from '../../modules/moduleService';
import { getDb } from '../../storage/db';
import { navigate } from '../app/router';
import { Ja } from '../components/Ja';

const SHOWN = 5;

export type OrderInfo = { outside: boolean; words: ForeWord[]; before: BeforeModule[] };

/** Whether the module is outside the order, its unpractised words and the modules recommended before it. */
export function useOrderInfo(moduleId: string, words?: ForeWord[] | null): OrderInfo | null {
  const [own, setOwn] = useState<ForeWord[] | null>(null);
  useEffect(() => {
    if (words !== undefined) return;
    let alive = true;
    foreWords(moduleId).then((w) => alive && setOwn(w), () => alive && setOwn([]));
    return () => { alive = false; };
  }, [moduleId, words]);
  const list = words === undefined ? own : words;
  const state = useLiveQuery(async () => {
    const outside = await outsideOrder(moduleId);
    const done = new Set((await getDb().moduleProgress.where('status').equals('completed').primaryKeys()) as string[]);
    return { outside, done };
  }, [moduleId]);
  const [path, setPath] = useState<Awaited<ReturnType<typeof loadTrackPath>> | null>(null);
  useEffect(() => { loadTrackPath().then(setPath, () => {}); }, []);
  if (!state || !list || !path) return null;
  const before = recommendedBefore(moduleId, list, state.done, (id) => path.sequenceIndex(id));
  return { outside: state.outside, words: list, before };
}

export function OrderPanel({ info, showWords = false, onGo }: { info: OrderInfo; showWords?: boolean; onGo?: () => void }) {
  const repo = getContent();
  const { outside, words, before } = info;
  if (!outside && !before.length) return null;
  return (
    <section className="card order-panel stack-sm" aria-label={outside ? 'Utanför ordningen' : 'Rekommenderad före denna'}>
      {outside && (
        <div className="stack-xs">
          <strong className="small">Utanför ordningen</strong>
          <p className="xsmall muted" style={{ margin: 0 }}>Det här är inte dagens modul. Du kan göra den ändå: dagens modul och turen mellan vardag och universitet står kvar. När vägen kommer hit hoppas den över.</p>
          <Ja as="p" className="xsmall muted" text="{今日|きょう}のモジュールではありませんが、{学習|がくしゅう}できます。" />
        </div>
      )}
      {showWords && words.length > 0 && (
        <p className="xsmall muted" style={{ margin: 0 }}>Texterna har {words.length} ord som du inte har övat: {words.slice(0, 12).map((w) => w.lemma).join(', ')}{words.length > 12 ? ' …' : ''}. De är streckade och går att trycka på.</p>
      )}
      {before.length > 0 && (
        <div className="stack-xs">
          <strong className="small">Rekommenderad före denna</strong>
          <ul className="list" aria-label="Rekommenderad före denna">
            {before.slice(0, SHOWN).map((b) => (
              <li key={b.moduleId} className="row before-row" style={{ gap: 8 }}>
                <span className="grow small">
                  <strong>{repo.getModule(b.moduleId)?.titleSv ?? b.moduleId}</strong><br />
                  <span className="xsmall muted" lang="sv">{b.words.map((w) => w.lemma).join(', ')}</span>
                </span>
                <button className="btn secondary small" onClick={() => { onGo?.(); navigate({ name: 'learn', id: b.moduleId }); }}>Gör den här nu</button>
              </li>
            ))}
          </ul>
          {before.length > SHOWN && <p className="xsmall faint" style={{ margin: 0 }}>och {before.length - SHOWN} till</p>}
        </div>
      )}
    </section>
  );
}
