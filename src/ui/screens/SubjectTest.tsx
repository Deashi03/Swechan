/**
 * Kapitelprov per underämne (#/prov/R06-A03.1), the plan "Kapitelprov per underämne" (decisions 19 December).
 *
 * - Locked until every module of the chapter is done; then it is the day's step (it counts as the day's module).
 * - 20 word questions from the chapter's words, then (from 24 December) a longer text with reading questions.
 *   Only the first answer counts, every question weighs the same, grade A–F (A from 90 %, F below 60 %).
 * - F: the subject waits in the recommendation and on the stig until the test is passed. The test can be taken
 *   again at once, after a short practice on the missed words. The best result is kept; old tests can always be
 *   taken again.
 * - Missed words fall due in the review the next day.
 */
import { ensureBank } from '../../content/sentenceBank';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useState } from 'react';
import { chapterTitleSv, type SubjectChapter } from '../../content/chapters';
import { loadChapterText, type ChapterText } from '../../content/chapterTexts';
import { getContent } from '../../content/repository';
import type { ReadingQuestion } from '../../content/schema';
import { registerTestCompletion } from '../../daily/dailySession';
import { confetti, fx } from '../../feedback/fx';
import { endSessionFx, startSessionFx } from '../../feedback/sessionFx';
import { generateExercise } from '../../learning/exercises/generate';
import type { ExerciseInstance } from '../../learning/exercises/types';
import { buildWordQuestions, chapterSenses, type WordQuestion } from '../../rewards/subjectTests';
import { getSubjectTests, passed, saveSubjectTest, scheduleMissed, scoreSubjectTest, testState, type SubjectTestResult } from '../../rewards/subjectTestState';
import { getDb } from '../../storage/db';
import { useTrackPath } from '../app/hooks';
import { goBack, href } from '../app/router';
import { ExerciseView } from '../exercises/ExerciseView';
import { Icon } from '../components/Icon';
import { Applause } from '../avatar/Avatar';
import { PageHeader } from '../components/PageHeader';
import { PageSkeleton } from '../components/Skeleton';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { useNoListen } from '../session/listening';
import { useSpeechReady } from '../session/useSpeechReady';

export const GRADE_SV: Record<string, string> = { A: 'Utmärkt', B: 'Mycket bra', C: 'Bra', D: 'Godkänt', E: 'Godkänt', F: 'Inte godkänt än' };
const pctSv = (p: number) => `${p.toLocaleString('sv-SE', { maximumFractionDigits: 1 })} %`;

type Phase = 'intro' | 'practice' | 'words' | 'text' | 'result';

export function SubjectTestScreen({ id }: { id: string }) {
  const path = useTrackPath();
  const done = useLiveQuery(async () => new Set((await getDb().moduleProgress.where('status').equals('completed').toArray()).map((p) => p.moduleId)), []);
  const tests = useLiveQuery(() => getSubjectTests(), []);
  if (!path || !done || !tests) return <PageSkeleton />;
  const index = path.chapters;
  const c = index?.get(id);
  if (!index || !c) return <div className="stack"><PageHeader title="Kapitelprov" onBack={() => goBack({ name: 'explore' })} /><p>Provet finns inte.</p></div>;
  const state = testState(index, c, done, tests);
  if (state === 'locked') return <LockedTest c={c} titleSv={index.titleOf(c)} chapters={index.file.areas[c.area]?.chapters ?? c.number} done={done} />;
  return <TestRun key={id} c={c} titleSv={index.titleOf(c)} chapters={index.file.areas[c.area]?.chapters ?? c.number} best={tests[id]?.best} last={tests[id]?.last} />;
}

function Mark({ titleSv, c, chapters }: { titleSv: string; c: SubjectChapter; chapters: number }) {
  return <div className="chapter-mark">{titleSv} · kap. {c.number} av {chapters}</div>;
}

