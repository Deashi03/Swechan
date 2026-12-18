import { useLiveQuery } from 'dexie-react-hooks';
import { PageSkeleton } from '../components/Skeleton';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { completeStep, getModuleProgress, learnPartWaiting, moduleLock, saveLearnState, startOrResumeLearn } from '../../modules/moduleService';
import type { LearnSessionState } from '../../storage/types';
import { navigate } from '../app/router';
import { useToday } from '../app/hooks';
import { LearnSession } from './LearnSession';

export function ModuleLearnScreen({ id }: { id: string }) {
  const m = getContent().getModule(id);
  const today = useToday();
  const [state, setState] = useState<LearnSessionState | null>(null);
  const loaded = useLiveQuery(async () => ({ p: await getModuleProgress(id), locked: (await moduleLock(id)).locked }), [id]);
  const progress = loaded?.p;
  // 1.6 (etapp 2): the next day part waits until tomorrow when a part was done today.
  const waiting = !!loaded && !!today && learnPartWaiting(progress, today);
  // 1.12 (etapp 9): a locked blandmodul is not started (a link straight to the step leads here).
  const locked = !!loaded?.locked && !state;
  // 1.18.3 (system 7): the session is prepared at once, side by side with the page's own reading of the
  // progress, instead of after it – the first card comes one database round sooner.
  useEffect(() => {
    if (!m || !today || state) return;
    let alive = true;
    void (async () => {
      const [p, lock] = await Promise.all([getModuleProgress(id), moduleLock(id)]);
      if (!alive || lock.locked || learnPartWaiting(p, today)) return;
      const s = await startOrResumeLearn(id);
      if (alive) setState(s);
    })();
    return () => { alive = false; };
  }, [id, m, today, state]);
  if (!m) return <p>Modulen finns inte.</p>;
  if (locked) {
    return (
      <div className="stack">
        <p>Det här är en blandmodul. Den öppnas när du har kommit tillräckligt långt i ämnesspåret som texten bygger på.</p>
        <button className="btn block" onClick={() => navigate({ name: 'module', id })}>Se vad som krävs</button>
      </div>
    );
  }
  if (waiting) {
    return (
      <div className="stack">
        <p>Du har lärt dig dagens tio nya ord i modulen. Nästa del kommer i morgon, så att ingen dag får fler än tio nya ord.</p>
        <button className="btn block" onClick={() => navigate({ name: 'module', id })}>Till modulen</button>
      </div>
    );
  }
  if (!state || !loaded) return <PageSkeleton />;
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
