import { useEffect, useState } from 'react';
import { getSpeech } from '../../audio/speech';

/**
 * 1.19.x (prestanda i modulerna): a Swedish voice that has been found is remembered, so the speaker buttons of
 * the next card are there in its first drawing. Until now every button asked again, drew nothing, and appeared
 * a moment later in a second drawing. A missing voice is still asked for each time (on iPhone it can come late).
 */
let found = false;
export const speechFound = () => found;
/** For tests. */
export function resetSpeechFound(): void { found = false; }

/** True when a Swedish voice exists on the device (null while checking). */
export function useSpeechReady(): boolean | null {
  const [ok, setOk] = useState<boolean | null>(found ? true : null);
  useEffect(() => {
    if (found) return;
    let alive = true;
    getSpeech().isAvailable().then((v) => { if (v) found = true; if (alive) setOk(v); });
    return () => { alive = false; };
  }, []);
  return ok;
}
