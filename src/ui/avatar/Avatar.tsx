/**
 * Avatarerna Jonathan och Urara (1.4). En animation är en remsa med unika bildrutor
 * (public/avatar/<namn>.webp) och en tidslista i manifest.json. Komponenten spelar remsan en
 * gång och stannar på slutbilden; med "minska rörelse" visas bara slutbilden. Remsan laddas
 * först när animationen ska spelas. Figurerna har samma skala i alla filer, så `size` (höjden
 * i bildpunkter) ger samma figurstorlek oavsett animation.
 */
import { useEffect, useRef, useState } from 'react';
import { clearToast } from '../../feedback/sessionFx';
import { reduced } from '../../feedback/fx';
import { useLiveQuery } from 'dexie-react-hooks';
import { getSettings } from '../../storage/settings';
import { AVATARS, avatarAllowed, celebrationFor, nextTogether, type AvatarName } from './moments';

const base = (): string => (import.meta as { env?: { BASE_URL?: string } }).env?.BASE_URL ?? '/';
const hashes: Record<string, string> = typeof __AVATAR_HASHES__ === 'undefined' ? {} : __AVATAR_HASHES__;
/** 1.5: the strip's fingerprint is part of the address, so a replaced strip is never taken from an old cache. */
export const avatarUrl = (name: AvatarName, still = false): string => {
  const file = `${name}${still ? '.still' : ''}.webp`;
  const v = hashes[file];
  return `${base()}avatar/${file}${v ? `?v=${v}` : ''}`;
};

export type AvatarProps = {
  name: AvatarName;
  /** Height in px. The width follows the file's proportions. */
  size: number;
  /** Swedish description for screen readers, e.g. "Jonathan vinkar". */
  label: string;
  /** false = only the still image. */
  play?: boolean;
  /** Wait before the animation starts (the summary's medal lands first). */
  delayMs?: number;
  /** Written on the sign in jonathan-skylt. */
  text?: string;
  onEnd?: () => void;
  className?: string;
  /** 1.4.3: shown as a still picture even when the figure is switched off (the home header). */
  always?: boolean;
};

/** 1.4.3: a figure the learner has switched off in Settings is not shown (`always`: a still picture instead). */
export function Avatar(props: AvatarProps) {
  const s = useFigureSettings();
  // Until the settings are read (a few ms), nothing that might be switched off is shown.
  if (!s) return props.always ? <AvatarStrip {...props} play={false} /> : null;
  if (avatarAllowed(props.name, s)) return <AvatarStrip {...props} />;
  if (props.always) return <AvatarStrip {...props} play={false} />;
  return <Gone onEnd={props.onEnd} />;
}

/** The settings, or undefined until they have been read (unlike useSettings, which starts with the defaults). */
const useFigureSettings = () => useLiveQuery(() => getSettings(), []);

/** A switched-off moment still ends, so that whoever waits for it can go on. */
function Gone({ onEnd }: { onEnd?: () => void }) {
  useEffect(() => { onEnd?.(); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  return null;
}

export function AvatarStrip({ name, size, label, play = true, delayMs = 0, text, onEnd, className }: AvatarProps) {
  const info = AVATARS[name];
  const animate = play && info.frames > 1 && !reduced();
  // step = index in seq; null = the still image (before the strip is loaded, and when not animating).
  const [step, setStep] = useState<number | null>(null);
  useEffect(() => {
    setStep(null);
    let timer: ReturnType<typeof setTimeout> | undefined;
    let alive = true;
    // Without motion the still image stays as long as a short look takes, then the moment is over.
    if (!animate) {
      if (play && onEnd) timer = setTimeout(() => { if (alive) onEnd(); }, 2500);
      return () => { alive = false; clearTimeout(timer); };
    }
    const img = new Image();
    const run = (i: number) => {
      if (!alive) return;
      setStep(i);
      if (i >= info.seq.length - 1) { timer = setTimeout(() => { if (alive) onEnd?.(); }, info.seq[i]![1]); return; }
      timer = setTimeout(() => run(i + 1), info.seq[i]![1]);
    };
    img.onload = () => { timer = setTimeout(() => run(0), delayMs); };
    img.onerror = () => { if (alive) onEnd?.(); };
    img.src = avatarUrl(name);
    return () => { alive = false; clearTimeout(timer); img.onload = null; img.onerror = null; };
    // onEnd is deliberately not a dependency: a new callback must not restart the animation.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [name, animate, delayMs]);

  const width = Math.round((size * info.w) / info.h);
  const frame = step === null ? null : info.seq[step]![0]!;
  const showText = text !== undefined && info.text && (step === null ? !animate : step >= info.text.from);
  return (
    <span
      className={`avatar${className ? ` ${className}` : ''}`}
      role="img"
      aria-label={label}
      data-avatar={name}
      data-playing={frame !== null ? 'true' : 'false'}
      style={{
        width,
        height: size,
        backgroundImage: `url("${frame === null ? avatarUrl(name, true) : avatarUrl(name)}")`,
        backgroundSize: frame === null ? '100% 100%' : `${info.frames * 100}% 100%`,
        backgroundPosition: frame === null || info.frames < 2 ? '0 0' : `${(frame / (info.frames - 1)) * 100}% 0`,
      }}
    >
      {showText && info.text && (
        <span className="avatar-text" aria-hidden style={{ left: `${info.text.x * 100}%`, top: `${info.text.y * 100}%`, fontSize: Math.round(size * (text.length > 2 ? 0.11 : 0.14)) }}>{text}</span>
      )}
    </span>
  );
}

/** 1.20.14: Jonathan applauds a good result (a passed test, a record, every word right). Nothing when he is switched off. */
export function Applause({ size = 120 }: { size?: number }) {
  // The last answer can also be the 15th in a row: the sign over the frame gives way, so there is one Jonathan, not two.
  useEffect(() => clearToast(), []);
  return <Avatar name="jonathan-applad" size={size} label="Jonathan applåderar" />;
}

/** A finished pass: one of the three animations with both of them, never the same as last time. */
/** 1.4.3: with one figure switched off the other celebrates alone; with both off, nothing is shown. */
export function TogetherAvatar({ size = 148, delayMs = 0 }: { size?: number; delayMs?: number }) {
  const s = useFigureSettings();
  const picked = useRef<AvatarName | null | undefined>(undefined);
  if (s && picked.current === undefined) picked.current = celebrationFor(s, nextTogether);
  const name = picked.current;
  if (!name) return null;
  const label = name.startsWith('tillsammans') ? 'Jonathan och Urara firar tillsammans' : name.startsWith('urara') ? 'Urara jublar' : 'Jonathan applåderar';
  return <Avatar name={name} size={size} delayMs={delayMs} label={label} />;
}
