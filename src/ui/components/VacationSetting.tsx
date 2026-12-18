/** 1.18 (del 5, Q3): vacation mode in Settings → Studier. */
import { useLiveQuery } from 'dexie-react-hooks';
import { useState } from 'react';
import { activeVacation, endVacation, getVacation, startVacation, VACATION_MAX_DAYS } from '../../daily/vacation';
import { addDays, diffDays } from '../../lib/date';
import { getDb } from '../../storage/db';
import { useToday } from '../app/hooks';
import { toast } from './Toast';

const MONTHS = ['januari', 'februari', 'mars', 'april', 'maj', 'juni', 'juli', 'augusti', 'september', 'oktober', 'november', 'december'];
export const dateSv = (d: string) => `${Number(d.slice(8, 10))} ${MONTHS[Number(d.slice(5, 7)) - 1]}`;

export function VacationSetting() {
  const today = useToday();
  const v = useLiveQuery(() => getVacation(), []);
  const doneToday = useLiveQuery(async () => (today ? !!(await getDb().dailySessions.get(today))?.completedAt : false), [today]);
  const [until, setUntil] = useState('');
  if (!today) return null;
  const active = activeVacation(v, today);
  if (active) {
    const away = diffDays(active.from, today) >= 0;
    return (
      <div className="setting-block stack-sm">
        <span>Semesterläge<br /><span className="xsmall muted">{away ? 'Du är borta' : `Från ${dateSv(active.from)}`} till och med {dateSv(active.until)}. Sviten står kvar utan att freezes går åt, och orden som förfaller sprids över första veckan efteråt.</span></span>
        <button className="btn secondary small" onClick={async () => { await endVacation(today); toast(away ? 'Välkommen tillbaka!' : 'Semesterläget är avstängt'); }}>{away ? 'Jag är tillbaka' : 'Stäng av'}</button>
      </div>
    );
  }
  // Away from tomorrow if today's pass is done, otherwise from today.
  const from = doneToday ? addDays(today, 1) : today;
  const max = addDays(from, VACATION_MAX_DAYS);
  return (
    <div className="setting-block stack-sm">
      <span>Semesterläge<br /><span className="xsmall muted">Borta en tid? Sviten står kvar utan att freezes går åt, och de förfallna orden sprids över första veckan när du kommer tillbaka.</span></span>
      <div className="row wrap" style={{ gap: 8 }}>
        <label className="small">Borta till och med <input className="input" type="date" min={from} max={max} value={until} onChange={(e) => setUntil(e.target.value)} aria-label="Borta till och med" style={{ width: 'auto' }} /></label>
        <button className="btn secondary small" disabled={!until || until < from || until > max} onClick={async () => { const r = await startVacation(from, until); toast(`Semesterläge till och med ${dateSv(r.until)}`); setUntil(''); }}>Slå på</button>
      </div>
    </div>
  );
}
