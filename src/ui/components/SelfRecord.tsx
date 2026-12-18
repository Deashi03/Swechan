/**
 * 1.18 (P5): voluntary – record yourself saying the word and compare with the voice. Lives in the dictionary only.
 * Nothing is stored or sent: the recording is kept in memory while the entry is open, and the microphone is
 * released as soon as the recording stops.
 */
import { useEffect, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { useSettings } from '../app/hooks';
import { Icon } from './Icon';

export const RECORD_MAX_MS = 4000;

export const canRecord = () =>
  typeof window !== 'undefined' && typeof window.MediaRecorder === 'function' && !!navigator.mediaDevices?.getUserMedia;

export function SelfRecord({ text }: { text: string }) {
  const s = useSettings();
  const [state, setState] = useState<'idle' | 'asking' | 'recording' | 'ready' | 'denied'>('idle');
  const rec = useRef<MediaRecorder | null>(null);
  const url = useRef<string | null>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const audio = useRef<HTMLAudioElement | null>(null);
  useEffect(() => () => { stopRec(); if (url.current) URL.revokeObjectURL(url.current); audio.current?.pause(); }, []);
  if (!canRecord()) return null;

  function stopRec() {
    clearTimeout(timer.current);
    if (rec.current && rec.current.state !== 'inactive') rec.current.stop();
  }
  const start = async () => {
    getSpeech().stop();
    setState('asking');
    let stream: MediaStream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); } catch { setState('denied'); return; }
    const chunks: Blob[] = [];
    const r = new MediaRecorder(stream);
    rec.current = r;
    r.ondataavailable = (e) => { if (e.data.size) chunks.push(e.data); };
    r.onstop = () => {
      stream.getTracks().forEach((t) => t.stop());
      if (url.current) URL.revokeObjectURL(url.current);
      url.current = chunks.length ? URL.createObjectURL(new Blob(chunks, { type: r.mimeType || 'audio/mp4' })) : null;
      setState(url.current ? 'ready' : 'idle');
    };
    r.start();
    setState('recording');
    timer.current = setTimeout(stopRec, RECORD_MAX_MS);
  };
  const playMine = (then?: () => void) => {
    if (!url.current) return;
    getSpeech().stop();
    audio.current?.pause();
    const a = new Audio(url.current);
    audio.current = a;
    a.onended = () => then?.();
    void a.play().catch(() => then?.());
  };
  const compare = () => playMine(() => setTimeout(() => getSpeech().speak(text, { rate: s.ttsRate }), 350));

  return (
    <div className="self-record row wrap" style={{ gap: 8 }} aria-live="polite">
      {state === 'recording' ? (
        <button className="btn small recording" onClick={stopRec}><span className="rec-dot" aria-hidden /> Spelar in … tryck när du är klar</button>
      ) : (
        <button className="btn ghost small" onClick={() => void start()} disabled={state === 'asking'}>
          <Icon name="mic" size={16} /> {state === 'ready' ? 'Spela in igen' : 'Spela in dig själv'}
        </button>
      )}
      {state === 'ready' && (
        <>
          <button className="btn secondary small" onClick={() => playMine()}>Lyssna på dig</button>
          <button className="btn secondary small" onClick={compare}>Jämför med rösten</button>
        </>
      )}
      {state === 'denied' && <span className="xsmall muted">Mikrofonen är inte tillåten. Du kan tillåta den i webbläsarens inställningar.</span>}
    </div>
  );
}
