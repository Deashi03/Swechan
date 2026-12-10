import { useEffect, useState } from 'react';
import { getSpeech } from '../../audio/speech';

/** True when a Swedish voice exists on the device (null while checking). */
export function useSpeechReady(): boolean | null {
  const [ok, setOk] = useState<boolean | null>(null);
  useEffect(() => { let alive = true; getSpeech().isAvailable().then((v) => alive && setOk(v)); return () => { alive = false; }; }, []);
  return ok;
}
