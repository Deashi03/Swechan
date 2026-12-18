/** 1.5 (P10): "Rapportera fel" – pick what looks wrong, add a note if you like, and the report is saved.
 *  1.18 (Ö5): after every tenth report the sheet offers to send the list to Jonathan. */
import { useState } from 'react';
import { getContent } from '../../content/repository';
import { addReport, getReports, markReportsReminded, REPORT_KINDS, reportReminderDue, reportsAsText, sendReports, type ReportKind, type ReportsReminded } from '../../learning/errorReports';
import { getMeta } from '../../storage/db';
import { BottomSheet } from './BottomSheet';
import { toast } from './Toast';

export async function sendAllReports(): Promise<void> {
  const list = await getReports();
  const repo = getContent();
  const r = await sendReports(reportsAsText(list, (id) => repo.getLex(id)?.entry.lemma ?? id), list.length);
  if (r === 'copied') toast('Listan är kopierad. Klistra in den i ett meddelande till Jonathan.');
  else if (r === 'failed') toast('Kunde inte skicka. Kopiera listan under Inställningar.');
}

export function ReportSheet({ senseId, word, onClose }: { senseId: string; word: string; onClose: () => void }) {
  const [kind, setKind] = useState<ReportKind | null>(null);
  const [note, setNote] = useState('');
  const [remind, setRemind] = useState<number | null>(null);
  const save = async () => {
    if (!kind) return;
    await addReport({ senseId, kind, note });
    toast('Tack! Felet är sparat.');
    const count = (await getReports()).length;
    if (reportReminderDue(count, await getMeta<ReportsReminded>('reportsRemindedAt'))) setRemind(count);
    else onClose();
  };
  if (remind !== null) {
    return (
      <BottomSheet title="Skicka rapporterna" onClose={onClose}>
        <div className="stack-sm">
          <p className="small" style={{ margin: 0 }}>Du har sparat {remind} rapporter. Skicka dem till Jonathan, så rättas felen i nästa version.</p>
          <button className="btn block" onClick={async () => { await sendAllReports(); onClose(); }}>Skicka till Jonathan</button>
          <button className="btn ghost block" onClick={async () => { await markReportsReminded(remind); onClose(); }}>Senare</button>
        </div>
      </BottomSheet>
    );
  }
  return (
    <BottomSheet title={`Rapportera fel – ${word}`} onClose={onClose}>
      <div className="stack-sm">
        <p className="small muted" style={{ margin: 0 }}>Vad ser fel ut? Rapporten sparas i appen, följer med säkerhetskopian och kan kopieras under Inställningar.</p>
        <div className="choice-list" role="radiogroup" aria-label="Typ av fel">
          {REPORT_KINDS.map((k) => (
            <button key={k.key} type="button" role="radio" aria-checked={kind === k.key} className={`choice-pill${kind === k.key ? ' on' : ''}`} onClick={() => setKind(k.key)}>{k.sv}</button>
          ))}
        </div>
        <textarea className="input" rows={2} placeholder="Vad borde det vara? (frivilligt)" value={note} onChange={(e) => setNote(e.target.value)} aria-label="Kommentar" />
        <button className="btn block" disabled={!kind} onClick={save}>Spara rapporten</button>
      </div>
    </BottomSheet>
  );
}
