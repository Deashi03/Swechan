/**
 * 1.18 (del 4, P10): the chapter test (#/chapters/<n>/test) and R4, the 60-second quick round (#/review/quick).
 * Both are practice only: nothing is scheduled, logged or counted for the day or the streak.
 */
import { ensureBank } from '../../content/sentenceBank';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useMemo, useRef, useState } from 'react';
import { getContent } from '../../content/repository';
import { endSessionFx, startSessionFx } from '../../feedback/sessionFx';
import { confetti, fx } from '../../feedback/fx';
import { generateExercise } from '../../learning/exercises/generate';
import type { ExerciseInstance } from '../../learning/exercises/types';
import { createRng, hashString, shuffle } from '../../lib/random';
import { markBonusDone } from '../../rewards/bonus';
import { useToday } from '../app/hooks';
import { buildChapterTest, saveChapterTest, scoreTest, SKILL_SV, type ChapterTestResult, type Skill } from '../../rewards/chapterTest';
import { getDb, getMeta, setMeta } from '../../storage/db';
import { leaveTo } from '../app/router';
import { ExerciseView } from '../exercises/ExerciseView';
import { FrameFoot, SessionFrame } from '../session/SessionFrame';
import { useSpeechReady } from '../session/useSpeechReady';
import { useNoListen } from '../session/listening';
import { PageSkeleton } from '../components/Skeleton';
import { Icon } from '../components/Icon';
import { Applause } from '../avatar/Avatar';
import { goodResult } from '../avatar/moments';

const ORDER: Skill[] = ['understand', 'listen', 'spell', 'inflect'];

export function SkillScores({ r }: { r: ChapterTestResult }) {
  return (
    <ul className="skill-scores" aria-label="Resultat per färdighet">
      {ORDER.filter((k) => r.skills[k]).map((k) => {
        const s = r.skills[k]!;
        return (
          <li key={k}>
            <span>{SKILL_SV[k]}</span>
            <span className="skill-bar" aria-hidden><span style={{ width: `${Math.round((s.right / s.total) * 100)}%` }} /></span>
            <strong>{s.right}/{s.total}</strong>
          </li>
        );
      })}
    </ul>
  );
}

export function ChapterTestScreen({ chapter }: { chapter: number }) {
  const repo = getContent();
  const rec = useLiveQuery(() => getDb().rewards.get(`chapter:${chapter}`), [chapter]);
  const voice = useSpeechReady();
  const noListen = useNoListen();
  const ids = useMemo(() => (rec ? rec.moduleIds.flatMap((id) => repo.getModule(id)?.words.map((w) => w.senseId) ?? []) : []), [rec, repo]);
  const [ready, setReady] = useState(false);
  useEffect(() => { if (ids.length) void Promise.all([repo.ensureSenses(ids), ensureBank(repo, ids)]).catch(() => undefined).then(() => setReady(true)); }, [ids, repo]);
  useEffect(() => { startSessionFx(); return () => endSessionFx(1500); }, []);
  const items = useMemo(() => (ready && voice !== null ? buildChapterTest(ids, repo, { seed: chapter * 131 + Date.now() % 997, canListen: !!voice && !noListen }) : []), [ready, voice]); // eslint-disable-line react-hooks/exhaustive-deps
  const [answers, setAnswers] = useState<boolean[]>([]);
  const [result, setResult] = useState<{ r: ChapterTestResult; best: boolean } | null>(null);
  const exit = () => leaveTo({ name: 'chapters' });
  const index = answers.length;
  useEffect(() => {
    if (!items.length || index < items.length || result) return;
    const r = scoreTest(items, answers);
    void saveChapterTest(chapter, r).then((best) => { setResult({ r, best }); fx.complete(); });
  }, [index, items, answers, chapter, result]);
  if (rec === undefined || (rec && (!ready || voice === null))) return <PageSkeleton />;
  if (!rec || !ids.length) return <div className="stack"><p>Kistan är inte öppnad än.</p><button className="btn secondary" onClick={exit}>Till kistorna</button></div>;
  return (
    <SessionFrame onExit={exit} exitLabel="Avsluta provet" progress={items.length ? index / items.length : 1} stepKey={index} menu={false}>
      {index < items.length ? (
        <div className="stack-sm">
          <div className="xsmall muted">Övningsprov · fråga {index + 1} av {items.length} · {SKILL_SV[items[index]!.skill]}</div>
          <ExerciseView key={index} exercise={items[index]!.exercise} onDone={(r) => setAnswers((a) => [...a, r.outcome === 'first'])} />
        </div>
      ) : !result ? <PageSkeleton /> : (
        <div className="stack celebrate" style={{ alignItems: 'stretch' }}>
          <h2 style={{ margin: 0, textAlign: 'center' }}>Övningsprov {chapter}: {result.r.right} av {result.r.total} rätt</h2>
          {goodResult(result.r.right, result.r.total) && <Applause />}
          <SkillScores r={result.r} />
          <p className="small muted" style={{ margin: 0, textAlign: 'center' }}>
            Bara första svaret räknas. Provet påverkar inte din repetition.{result.best ? ' Resultatet står vid kistan under Prov, kistor och pokaler.' : ' Ditt bästa resultat står kvar vid kistan.'}
          </p>
          <FrameFoot><button className="btn block" onClick={exit}>Till kistorna</button></FrameFoot>
        </div>
      )}
    </SessionFrame>
  );
}

