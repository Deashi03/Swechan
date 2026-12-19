import { buildStudyData } from '../../dev/studyData';
import { downloadJson, previewBackup, type BackupPreview } from '../../storage/backup';
import { sendAllReports } from '../components/ReportSheet';
import { VacationSetting } from '../components/VacationSetting';
import { Ja } from '../components/Ja';
import { startTour } from '../../tour/tourState';
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { loadPronunciations, setPronunciation, usePronunciationMap } from '../../audio/pronunciation';
import { APP_VERSION, sessionConfig } from '../../config/appConfig';
import { allWordImages } from '../../content/images';
import { getContent } from '../../content/repository';
import { getScheduler } from '../../repetition/fsrsScheduler';
import { hasRestorePoint, importBackup, saveBackupFile, undoLastImport } from '../../storage/backup';
import { getExcluded, includeWord } from '../../learning/excluded';
import { getReports, removeReport, reportsAsText, REPORT_KINDS } from '../../learning/errorReports';
import { PageHeader } from '../components/PageHeader';
import { Segmented, SettingSlider, SettingSwitch } from '../components/Controls';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { getMeta, requestPersistentStorage } from '../../storage/db';
import { updateSettings } from '../../storage/settings';
import type { PlacementResult } from '../../storage/types';
import { useSettings } from '../app/hooks';
import { goBack, href, navigate } from '../app/router';
import { toast } from '../components/Toast';
import { askConfirm } from '../components/Confirm';
import { DEV_SWITCH_TAPS, devToolsOn, setDevToolsOn } from '../../dev/devSwitch';
import { loadDevState } from '../../dev/devTools';
import { Icon } from '../components/Icon';
import { DevToolsPanel } from './DevTools';
import { measureReport, resetMeasure } from '../../dev/measure';
import { getDb } from '../../storage/db';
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
  const [voice, setVoice] = useState<string | null | undefined>(undefined);
  useEffect(() => { void getSpeech().isAvailable().then((ok) => setVoice(ok ? getSpeech().voiceName : null)); }, []);
  const says = usePronunciationMap();
  useEffect(() => { void loadPronunciations(); }, []);
  const words = Object.entries(says);
  return (
    <section className="card stack-sm">
      <h2>Ljud och övningar</h2>
      <SettingSwitch label="Ljudeffekter" hint="Rätt, fel, svit och avslutning. Skapas i appen, inga ljudfiler." checked={s.sound} onChange={(v) => updateSettings({ sound: v })} />
      <SettingSlider label={<>Ljudfördröjning: {s.audioLag} ms</>} hint="Om ljudet kommer efter animationen (till exempel med Bluetooth-hörlurar) väntar animationerna så här mycket extra." min={0} max={300} step={20} value={s.audioLag} onChange={(v) => updateSettings({ audioLag: v })} ariaLabel="Ljudfördröjning" />
      <div className="row between">
        <span>Uppläsning (svensk röst)<br /><span className="xsmall muted">{voice === undefined ? 'Kontrollerar…' : voice ? `Röst: ${voice}` : 'Ingen svensk röst hittades på enheten'}</span></span>
        {voice && <button className="btn secondary small" onClick={() => getSpeech().speak('Hej! Välkommen till Swechan.', { rate: s.ttsRate })}>Testa</button>}
      </div>
      <SettingSlider label={<>Taltempo: {Math.round(s.ttsRate * 100)} %</>} min={0.6} max={1.2} step={0.1} value={s.ttsRate} onChange={(v) => updateSettings({ ttsRate: v })} ariaLabel="Taltempo" />
      <SettingSwitch label="Instruktion på japanska" hint="En rad på japanska under uppgiften i övningarna." checked={s.jaInstruction} onChange={(v) => updateSettings({ jaInstruction: v })} />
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

/** 1.5 (Q8): words marked "Studera inte", with undo. */
function ExcludedWords() {
  const list = useLiveQuery(() => getExcluded(), []);
  const dict = useDictionarySheet();
  if (!list?.length) return null;
  const repo = getContent();
  return (
    <section className="card stack-sm">
      <h2>Ord du inte studerar ({list.length})</h2>
      <p className="xsmall muted" style={{ margin: 0 }}>De kommer inte i moduler eller repetition. Ångra så kommer ordet tillbaka, med det du redan har lärt dig.</p>
      <ul className="say-list">
        {list.map((w) => (
          <li key={w.senseId} className="row between">
            <button type="button" className="btn ghost small" style={{ paddingLeft: 0 }} lang="sv" onClick={() => dict.open({ senseId: w.senseId })}><strong>{repo.getLex(w.senseId)?.entry.lemma ?? w.senseId}</strong></button>
            <button className="btn ghost small" onClick={async () => { await includeWord(w.senseId); toast('Ordet studeras igen'); }}>Ångra</button>
          </li>
        ))}
      </ul>
    </section>
  );
}

/** 1.18 (del 1): the measurement report – what the phone has measured, as text to copy and send. */
function MeasureReport() {
  const s = useSettings();
  const make = async () => {
    const db = getDb();
    const [cards, done, logs] = await Promise.all([db.cards.count(), db.moduleProgress.where('status').equals('completed').count(), db.reviewEvents.count()]);
    return measureReport({
      'Kort i repetitionen': cards, 'Klara moduler': done, 'Svar sparade': logs,
      'Inställningar': `ljud ${s.sound ? 'på' : 'av'}, animationer ${s.reducedMotion}, uppläsning ${s.ttsRate}×, tema ${s.theme}`,
      'Röst': getSpeech().voiceName ?? 'ingen',
    });
  };
  const copy = async () => { try { await navigator.clipboard.writeText(await make()); toast('Rapporten är kopierad'); } catch { toast('Kunde inte kopiera'); } };
  const share = async () => { const text = await make(); try { if (navigator.share) await navigator.share({ title: 'Swechan mätrapport', text }); else { await navigator.clipboard.writeText(text); toast('Rapporten är kopierad'); } } catch { /* cancelled */ } };
  return (
    <details className="card small" aria-label="Mätrapport">
      <summary><strong>Mätrapport</strong></summary>
      <div className="stack-sm" style={{ marginTop: 8 }}>
      <p className="xsmall muted" style={{ margin: 0 }}>Telefonen mäter hur snabb appen är medan du använder den: starten, varje sidbyte, scrollningen, fel och uppläsningen. Inget skickas av sig självt. Kopiera eller dela rapporten och skicka den till Jonathan när något känns långsamt eller fel.</p>
      <div className="row" style={{ gap: 8 }}>
        <button className="btn small grow" onClick={() => void share()}>Dela rapporten</button>
        <button className="btn secondary small" onClick={() => void copy()}>Kopiera</button>
        <button className="btn ghost small" onClick={() => { resetMeasure(); toast('Mätningen börjar om'); }}>Börja om</button>
      </div>
      </div>
    </details>
  );
}

/** 1.5 (P10): the learner's error reports, ready to copy into a message. */
function ErrorReports() {
  const list = useLiveQuery(() => getReports(), []);
  if (!list?.length) return null;
  const repo = getContent();
  const lemma = (id: string) => repo.getLex(id)?.entry.lemma ?? id;
  const kind = (k: string) => REPORT_KINDS.find((x) => x.key === k)?.sv ?? k;
  const copy = async () => {
    try { await navigator.clipboard.writeText(reportsAsText(list, lemma)); toast('Kopierat'); } catch { toast('Kunde inte kopiera'); }
  };
  return (
    <section className="card stack-sm">
      <h2>Rapporterade fel ({list.length})</h2>
      <p className="xsmall muted" style={{ margin: 0 }}>Fel du har markerat i ordkort och ordbok. Kopiera listan och skicka den, så rättas innehållet.</p>
      <ul className="say-list">
        {list.map((r) => (
          <li key={r.at} className="row between">
            <span className="small"><strong lang="sv">{lemma(r.senseId)}</strong> · {kind(r.kind)}{r.note ? `: ${r.note}` : ''}</span>
            <button className="btn ghost small" onClick={() => void removeReport(r.at)}>Ta bort</button>
          </li>
        ))}
      </ul>
      <button className="btn block" onClick={() => void sendAllReports()}>Skicka till Jonathan</button>
      <button className="btn secondary block" onClick={() => void copy()}>Kopiera listan</button>
    </section>
  );
}

/**
 * 1.19: the version row is also the hidden switch for the developer tools. Seven taps in a row show them, seven
 * more hide them again (and the simulated date goes back to the real one).
 */
function VersionRow() {
  const taps = useRef({ n: 0, at: 0 });
  const tap = async () => {
    const t = Date.now();
    taps.current = { n: t - taps.current.at < 1500 ? taps.current.n + 1 : 1, at: t };
    if (taps.current.n < DEV_SWITCH_TAPS) return;
    taps.current = { n: 0, at: 0 };
    setDevToolsOn(!devToolsOn());
    await loadDevState();
    toast(devToolsOn() ? 'Utvecklarverktygen visas' : 'Utvecklarverktygen är dolda');
  };
  return <div data-testid="version-row" onClick={() => void tap()}>Swechan {APP_VERSION}</div>;
}

export function SettingsScreen() {
  const s = useSettings();
  const placement = useLiveQuery(() => getMeta<PlacementResult>('placement'), []);
  const restore = useLiveQuery(() => hasRestorePoint(), []);
  const [persisted, setPersisted] = useState<boolean | null>(null);
  const [importMsg, setImportMsg] = useState<string | null>(null);
  const file = useRef<HTMLInputElement>(null);
  useEffect(() => { navigator.storage?.persisted?.().then(setPersisted).catch(() => setPersisted(null)); }, []);

  const exportStudyData = async () => {
    const repo = getContent();
    const data = buildStudyData(await getDb().reviewEvents.toArray(), (id) => repo.getLex(id)?.entry.lemma, { appVersion: APP_VERSION });
    downloadJson(`swechan-studiedata-${new Date().toISOString().slice(0, 10)}.json`, data);
    toast(`Studiedata med ${data.answers} svar är sparad`);
  };
  const lastBackup = useLiveQuery(() => getMeta<number>('lastBackupAt'), []);
  const doExport = async () => {
    if (await saveBackupFile()) toast('Säkerhetskopian är sparad');
  };
  // 1.18 (del 5, Ö10): the file is read first and shown, and nothing is replaced until "Läs in" is pressed.
  const [pending, setPending] = useState<{ text: string; preview: BackupPreview } | null>(null);
  const doImport = async (f: File) => {
    const text = await f.text();
    const p = previewBackup(text);
    if (!p.ok) { setImportMsg(p.error); return; }
    setImportMsg(null);
    setPending({ text, preview: p.preview });
  };
  const confirmImport = async () => {
    if (!pending) return;
    const r = await importBackup(pending.text);
    setPending(null);
    setImportMsg(r.ok ? `Inläst: ${r.counts.cards} repetitionskort, ${r.counts.modules} moduler, ${r.counts.savedWords} sparade ord.` : r.error);
  };

  return (
    <div className="stack">
      <PageHeader title="Inställningar" onBack={() => goBack({ name: 'home' })} backLabel="Hem" />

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
        <VacationSetting />
        <div className="row between">
          <span>Nivåtest<br /><span className="xsmall muted">{placement?.estimatedLevel ? `Uppskattad nivå: ungefär ${placement.estimatedLevel}` : placement?.skipped ? 'Överhoppat' : 'Inte gjort'}</span></span>
          <a className="btn secondary small" href={href({ name: 'placement' })}>{placement && !placement.skipped ? 'Gör om' : 'Gör testet'}</a>
        </div>
        <div className="row between">
          <span>Rundtur i appen<br /><span className="xsmall muted">Jonathan visar dig runt i appen igen.</span></span>
          <button className="btn secondary small" onClick={async () => { await startTour(); navigate({ name: 'home' }); }}>Visa rundturen igen</button>
        </div>
      </section>

      <section className="card stack-sm">
        <h2>Visning</h2>
        <div className="setting">
          <span>Utseende</span>
          <Segmented label="Utseende" value={s.theme} onChange={(v) => updateSettings({ theme: v })} options={[{ value: 'system', label: 'System' }, { value: 'light', label: 'Ljust' }, { value: 'dark', label: 'Mörkt' }]} />
        </div>
        <SettingSlider label={<>Svensk text: {Math.round(s.textSv * 100)} %</>} min={0.9} max={1.3} step={0.05} value={s.textSv} onChange={(v) => updateSettings({ textSv: v })} ariaLabel="Storlek på svensk text" />
        <SettingSlider label={<>Japansk text: {Math.round(s.textJa * 100)} %</>} min={0.9} max={1.3} step={0.05} value={s.textJa} onChange={(v) => updateSettings({ textJa: v })} ariaLabel="Storlek på japansk text" />
        {s.furigana && <SettingSlider label={<>Furigana: {Math.round(s.textRuby * 100)} %</>} min={0.9} max={1.3} step={0.05} value={s.textRuby} onChange={(v) => updateSettings({ textRuby: v })} ariaLabel="Storlek på furigana" />}
        <p className="xsmall muted" style={{ margin: 0 }}>Exempel: <span lang="sv">Jag dricker kaffe.</span> <Ja text="{私|わたし}はコーヒーを{飲|の}みます。" className="ja-gloss" /></p>
        <SettingSwitch label="Visa furigana" checked={s.furigana} onChange={(v) => updateSettings({ furigana: v })} />
        <div className="setting">
          <span>Animationer</span>
          <Segmented label="Animationer" value={s.reducedMotion} onChange={(v) => updateSettings({ reducedMotion: v })} options={[{ value: 'system', label: 'System' }, { value: 'reduce', label: 'Färre' }, { value: 'full', label: 'Alla' }]} />
        </div>
        <SettingSwitch label="Jonathans animationer" hint="Skylten vid tio i rad, firandet och de andra ställena där han visas." checked={s.avatarJonathan} onChange={(v) => updateSettings({ avatarJonathan: v })} />
        <SettingSwitch label="Uraras animationer" hint="Jublet vid fem i rad, firandet och hälsningarna. Avstängt står hon still på startsidan." checked={s.avatarUrara} onChange={(v) => updateSettings({ avatarUrara: v })} />
        <div className="xsmall muted">Studiedatum: enhetens lokala tid{s.timeZone ? ` (fast tidszon: ${s.timeZone})` : ''}. En ny studiedag börjar klockan 0{sessionConfig.dayStartHour}.00, så att öva efter midnatt räknas till kvällen innan.</div>
      </section>

      <SoundSettings />

      <section className="card stack-sm">
        <h2>Säkerhetskopia</h2>
        <p className="small muted">Din progression sparas bara på den här telefonen. Spara en säkerhetskopia i Filer (till exempel iCloud Drive) ungefär varannan månad; appen påminner dig. Med ”Importera” läser appen tillbaka filen.</p>
        <p className="xsmall muted" style={{ margin: 0 }}>{lastBackup ? `Senast sparad ${new Date(lastBackup).toLocaleDateString('sv-SE', { day: 'numeric', month: 'long', year: 'numeric' })}.` : 'Ingen säkerhetskopia sparad ännu.'}</p>
        <button className="btn block" onClick={doExport}><Icon name="share" size={18} /> Spara säkerhetskopia</button>
        <button className="btn secondary block" onClick={() => file.current?.click()}>Importera säkerhetskopia</button>
        <input ref={file} type="file" accept="application/json,.json" hidden onChange={(e) => { const f = e.target.files?.[0]; if (f) doImport(f); e.target.value = ''; }} />
        {pending && (
          <div className="card tint-accent stack-sm backup-preview" role="region" aria-label="Säkerhetskopians innehåll">
            <strong>Det här finns i kopian</strong>
            <span className="small">Sparad {new Date(pending.preview.exportedAt).toLocaleString('sv-SE', { day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' })}{pending.preview.appVersion ? ` · version ${pending.preview.appVersion}` : ''}</span>
            <ul className="small" style={{ margin: 0, paddingLeft: 18 }}>
              <li>{pending.preview.cards} ord i repetitionen</li>
              <li>{pending.preview.modulesDone} klara moduler</li>
              <li>{pending.preview.streak} dagar i rad · {pending.preview.studyDays} studiedagar totalt</li>
              <li>{pending.preview.savedWords} sparade ord{pending.preview.lists ? ` · ${pending.preview.lists} listor` : ''}</li>
            </ul>
            <span className="xsmall muted">Det som finns i appen nu ersätts. En återställningspunkt sparas först, så du kan ångra.</span>
            <div className="row" style={{ gap: 8 }}>
              <button className="btn small" onClick={() => void confirmImport()}>Läs in kopian</button>
              <button className="btn ghost small" onClick={() => setPending(null)}>Avbryt</button>
            </div>
          </div>
        )}
        {importMsg && <p className="small" role="status">{importMsg}</p>}
        <details className="small move-guide">
          <summary><strong>Byta telefon?</strong></summary>
          <ol style={{ paddingLeft: 20, margin: '8px 0 0' }}>
            <li>Tryck på <strong>Spara säkerhetskopia</strong> på den gamla telefonen och spara filen i Filer, till exempel iCloud Drive.</li>
            <li>Öppna Swechan på den nya telefonen (Safari → Dela → Lägg till på hemskärmen).</li>
            <li>Gå till Inställningar → <strong>Importera säkerhetskopia</strong> och välj filen. Appen visar vad kopian innehåller innan något ersätts.</li>
          </ol>
          <p className="xsmall muted" style={{ marginBottom: 0 }}>Kopian innehåller allt: orden och deras schema, modulerna, sviten, sparade ord, listor och inställningar.</p>
        </details>
        <button className="btn ghost small" onClick={() => void exportStudyData()}>Exportera studiedata (för analys, utan personuppgifter)</button>
        {restore && (
          <button className="btn ghost small" onClick={async () => { if (await askConfirm('Ångra senaste importen och återställ datan som fanns innan?', { confirmLabel: 'Ångra importen' })) { await undoLastImport(); toast('Återställt'); } }}>
            Ångra senaste import ({new Date(restore).toLocaleString('sv-SE')})
          </button>
        )}
        <div className="row between xsmall muted">
          <span>Skyddad lagring: {persisted === null ? 'okänt' : persisted ? 'ja' : 'nej'}</span>
          {!persisted && <button className="btn ghost small" onClick={async () => setPersisted(await requestPersistentStorage())}>Begär skydd</button>}
        </div>
      </section>

      <OfflineDownload />

      <ExcludedWords />

      <ErrorReports />

      <MeasureReport />

      <DevToolsPanel />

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
        <VersionRow />
        <div>Repetitionsalgoritm: {getScheduler().name}</div>
        <div>Innehållet är framtaget med AI-stöd och har ännu inte granskats av en mänsklig språkgranskare.</div>
      </section>
    </div>
  );
}
