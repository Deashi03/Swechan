/**
 * 1.18 (del 2, Q8): "Öva de här en gång till" – the words that went wrong in the pass, once more each, as a
 * choice exercise. Practice only, like Träna paret: nothing is scheduled or logged. And R9: the records a pass beat.
 */
import { ensureBank } from '../../content/sentenceBank';
import { useEffect, useMemo, useState } from 'react';
import { getContent } from '../../content/repository';
import { generateExercise } from '../../learning/exercises/generate';
import type { ExerciseInstance } from '../../learning/exercises/types';
import { checkRecords } from '../../rewards/records';
import { endSessionFx, startSessionFx } from '../../feedback/sessionFx';
import { navigate, leaveTo } from '../app/router';
import { ExerciseView } from '../exercises/ExerciseView';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { PageSkeleton } from '../components/Skeleton';
import { Icon } from '../components/Icon';
import { Applause } from '../avatar/Avatar';

const KEY = 'swechan.missed';
export function startMissedDrill(senseIds: string[]) {
  try { sessionStorage.setItem(KEY, JSON.stringify(senseIds)); } catch { /* private mode */ }
  navigate({ name: 'missedDrill' });
}

export function MissedDrillScreen() {
  const repo = getContent();
  const ids = useMemo<string[]>(() => { try { return JSON.parse(sessionStorage.getItem(KEY) ?? '[]') as string[]; } catch { return []; } }, []);
  const [ready, setReady] = useState(false);
  const [index, setIndex] = useState(0);
  const [right, setRight] = useState(0);
  // 1.19: the drill is a session of its own, so it starts the sound for right and wrong answers itself.
  useEffect(() => { startSessionFx(); return () => endSessionFx(1500); }, []);
  useEffect(() => { void Promise.all([repo.ensureSenses(ids), ensureBank(repo, ids)]).catch(() => undefined).then(() => setReady(true)); }, [ids, repo]);
  const items = useMemo(() => (ready ? ids.map((id, i) => generateExercise(i % 2 ? 'meaning_choice' : 'reverse_choice', id, { repo, poolSenseIds: ids, seed: 77 + i, canListen: false })).filter((x): x is ExerciseInstance => !!x) : []), [ready, ids, repo]);
  const exit = () => leaveTo({ name: 'review' });
  if (!ready) return <PageSkeleton />;
  const done = index >= items.length;
  return (
    <SessionFrame onExit={exit} exitLabel="Tillbaka till Repetition" progress={items.length ? index / items.length : 1} stepKey={index} menu={false}>
      {done ? (
        <div className="stack drill-done" style={{ textAlign: 'center', alignItems: 'center', paddingTop: 'var(--sp-8)' }}>
          <span className="icon-circle" aria-hidden><Icon name="check" size={28} /></span>
          <h2 style={{ margin: 0 }}>{right} av {items.length} rätt</h2>
          {items.length > 0 && right === items.length && <Applause />}
          <p className="muted small" style={{ margin: 0 }}>Det här påverkar inte din repetition. Orden kommer igen när de behövs.</p>
          <FrameFoot><button className="btn block" onClick={exit}>Klar</button></FrameFoot>
        </div>
      ) : (
        <ExerciseView key={index} exercise={items[index]!} onDone={(r) => { if (r.outcome === 'first') setRight((n) => n + 1); setIndex((i) => i + 1); }} />
      )}
    </SessionFrame>
  );
}

/** R9: the records this pass beat, once. */
export function RecordLines({ run, answered, first }: { run: number; answered: number; first: number }) {
  const [lines, setLines] = useState<string[] | null>(null);
  useEffect(() => { if (lines === null) void checkRecords({ bestRun: run, answered, first }).then(setLines, () => setLines([])); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  if (!lines?.length) return null;
  return (
    <div className="record-lines" role="status">
      {lines.map((l) => <div key={l} className="record-line"><Icon name="trophy" size={16} /> <strong>Nytt rekord!</strong> {l}</div>)}
    </div>
  );
}