function LockedTest({ c, titleSv, chapters, done }: { c: SubjectChapter; titleSv: string; chapters: number; done: ReadonlySet<string> }) {
  const repo = getContent();
  const left = c.modules.filter((m) => !done.has(m)).length;
  const words = c.modules.reduce((n, m) => n + (repo.getModule(m)?.words.length ?? 0), 0);
  return (
    <div className="stack subject-test">
      <PageHeader title="Kapitelprov" onBack={() => goBack({ name: 'explore' })} />
      <header>
        <Mark titleSv={titleSv} c={c} chapters={chapters} />
        <h1>Kapitelprov: {chapterTitleSv(titleSv, c)}</h1>
        <p className="small muted" style={{ margin: 0 }}>{c.modules.length} moduler · {words} ord</p>
      </header>
      <div className="card">
        <strong>{left} {left === 1 ? 'modul' : 'moduler'} kvar innan provet öppnas.</strong>
        <p className="small" style={{ marginBottom: 0 }}>Provet repeterar kapitlets ord och har sedan en längre text med frågor om läsförståelsen. Du får betyg från A till F. Med F görs provet om innan {titleSv} går vidare.</p>
      </div>
      <ModuleList c={c} done={done} />
    </div>
  );
}

function ModuleList({ c, done }: { c: SubjectChapter; done: ReadonlySet<string> }) {
  const repo = getContent();
  return (
    <ol className="subject-test-modules" aria-label="Kapitlets moduler">
      {c.modules.map((m, i) => {
        const mod = repo.getModule(m);
        if (!mod) return null;
        return (
          <li key={m}>
            <a href={href({ name: 'module', id: m })} className="row between">
              <span>{i + 1}. {mod.titleSv}</span>
              {done.has(m) ? <span className="chip ok"><Icon name="check" size={12} /> Klar</span> : <span className="chip">Kvar</span>}
            </a>
          </li>
        );
      })}
    </ol>
  );
}

