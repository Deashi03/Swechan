/** 1.5 (P10): "Rapportera fel" – pick what looks wrong, add a note if you like, and the report is saved. */
import { useState } from 'react';
import { addReport, REPORT_KINDS, type ReportKind } from '../../learning/errorReports';
import { BottomSheet } from './BottomSheet';
import { toast } from './Toast';

export function ReportSheet({ senseId, word, onClose }: { senseId: string; word: string; onClose: () => void }) {
  const [kind, setKind] = useState<ReportKind | null>(null);
  const [note, setNote] = useState('');
  const save = async () => {
    if (!kind) return;
    await addReport({ senseId, kind, note });
    toast('Tack! Felet är sparat.');
    onClose();
  };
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
