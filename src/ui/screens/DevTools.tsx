/**
 * Developer tools panel (development phase only, devConfig.toolsEnabled).
 */
import { useEffect, useState } from 'react';
import { APP_VERSION, devConfig } from '../../config/appConfig';
import {
  addAllWordsToReview, completeTodaysReviewInstantly, getDevState, makeAllCardsDue, recreateTodaysReview, resetAllProgress, simulateStudyHistory, updateDevState, type DevState,
} from '../../dev/devTools';
import { now, todayStudyDate } from '../../lib/clock';
import { toast } from '../components/Toast';

export function DevToolsPanel() {
  const [st, setSt] = useState<DevState>(getDevState());
  const [today, setToday] = useState('');
  useEffect(() => { todayStudyDate(now()).then(setToday); }, [st.clockOffsetDays]);
  if (!devConfig.toolsEnabled) return null;
  const run = async (label: string, fn: () => Promise<unknown>) => { await fn(); toast(label); };
  const shift = async (d: number) => setSt(await updateDevState({ clockOffsetDays: st.clockOffsetDays + d }));
  return (
    <section className="card stack-sm" style={{ borderStyle: 'dashed' }}>
      <h2>Utvecklarverktyg</h2>
      <p className="xsmall muted">Bara under utvecklingen. Vid varje ny version nollställs all progression automatiskt{devConfig.resetProgressOnUpdate ? '' : ' (avstängt)'}; en återställningspunkt sparas (Säkerhetskopia → Ångra).</p>
      <div className="row between small">
        <span>Simulerat datum<br /><strong>{today}</strong>{st.clockOffsetDays !== 0 && <span className="muted"> ({st.clockOffsetDays > 0 ? '+' : ''}{st.clockOffsetDays} d)</span>}</span>
        <span className="row">
          <button className="btn secondary small" onClick={() => shift(-1)}>−1 dag</button>
          <button className="btn small" onClick={() => shift(1)}>+1 dag</button>
        </span>
      </div>
      {st.clockOffsetDays !== 0 && <button className="btn ghost small" onClick={async () => setSt(await updateDevState({ clockOffsetDays: 0 }))}>Tillbaka till riktigt datum</button>}
      <label className="row between small">
        <span>Lås upp alla modulsteg</span>
        <input type="checkbox" checked={st.unlockAllSteps} onChange={async (e) => setSt(await updateDevState({ unlockAllSteps: e.target.checked }))} style={{ width: 24, height: 24 }} />
      </label>
      <label className="row between small">
        <span>Testknappar i frågorna (Test: rätt / Test: fel)</span>
        <input type="checkbox" checked={st.answerButtons} onChange={async (e) => setSt(await updateDevState({ answerButtons: e.target.checked }))} style={{ width: 24, height: 24 }} />
      </label>
      <SimulateButtons />
      <button className="btn secondary small" onClick={() => run('Alla ord ligger nu i repetitionen', addAllWordsToReview)}>Lägg alla ord i repetitionen</button>
      <button className="btn secondary small" onClick={() => run('Alla repetitionskort är förfallna', makeAllCardsDue)}>Gör alla repetitionskort förfallna nu</button>
      <button className="btn secondary small" onClick={() => run('Dagens repetition är planerad på nytt', recreateTodaysReview)}>Planera dagens repetition på nytt</button>
      <button className="btn secondary small" onClick={() => run('Dagens repetition markerad som klar', completeTodaysReviewInstantly)}>Slutför dagens repetition direkt</button>
      <button className="btn secondary small" style={{ color: 'var(--c-error)' }} onClick={async () => { if (confirm('Nollställa all progression nu? (En återställningspunkt sparas.)')) { await resetAllProgress('Progressionen nollställdes manuellt.'); location.reload(); } }}>Nollställ all progression</button>
      <p className="xsmall faint">Version {APP_VERSION}</p>
    </section>
  );
}

/** 1.3.1: one tap fills the review pool with a realistic history (modules learned and reviewed on past days). */
function SimulateButtons() {
  const [busy, setBusy] = useState(false);
  const sim = async (days: number) => {
    setBusy(true);
    try {
      const r = await simulateStudyHistory({ days });
      toast(`${r.modules} moduler, ${r.reviews} repetitioner. ${r.dueToday} ord att repetera i dag.`);
    } finally { setBusy(false); }
  };
  return (
    <div className="stack-sm">
      <div className="xsmall muted">Simulera studier bakåt i tiden: en modul varannan dag och dagens repetition varje dag (85 % rätt). Korten får olika intervall, färdigheter och svåra ord, och i dag finns ord att repetera.</div>
      <div className="row" style={{ gap: 8 }}>
        <button className="btn secondary small grow" disabled={busy} onClick={() => sim(14)}>{busy ? 'Simulerar…' : '2 veckor'}</button>
        <button className="btn secondary small grow" disabled={busy} onClick={() => sim(60)}>{busy ? 'Simulerar…' : '2 månader'}</button>
      </div>
    </div>
  );
}

/**
 * 1.3.1: the developer tools for the repetition engine, on the Repetition screen: simulate a history,
 * travel in time and make cards due, without going to Settings.
 */
export function DevReviewTools() {
  const [st, setSt] = useState<DevState>(getDevState());
  const [today, setToday] = useState('');
  useEffect(() => { todayStudyDate(now()).then(setToday); }, [st.clockOffsetDays]);
  if (!devConfig.toolsEnabled) return null;
  const shift = async (d: number) => { setSt(await updateDevState({ clockOffsetDays: st.clockOffsetDays + d })); await recreateTodaysReview(); toast(d > 0 ? 'En dag framåt' : 'En dag bakåt'); };
  return (
    <section className="card stack-sm" style={{ borderStyle: 'dashed' }} aria-label="Utvecklarverktyg för repetitionen">
      <h2 className="small" style={{ margin: 0 }}>Testa repetitionen (utvecklare)</h2>
      <SimulateButtons />
      <div className="row between small">
        <span>Datum <strong>{today}</strong>{st.clockOffsetDays !== 0 && <span className="muted"> ({st.clockOffsetDays > 0 ? '+' : ''}{st.clockOffsetDays} d)</span>}</span>
        <span className="row" style={{ gap: 6 }}>
          <button className="btn secondary small" onClick={() => shift(-1)}>−1 dag</button>
          <button className="btn small" onClick={() => shift(1)}>+1 dag</button>
        </span>
      </div>
      <div className="row" style={{ gap: 8 }}>
        <button className="btn ghost small grow" onClick={async () => { await makeAllCardsDue(); toast('Alla kort är förfallna'); }}>Gör alla kort förfallna</button>
        <button className="btn ghost small grow" onClick={async () => { await recreateTodaysReview(); toast('Dagens repetition är planerad på nytt'); }}>Planera om dagen</button>
      </div>
      <p className="xsmall faint" style={{ margin: 0 }}>Kortets tillstånd syns i ordboken under varje betydelse.</p>
    </section>
  );
}
