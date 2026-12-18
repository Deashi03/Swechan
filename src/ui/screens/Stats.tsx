/**
 * Statistik (1.5, U5: produktägaren vill ha statistiken som en egen huvudmeny, "som i japanska appen fast
 * bättre"). One screen that answers: how much is left today, how it is going (right on the first try against
 * the goal of 90 %), what is coming (the forecast for seven days), the study days (calendar and answers per day)
 * and how far the words have come (the knowledge staircase).
 */
import { shareWeekCard } from '../stats/weekCard';
import { toast } from '../components/Toast';
import { PageHeader } from '../components/PageHeader';
import { PageSkeleton } from '../components/Skeleton';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { ensureDailySession } from '../../daily/dailySession';
import { addDays, diffDays, weekdayShortSv } from '../../lib/date';
import { computeForecast } from '../../stats/forecast';
import { computeStats, RETENTION_DAYS, type Stats } from '../../stats/stats';
import { getDb, getMeta } from '../../storage/db';
import type { StreakState } from '../../storage/types';
import { useStreak, useToday } from '../app/hooks';
import { goBack, navigate } from '../app/router';
import { Avatar } from '../avatar/Avatar';
import { Icon } from '../components/Icon';

const LEVELS = [
  { key: 'introduced', sv: 'Introducerade', help: 'Du har mött ordet.' },
  { key: 'understood', sv: 'Förstådda', help: 'Rätt betydelse på första försöket minst en gång.' },
  { key: 'active', sv: 'Aktivt behärskade', help: 'Stavat (och böjt) rätt på första försöket.' },
  { key: 'consolidated', sv: 'Långsiktigt befästa', help: 'Minnet håller minst tre veckor.' },
] as const;

const DIM_SV = { all: 'Alla', meaning: 'Betydelse', spelling: 'Stavning', inflection: 'Böjning' } as const;
const GOAL = 0.9;
const fmt = new Intl.NumberFormat('sv-SE');
const dayLabel = (date: string, today: string) => (date === today ? 'i dag' : weekdayShortSv(date));

export function StatsScreen() {
  const today = useToday();
  const streak = useStreak();
  const [ready, setReady] = useState(false);
  useEffect(() => { if (today) void ensureDailySession().then(() => setReady(true)); }, [today]);
  const data = useLiveQuery(async () => {
    if (!today || !ready) return undefined;
    const day = await getDb().dailySessions.get(today);
    if (!day) return undefined;
    const [stats, forecast, installDate] = await Promise.all([computeStats(), computeForecast(day), getMeta<string>('installDate')]);
    return { day, stats, forecast, installDate: installDate ?? today };
  }, [today, ready]);
  if (!data || !today) return <div className="stack"><PageHeader title="Statistik" onBack={() => goBack({ name: 'home' })} backLabel="Hem" /><PageSkeleton /></div>;
  const { day, stats, forecast } = data;
  const left = day.noReviewMaterial ? 0 : Math.max(0, day.reviewPlan.length - day.reviewIndex);
  const done = day.reviewIndex;
  const empty = stats.levels.introduced === 0;

  return (
    <div className="stack">
      {/* 1.17 (del 2, D2): Statistik opens from Urara's menu on the home screen. */}
      {/* 1.18 (del 5, U4): one title. The heading is for screen readers, the header shows it. */}
      <PageHeader title="Statistik" onBack={() => goBack({ name: 'home' })} backLabel="Hem" />
      <h1 className="sr-only">Statistik</h1>

      {empty && (
        <section className="card empty-state">
          <Avatar name="urara" size={72} label="Urara" />
          <div className="stack-sm">
            <strong>Här växer din statistik</strong>
            <span className="small muted">Gör dagens modul, så syns orden, svaren och prognosen här från i morgon.</span>
            <button className="btn small" onClick={() => navigate({ name: 'home' })}>Till dagens pass</button>
          </div>
        </section>
      )}
      {/* U4: until there is something to show, the welcome card stands alone. */}
      {!empty && <>

      <section className="card stack-sm" aria-label="I dag">
        <div className="row between">
          <span><strong style={{ fontSize: 'var(--fs-xl)' }}>{left}</strong> <span className="small muted">ord kvar att repetera i dag</span></span>
          {day.completedAt && <span className="chip done"><Icon name="check" size={14} /> Dagen klar</span>}
        </div>
        <div className="meter" role="img" aria-label={`${done} av ${done + left} repeterade i dag`}>
          <span style={{ width: `${done + left ? (done / (done + left)) * 100 : 0}%` }} />
        </div>
        <span className="xsmall muted">{done} repeterade hittills i dag{left === 0 && !day.noReviewMaterial ? ', allt klart' : ''}.</span>
      </section>

      <div className="tiles">
        <Ring rows={stats.retention} />
        <Tile icon="flame" tone="streak" value={streak?.current ?? 0} label={streak?.current === 1 ? 'dag i rad' : 'dagar i rad'} />
        <Tile value={streak?.longest ?? 0} label="längsta svit" />
        <Tile icon="snow" tone="freeze" value={streak?.freezes ?? 0} label="freezes kvar" />
        <Tile value={stats.levels.introduced} label="ord du har mött" />
        <Tile value={stats.modulesCompleted} label="moduler klara" />
      </div>

      <section className="card stack-sm" aria-labelledby="forecast-h">
        <h2 id="forecast-h" className="card-title">Kommande repetitioner</h2>
        <span className="xsmall muted">Ord som ska repeteras de närmaste sju dagarna. I morgon cirka {forecast.tomorrow.minutes} min{forecast.tomorrow.waiting ? `, ${forecast.tomorrow.waiting} ord får vänta en dag` : ''}.</span>
        <Bars unit="ord" data={forecast.days.map((d) => ({ key: d.date, label: dayLabel(d.date, today), value: d.count, today: d.date === today }))} />
      </section>

      <section className="card stack-sm" aria-labelledby="days-h">
        <h2 id="days-h" className="card-title">Svar per dag</h2>
        <span className="xsmall muted">Senaste 14 dagarna. Mörkt: repetition, ljust: nya ord.</span>
        <Bars unit="svar" stacked labelEvery={2} data={stats.perDay.map((d) => ({ key: d.date, label: dayLabel(d.date, today), value: d.review, extra: d.learn, today: d.date === today, frozen: streak?.history[d.date] === 'frozen' }))} />
      </section>

      {streak && <Calendar streak={streak} today={today} start={data.installDate} />}

      <section className="card stack-sm" aria-labelledby="levels-h">
        <h2 id="levels-h" className="card-title">Hur långt orden har kommit</h2>
        <Staircase levels={stats.levels} />
      </section>

      <Retention rows={stats.retention} />
      {/* 1.18 (del 5, Ö4): the week as a picture, for the share sheet. */}
      <button className="btn secondary block" onClick={async () => { const r = await shareWeekCard(today); if (r === 'saved') toast('Bilden är sparad'); else if (r === 'failed') toast('Bilden kunde inte göras'); }}>
        <Icon name="share" size={18} /> Dela veckan som bild
      </button>
      </>}
    </div>
  );
}

