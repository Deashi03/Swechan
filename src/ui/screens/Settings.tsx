import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { loadPronunciations, setPronunciation, usePronunciationMap } from '../../audio/pronunciation';
import { APP_VERSION, sessionConfig } from '../../config/appConfig';
import { allWordImages } from '../../content/images';
import { getContent } from '../../content/repository';
import { getScheduler } from '../../repetition/fsrsScheduler';
import { downloadJson, exportBackup, hasRestorePoint, importBackup, undoLastImport } from '../../storage/backup';
import { getMeta, requestPersistentStorage } from '../../storage/db';
import { updateSettings } from '../../storage/settings';
import type { PlacementResult } from '../../storage/types';
import { useSettings } from '../app/hooks';
import { href, navigate } from '../app/router';
import { toast } from '../components/Toast';
import { DevToolsPanel } from './DevTools';
import { downloadEverything } from '../app/prefetch';

/** 1.2: lessons and dictionary are loaded when needed; this downloads everything for offline use. */
function OfflineDownload() {
  const [progress, setProgress] = useState<{ done: number; total: number } | null>(null);
  const [finished, setFinished] = useState(false);
  const start = () => {
    setFinished(false);
    setProgress({ done: 0, total: 1 });
    void downloadEverything((done, total) => setProgress({ done, total })).then(() => { setProgress(null); setFinished(true); });
  };
  return (
    <section className="card stack-sm">
      <h2>Offline</h2>
      <p className="small muted">Moduler du har påbörjat och orden du repeterar sparas på enheten automatiskt. Vill du kunna öppna alla moduler och hela ordboken utan internet kan du ladda ner allt (cirka 40 MB). Det tar några minuter.</p>
      {progress ? (
        <div className="stack-sm" role="status">
          <div className="progress"><span style={{ width: `${Math.round((progress.done / progress.total) * 100)}%` }} /></div>
          <span className="xsmall muted">Laddar ner … {Math.round((progress.done / progress.total) * 100)} %</span>
        </div>
      ) : <button className="btn secondary block" onClick={start}>Ladda ner allt för offline</button>}
      {finished && <p className="small" role="status">Allt är nedladdat.</p>}
    </section>
  );
}

function SoundSettings() {
  const s = useSettings();
  const says = usePronunciationMap();
  useEffect(() => { void loadPronunciations(); }, []);
  const words = Object.entries(says);
  return (
    <section className="card stack-sm">
      <h2>Ljud och övningar</h2>
      <label className="row between">
        <span>Ljudeffekter<br /><span className="xsmall muted">Rätt, fel, svit och avslutning. Skapas i appen, inga ljudfiler.</span></span>
        <input type="checkbox" checked={s.sound} onChange={(e) => updateSettings({ sound: e.target.checked })} style={{ width: 24, height: 24 }} />
      </label>
      <label className="row between">
        <span>Vibration<br /><span className="xsmall muted">På telefoner som stöder det.</span></span>
        <input type="checkbox" checked={s.haptics} onChange={(e) => updateSettings({ haptics: e.target.checked })} style={{ width: 24, height: 24 }} />
      </label>
      <label className="row between">
        <span>Ljudfördröjning: {s.audioLag} ms<br /><span className="xsmall muted">Om ljudet kommer efter animationen (till exempel med Bluetooth-hörlurar) väntar animationerna så här mycket extra.</span></span>
        <input type="range" min={0} max={300} step={20} value={s.audioLag} onChange={(e) => updateSettings({ audioLag: Number(e.target.value) })} aria-label="Ljudfördröjning" />
      </label>
      <label className="row between">
        <span>Instruktion på japanska<br /><span className="xsmall muted">En rad på japanska under uppgiften i övningarna.</span></span>
        <input type="checkbox" checked={s.jaInstruction} onChange={(e) => updateSettings({ jaInstruction: e.target.checked })} style={{ width: 24, height: 24 }} />
      </label>
      <div className="stack-sm">
        <span>Egna uttal<br /><span className="xsmall muted">Rätta ett ord med ”Fel uttal?” vid ordet. Rättningen gäller överallt där ordet läses upp och följer med i säkerhetskopian.</span></span>
        {words.length === 0 ? <span className="xsmall muted">Inga rättade ord.</span> : (
          <ul className="say-list">
            {words.map(([w, say]) => (
              <li key={w} className="row between">
                <span lang="sv"><strong>{w}</strong> läses som ”{say}”</span>
                <span className="row">
                  <button className="btn ghost small" onClick={() => getSpeech().speak(w, { rate: s.ttsRate })}>Lyssna</button>
                  <button className="btn ghost small" onClick={() => void setPronunciation(w, null)}>Ta bort</button>
                </span>
              </li>
            ))}
          </ul>
        )}
      </div>
    </section>
  );
}

