import { useEffect, useState } from 'react';
import { PageSkeleton } from '../components/Skeleton';
import { finishPersonalLearn, savePersonalLearn, startOrResumePersonalLearn } from '../../modules/savedWords';
import { navigate, leaveTo } from '../app/router';
import { LearnSession } from './LearnSession';

type PL = Awaited<ReturnType<typeof startOrResumePersonalLearn>>;

export function PersonalLearnScreen() {
  const [pl, setPl] = useState<PL | undefined>(undefined);
  useEffect(() => { startOrResumePersonalLearn().then(setPl); }, []);
  if (pl === undefined) return <PageSkeleton />;
  if (pl === null) return <div className="stack"><p>Inga ord i kön.</p><button className="btn" onClick={() => navigate({ name: 'review' })}>Tillbaka</button></div>;
  return (
    <LearnSession
      state={pl.learn}
      poolSenseIds={pl.senseIds}
      onSave={(learn) => savePersonalLearn({ ...pl, learn })}
      onExit={() => leaveTo({ name: 'review' })}
      finishedLabel="Klar"
      // 1.21: the words go into the review when the last exercise is done, not when the button is pressed.
      onComplete={() => void finishPersonalLearn()}
      onFinished={async () => { await finishPersonalLearn(); leaveTo({ name: 'review' }); }}
    />
  );
}
