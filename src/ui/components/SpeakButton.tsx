import { useEffect, useRef, useState } from 'react';
import { getSpeech } from '../../audio/speech';
import { useSettings } from '../app/hooks';
import { toast } from './Toast';
import { Icon } from './Icon';

/** 1.18 (del 2, Q6): a long press reads slowly (60 % of the usual speed); a tap reads as usual. */
export const SLOW_FACTOR = 0.6;
export function useSlowPress(play: (rate: number) => void, rate: number) {
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const long = useRef(false);
  return {
    onPointerDown: () => { long.current = false; clearTimeout(timer.current); timer.current = setTimeout(() => { long.current = true; toast('Långsamt'); play(rate * SLOW_FACTOR); }, 450); },
    onPointerUp: () => clearTimeout(timer.current),
    onPointerLeave: () => clearTimeout(timer.current),
    onContextMenu: (e: { preventDefault: () => void }) => e.preventDefault(),
    onClick: () => { if (long.current) { long.current = false; return; } play(rate); },
  };
}

/** Pronunciation button – only rendered if a Swedish voice is available (no fake functionality). */
export function SpeakButton({ text, label = 'Lyssna' }: { text: string; label?: string }) {
  const [ok, setOk] = useState(false);
  const settings = useSettings();
  const press = useSlowPress((rate) => getSpeech().speak(text, { rate }), settings.ttsRate);
  useEffect(() => { let alive = true; getSpeech().isAvailable().then((v) => alive && setOk(v)); return () => { alive = false; }; }, []);
  if (!ok) return null;
  return (
    <button className="icon-btn" {...press} aria-label={`${label}: ${text} (håll inne för långsamt)`}>
      <Icon name="speaker" />
    </button>
  );
}