function Tile({ value, label, icon, tone }: { value: number; label: string; icon?: string; tone?: 'streak' | 'freeze' }) {
  return (
    <div className="tile">
      <strong className={tone ? `tone-${tone}` : undefined}>{icon && <Icon name={icon} size={20} />}{fmt.format(value)}</strong>
      <span>{label}</span>
    </div>
  );
}

/** Right on the first try in the review, against the goal of 90 % (what FSRS aims at). */
function Ring({ rows }: { rows: Stats['retention'] }) {
  const all = rows[0];
  const share = all && all.answers ? all.first / all.answers : null;
  const r = 26, c = 2 * Math.PI * r;
  return (
    <div className="tile hero ring-tile" aria-label={share === null ? 'Rätt på första försöket: inga repetitioner ännu' : `Rätt på första försöket: ${Math.round(share * 100)} procent, målet är 90`}>
      <svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true">
        <circle cx="32" cy="32" r={r} fill="none" stroke="var(--c-surface-2)" strokeWidth="7" />
        {share !== null && <circle cx="32" cy="32" r={r} fill="none" stroke={share >= GOAL - 0.05 ? 'var(--c-success)' : 'var(--c-primary)'} strokeWidth="7" strokeLinecap="round" strokeDasharray={`${c * share} ${c}`} transform="rotate(-90 32 32)" />}
        <line x1="32" y1="2" x2="32" y2="10" transform={`rotate(${GOAL * 360} 32 32)`} stroke="var(--c-text)" strokeWidth="2" />
      </svg>
      <span className="ring-text">
        <strong>{share === null ? '–' : `${Math.round(share * 100)} %`}</strong>
        <span>rätt på första försöket · mål 90 %</span>
      </span>
    </div>
  );
}

