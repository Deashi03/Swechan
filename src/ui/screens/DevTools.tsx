/**
 * Developer tools panel. Hidden until switched on with seven taps on the version row (dev/devSwitch.ts).
 */
import { introConfig, introEveryStart } from '../../config/intro';
import { useEffect, useState } from 'react';
import { previewGift } from '../../config/gift';
import { navigate } from '../app/router';
import { APP_VERSION, devConfig } from '../../config/appConfig';
import {
  addAllWordsToReview, completeTodaysReviewInstantly, getDevState, makeAllCardsDue, recreateTodaysReview, resetAllProgress, simulateStudyHistory, updateDevState, type DevState,
} from '../../dev/devTools';
import { now, todayStudyDate } from '../../lib/clock';
import { toast } from '../components/Toast';
import { askConfirm } from '../components/Confirm';
import { useDevToolsOn } from '../../dev/devSwitch';
import { audioLog, audioState, fx, rebuildAudio, syncLog, type SyncEntry } from '../../feedback/fx';
import { getSpeech } from '../../audio/speech';
import { useSettings } from '../app/hooks';
import { PERF_BUDGET, perf, perfReport, perfSummary, resetPerf } from '../../dev/perfMeter';

export function DevToolsPanel() {
  const shown = useDevToolsOn();
  const [st, setSt] = useState<DevState>(getDevState());
  const [today, setToday] = useState('');
  const [introOn, setIntroOn] = useState(introEveryStart);
  useEffect(() => { todayStudyDate(now()).then(setToday); }, [st.clockOffsetDays]);
  if (!shown) return null;
  const run = async (label: string, fn: () => Promise<unknown>) => { await fn(); toast(label); };
  const shift = async (d: number) => setSt(await updateDevState({ clockOffsetDays: st.clockOffsetDays + d }));
  return (
    <section className="card stack-sm" style={{ borderStyle: 'dashed' }}>
      <h2>Utvecklarverktyg</h2>
      <p className="xsmall muted">Dolda tills de slås på med sju tryck på versionsraden längst ner. {devConfig.resetProgressOnUpdate ? 'Vid varje ny version nollställs all progression automatiskt; en återställningspunkt sparas (Säkerhetskopia → Ångra).' : 'Progressionen behålls mellan versioner. Nollställ den med knappen längst ner (en återställningspunkt sparas).'}</p>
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
        <input type="checkbox" className="switch" checked={st.unlockAllSteps} onChange={async (e) => setSt(await updateDevState({ unlockAllSteps: e.target.checked }))} />
      </label>
      <label className="row between small">
        <span>Testknappar i frågorna (Test: rätt / Test: fel)</span>
        <input type="checkbox" className="switch" checked={st.answerButtons} onChange={async (e) => setSt(await updateDevState({ answerButtons: e.target.checked }))} />
      </label>
      {!introConfig.released && (
        <label className="row between small">
          <span>Visa introduktionen vid varje start<br /><span className="xsmall muted">Den går inte att hoppa över. Slå av här när du vill använda appen som vanligt.</span></span>
          <input type="checkbox" className="switch" checked={introOn} onChange={(e) => { try { localStorage.setItem('swechan.intro', e.target.checked ? 'on' : 'off'); } catch { /* private mode */ } setIntroOn(e.target.checked); }} />
        </label>
      )}
      <button className="btn secondary small" onClick={() => { previewGift(true); navigate({ name: 'welcome' }); }}>Visa julhälsningen (förhandsvisning)</button>
      <PerfMeter />
      <SimulateButtons />
      <AudioDiagnosis />
      <AudioSync />
      <button className="btn secondary small" onClick={() => run('Alla ord ligger nu i repetitionen', addAllWordsToReview)}>Lägg alla ord i repetitionen</button>
      <button className="btn secondary small" onClick={() => run('Alla repetitionskort är förfallna', makeAllCardsDue)}>Gör alla repetitionskort förfallna nu</button>
      <button className="btn secondary small" onClick={() => run('Dagens repetition är planerad på nytt', recreateTodaysReview)}>Planera dagens repetition på nytt</button>
      <button className="btn secondary small" onClick={() => run('Dagens repetition markerad som klar', completeTodaysReviewInstantly)}>Slutför dagens repetition direkt</button>
      <button className="btn secondary small" style={{ color: 'var(--c-error)' }} onClick={async () => { if (await askConfirm('Nollställa all progression nu? En återställningspunkt sparas.', { confirmLabel: 'Nollställ', danger: true })) { await resetAllProgress('Progressionen nollställdes manuellt.'); location.reload(); } }}>Nollställ all progression</button>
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
  const shown = useDevToolsOn();
  const [st, setSt] = useState<DevState>(getDevState());
  const [today, setToday] = useState('');
  useEffect(() => { todayStudyDate(now()).then(setToday); }, [st.clockOffsetDays]);
  if (!shown) return null;
  const shift = async (d: number) => { setSt(await updateDevState({ clockOffsetDays: st.clockOffsetDays + d })); await recreateTodaysReview(); toast(d > 0 ? 'En dag framåt' : 'En dag bakåt'); };
  return (
    <section className="card stack-sm" style={{ borderStyle: 'dashed' }} aria-label="Utvecklarverktyg för repetitionen">
      <h2 className="small" style={{ margin: 0 }}>Testa repetitionen (utvecklare)</h2>
      <PerfMeter />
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

/**
 * 1.5 "Ljudsynk": what happened at the last taps that played a sound. "Efter tryck" is the time from the finger
 * touching the screen until the sound was scheduled; "motor" the engine's state at that moment (anything other
 * than running means the sound waited for it to wake); "uppmätt" the output delay measured with
 * getOutputTimestamp; "väntan" how long the animations wait so that they land with the sound.
 */
function AudioSync() {
  const [rows, setRows] = useState<SyncEntry[]>(syncLog.entries);
  useEffect(() => { const id = setInterval(() => setRows(syncLog.entries), 500); return () => clearInterval(id); }, []);
  return (
    <div className="stack-sm" aria-label="Ljudsynk">
      <div className="row between small"><strong>Ljudsynk</strong><button className="btn secondary small" onClick={() => fx.correct(1)}>Prova ljud</button></div>
      <div className="xsmall muted">Tryck på Prova ljud några gånger, eller svara i ett pass och kom tillbaka hit. Motorn ska stå på <em>running</em>, och efter tryck ska vara under cirka 150 ms (tiden fingret ligger på skärmen räknas med).</div>
      {rows.length === 0 ? <p className="xsmall faint" style={{ margin: 0 }}>Inga ljud ännu.</p> : (
        <table className="xsmall" style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead><tr><th align="left">Efter tryck</th><th align="left">Motor</th><th align="right">Rapp.</th><th align="right">Uppmätt</th><th align="right">Väntan</th></tr></thead>
          <tbody>
            {rows.map((r, i) => (
              <tr key={`${r.at}-${i}`}><td>{r.press === undefined ? '–' : `${r.press} ms`}</td><td>{r.state}</td><td align="right">{r.reported}</td><td align="right">{r.measured}</td><td align="right">{r.lag}</td></tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

/**
 * 1.5.1: Ljuddiagnos. What the effects engine and the speech look like right now, the last things that happened
 * to them, three tests and a report to copy and send. Made for the iPhone 17 home-screen app, where sound came
 * and went; the report tells which part is silent and why.
 */
function AudioDiagnosis() {
  const settings = useSettings();
  const [tick, setTick] = useState(0);
  useEffect(() => { const id = setInterval(() => setTick((t) => t + 1), 500); return () => clearInterval(id); }, []);
  const a = audioState();
  const sp = getSpeech().state?.();
  const standalone = typeof matchMedia !== 'undefined' && matchMedia('(display-mode: standalone)').matches || (navigator as { standalone?: boolean }).standalone === true;
  const ios = /OS (\d+[_\d]*) like Mac OS X/.exec(navigator.userAgent)?.[1]?.replace(/_/g, '.') ?? 'inte iOS';
  const rows: [string, string][] = [
    ['Version', APP_VERSION],
    ['iOS', ios],
    ['Öppnad', standalone ? 'från hemskärmen' : 'i webbläsaren'],
    ['Ljudeffekter (inställning)', a.sound ? 'på' : 'av'],
    ['Motor', `${a.engine}${a.startedByTap ? ', startad av tryck' : ''}`],
    ['Motorns klocka', `${a.clock} s`],
    ['Tyst håll-vaken-signal', a.keepAlive ? 'på' : 'av'],
    ['Ljudsession', a.audioSession],
    ['Motorer byggda', String(a.builds)],
    ['Uppläsning', sp ? `${sp.supported ? sp.voice : 'stöds inte'} (${sp.voices} röster)` : '–'],
    ['Uppläsningar', sp ? `${sp.started} startade av ${sp.asked}` : '–'],
    ['Talkön', sp ? [sp.speaking && 'talar', sp.pending && 'väntar', sp.paused && 'pausad'].filter(Boolean).join(', ') || 'tom' : '–'],
  ];
  const report = () => [...rows.map(([k, v]) => `${k}: ${v}`), '', ...audioLog.entries.map((e) => `${new Date(e.at).toLocaleTimeString('sv-SE')} ${e.text}`)].join('\n');
  const copy = async () => {
    try { await navigator.clipboard.writeText(report()); toast('Rapporten är kopierad'); } catch { toast('Kunde inte kopiera'); }
  };
  void tick;
  return (
    <div className="stack-sm" aria-label="Ljuddiagnos">
      <strong className="small">Ljuddiagnos</strong>
      <div className="xsmall muted">Om ljudet är tyst: tryck på Testton och Testa uppläsning, och sedan Kopiera rapport och skicka den. Hjälper det att trycka Bygg om ljudmotorn?</div>
      <table className="xsmall" style={{ width: '100%', borderCollapse: 'collapse' }}>
        <tbody>{rows.map(([k, v]) => <tr key={k}><td className="muted">{k}</td><td align="right">{v}</td></tr>)}</tbody>
      </table>
      <div className="row" style={{ flexWrap: 'wrap', gap: 8 }}>
        <button className="btn secondary small" onClick={() => fx.correct(1)}>Testton</button>
        <button className="btn secondary small" onClick={() => getSpeech().speak('Hej! Hör du mig?', { rate: settings.ttsRate })}>Testa uppläsning</button>
        <button className="btn secondary small" onClick={() => { rebuildAudio(); fx.correct(1); }}>Bygg om ljudmotorn</button>
        <button className="btn small" onClick={copy}>Kopiera rapport</button>
      </div>
      <div className="xsmall" style={{ maxHeight: 160, overflowY: 'auto', fontFamily: 'ui-monospace, monospace' }} aria-label="Ljudlogg">
        {audioLog.entries.length === 0 ? <span className="faint">Inget har hänt än.</span> : audioLog.entries.map((e, i) => <div key={`${e.at}-${i}`}>{new Date(e.at).toLocaleTimeString('sv-SE')} {e.text}</div>)}
      </div>
    </div>
  );
}

/** 1.16 (etapp 1): the meter – start time, page changes and stops measured on this phone (dev/perfMeter.ts). */
function PerfMeter() {
  const [, setTick] = useState(0);
  useEffect(() => { const id = setInterval(() => setTick((n) => n + 1), 1000); return () => clearInterval(id); }, []);
  const s = perfSummary();
  const mark = (ok: boolean) => (ok ? 'inom målet' : 'över målet');
  const rows: [string, string][] = [
    ['Start', s.startMs === null ? '–' : `${s.startMs} ms`],
    ['Sidbyten', `${s.navCount} st`],
    ['Sidbyte, median', s.navCount ? `${s.navMedian} ms (${mark(s.navMedian <= PERF_BUDGET.navMs)})` : '–'],
    ['Sidbyte, längsta', s.navCount ? `${s.navWorst} ms` : '–'],
    [`Sidbyten över ${PERF_BUDGET.navMs} ms`, `${s.navOver} st`],
    [`Stopp över ${PERF_BUDGET.stopMs} ms`, `${s.stopCount} st${s.stopCount ? `, längsta ${s.stopWorst} ms` : ''}`],
  ];
  const copy = async () => {
    try { await navigator.clipboard.writeText(perfReport(APP_VERSION)); toast('Rapporten är kopierad'); } catch { toast('Kunde inte kopiera'); }
  };
  const slow = [...perf.navs].filter((n) => n.ms > PERF_BUDGET.navMs).slice(-6).reverse();
  return (
    <div className="stack-sm" aria-label="Mätare">
      <strong className="small">Mätare</strong>
      <div className="xsmall muted">Använd appen som vanligt, kom tillbaka hit och tryck Kopiera rapport. Mätaren visar hur lång tid starten och varje sidbyte tog på den här telefonen, och varje gång appen stod still i mer än {PERF_BUDGET.stopMs} ms.</div>
      <table className="xsmall" style={{ width: '100%', borderCollapse: 'collapse' }}>
        <tbody>{rows.map(([k, v]) => <tr key={k}><td className="muted">{k}</td><td align="right">{v}</td></tr>)}</tbody>
      </table>
      {slow.length > 0 && (
        <div className="xsmall" style={{ fontFamily: 'ui-monospace, monospace' }} aria-label="Långsamma sidbyten">
          {slow.map((n, i) => <div key={`${n.at}-${i}`}>{n.ms} ms {n.to}</div>)}
        </div>
      )}
      <div className="row" style={{ flexWrap: 'wrap', gap: 8 }}>
        <button className="btn small" onClick={copy}>Kopiera rapport</button>
        <button className="btn secondary small" onClick={() => { resetPerf(); setTick((n) => n + 1); }}>Nollställ mätaren</button>
      </div>
    </div>
  );
}
