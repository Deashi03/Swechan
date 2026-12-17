/**
 * 1.7 (etapp 4): the sheet of a coming module on the path. It shows what the module holds, the words in its
 * text that the learner has not learned yet ("Förhandsord"), and lets her do it now or put it in Min kö.
 * The path itself does not change: it continues where she was.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { foreWords, type ForeWord } from '../../content/newWords';
import { getContent } from '../../content/repository';
import type { TrackPath } from '../../content/tracks';
import { addToModuleQueue, getModuleQueue } from '../../modules/moduleQueue';
import type { PathStep } from '../../modules/pathWindow';
import { navigate } from '../app/router';
import { Art } from '../art/LazyArt';
import { BottomSheet } from '../components/BottomSheet';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { toast } from '../components/Toast';
import { MixedPanel, mixedClasses, useMixedState } from './MixedPanel';
import { OrderPanel, useOrderInfo } from './OrderPanel';
import { inDaysSv } from './PathView';

const NUM_SV = ['inga', 'ett', 'två', 'tre', 'fyra', 'fem', 'sex', 'sju', 'åtta', 'nio', 'tio'];

export function ModuleSheet({ step, path, newWords, onClose }: { step: PathStep; path: TrackPath; newWords: number; onClose: () => void }) {
  const m = getContent().getModule(step.moduleId);
  const place = path.placeOf(step.moduleId);
  const [words, setWords] = useState<ForeWord[] | null | 'error'>(null);
  useEffect(() => {
    let alive = true;
    setWords(null);
    foreWords(step.moduleId).then((w) => alive && setWords(w), () => alive && setWords('error'));
    return () => { alive = false; };
  }, [step.moduleId]);
  const queued = useLiveQuery(async () => (await getModuleQueue()).includes(step.moduleId), [step.moduleId]);
  const mixed = useMixedState(step.moduleId);
  const locked = !!mixed?.locked;
  const order = useOrderInfo(step.moduleId, Array.isArray(words) ? words : null);
  if (!m) return null;
  const count = Array.isArray(words) ? words.length : 0;

  return (
    <BottomSheet title={m.titleSv} onClose={onClose}>
      <div className="stack module-sheet">
        <div className="row" style={{ gap: 14 }}>
          <span className={`path-node sheet-art ${step.systemId ?? 'other'}${mixed ? ` mixed ${mixedClasses(path, m.id)}` : ''}`} aria-hidden><Art id={m.id} size={52} /></span>
          <div className="grow">
            <h2 style={{ margin: 0 }}>{m.titleSv}</h2>
            {place && <div className="small muted row" style={{ gap: 6 }}><span className={`path-dot ${place.systemId}`} />{place.systemTitle} · {place.trackTitle}</div>}
          </div>
        </div>
        <div className="row wrap" style={{ gap: 8 }}>
          <span className="chip">Nivå {m.level}</span>
          <span className="chip">{newWords} nya ord</span>
          {step.inDays !== undefined && <span className="chip">{inDaysSv(step.inDays)}</span>}
        </div>
        {mixed && <MixedPanel moduleId={m.id} state={mixed} />}
        <div className="stack-sm">
          <h3 style={{ margin: 0 }}>Förhandsord</h3>
          {words === null && <p className="small muted" style={{ margin: 0 }}>Läser texten …</p>}
          {words === 'error' && <p className="small muted" style={{ margin: 0 }}>Texten kunde inte laddas just nu.</p>}
          {Array.isArray(words) && count === 0 && <p className="small muted" style={{ margin: 0 }}>Texten innehåller inga ord som du inte har lärt dig än.</p>}
          {Array.isArray(words) && count > 0 && (
            <>
              <p className="small muted" style={{ margin: 0 }}>
                Gör du modulen redan nu möter du {count <= 10 ? NUM_SV[count] : count} {count === 1 ? 'ord' : 'ord'} som du inte har lärt dig än. De är streckade i texten och går att trycka på.
              </p>
              <ul className="fore-words" aria-label="Förhandsord">
                {words.map((w) => (
                  <li key={w.entryId} className="fore-word" lang="sv"><strong>{w.lemma}</strong> <Ja text={w.ja} className="small" /></li>
                ))}
              </ul>
            </>
          )}
        </div>
        {order && <OrderPanel info={order} onGo={onClose} />}
        <button className="btn block" disabled={locked} onClick={() => { onClose(); navigate({ name: 'learn', id: m.id }); }}>{locked ? <><Icon name="lock" size={16} /> Låst tills kraven är nådda</> : 'Gör den här nu'}</button>
        <button
          className="btn secondary block"
          disabled={!!queued || locked}
          onClick={async () => { await addToModuleQueue(m.id); toast('Modulen ligger i Min kö'); onClose(); }}
        >
          {queued ? 'Ligger i Min kö' : 'Lägg i Min kö'}
        </button>
        <p className="xsmall faint" style={{ textAlign: 'center', margin: 0 }}>Stigen fortsätter där du var.</p>
      </div>
    </BottomSheet>
  );
}
