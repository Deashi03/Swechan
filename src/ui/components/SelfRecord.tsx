/**
 * 1.18 (P5): voluntary – record yourself saying the word and compare with the voice. Lives in the dictionary only.
 * Nothing is stored or sent: the recording is kept in memory while the entry is open, and the microphone is
 * released as soon as the recording stops.
 * 1.21.5: the app's sound gives way to the microphone while recording (`beginCapture`), and only a refused
 * permission is called one; other errors say that the microphone did not start.
 */
import { useEffect, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { audioLog, beginCapture, endCapture } from '../../feedback/fx';
import { useSettings } from '../app/hooks';
import { Icon } from './Icon';

export const RECORD_MAX_MS = 4000;

export const canRecord = () =>
  typeof window !== 'undefined' && typeof window.MediaRecorder === 'function' && !!navigator.mediaDevices?.getUserMedia;

export function SelfRecord({ text }: { text: string }) {
  const s = useSettings();
  const [state, setState] = useState<'idle' | 'asking' | 'recording' | 'ready' | 'denied' | 'failed'>('idle');
  const rec = useRef<MediaRecorder | null>(null);
  const url = useRef<string | null>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const audio = useRef<HTMLAudioElement | null>(null);
  const alive = useRef(true);
  useEffect(() => {
    alive.current = true;
    return () => { alive.current = false; stopRec(); if (url.current) URL.revokeObjectURL(url.current); audio.current?.pause(); };
  }, []);
  if (!canRecord()) return null;

  function stopRec() {
    clearTimeout(timer.current);
    if (rec.current && rec.current.state !== 'inactive') rec.current.stop();
  }
  const start = async () => {
    getSpeech().stop();
    audio.current?.pause();
    setState('asking');
    let stream: MediaStream | null = null;
    const release = () => { stream?.getTracks().forEach((t) => t.stop()); endCapture(); };
    try {
      beginCapture();
      stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      if (!alive.current) { release(); return; }
      const chunks: Blob[] = [];
      const r = new MediaRecorder(stream);
      r.ondataavailable = (e) => { if (e.data.size) chunks.push(e.data); };
      r.onstop = () => {
        clearTimeout(timer.current);
        release();
        if (!alive.current) return;
        if (url.current) URL.revokeObjectURL(url.current);
        url.current = chunks.length ? URL.createObjectURL(new Blob(chunks, { type: r.mimeType || 'audio/mp4' })) : null;
        setState(url.current ? 'ready' : 'failed');
      };
      r.start();
      rec.current = r;
      setState('recording');
      timer.current = setTimeout(stopRec, RECORD_MAX_MS);
    } catch (err) {
      release();
      const name = err instanceof Error || err instanceof DOMException ? err.name : String(err);
      audioLog.add(`mikrofonen: ${name}${err instanceof Error ? ` (${err.message})` : ''}`);
      if (alive.current) setState(name === 'NotAllowedError' ? 'denied' : 'failed');
    }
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
      {state === 'failed' && <span className="xsmall muted">Mikrofonen startade inte. Försök igen, eller stäng appen och öppna den på nytt.</span>}
    </div>
  );
}
