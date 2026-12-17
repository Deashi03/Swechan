/**
 * 1.17 (del 3, punkt 12): "Öva på valda ord". New words are learned first, as in a module but without the text;
 * then every chosen word is repeated once. Unfinished rounds are kept (meta `wordPractice`) and continue here.
 */
import { useEffect, useState } from 'react';
import { clearWordPractice, createWordList, finishPracticeLearning, getWordPractice, saveWordPractice, splitChoice, startWordPractice, suggestListName, type WordPractice } from '../../modules/wordPractice';
import { goBack, navigate, type Route } from '../app/router';
import { PageSkeleton } from '../components/Skeleton';
import { toast } from '../components/Toast';
import { SessionSummary } from '../session/SessionSummary';
import { LearnSession } from './LearnSession';
import { ReviewSession } from './ReviewSession';

function backRoute(wp: WordPractice | null): Route {
  return wp?.listId ? { name: 'list', id: wp.listId } : { name: 'dictionary' };
}

function Finished({ wp, answered, first, restart }: { wp: WordPractice; answered: number; first: number; restart: (wp: WordPractice) => void }) {
  const [left, setLeft] = useState<number | null>(null);
  useEffect(() => { void splitChoice(wp.senseIds).then((s) => setLeft(s.fresh.length)); }, [wp]);
  const done = async () => { await clearWordPractice(); navigate(backRoute(wp), { replace: true }); };
  const learned = wp.freshIds.length;
  return (
    <SessionSummary
      title="Bra övat!"
      tiles={[
        ...(learned ? [{ value: learned, label: 'nya ord' }] : []),
        { value: wp.reviewIds.length, label: 'repeterade' },
        ...(answered ? [{ value: Math.round((first / answered) * 100), suffix: '%', label: 'rätt direkt' }] : []),
      ]}
      note={<p className="muted">{learned ? 'De nya orden finns nu i din repetition och kommer igen från i morgon.' : 'Orden kommer igen i den vanliga repetitionen när de behövs.'}{left ? ` ${left} ord i urvalet är kvar att lära in.` : ''}</p>}
      doneLabel={wp.listId ? 'Tillbaka till listan' : 'Tillbaka till ordboken'}
      onDone={() => void done()}
      actions={(
        <>
          {!!left && <button className="btn secondary block" onClick={async () => { const next = await startWordPractice(wp.senseIds, wp.listId); if (next) restart(next); }}>Lär dig {Math.min(left, 10)} ord till</button>}
          {!wp.listId && (
            <button className="btn secondary block" onClick={async () => {
              const list = await createWordList(await suggestListName(), wp.senseIds);
              await clearWordPractice();
              toast(`Sparad som ”${list.name}” under Mina listor`);
              navigate({ name: 'list', id: list.id }, { replace: true });
            }}>Spara orden som lista</button>
          )}
        </>
      )}
    />
  );
}

export function WordPracticeScreen() {
  const [wp, setWp] = useState<WordPractice | null | undefined>(undefined);
  const [round, setRound] = useState(0);
  useEffect(() => { void getWordPractice().then(setWp); }, []);
  if (wp === undefined) return <PageSkeleton />;
  if (wp === null) {
    return (
      <div className="stack">
        <p>Inga ord att öva på just nu. Välj ord i ordboken eller öppna en lista.</p>
        <button className="btn" onClick={() => navigate({ name: 'dictionary' })}>Till ordboken</button>
      </div>
    );
  }
  const leave = () => goBack(backRoute(wp));
  const restart = (next: WordPractice) => { setWp(next); setRound((r) => r + 1); };
  if (wp.phase === 'learn' && wp.learn) {
    return (
      <LearnSession
        key={`learn-${round}`}
        state={wp.learn}
        poolSenseIds={wp.senseIds}
        onSave={async (learn) => { const next = { ...wp, learn }; await saveWordPractice(next); }}
        onExit={leave}
        finishedLabel="Repetera orden"
        onFinished={async () => { const next = await finishPracticeLearning(); if (next) restart(next); }}
      />
    );
  }
  return (
    <ReviewSession
      key={`review-${round}`}
      mode="words"
      words={{ practice: wp, onExit: leave, onFinished: (p, s) => <Finished wp={p} answered={s.answered} first={s.first} restart={restart} /> }}
    />
  );
}