/** R4: as many "en eller ett" or word-to-picture as possible in 60 seconds, on learned words, with a record. */
export const QUICK_MS = 60_000;
export async function saveQuickBest(n: number): Promise<{ best: number; record: boolean }> {
  const prev = (await getMeta<number>('quickBest')) ?? 0;
  if (n > prev) { await setMeta('quickBest', n); return { best: n, record: prev > 0 }; }
  return { best: prev, record: false };
}

export function QuickRoundScreen() {
  const repo = getContent();
  const pool = useLiveQuery(async () => [...new Set((await getDb().cards.toArray()).map((c) => c.senseId))], [], null);
  const [ready, setReady] = useState(false);
  useEffect(() => { if (pool?.length) void Promise.all([repo.ensureSenses(pool), ensureBank(repo, pool)]).catch(() => undefined).then(() => setReady(true)); }, [pool, repo]);
  useEffect(() => { startSessionFx(); return () => endSessionFx(1500); }, []);
  const order = useMemo(() => (pool && ready ? shuffle(pool, createRng(Date.now() % 100000)) : []), [pool, ready]);
  const [i, setI] = useState(0);
  const [right, setRight] = useState(0);
  const [startAt, setStartAt] = useState<number | null>(null);
  const [left, setLeft] = useState(QUICK_MS);
  const [end, setEnd] = useState<{ best: number; record: boolean } | null>(null);
  const over = startAt !== null && left <= 0;
  const rightRef = useRef(0);
  rightRef.current = right;
  useEffect(() => {
    if (startAt === null || over) return;
    const t = setInterval(() => setLeft(Math.max(0, QUICK_MS - (Date.now() - startAt))), 200);
    return () => clearInterval(t);
  }, [startAt, over]);
  useEffect(() => {
    if (!over || end) return;
    void saveQuickBest(rightRef.current).then((r) => { setEnd(r); if (r.record) { fx.complete(); confetti(); } });
  }, [over, end]);
  // Picture questions where the word has a picture, otherwise "en eller ett" for nouns, otherwise the meaning.
  const exercise = useMemo<ExerciseInstance | null>(() => {
    for (let k = 0; k < order.length; k++) {
      const id = order[(i + k) % order.length]!;
      for (const type of ['image_choice', 'article_choice', 'meaning_choice'] as const) {
        const ex = generateExercise(type, id, { repo, poolSenseIds: order, seed: 991 + i * 31, canListen: false });
        if (ex && ex.type === type) return ex;
      }
    }
    return null;
  }, [order, i, repo]);
  const exit = () => leaveTo({ name: 'review' });
  if (pool === null || (pool.length > 0 && !ready)) return <PageSkeleton />;
  if (pool.length < 4 || !exercise) return <div className="stack"><p>Snabbrundan använder ord du redan har lärt dig. Lär dig några ord först.</p><button className="btn secondary" onClick={exit}>Tillbaka</button></div>;
  if (startAt === null) {
    return (
      <div className="stack celebrate">
        <span className="icon-circle" aria-hidden><Icon name="flame" size={28} /></span>
        <h1>Snabbrunda</h1>
        <p className="muted">Så många rätt som möjligt på en minut: en eller ett, ord till bild och betydelser. Bara ord du har lärt dig. Påverkar inte din repetition.</p>
        <button className="btn block" onClick={() => setStartAt(Date.now())}>Börja</button>
        <button className="btn ghost block" onClick={exit}>Tillbaka</button>
      </div>
    );
  }
  return (
    <SessionFrame onExit={exit} exitLabel="Avsluta snabbrundan" progress={1 - left / QUICK_MS} stepKey={i} menu={false}>
      {!over ? (
        <div className="stack-sm">
          <div className="row between small"><strong aria-live="off">{Math.ceil(left / 1000)} s</strong><span>{right} rätt</span></div>
          <ExerciseView key={i} exercise={exercise} onDone={(r) => { if (r.outcome === 'first') setRight((n) => n + 1); setI((n) => n + 1); }} />
        </div>
      ) : (
        <div className="stack celebrate">
          <h2 style={{ margin: 0 }}>{right} rätt på en minut</h2>
          {end?.record && <Applause />}
          {end && <p className="muted" style={{ margin: 0 }}>{end.record ? 'Nytt rekord!' : `Ditt rekord: ${end.best}`}</p>}
          <FrameFoot>
            <button className="btn block" onClick={() => { setI((n) => n + 1); setRight(0); setLeft(QUICK_MS); setEnd(null); setStartAt(Date.now()); }}>En gång till</button>
            <button className="btn ghost block" onClick={exit}>Klar</button>
          </FrameFoot>
        </div>
      )}
    </SessionFrame>
  );
}

