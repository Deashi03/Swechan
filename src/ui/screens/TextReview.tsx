/**
 * 1.6 (etapp 3): the daily text review – an earlier module's text, read again, with three of its questions.
 * The words the learner has had trouble with in the review lately are highlighted in the text. The answers are
 * saved, but they never change when a word comes back in the word review.
 */
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { answerTextReview, ensureTextReview, getTextReview } from '../../daily/textReview';
import { todayStudyDate } from '../../lib/clock';
import type { TextReviewRecord } from '../../storage/types';
import { navigate } from '../app/router';
import { useModuleBody } from '../app/useModuleBody';
import { TogetherAvatar } from '../avatar/Avatar';
import { Icon } from '../components/Icon';
import { LessonLoadError, Questions, ReadingText } from './ReadStep';

export function TextReviewScreen() {
  const [rec, setRec] = useState<TextReviewRecord | null | undefined>(undefined);
  useEffect(() => { ensureTextReview().then((r) => setRec(r ?? null)); }, []);
  if (rec === undefined) return <PageSkeleton />;
  if (rec === null) {
    return (
      <div className="stack">
        <p>Ingen text att repetera i dag. Textrepetitionen kommer efter dagens ordrepetition, när du har läst minst en modul klart.</p>
        <button className="btn block" onClick={() => navigate({ name: 'home' })}>Till startsidan</button>
      </div>
    );
  }
  return <TextReviewBody initial={rec} />;
}

function TextReviewBody({ initial }: { initial: TextReviewRecord }) {
  const repo = getContent();
  const meta = repo.getModule(initial.moduleId);
  const { body, error, retry } = useModuleBody(initial.moduleId);
  const live = useLiveQuery(async () => getTextReview(await todayStudyDate()), []);
  const rec = live?.date === initial.date ? live : initial;
  const [phase, setPhase] = useState<'text' | 'questions' | 'done'>(initial.completedAt ? 'done' : initial.index > 0 ? 'questions' : 'text');
  if (!meta) return <p>Modulen finns inte.</p>;
  if (error && !body) return <LessonLoadError error={error} retry={retry} />;
  if (!body) return <PageSkeleton />;
  const questions = rec.questionIds.map((id) => body.reading.questions.find((q) => q.id === id)).filter((q): q is NonNullable<typeof q> => !!q);
  return (
    <div className="stack">
      <div className="session-bar">
        <button className="icon-btn" onClick={() => navigate({ name: 'home' })} aria-label="Tillbaka till startsidan"><Icon name="close" /></button>
        <strong className="grow">Textrepetition · {meta.titleSv}</strong>
      </div>
      {phase === 'text' && (
        <ReadingText
          moduleId={meta.id}
          hardEntryIds={new Set(rec.hardEntryIds)}
          intro={rec.hardEntryIds.length ? 'En text från en modul du redan har gjort. Markerade ord har du haft svårt för i repetitionen. Tryck på ett ord för att slå upp det.' : 'En text från en modul du redan har gjort. Tryck på ett ord för att slå upp det.'}
          doneLabel={`Jag har läst texten – till frågorna (${questions.length})`}
          onDone={() => setPhase('questions')}
        />
      )}
      {phase === 'questions' && (
        <Questions
          questions={questions}
          links={body.reading.senseLinks}
          initial={{ answers: rec.answers, questionIndex: rec.index }}
          onAnswer={(_answers, _next, questionId, correct) => answerTextReview(rec.date, questionId, correct)}
          finishLabel="Klar med textrepetitionen"
          onFinish={async () => setPhase('done')}
        />
      )}
      {phase === 'done' && (
        <div className="celebrate stack">
          <TogetherAvatar />
          <h1>Textrepetitionen är klar!</h1>
          <p className="muted">I morgon kommer en ny text.</p>
          <button className="btn block" onClick={() => navigate({ name: 'home' })}>Till startsidan</button>
          <button className="btn ghost" onClick={() => setPhase('text')}>Läs texten igen</button>
        </div>
      )}
    </div>
  );
}
