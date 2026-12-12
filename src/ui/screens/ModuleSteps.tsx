import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { completeStep, getModuleProgress, learnPartWaiting, saveLearnState, startOrResumeLearn } from '../../modules/moduleService';
import type { LearnSessionState } from '../../storage/types';
import { navigate } from '../app/router';
import { useToday } from '../app/hooks';
import { LearnSession } from './LearnSession';

export function ModuleLearnScreen({ id }: { id: string }) {
  const m = getContent().getModule(id);
  const today = useToday();
  const [state, setState] = useState<LearnSessionState | null>(null);
  const loaded = useLiveQuery(async () => ({ p: await getModuleProgress(id) }), [id]);
  const progress = loaded?.p;
  // 1.6 (etapp 2): the next day part waits until tomorrow when a part was done today.
  const waiting = !!loaded && !!today && learnPartWaiting(progress, today);
  useEffect(() => { if (m && loaded && today && !waiting && !state) startOrResumeLearn(id).then(setState); }, [id, m, loaded, today, waiting, state]);
  if (!m) return <p>Modulen finns inte.</p>;
  if (waiting) {
    return (
      <div className="stack">
        <p>Du har lärt dig dagens tio nya ord i modulen. Nästa del kommer i morgon, så att ingen dag får fler än tio nya ord.</p>
        <button className="btn block" onClick={() => navigate({ name: 'module', id })}>Till modulen</button>
      </div>
    );
  }
  if (!state || !loaded) return <p className="muted">Laddar…</p>;
  const alreadyDone = progress?.steps.learn === 'completed';
  const parts = progress?.learnParts;
  const morePartsAfterThis = !alreadyDone && !!parts && parts.index < parts.parts.length - 1;
  return (
    <LearnSession
      state={state}
      poolSenseIds={m.words.map((w) => w.senseId)}
      onSave={(s) => saveLearnState(id, s)}
      onExit={() => navigate({ name: 'module', id })}
      finishedLabel={morePartsAfterThis ? 'Klart för i dag – nästa del i morgon' : 'Vidare till läsningen'}
      onFinished={async () => {
        if (!alreadyDone) await completeStep(id, 'learn');
        navigate(morePartsAfterThis ? { name: 'module', id } : { name: 'read', id }, { replace: true });
      }}
    />
  );
}