/** R10: the week's bonus question – one harder question (spelling) on a word learned some time ago, with extra celebration. */
export function BonusScreen() {
  const repo = getContent();
  const today = useToday();
  const pool = useLiveQuery(async () => {
    const cards = await getDb().cards.toArray();
    // Words learned a while ago, so the question is a real recall; any learned word if there are few.
    const old = cards.filter((c) => c.sched.reps >= 2).map((c) => c.senseId);
    return [...new Set(old.length >= 4 ? old : cards.map((c) => c.senseId))];
  }, [], null);
  const [ready, setReady] = useState(false);
  useEffect(() => { if (pool?.length) void Promise.all([repo.ensureSenses(pool), ensureBank(repo, pool)]).catch(() => undefined).then(() => setReady(true)); }, [pool, repo]);
  useEffect(() => { startSessionFx(); return () => endSessionFx(2500); }, []);
  const [result, setResult] = useState<boolean | null>(null);
  const exercise = useMemo(() => {
    if (!pool || !ready || !today) return null;
    const order = shuffle(pool, createRng(hashString(today)));
    for (const id of order) {
      for (const type of ['spelling', 'reverse_choice'] as const) {
        const ex = generateExercise(type, id, { repo, poolSenseIds: order, seed: hashString(today + id), canListen: false });
        if (ex) return ex;
      }
    }
    return null;
  }, [pool, ready, today, repo]);
  const exit = () => leaveTo({ name: 'review' });
  if (pool === null || (pool.length > 0 && !ready)) return <PageSkeleton />;
  if (!exercise || !today) return <div className="stack"><p>Bonusfrågan kommer när du har lärt dig några ord.</p><button className="btn secondary" onClick={exit}>Tillbaka</button></div>;
  return (
    <SessionFrame onExit={exit} exitLabel="Tillbaka till Repetition" progress={result === null ? 0 : 1} stepKey={result === null ? 0 : 1} menu={false}>
      {result === null ? (
        <div className="stack-sm">
          <div className="xsmall muted" style={{ fontWeight: 800 }}>Veckans bonusfråga</div>
          <ExerciseView exercise={exercise} onDone={(r) => {
            const ok = r.outcome !== 'failed';
            setResult(ok);
            void markBonusDone(today);
            // 1.20.4: the fanfare starts with the tap (it waited 0.4 s).
            if (ok) { fx.complete(); confetti(); }
          }} />
        </div>
      ) : (
        <div className="stack celebrate">
          <span className="icon-circle" aria-hidden><Icon name={result ? 'trophy' : 'check'} size={28} /></span>
          <h2 style={{ margin: 0 }}>{result ? 'Bonus! Snyggt.' : 'Bra försök!'}</h2>
          {result && <Applause />}
          <p className="muted" style={{ margin: 0 }}>{result ? 'Det var ett ord du lärde dig för ett tag sedan.' : 'Ordet kommer igen i repetitionen när det behövs.'} Nästa bonusfråga kommer någon gång nästa vecka.</p>
          <FrameFoot><button className="btn block" onClick={exit}>Klar</button></FrameFoot>
        </div>
      )}
    </SessionFrame>
  );
}