export function SettingsScreen() {
  const s = useSettings();
  const placement = useLiveQuery(() => getMeta<PlacementResult>('placement'), []);
  const restore = useLiveQuery(() => hasRestorePoint(), []);
  const [voice, setVoice] = useState<string | null | undefined>(undefined);
  const [persisted, setPersisted] = useState<boolean | null>(null);
  const [importMsg, setImportMsg] = useState<string | null>(null);
  const file = useRef<HTMLInputElement>(null);
  useEffect(() => { getSpeech().isAvailable().then((ok) => setVoice(ok ? getSpeech().voiceName : null)); navigator.storage?.persisted?.().then(setPersisted).catch(() => setPersisted(null)); }, []);

  const doExport = async () => {
    const b = await exportBackup();
    downloadJson(`swechan-backup-${b.exportedAt.slice(0, 10)}.json`, b);
    toast('Säkerhetskopian är skapad');
  };
  const doImport = async (f: File) => {
    if (!confirm('Importera säkerhetskopian? Nuvarande data ersätts (en återställningspunkt sparas först).')) return;
    const r = await importBackup(await f.text());
    setImportMsg(r.ok ? `Importerat: ${r.counts.cards} repetitionskort, ${r.counts.modules} moduler, ${r.counts.savedWords} sparade ord.` : r.error);
  };

  return (
    <div className="stack">
      <button className="btn ghost small" style={{ paddingLeft: 0 }} onClick={() => navigate({ name: 'home' })}>‹ Hem</button>
      <h1>Inställningar</h1>

      <section className="card stack-sm">
        <h2>Studier</h2>
        <label className="row between">
          <span>Högst antal ord att repetera per dag<br /><span className="xsmall muted">Standard {sessionConfig.defaultDailyReviewCount}. Du repeterar bara de ord som ska repeteras, högst så här många. Gäller från nästa dag.</span></span>
          <span className="row">
            <button className="icon-btn" aria-label="Minska" onClick={() => updateSettings({ dailyReviewCount: s.dailyReviewCount - 5 })}>−</button>
            <strong aria-live="polite">{s.dailyReviewCount}</strong>
            <button className="icon-btn" aria-label="Öka" onClick={() => updateSettings({ dailyReviewCount: s.dailyReviewCount + 5 })}>+</button>
          </span>
        </label>
        <div className="row between">
          <span>Nivåtest<br /><span className="xsmall muted">{placement?.estimatedLevel ? `Uppskattad nivå: ungefär ${placement.estimatedLevel}` : placement?.skipped ? 'Överhoppat' : 'Inte gjort'}</span></span>
          <a className="btn secondary small" href={href({ name: 'placement' })}>{placement && !placement.skipped ? 'Gör om' : 'Gör testet'}</a>
        </div>
      </section>

      <section className="card stack-sm">
        <h2>Visning</h2>
        <label className="row between">
          <span>Visa furigana</span>
          <input type="checkbox" checked={s.furigana} onChange={(e) => updateSettings({ furigana: e.target.checked })} style={{ width: 24, height: 24 }} />
        </label>
        <label className="row between">
          <span>Animationer</span>
          <select value={s.reducedMotion} onChange={(e) => updateSettings({ reducedMotion: e.target.value as never })} className="input" style={{ width: 'auto', minHeight: 40, fontSize: 'var(--fs-sm)' }}>
            <option value="system">Följ systemet</option>
            <option value="reduce">Minska</option>
            <option value="full">Visa alla</option>
          </select>
        </label>
        <label className="row between">
          <span>Jonathans animationer<br /><span className="xsmall muted">Skylten vid tio i rad, firandet och de andra ställena där han visas.</span></span>
          <input type="checkbox" checked={s.avatarJonathan} onChange={(e) => updateSettings({ avatarJonathan: e.target.checked })} style={{ width: 24, height: 24 }} />
        </label>
        <label className="row between">
          <span>Uraras animationer<br /><span className="xsmall muted">Jublet vid fem i rad, firandet och hälsningarna. Avstängt står hon still på startsidan.</span></span>
          <input type="checkbox" checked={s.avatarUrara} onChange={(e) => updateSettings({ avatarUrara: e.target.checked })} style={{ width: 24, height: 24 }} />
        </label>
        <div className="row between">
          <span>Uppläsning (svensk röst)<br /><span className="xsmall muted">{voice === undefined ? 'Kontrollerar…' : voice ? `Röst: ${voice}` : 'Ingen svensk röst hittades på enheten'}</span></span>
          {voice && <button className="btn secondary small" onClick={() => getSpeech().speak('Hej! Välkommen till Swechan.', { rate: s.ttsRate })}>Testa</button>}
        </div>
        <label className="row between">
          <span>Taltempo</span>
          <input type="range" min={0.6} max={1.2} step={0.1} value={s.ttsRate} onChange={(e) => updateSettings({ ttsRate: Number(e.target.value) })} aria-label="Taltempo" />
        </label>
        <div className="xsmall muted">Studiedatum: enhetens lokala tid{s.timeZone ? ` (fast tidszon: ${s.timeZone})` : ''}. En ny studiedag börjar klockan 0{sessionConfig.dayStartHour}.00, så att öva efter midnatt räknas till kvällen innan.</div>
      </section>

      <SoundSettings />

      <section className="card stack-sm">
        <h2>Säkerhetskopia</h2>
        <p className="small muted">Din progression sparas bara lokalt på den här enheten. Lokal lagring är inte en permanent säkerhetskopia – exportera regelbundet och spara filen t.ex. i iCloud Drive.</p>
        <button className="btn block" onClick={doExport}>Exportera progression</button>
        <button className="btn secondary block" onClick={() => file.current?.click()}>Importera säkerhetskopia</button>
        <input ref={file} type="file" accept="application/json,.json" hidden onChange={(e) => { const f = e.target.files?.[0]; if (f) doImport(f); e.target.value = ''; }} />
        {importMsg && <p className="small" role="status">{importMsg}</p>}
        {restore && (
          <button className="btn ghost small" onClick={async () => { if (confirm('Ångra senaste importen och återställ datan som fanns innan?')) { await undoLastImport(); toast('Återställt'); } }}>
            Ångra senaste import ({new Date(restore).toLocaleString('sv-SE')})
          </button>
        )}
        <div className="row between xsmall muted">
          <span>Skyddad lagring: {persisted === null ? 'okänt' : persisted ? 'ja' : 'nej'}</span>
          {!persisted && <button className="btn ghost small" onClick={async () => setPersisted(await requestPersistentStorage())}>Begär skydd</button>}
        </div>
      </section>

      <OfflineDownload />

      <DevToolsPanel />

      <a className="card clickable" href={href({ name: 'stats' })} style={{ textDecoration: 'none' }}><strong>Statistik och kunskapsutveckling ›</strong></a>

      <details className="card small">
        <summary><strong>Bildkällor</strong></summary>
        <p className="muted">Illustrationerna är ritade för Swechan. Fotona är fritt licensierade:</p>
        <ul className="stack-sm" style={{ paddingLeft: 18, margin: 0 }}>
          {allWordImages().map((img) => img.kind === 'photo' && (
            <li key={img.senseId}>
              <span lang="sv">{getContent().getLex(img.senseId)?.entry.lemma}</span>: <a href={img.credit.source} target="_blank" rel="noreferrer">{img.credit.title}</a> av {img.credit.creator}, <a href={img.credit.licenseUrl} target="_blank" rel="noreferrer">{img.credit.license}</a> (beskuren och komprimerad)
            </li>
          ))}
        </ul>
      </details>

      <section className="small muted stack-sm">
        <div>Swechan {APP_VERSION}</div>
        <div>Repetitionsalgoritm: {getScheduler().name}</div>
        <div>Innehållet i version 0.1 är framtaget med AI-stöd och har ännu inte granskats av en mänsklig språkgranskare.</div>
      </section>
    </div>
  );
}
