/**
 * 1.5 (buggrapporten 4): the module pictures (about 690 kB of source) are only used in Kurser and the module
 * overview, so they load as their own part instead of with the app. Until they have loaded, an empty square of
 * the same size keeps the layout still.
 */
import { lazy, Suspense } from 'react';

const ArtImpl = lazy(() => import('./Art').then((m) => ({ default: m.Art })));

export function Art({ id, size = 48 }: { id: string | undefined; size?: number }) {
  return (
    <Suspense fallback={<span className="art-placeholder" style={{ width: size, height: size, display: 'inline-block', flex: 'none' }} aria-hidden="true" />}>
      <ArtImpl id={id} size={size} />
    </Suspense>
  );
}
