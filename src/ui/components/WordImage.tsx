/**
 * Visual for a word sense (0.6, animations 0.12): an animation from
 * Animation_tool- (player loaded lazily as its own chunk), a code illustration
 * (also lazy) or a freely licensed photo. Renders nothing for senses without a
 * visual. `mode="intro"` plays an animation once (word introduction), `once` plays it once and
 * returns to the poster frame (picture → word exercise, 0.16); `still` shows the poster frame.
 */
import { lazy, Suspense, useEffect, useState } from 'react';
import { imageFor, photoUrl } from '../../content/images';

import { loadRenderer, loadedRenderer } from './preloadVisual';
const AnimatedWordVisual = lazy(() => import('./AnimatedWordVisual'));
const AnimatedFace = lazy(() => import('./AnimatedFace'));

function Illustration({ motif, size, aria, play = false }: { motif: string; size: number; aria: string; play?: boolean }) {
  const [, force] = useState(0);
  const svg = loadedRenderer()?.renderWordArt(motif) ?? null;
  useEffect(() => { if (!svg) loadRenderer(motif).then(() => force((n) => n + 1)).catch(() => undefined); }, [motif, svg]);
  const style = { width: size, height: size };
  return svg
    ? <span className={play ? 'word-image play' : 'word-image'} role="img" aria-label={aria} style={style} dangerouslySetInnerHTML={{ __html: svg }} />
    : <span className="word-image loading" role="img" aria-label={aria} style={style} />;
}

/** 1.18.3 (system 9): a photo is decoded before it shows and then fades in, instead of appearing line by line. */
function Photo({ src, size, alt }: { src: string; size: number; alt: string }) {
  const [ready, setReady] = useState(false);
  return (
    <img
      ref={(el) => { if (el?.complete && el.naturalWidth && !ready) setReady(true); }}
      className={`word-image photo${ready ? ' ready' : ''}`} src={src} width={size} height={size} alt={alt} loading="lazy" decoding="async"
      style={{ width: size, height: size }}
      onLoad={(e) => { const el = e.currentTarget; void (el.decode?.() ?? Promise.resolve()).catch(() => {}).then(() => setReady(true)); }}
      onError={() => setReady(true)}
    />
  );
}

export function WordImage({ senseId, size = 160, label, mode = 'still' }: { senseId: string; size?: number; label?: string; mode?: 'intro' | 'once' | 'still' }) {
  const img = imageFor(senseId);
  if (!img) return null;
  const aria = label ?? 'Bild';
  if (img.kind === 'photo') {
    return <Photo src={photoUrl(img.file)} size={size} alt={aria} />;
  }
  if (img.kind === 'animation') {
    const fallback = img.fallbackMotif ? <Illustration motif={img.fallbackMotif} size={size} aria={aria} /> : null;
    return (
      <Suspense fallback={<span className="word-image loading" role="img" aria-label={aria} style={{ width: size, height: size }} />}>
        <AnimatedWordVisual file={img.file} size={size} mode={mode} label={aria} fallback={fallback} />
      </Suspense>
    );
  }
  if (img.kind === 'face') {
    const fallback = img.fallbackMotif ? <Illustration motif={img.fallbackMotif} size={size} aria={aria} /> : null;
    return (
      <Suspense fallback={<span className="word-image loading" role="img" aria-label={aria} style={{ width: size, height: size }} />}>
        <AnimatedFace senseId={senseId} size={size} mode={mode} label={aria} fallback={fallback} />
      </Suspense>
    );
  }
  // Kvalitetsplanen A5: an animated illustration moves only in the word introduction; elsewhere (and with
  // "reduce motion") it shows its base state, the poster frame.
  return <Illustration motif={img.motif} size={size} aria={aria} play={mode === 'intro' && img.animated === true} />;
}

/** Short attribution line for photos (required by CC BY). */
export function PhotoCredit({ senseId }: { senseId: string }) {
  const img = imageFor(senseId);
  if (img?.kind !== 'photo') return null;
  return (
    <div className="xsmall faint">
      Foto: <a href={img.credit.source} target="_blank" rel="noreferrer">{img.credit.creator}</a> · <a href={img.credit.licenseUrl} target="_blank" rel="noreferrer">{img.credit.license}</a>
    </div>
  );
}
