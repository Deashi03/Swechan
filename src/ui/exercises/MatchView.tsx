/**
 * Dra ord till betydelse (1.0, etapp 8). Varje svenskt ord dras till sin japanska betydelse – eller
 * trycks: först ordet, sedan betydelsen. Ett par som hamnar rätt låses med ett litet ljud.
 * Ett feldrag är inte ett fel (japanska appen 0.12): paret skakar till och kan provas igen.
 * Ett markerat val är blått, aldrig rött (japanska appen 0.4).
 */
import { useRef, useState } from 'react';
import { emit } from '../../feedback/events';
import { fx, reduced } from '../../feedback/fx';
import type { ExerciseResult, MatchExercise } from '../../learning/exercises/types';
import { Ja } from '../components/Ja';
import { FrameFoot } from '../session/SessionFrame';
import { Instruction } from './ExerciseView';
import { useEnterToContinue } from './AnswerBox';
import { DevAnswerButtons } from './DevAnswerButtons';
import { Icon } from '../components/Icon';

export function MatchView({ ex, onDone }: { ex: MatchExercise; onDone: (r: ExerciseResult) => void }) {
  const [done, setDone] = useState<Set<string>>(new Set());
  const [selected, setSelected] = useState<string | null>(null);
  const [shake, setShake] = useState<string | null>(null);
  const misses = useRef(0);
  const start = useRef<string | null>(null);
  const finished = done.size === ex.words.length;
  const doneRef = useRef(false);
  // 1.18 (del 2, A5): a right pair glides together, becomes one card that sinks away.
  // 1.20.10: the rest stay where they were (the pair leaves an empty space).
  const chips = useRef(new Map<string, HTMLButtonElement | null>());
  const [glide, setGlide] = useState<Record<string, { dx: number; dy: number }>>({});
  const [gone, setGone] = useState<Set<string>>(new Set());

  const attempt = (wordId: string, meaningId: string) => {
    if (done.has(wordId)) return;
    if (wordId === meaningId) {
      const next = new Set(done).add(wordId);
      setDone(next);
      setSelected(null);
      fx.pop(next.size);
      const a = chips.current.get(`w:${wordId}`)?.getBoundingClientRect(), b = chips.current.get(`m:${meaningId}`)?.getBoundingClientRect();
      if (a && b && !reduced()) {
        setGlide((g) => ({ ...g, [wordId]: { dx: b.left - a.left, dy: b.top - a.top } }));
        setTimeout(() => setGone((x) => new Set(x).add(wordId)), 700);
      }
      if (next.size === ex.words.length) emit({ type: 'answer_correct', senseId: ex.senseId, firstTry: misses.current === 0 });
    } else {
      misses.current++;
      fx.nudge(); // 1.18 (L8): a soft thud, not the "wrong" melody – a wrong drag is not a mistake
      setShake(`${wordId}|${meaningId}`);
      setTimeout(() => setShake(null), 420);
      setSelected(null);
    }
  };

  // 1.4.3: developer shortcuts. "Test: rätt" puts every remaining pair in place, "Test: fel" makes one wrong drag.
  const devRight = () => {
    const all = new Set(ex.words.map((w) => w.senseId));
    setDone(all);
    setSelected(null);
    fx.pop(all.size);
    emit({ type: 'answer_correct', senseId: ex.senseId, firstTry: misses.current === 0 });
  };
  const devWrong = () => {
    const w = ex.words.find((x) => !done.has(x.senseId));
    const m = ex.meanings.find((x) => w && x.senseId !== w.senseId && !done.has(x.senseId)) ?? ex.meanings.find((x) => w && x.senseId !== w.senseId);
    if (w && m) attempt(w.senseId, m.senseId);
  };

  const meaningAt = (x: number, y: number) => (document.elementFromPoint?.(x, y) as HTMLElement | null)?.closest<HTMLElement>('[data-meaning]')?.dataset.meaning ?? null;

  const finish = () => {
    if (doneRef.current) return;
    doneRef.current = true;
    onDone({ senseId: ex.senseId, dimension: ex.dimension, exerciseType: 'match', outcome: 'first', attempts: 1 });
  };

  return (
    <div className="exercise">
      <Instruction sv={ex.instructionSv} ja={ex.instructionJa} />
      <DevAnswerButtons off={finished} onRight={devRight} onWrong={devWrong} />
      <div className="match-grid">
        <div className="match-col" role="group" aria-label="Svenska ord">
          {ex.words.map((w, i) => {
            const isDone = done.has(w.senseId);
            const shaking = shake?.startsWith(`${w.senseId}|`);
            return (
              <button
                key={w.senseId}
                type="button"
                lang="sv"
                ref={(el) => { chips.current.set(`w:${w.senseId}`, el); }}
                className={`match-chip word${isDone ? ' done' : ''}${selected === w.senseId ? ' selected' : ''}${shaking ? ' shake' : ''}${glide[w.senseId] ? ' glide' : ''}${gone.has(w.senseId) ? ' gone' : ''}`}
                style={{ '--i': i, ...(glide[w.senseId] ? { '--gx': `${glide[w.senseId]!.dx}px`, '--gy': `${glide[w.senseId]!.dy}px` } : {}) } as React.CSSProperties}
                disabled={isDone}
                aria-pressed={selected === w.senseId}
                onPointerDown={() => { start.current = w.senseId; setSelected(w.senseId); }}
                onPointerUp={(e) => {
                  const m = meaningAt(e.clientX, e.clientY);
                  if (m && start.current === w.senseId) attempt(w.senseId, m);
                  start.current = null;
                }}
                onClick={() => setSelected(w.senseId)}
              >
                {w.label}
              </button>
            );
          })}
        </div>
        <div className="match-col" role="group" aria-label="Betydelser">
          {ex.meanings.map((m, i) => {
            const isDone = done.has(m.senseId);
            const shaking = shake?.endsWith(`|${m.senseId}`);
            return (
              <button
                key={m.senseId}
                type="button"
                data-meaning={m.senseId}
                ref={(el) => { chips.current.set(`m:${m.senseId}`, el); }}
                className={`match-chip meaning${isDone ? ' done' : ''}${shaking ? ' shake' : ''}${glide[m.senseId] ? ' glide-to' : ''}${gone.has(m.senseId) ? ' gone' : ''}`}
                style={{ '--i': i } as React.CSSProperties}
                disabled={isDone}
                onClick={() => { if (selected) attempt(selected, m.senseId); }}
              >
                <Ja text={m.label} className="ja-gloss" />
              </button>
            );
          })}
        </div>
      </div>
      <FrameFoot>
        {!finished && <p className="small muted match-help">Tryck på ett ord och sedan på dess betydelse, eller dra ordet dit. Feldrag räknas inte som fel.</p>}
        {finished && <MatchDone onContinue={finish} />}
      </FrameFoot>
    </div>
  );
}

function MatchDone({ onContinue }: { onContinue: () => void }) {
  useEnterToContinue(onContinue);
  return (
    <>
      <div className="answer-spacer" aria-hidden />
      <div className="answer-box ok" role="status" aria-live="polite">
        <div className="answer-title"><span className="answer-icon" aria-hidden><Icon name="check" size={16} /></span><strong>Alla par är klara!</strong></div>
        <button type="button" className="btn block success" onClick={onContinue} autoFocus>Fortsätt</button>
      </div>
    </>
  );
}
