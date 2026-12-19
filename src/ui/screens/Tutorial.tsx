/**
 * 1.20.1 (akt 2 of the introduction): the tutorial module "Så fungerar en modul" (tour/tutorial.ts). The same
 * session player, word cards, exercises and answer box as every module, in a fixed order, with pauses that point
 * at what is new (ui/tour/Spotlight.tsx). Then the letter as the reading text, its two questions, and the choice
 * to see the rest of the app now or later.
 */
import { useEffect, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { emit } from '../../feedback/events';
import { endSessionFx, startSessionFx } from '../../feedback/sessionFx';
import { fx } from '../../feedback/fx';
import { TIPS } from '../../tour/tips';
import { getTour, markAllTipsSeen, pauseTourForLater, resumeTourAfterTutorial } from '../../tour/tourState';
import {
  DONE_MARKS, LATER_TYPES, LETTER, LETTER_MARKS, LETTER_QUESTIONS, MODULE_MARKS, QUESTION_MARKS, TUTORIAL_POOL, coachFor,
  finishTutorial, finishTutorialLearn, restartTutorial, saveTutorial, startOrResumeTutorial, type TutorialState,
} from '../../tour/tutorial';
import { navigate } from '../app/router';
import { useSettings } from '../app/hooks';
import { TogetherAvatar } from '../avatar/Avatar';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { PageSkeleton } from '../components/Skeleton';
import { SvText } from '../components/SvText';
import { CoachMarks } from '../tour/Spotlight';
import { LearnSession } from './LearnSession';

export function TutorialScreen() {
  const [st, setSt] = useState<TutorialState | null>(null);
  const cur = useRef<TutorialState | null>(null);
  // While the tour runs (the introduction is being shown) the module starts from its beginning; opened by itself
  // it goes on where it was.
  useEffect(() => {
    let alive = true;
    void (getTour().active ? restartTutorial() : startOrResumeTutorial()).then((s) => { if (alive) { cur.current = s; setSt(s); } });
    return () => { alive = false; };
  }, []);
  if (!st) return <PageSkeleton />;

  const update = (patch: Partial<TutorialState>) => {
    const next = { ...(cur.current ?? st), ...patch };
    cur.current = next;
    setSt(next);
    return saveTutorial(next);
  };
  const set = (s: TutorialState) => { cur.current = s; setSt(s); };
  const seen = (key: string) => void update({ seen: [...new Set([...(cur.current ?? st).seen, key])] });
  const marks = (list: Parameters<typeof CoachMarks>[0]['marks']) => <CoachMarks marks={list} seen={st.seen} onSeen={seen} />;
  const leave = () => navigate({ name: 'home' }, { replace: true });

  if (st.phase === 'module') {
    return (
      <div className="stack tutorial">
        <div className="session-bar">
          <button className="icon-btn" onClick={leave} aria-label="Stäng"><Icon name="close" /></button>
          <strong className="grow">Modul</strong>
          <button className="btn ghost small" lang="ja" aria-label="Hoppa över modulen" onClick={async () => set(await finishTutorial(cur.current ?? st, { skipped: true }))}>スキップ</button>
        </div>
        <h1 style={{ margin: 0 }}>Så fungerar en modul</h1>
        <Ja as="p" className="muted" text="モジュールのしくみ：{言葉|ことば}３つで{試|ため}してみよう" />
        <ol className="card tutorial-steps">
          <li><strong>Lär dig orden</strong><Ja as="div" className="small muted" text="{言葉|ことば}を{覚|おぼ}える：god jul · jag älskar dig · välkommen hem" /></li>
          <li><strong>Läs texten</strong><Ja as="div" className="small muted" text="{文章|ぶんしょう}を{読|よ}んで、{質問|しつもん}に{答|こた}える" /></li>
          <li><strong>Prata om orden</strong> <span className="small muted">(frivilligt)</span><Ja as="div" className="small muted" text="{会話|かいわ}の{練習|れんしゅう}（やらなくても{大丈夫|だいじょうぶ}）" /></li>
        </ol>
        <button className="btn block" onClick={() => { fx.tap(); void update({ phase: 'learn' }); }}>Börja: Lär dig orden</button>
        {marks(MODULE_MARKS)}
      </div>
    );
  }

  if (st.phase === 'learn') {
    return (
      <LearnSession
        state={st.learn}
        poolSenseIds={TUTORIAL_POOL}
        onSave={(learn) => update({ learn })}
        onExit={leave}
        finishedLabel="Vidare"
        onFinished={async () => set(await finishTutorialLearn(cur.current ?? st))}
        overlay={(item) => marks(coachFor(item))}
      />
    );
  }

  if (st.phase === 'later') {
    return (
      <div className="stack tutorial">
        <h1 style={{ margin: 0 }}>Kommer senare</h1>
        <Ja as="p" className="muted" text="この３つの{言葉|ことば}では{見|み}せられない{問題|もんだい}もあります。これから{出|で}てきます。" />
        <ul className="card tutorial-later">
          {LATER_TYPES.map((t) => (
            <li key={t.sv}>
              <div className="row between"><strong>{t.sv}</strong><span className="small muted" lang="sv">{t.example}</span></div>
              <Ja as="div" className="small" text={t.ja} />
            </li>
          ))}
        </ul>
        <button className="btn block" onClick={() => { fx.tap(); void update({ phase: 'letter' }); }}>Vidare till läsningen</button>
      </div>
    );
  }

  if (st.phase === 'letter') return <Letter seenMarks={st.seen} onSeen={seen} onDone={() => void update({ phase: 'questions' })} onExit={leave} />;

  if (st.phase === 'questions') {
    return (
      <div className="stack tutorial">
        <div className="session-bar"><button className="icon-btn" onClick={leave} aria-label="Stäng"><Icon name="close" /></button><strong className="grow">Steg 2 · Läsning</strong></div>
        <LetterQuestions onFinish={async () => {
          await markAllTipsSeen(Object.keys(TIPS));
          set(await finishTutorial(cur.current ?? st));
        }} />
        {marks(QUESTION_MARKS)}
      </div>
    );
  }

  // done: the module is finished (or skipped). The rest of the app now, or later.
  const touring = getTour().active;
  return (
    <div className="celebrate stack tutorial">
      <TogetherAvatar />
      <h1>Modulen är klar!</h1>
      <Ja as="p" text="モジュール{完了|かんりょう}！これがSwechanの{毎日|まいにち}のレッスンです。" />
      {touring ? (
        <>
          <Ja as="p" className="muted" text="アプリの{残|のこ}りも{見|み}てみる？３{分|ぷん}くらいです。" />
          <button className="btn block" lang="ja" aria-label="Visa resten nu" onClick={async () => { await resumeTourAfterTutorial(); leave(); }}><Ja text="{今|いま}{見|み}る" /></button>
          <button className="btn ghost block" lang="ja" aria-label="Senare" onClick={async () => { await pauseTourForLater(); leave(); }}><Ja text="あとで" /></button>
        </>
      ) : <button className="btn block" onClick={leave}>Till startsidan</button>}
      {marks(DONE_MARKS)}
    </div>
  );
}

/** The letter: clean at first; the pauses come when she goes on, and then she can try what they showed. */
function Letter({ seenMarks, onSeen, onDone, onExit }: { seenMarks: readonly string[]; onSeen: (key: string) => void; onDone: () => void; onExit: () => void }) {
  const settings = useSettings();
  const [voice, setVoice] = useState(false);
  const [speaking, setSpeaking] = useState(false);
  const [ja, setJa] = useState(false);
  const explainedBefore = LETTER_MARKS.every((m) => seenMarks.includes(m.key));
  const [explain, setExplain] = useState(false);
  useEffect(() => { void getSpeech().isAvailable().then(setVoice); return () => getSpeech().stop(); }, []);
  const toggleSpeech = () => {
    const sp = getSpeech();
    if (speaking) { sp.stop(); setSpeaking(false); return; }
    setSpeaking(true);
    sp.speakAll(LETTER.paragraphs, { rate: settings.ttsRate, gapMs: 250, onEnd: () => setSpeaking(false) });
  };
  const explained = explainedBefore || (explain && LETTER_MARKS.every((m) => seenMarks.includes(m.key)));
  return (
    <div className="stack tutorial">
      <div className="session-bar"><button className="icon-btn" onClick={onExit} aria-label="Stäng"><Icon name="close" /></button><strong className="grow">Steg 2 · Läsning</strong></div>
      <div className="row between">
        <h1 style={{ margin: 0 }}>{LETTER.titleSv}</h1>
        <button className="btn secondary small tutorial-listen" onClick={toggleSpeech} aria-pressed={speaking} disabled={!voice}>
          <Icon name={speaking ? 'stop' : 'speaker'} size={18} /> {speaking ? 'Stoppa' : 'Lyssna'}
        </button>
      </div>
      <div className="card reading tutorial-letter" lang="sv">
        {LETTER.paragraphs.map((p, i) => <p key={i}><SvText text={p} /></p>)}
      </div>
      <button className="btn ghost small tutorial-ja-btn" lang="ja" aria-pressed={ja} aria-label="Läs på japanska" onClick={() => setJa((v) => !v)}><Ja text={ja ? '{日本語|にほんご}を{隠|かく}す' : '{日本語|にほんご}で{読|よ}む'} /></button>
      {ja && <div className="card tutorial-letter-ja">{LETTER.ja.map((p, i) => <Ja key={i} as="p" text={p} />)}</div>}
      {explained
        ? <button className="btn block" onClick={() => { getSpeech().stop(); onDone(); }}>Jag har läst texten – till frågorna</button>
        : <button className="btn block" onClick={() => { fx.tap(); setExplain(true); }}>Fortsätt</button>}
      {explain && <CoachMarks marks={LETTER_MARKS} seen={seenMarks} onSeen={onSeen} />}
    </div>
  );
}

/** The two questions about the letter. The second has no wrong answer. */
function LetterQuestions({ onFinish }: { onFinish: () => Promise<void> }) {
  const [index, setIndex] = useState(0);
  const [picked, setPicked] = useState<number | null>(null);
  useEffect(() => { startSessionFx(); return () => endSessionFx(1500); }, []);
  const q = LETTER_QUESTIONS[index]!;
  const answered = picked !== null;
  const right = (i: number) => q.correctIndex === null || i === q.correctIndex;
  const last = index === LETTER_QUESTIONS.length - 1;
  return (
    <div className="stack">
      <div className="small muted">Fråga {index + 1} av {LETTER_QUESTIONS.length} · Välj rätt svar</div>
      <div className="card tutorial-question"><strong lang="sv">{q.promptSv}</strong><Ja as="div" className="small muted" text={q.promptJa} /></div>
      <div className="options">
        {q.options.map((o, i) => (
          <button key={i} className={`option ${answered && right(i) && (q.correctIndex !== null || i === picked) ? 'correct' : answered && i === picked ? 'wrong' : answered ? 'dim' : ''}`} disabled={answered}
            onClick={() => { setPicked(i); emit(right(i) ? { type: 'answer_correct', senseId: '', firstTry: true } : { type: 'answer_incorrect', senseId: '' }); }}>
            {o}
          </button>
        ))}
      </div>
      {answered && (
        <div className={`feedback ${right(picked) ? 'ok' : 'fail'} stack-sm`} aria-live="polite">
          <strong>{right(picked) ? 'Rätt!' : 'Inte riktigt.'}</strong>
          <div className="small" lang="sv">{q.explanationSv}</div>
          <Ja text={q.explanationJa} as="div" className="ja-word" />
        </div>
      )}
      {answered && <button className="btn block" autoFocus onClick={() => { if (last) void onFinish(); else { setPicked(null); setIndex(index + 1); } }}>{last ? 'Klar med läsningen' : 'Fortsätt'}</button>}
    </div>
  );
}