function TestRun({ c, titleSv, chapters, best, last }: { c: SubjectChapter; titleSv: string; chapters: number; best?: SubjectTestResult; last?: SubjectTestResult }) {
  const repo = getContent();
  const voice = useSpeechReady();
  const noListen = useNoListen();
  const senses = useMemo(() => chapterSenses(c, repo), [c, repo]);
  const [ready, setReady] = useState(false);
  const [text, setText] = useState<ChapterText | null | undefined>(undefined);
  useEffect(() => { void Promise.all([repo.ensureSenses(senses), ensureBank(repo, senses)]).catch(() => undefined).then(() => setReady(true)); }, [senses, repo]);
  useEffect(() => { loadChapterText(c.id).then(setText, () => setText(null)); }, [c.id]);
  const [phase, setPhase] = useState<Phase>('intro');
  const [round, setRound] = useState(0);
  const [practice, setPractice] = useState<ExerciseInstance[]>([]);
  const [pi, setPi] = useState(0);
  const [questions, setQuestions] = useState<WordQuestion[]>([]);
  const [wordAnswers, setWordAnswers] = useState<boolean[]>([]);
  const [textAnswers, setTextAnswers] = useState<boolean[]>([]);
  const [result, setResult] = useState<{ r: SubjectTestResult; best: boolean } | null>(null);
  useEffect(() => { if (phase === 'words' || phase === 'text' || phase === 'practice') startSessionFx(); return () => endSessionFx(1500); }, [phase]);

  const start = () => {
    setQuestions(buildWordQuestions(senses, repo, { seed: (Date.now() % 100_000) + round * 7, canListen: !!voice && !noListen }));
    setWordAnswers([]); setTextAnswers([]); setResult(null); setRound((r) => r + 1);
    setPhase('words');
  };
  // B5: before a new try after F, a short practice on the missed words (nothing counts).
  const missed = (result?.r ?? last)?.missed ?? [];
  const startPractice = () => {
    const ex = missed.slice(0, 10).map((s, i) => generateExercise('reverse_choice', s, { repo, poolSenseIds: senses, seed: 4711 + i * 13, canListen: false })).filter((e): e is ExerciseInstance => !!e);
    if (!ex.length) { start(); return; }
    setPractice(ex); setPi(0); setPhase('practice');
  };
  const finish = async (words: boolean[], textA: boolean[]) => {
    const r = scoreSubjectTest(questions, words, textA);
    const saved = await saveSubjectTest(c.id, r);
    await scheduleMissed(r.missed);
    await registerTestCompletion(c.id);
    setResult({ r, best: saved.best });
    setPhase('result');
    fx.complete();
    if (passed(r.grade)) confetti();
  };
  const exit = () => goBack({ name: 'home' });

  if (!ready || voice === null || text === undefined) return <PageSkeleton />;

  if (phase === 'practice') {
    const ex = practice[pi];
    return (
      <SessionFrame onExit={() => setPhase('intro')} exitLabel="Avsluta övningen" progress={pi / practice.length} stepKey={`p${pi}`} menu={false}>
        <div className="stack-sm">
          <div className="xsmall muted">Övning före provet · {pi + 1} av {practice.length} · räknas inte</div>
          {ex && <ExerciseView key={`p${pi}`} exercise={ex} onDone={() => { if (pi + 1 < practice.length) setPi(pi + 1); else start(); }} />}
        </div>
      </SessionFrame>
    );
  }

  if (phase === 'words') {
    const i = wordAnswers.length;
    const total = questions.length + (text?.questions.length ?? 0);
    const q = questions[i];
    if (!q) return <PageSkeleton />;
    return (
      <SessionFrame onExit={() => setPhase('intro')} exitLabel="Avsluta provet" progress={i / total} stepKey={`w${round}-${i}`} menu={false}>
        <div className="stack-sm">
          <div className="xsmall muted">Kapitelprov · fråga {i + 1} av {total} · bara första svaret räknas</div>
          <ExerciseView key={`w${round}-${i}`} exercise={q.exercise} onDone={(res) => {
            const next = [...wordAnswers, res.outcome === 'first'];
            setWordAnswers(next);
            if (next.length >= questions.length) { if (text) setPhase('text'); else void finish(next, []); }
          }} />
        </div>
      </SessionFrame>
    );
  }

  if (phase === 'text' && text) {
    return (
      <SessionFrame onExit={() => setPhase('intro')} exitLabel="Avsluta provet" progress={(questions.length + textAnswers.length) / (questions.length + text.questions.length)} stepKey={`t${round}-${textAnswers.length}`} menu={false}>
        <ReadingPart text={text} offset={questions.length} total={questions.length + text.questions.length} onAnswer={(ok) => {
          const next = [...textAnswers, ok];
          setTextAnswers(next);
          if (next.length >= text.questions.length) void finish(wordAnswers, next);
        }} answered={textAnswers.length} />
      </SessionFrame>
    );
  }

  if (phase === 'result' && result) {
    const r = result.r;
    const ok = passed(r.grade);
    return (
      <div className="stack celebrate subject-result">
        <Mark titleSv={titleSv} c={c} chapters={chapters} />
        <div className={`grade-badge grade-${r.grade}`} aria-label={`Betyg ${r.grade}`}>{r.grade}</div>
        <h1 style={{ margin: 0 }}>{GRADE_SV[r.grade]}</h1>
        {ok && <Applause />}
        <p className="muted" style={{ margin: 0 }}>{r.right} av {r.total} rätt · {pctSv(r.pct)}</p>
        <ul className="skill-scores" aria-label="Resultat per del">
          <li><span>Orden</span><span className="skill-bar" aria-hidden><span style={{ width: `${Math.round((r.words.right / Math.max(1, r.words.total)) * 100)}%` }} /></span><strong>{r.words.right}/{r.words.total}</strong></li>
          {r.text && <li><span>Texten</span><span className="skill-bar" aria-hidden><span style={{ width: `${Math.round((r.text.right / r.text.total) * 100)}%` }} /></span><strong>{r.text.right}/{r.text.total}</strong></li>}
        </ul>
        {ok
          ? <p className="small" style={{ margin: 0 }}>{titleSv} går vidare på stigen.{result.best ? '' : ' Ditt bästa resultat står kvar.'}{r.missed.length ? ` ${r.missed.length} ${r.missed.length === 1 ? 'ord' : 'ord'} som blev fel kommer i repetitionen i morgon.` : ''}</p>
          : <p className="small" style={{ margin: 0 }}>Provet behöver göras om innan {titleSv} går vidare. Resten av stigen fortsätter som vanligt. Orden som blev fel kommer i repetitionen i morgon, och du kan göra om provet när du vill.</p>}
        <FrameFoot>
          {!ok && <button className="btn block" onClick={startPractice}>Öva på de missade orden och gör om</button>}
          <button className={`btn block${ok ? '' : ' secondary'}`} onClick={exit}>{ok ? 'Vidare' : 'Senare'}</button>
        </FrameFoot>
      </div>
    );
  }

  // Intro: the test, the best result so far and the way in.
  const failed = !!best && !passed(best.grade);
  return (
    <div className="stack subject-test">
      <PageHeader title="Kapitelprov" onBack={exit} />
      <header>
        <Mark titleSv={titleSv} c={c} chapters={chapters} />
        <h1>Kapitelprov: {chapterTitleSv(titleSv, c)}</h1>
        <p className="small muted" style={{ margin: 0 }}>
          {Math.min(senses.length, 20)} frågor om kapitlets ord{text ? ` och en text med ${text.questions.length} frågor` : ''} · bara första svaret räknas
        </p>
      </header>
      {best && (
        <div className="card row" style={{ gap: 12 }}>
          <div className={`grade-badge small grade-${best.grade}`} aria-hidden>{best.grade}</div>
          <div className="grow small"><strong>Bästa resultat: {best.grade}</strong><br /><span className="muted">{best.right} av {best.total} rätt · {pctSv(best.pct)} · {new Date(best.at).toLocaleDateString('sv-SE')}</span></div>
        </div>
      )}
      <div className="card small">
        {failed
          ? <>Provet har betyget F än. {titleSv} väntar på stigen tills provet är godkänt (E eller bättre). Övriga moduler fortsätter som vanligt.</>
          : best ? <>Du kan göra om provet när du vill. Det bästa resultatet sparas.</>
          : <>Betyg: A från 90 %, B från 85 %, C från 80 %, D från 70 %, E från 60 %. Under 60 % blir det F, och då görs provet om innan {titleSv} går vidare.</>}
      </div>
      <FrameFoot>
        {failed && missed.length > 0 && <button className="btn block" onClick={startPractice}>Öva på de missade orden och gör om</button>}
        <button className={`btn block${failed && missed.length > 0 ? ' secondary' : ''}`} onClick={start}>{best ? 'Gör om provet' : 'Börja provet'}</button>
      </FrameFoot>
    </div>
  );
}

