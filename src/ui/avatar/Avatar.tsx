/**
 * Avatarerna Jonathan och Urara (1.4). En animation är en remsa med unika bildrutor
 * (public/avatar/<namn>.webp) och en tidslista i manifest.json. Komponenten spelar remsan en
 * gång och stannar på slutbilden; med "minska rörelse" visas bara slutbilden. Remsan laddas
 * först när animationen ska spelas. Figurerna har samma skala i alla filer, så `size` (höjden
 * i bildpunkter) ger samma figurstorlek oavsett animation.
 */
import { useEffect, useState } from 'react';
import { reduced } from '../../feedback/fx';
import { AVATARS, nextTogether, type AvatarName } from './moments';

const base = (): string => (import.meta as { env?: { BASE_URL?: string } }).env?.BASE_URL ?? '/';
export const avatarUrl = (name: AvatarName, still = false): string => `${base()}avatar/${name}${still ? '.still' : ''}.webp`;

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
};

export function Avatar({ name, size, label, play = true, delayMs = 0, text, onEnd, className }: AvatarProps) {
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

/** A finished pass: one of the three animations with both of them, never the same as last time. */
export function TogetherAvatar({ size = 148, delayMs = 0 }: { size?: number; delayMs?: number }) {
  const [name] = useState(() => nextTogether());
  return <Avatar name={name} size={size} delayMs={delayMs} label="Jonathan och Urara firar tillsammans" />;
}
