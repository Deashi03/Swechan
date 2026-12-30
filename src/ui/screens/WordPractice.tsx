/**
 * 1.17 (del 3, punkt 12): "Öva på valda ord". New words are learned first, as in a module but without the text;
 * then every chosen word is repeated once. Unfinished rounds are kept (meta `wordPractice`) and continue here.
 */
import { useEffect, useState } from 'react';
import { useLiveQuery } from 'dexie-react-hooks';
import { getContent } from '../../content/repository';
import { clearWordPractice, commitLearnedWords, createWordList, finishPracticeLearning, getWordPractice, saveWordPractice, splitChoice, startWordPractice, suggestListName, type WordPractice } from '../../modules/wordPractice';
import { getDb } from '../../storage/db';
import { Icon } from '../components/Icon';
import { goBack, leaveTo, type Route } from '../app/router';
import { PageSkeleton } from '../components/Skeleton';
import { toast } from '../components/Toast';
import { SessionSummary } from '../session/SessionSummary';
import { LearnSession } from './LearnSession';
import { ReviewSession } from './ReviewSession';

function backRoute(wp: WordPractice | null): Route {
  return wp?.listId ? { name: 'list', id: wp.listId } : { name: 'dictionary' };
}

/**
 * 1.21 (förslag 15): the words of the round, each with how it went: right at once, or missed at least once
 * (from the answers logged since the round started).
 */
function RoundWords({ wp }: { wp: WordPractice }) {
  const repo = getContent();
  const ids = [...new Set([...wp.freshIds, ...wp.reviewIds])];
  const missed = useLiveQuery(async () => {
    const events = await getDb().reviewEvents.where('senseId').anyOf(ids).toArray();
    return new Set(events.filter((e) => e.at >= wp.startedAt && !e.correct).map((e) => e.senseId));
  }, [ids.join('|'), wp.startedAt]);
  if (!missed) return null;
  return (
    <ul className="list card round-words" style={{ padding: '0 12px' }} aria-label="Orden i rundan">
      {ids.map((id) => {
        const ref = repo.getLex(id);
        if (!ref) return null;
        const bad = missed.has(id);
        return (
          <li key={id} className="row" style={{ gap: 8, padding: '8px 0' }}>
            <span className={`icon-circle${bad ? '' : ' done'}`} aria-hidden><Icon name={bad ? 'review' : 'check'} size={16} /></span>
            <strong className="grow" lang="sv">{ref.entry.lemma}</strong>
            <span className="xsmall muted">{bad ? 'missad minst en gång' : 'rätt direkt'}</span>
          </li>
        );
      })}
    </ul>
  );
}

function Finished({ wp, answered, first, restart }: { wp: WordPractice; answered: number; first: number; restart: (wp: WordPractice) => void }) {
  const [left, setLeft] = useState<number | null>(null);
  useEffect(() => { void splitChoice(wp.senseIds).then((s) => setLeft(s.fresh.length)); }, [wp]);
  const done = async () => { await clearWordPractice(); leaveTo(backRoute(wp)); };
  const learned = wp.freshIds.length;
  return (
    <SessionSummary
      title="Bra övat!"
      tiles={[
        ...(learned ? [{ value: learned, label: 'nya ord' }] : []),
        { value: wp.reviewIds.length, label: 'repeterade' },
        ...(answered ? [{ value: Math.round((first / answered) * 100), suffix: '%', label: 'rätt direkt' }] : []),
      ]}
      note={<><RoundWords wp={wp} /><p className="muted">{learned ? 'De nya orden finns nu i din repetition och kommer igen från i morgon.' : 'Orden kommer igen i den vanliga repetitionen när de behövs.'}{left ? ` ${left} ord i urvalet är kvar att lära in.` : ''}</p></>}
      doneLabel={wp.listId ? 'Tillbaka till listan' : 'Tillbaka till ordboken'}
      onDone={() => void done()}
      actions={(
        <>
          {!!left && <button className="btn secondary block" onClick={async () => { const next = await startWordPractice(wp.senseIds, wp.listId); if (next) restart(next); }}>Lär dig {Math.min(left, 10)} ord till</button>}
          {!wp.listId && !(wp.wanted && wp.senseIds.length === 1) && (
            <button className="btn secondary block" onClick={async () => {
              const list = await createWordList(await suggestListName(), wp.senseIds);
              await clearWordPractice();
              toast(`Sparad som ”${list.name}” under Mina listor`);
              leaveTo({ name: 'list', id: list.id });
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
        <button className="btn" onClick={() => leaveTo({ name: 'dictionary' })}>Till ordboken</button>
      </div>
    );
  }
  // 1.21 (förslag 7): leaving in the middle keeps the words that are learned so far.
  const leave = () => { void commitLearnedWords().finally(() => goBack(backRoute(wp))); };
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
        // 1.21 (förslag 7): the cards are made when the last exercise is done, not when the button is pressed.
        onComplete={() => void finishPracticeLearning()}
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
