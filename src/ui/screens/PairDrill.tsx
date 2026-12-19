/**
 * 1.5 (P7): "Träna paret" – a short practice with two words the learner mixes up: three sentences, each an
 * example of one of them, and the choice between the two. Practice only: nothing is scheduled or logged, so
 * it can be repeated as often as the learner likes. Started from "Ord du blandar ihop" under Repetition.
 */
import { PageSkeleton } from '../components/Skeleton';
import { useEffect, useMemo, useState } from 'react';
import { getContent } from '../../content/repository';
import { genPairDrill } from '../../learning/exercises/generate';
import { endSessionFx, startSessionFx } from '../../feedback/sessionFx';
import { navigate } from '../app/router';
import { ExerciseView } from '../exercises/ExerciseView';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { Icon } from '../components/Icon';

export function PairDrillScreen({ a, b }: { a: string; b: string }) {
  const repo = getContent();
  const [ready, setReady] = useState(false);
  const [index, setIndex] = useState(0);
  const [right, setRight] = useState(0);
  const [round, setRound] = useState(0);
  // 1.19: the drill is a session of its own, so it starts the sound for right and wrong answers itself.
  useEffect(() => { startSessionFx(); return () => endSessionFx(1500); }, []);
  useEffect(() => { void repo.ensureSenses([a, b]).catch(() => undefined).then(() => setReady(true)); }, [a, b, repo]);
  const items = useMemo(() => (ready ? genPairDrill(a, b, repo) : []), [ready, a, b, repo, round]);
  const exit = () => navigate({ name: 'review' });
  if (!ready) return <PageSkeleton />;
  const la = repo.getLex(a)?.entry.lemma ?? a, lb = repo.getLex(b)?.entry.lemma ?? b;
  if (!items.length) {
    return (
      <div className="stack">
        <p>Det finns inga exempelmeningar att träna ”{la}” och ”{lb}” med ännu.</p>
        <button className="btn" onClick={exit}>Tillbaka</button>
      </div>
    );
  }
  const done = index >= items.length;
  return (
    <SessionFrame onExit={exit} exitLabel="Tillbaka till Repetition" progress={index / items.length} stepKey={`${round}-${index}`} menu={false}>
      {done ? (
        <div className="stack" style={{ textAlign: 'center', alignItems: 'center', paddingTop: 'var(--sp-8)' }}>
          <span className="icon-circle" aria-hidden><Icon name="check" size={28} /></span>
          <h2 style={{ margin: 0 }}>{right} av {items.length} rätt</h2>
          <p className="muted small" style={{ margin: 0 }}><span lang="sv">{la}</span> och <span lang="sv">{lb}</span>. Träna igen när du vill; det påverkar inte din repetition.</p>
          <FrameFoot>
            <div className="row" style={{ gap: 'var(--sp-2)' }}>
              <button className="btn secondary grow" onClick={() => { setIndex(0); setRight(0); setRound((r) => r + 1); }}>Träna igen</button>
              <button className="btn grow" onClick={exit}>Klar</button>
            </div>
          </FrameFoot>
        </div>
      ) : (
        <ExerciseView key={`${round}-${index}`} exercise={items[index]!} onDone={(r) => { if (r.outcome === 'first') setRight((n) => n + 1); setIndex((i) => i + 1); }} />
      )}
    </SessionFrame>
  );
}
