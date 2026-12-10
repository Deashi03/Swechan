/**
 * "Fel uttal?" (1.0, efter japanska appen 0.14). Användaren skriver hur ordet ska låta, provlyssnar
 * och sparar; rättningen gäller sedan överallt där ordet läses upp (src/audio/pronunciation.ts).
 * Knappen visas aldrig medan en fråga pågår, eftersom den kan avslöja svaret.
 */
import { useEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { getSpeech } from '../../audio/speech';
import { setPronunciation, usePronunciation } from '../../audio/pronunciation';
import { useSettings } from '../app/hooks';
import { useSpeechReady } from '../session/useSpeechReady';

export function PronunciationButton({ word }: { word: string }) {
  const ready = useSpeechReady();
  const custom = usePronunciation(word);
  const [open, setOpen] = useState(false);
  if (!ready) return null;
  return (
    <>
      <button type="button" className="btn ghost small say-btn" onClick={() => setOpen(true)} aria-label={`Fel uttal? Rätta hur ${word} läses upp`}>
        {custom ? 'Eget uttal' : 'Fel uttal?'}
      </button>
      {open && <PronunciationDialog word={word} onClose={() => setOpen(false)} />}
    </>
  );
}

export function PronunciationDialog({ word, onClose }: { word: string; onClose: () => void }) {
  const custom = usePronunciation(word);
  const s = useSettings();
  const [value, setValue] = useState(custom ?? word);
  const input = useRef<HTMLInputElement>(null);
  useEffect(() => {
    input.current?.focus();
    input.current?.select();
    // The dialog sits directly under <body>; keys must not reach the session behind it
    // (Enter would otherwise continue the exercise – japanska appen 0.14).
    const onKey = (e: KeyboardEvent) => { e.stopPropagation(); if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', onKey, true);
    return () => { window.removeEventListener('keydown', onKey, true); getSpeech().stop(); };
  }, [onClose]);
  const save = async () => { await setPronunciation(word, value === word ? null : value); onClose(); };
  return createPortal(
    <div className="say-backdrop" onClick={onClose}>
      <div className="say-dialog stack-sm" role="dialog" aria-modal="true" aria-label={`Uttal av ${word}`} onClick={(e) => e.stopPropagation()}>
        <strong>Hur ska ”{word}” låta?</strong>
        <p className="small muted" style={{ margin: 0 }}>Skriv ordet så som rösten ska läsa det, till exempel med ett annat stavningssätt eller bindestreck mellan stavelserna. Rättningen gäller överallt där ordet läses upp.</p>
        <form className="stack-sm" onSubmit={(e) => { e.preventDefault(); void save(); }}>
          <input ref={input} className="input" lang="sv" value={value} onChange={(e) => setValue(e.target.value)} aria-label="Så här ska ordet låta" autoCapitalize="off" autoCorrect="off" spellCheck={false} />
          <div className="row" style={{ flexWrap: 'wrap' }}>
            <button type="button" className="btn secondary small" onClick={() => getSpeech().speak(value || word, { raw: true, rate: s.ttsRate })}>Provlyssna</button>
            {custom && <button type="button" className="btn ghost small" onClick={() => void setPronunciation(word, null).then(onClose)}>Återställ</button>}
            <span className="grow" />
            <button type="button" className="btn ghost small" onClick={onClose}>Avbryt</button>
            <button type="submit" className="btn small">Spara</button>
          </div>
        </form>
      </div>
    </div>,
    document.body,
  );
}