/** The longer text, then its questions one at a time (only the first answer counts). */
function ReadingPart({ text, offset, total, answered, onAnswer }: { text: ChapterText; offset: number; total: number; answered: number; onAnswer: (ok: boolean) => void }) {
  const q = text.questions[answered];
  const [picked, setPicked] = useState<number | null>(null);
  useEffect(() => setPicked(null), [answered]);
  if (!q) return null;
  const opts = q.kind === 'choice' ? q.options : ['Sant', 'Falskt'];
  const right = q.kind === 'choice' ? q.correctIndex : q.correct ? 0 : 1;
  return (
    <div className="stack-sm reading-part">
      <div className="xsmall muted">Kapitelprov · fråga {offset + answered + 1} av {total} · läsförståelse</div>
      <article className="card reading-text" lang="sv">
        <h2 style={{ marginTop: 0 }}>{text.titleSv}</h2>
        {text.paragraphs.map((p, i) => <p key={i}>{p}</p>)}
      </article>
      <QuestionView q={q} />
      <div className="stack-sm" role="list">
        {opts.map((o, i) => (
          <button key={i} role="listitem" className={`btn secondary block option${picked !== null ? (i === right ? ' correct' : i === picked ? ' wrong' : '') : ''}`} disabled={picked !== null} onClick={() => setPicked(i)} lang="sv">{o}</button>
        ))}
      </div>
      <FrameFoot>{picked !== null && <button className="btn block" onClick={() => onAnswer(picked === right)}>Nästa</button>}</FrameFoot>
    </div>
  );
}

function QuestionView({ q }: { q: ReadingQuestion }) {
  return <strong lang="sv">{q.kind === 'choice' ? q.promptSv : q.statementSv}</strong>;
}