type Bar = { key: string; label: string; value: number; extra?: number; today?: boolean; frozen?: boolean };
function Bars({ data, unit, stacked, labelEvery = 1 }: { data: Bar[]; unit: string; stacked?: boolean; labelEvery?: number }) {
  const max = Math.max(1, ...data.map((d) => d.value + (stacked ? d.extra ?? 0 : 0)));
  return (
    <div className="bars" role="img" aria-label={data.map((d) => `${d.label}: ${d.value + (d.extra ?? 0)} ${unit}`).join(', ')}>
      {data.map((d, i) => {
        const total = d.value + (stacked ? d.extra ?? 0 : 0);
        return (
          <div className="bar-col" key={d.key}>
            <div className="bar-track">
              {total > 0 && total === max && <span className="bar-value">{total}</span>}
              {d.frozen && <span className="bar-frozen" title="Skyddad av en freeze"><Icon name="snow" size={13} /></span>}
              {stacked && (d.extra ?? 0) > 0 && <div className="bar extra" style={{ height: `${((d.extra ?? 0) / max) * 100}%` }} />}
              <div className={`bar${d.value === 0 && !(stacked && d.extra) ? ' zero' : ''}`} style={{ height: `${(d.value / max) * 100}%` }} />
            </div>
            <span className={`bar-label${d.today ? ' today' : ''}`}>{(data.length - 1 - i) % labelEvery === 0 ? d.label : ''}</span>
          </div>
        );
      })}
    </div>
  );
}

/** The last five weeks of study days: done, saved by a freeze, or missed. */
function Calendar({ streak, today, start }: { streak: StreakState; today: string; start: string }) {
  // Weeks start on Monday; five rows ending with the current week.
  const dow = (new Date(`${today}T12:00:00Z`).getUTCDay() + 6) % 7;
  const first = addDays(today, -dow - 28);
  const days = Array.from({ length: 35 }, (_, i) => addDays(first, i));
  const mark = (d: string) => {
    const h = streak.history[d];
    if (d === today) return h === 'completed' ? 'done' : 'today';
    if (diffDays(today, d) > 0) return 'future';
    if (h === 'completed') return 'done';
    if (h === 'frozen') return 'frozen';
    return d < start ? 'before' : 'missed';
  };
  const studied = days.filter((d) => mark(d) === 'done').length;
  return (
    <section className="card stack-sm" aria-labelledby="cal-h">
      <div className="row between"><h2 id="cal-h" className="card-title">Studiedagar</h2><span className="xsmall muted">{studied} av de senaste 35 dagarna</span></div>
      <div className="cal">
        {['må', 'ti', 'on', 'to', 'fr', 'lö', 'sö'].map((w) => <span key={w} className="cal-head">{w}</span>)}
        {days.map((d) => {
          const m = mark(d);
          return <span key={d} className={`cal-day ${m}`} title={d}>{m === 'frozen' ? <Icon name="snow" size={12} /> : Number(d.slice(8))}</span>;
        })}
      </div>
      <span className="xsmall muted">Var sjunde studiedag ger en freeze. Missar du en dag används den av sig själv, så att sviten ligger kvar.</span>
    </section>
  );
}

/** The four knowledge levels as a staircase: every step is a subset of the one before. */
function Staircase({ levels }: { levels: Stats['levels'] }) {
  const max = Math.max(1, levels.introduced);
  return (
    <div className="stairs">
      {LEVELS.map((l, i) => (
        <div key={l.key} className="stair" style={{ '--i': i } as React.CSSProperties}>
          <div className="stair-bar" style={{ width: `${Math.max(levels[l.key] ? 8 : 0, (levels[l.key] / max) * 100)}%` }} />
          <div className="row between small"><span><strong>{l.sv}</strong> <span className="xsmall muted">{l.help}</span></span><strong>{fmt.format(levels[l.key])}</strong></div>
        </div>
      ))}
    </div>
  );
}

/** 1.1: is the schedule working? FSRS aims at about 90 % right on the first try. */
function Retention({ rows }: { rows: Stats['retention'] }) {
  const all = rows[0];
  return (
    <section className="card small stack-sm" aria-labelledby="ret-h">
      <h2 id="ret-h" className="card-title">Rätt på första försöket</h2>
      <span className="xsmall muted">Repetitionen, senaste {RETENTION_DAYS} dagarna. Målet är ungefär 90 %. Mycket lägre betyder att för mycket hinner glömmas, mycket högre att orden kunde komma mer sällan.</span>
      {!all || all.answers === 0 ? <p className="muted" style={{ margin: 0 }}>Inga repetitioner ännu.</p> : rows.filter((r) => r.answers > 0).map((r) => (
        <div key={r.dimension} className="row between">
          <span>{DIM_SV[r.dimension]} <span className="xsmall muted">({fmt.format(r.answers)} svar)</span></span>
          <strong>{Math.round((r.first / r.answers) * 100)} %</strong>
        </div>
      ))}
    </section>
  );
}
