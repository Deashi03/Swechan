/**
 * Avslutningen (1.0, etapp 2): medalj, ringar och siffror som räknas upp landar på slutmusikens
 * ackord (fx.ts: HIT_TIMES, FINALE_AT), med konfetti och fyrverkeri. Jonathan och Urara firar tillsammans (1.4).
 * Med "minska rörelse" visas allt direkt och utan partiklar.
 */
import { useEffect, useRef, useState, type ReactNode } from 'react';
import { FINALE_AT, HIT_TIMES, reduced } from '../../feedback/fx';
import { finishSessionFx } from '../../feedback/sessionFx';
import { Icon } from '../components/Icon';
import { TogetherAvatar } from '../avatar/Avatar';
import { useEnterToContinue } from '../exercises/AnswerBox';

function CountUp({ to, suffix = '', delayMs = 0 }: { to: number; suffix?: string; delayMs?: number }) {
  const [n, setN] = useState(0);
  useEffect(() => {
    if (reduced()) { setN(to); return; }
    let raf = 0;
    const start = performance.now() + delayMs;
    const tick = (t: number) => {
      const k = Math.min(1, Math.max(0, (t - start) / 700));
      setN(Math.round(to * (1 - Math.pow(1 - k, 3))));
      if (k < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [to, delayMs]);
  return <>{n}{suffix}</>;
}

/**
 * 1.17 (punkt 6): the figures grow with the screen, so that a tall iPhone is not half empty at the bottom.
 * About a fifth of the visible height (a little less on the smallest phones), between 92 and 230 px.
 */
function useFigureSize(): number {
  const get = () => Math.round(Math.min(230, Math.max(92, (window.visualViewport?.height ?? window.innerHeight) * 0.2 - (window.innerHeight < 700 ? 30 : 0))));
  const [size, setSize] = useState(get);
  useEffect(() => {
    const on = () => setSize(get());
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
  }, []);
  return size;
}

export type SummaryTile = { value: number; suffix?: string; label: string };

export function SessionSummary({ title, tiles, note, actions, onDone, doneLabel }: { title: string; tiles: SummaryTile[]; note?: ReactNode; actions?: ReactNode; onDone: () => void; doneLabel: string }) {
  const played = useRef(false);
  useEffect(() => { if (!played.current) { played.current = true; finishSessionFx(); } }, []);
  useEnterToContinue(onDone);
  const figure = useFigureSize();
  const at = (s: number) => `calc(var(--lag, 0ms) + ${Math.round(s * 1000)}ms)`;
  return (
    <div className="summary celebrate">
      <div className="medal-wrap" aria-hidden>
        <div className="summary-rays" />
        {HIT_TIMES.map((t, i) => <i className={`shock${t === FINALE_AT ? ' big' : ''}`} style={{ animationDelay: at(t) }} key={i} />)}
        <div className="medal" style={{ animationDelay: at(FINALE_AT) }}><Icon name="check" size={52} /></div>
      </div>
      <h1 className="done-title" aria-label={title}>
        {[...title].map((ch, i) => <span aria-hidden key={i} style={{ animationDelay: at(0.25 + i * 0.03) }}>{ch === ' ' ? ' ' : ch}</span>)}
      </h1>
      <TogetherAvatar delayMs={600} size={figure} />
      <div className="summary-tiles">
        {tiles.map((t, i) => {
          const d = HIT_TIMES[Math.min(i, HIT_TIMES.length - 1)]!;
          return (
            <div className="summary-tile" key={t.label} style={{ animationDelay: at(d) }}>
              <strong><CountUp to={t.value} suffix={t.suffix} delayMs={d * 1000} /></strong>
              <span>{t.label}</span>
            </div>
          );
        })}
      </div>
      {note}
      <button className="btn block" onClick={onDone}>{doneLabel}</button>
      {actions}
    </div>
  );
}
