/**
 * Preloading of word visuals (kvalitetsplanen A3). A card should never wait for its picture:
 * sessions preload every word's visual when they start and the next card's visuals (including
 * the picture options of the next exercise) while the current card is shown.
 */
import { imageFor, photoUrl, sceneUrl } from '../../content/images';
import { idle } from '../../lib/idle';

type RenderModule = typeof import('../wordArt/render');
let rendererPromise: Promise<RenderModule> | null = null;
let renderer: RenderModule | null = null;

/** The illustration renderer, if it has been loaded. */
export function loadedRenderer(): RenderModule | null { return renderer; }

/** Load the illustration renderer and the chunk that holds `motif`. */
export function loadRenderer(motif: string): Promise<void> {
  rendererPromise ??= import('../wordArt/render').then((m) => (renderer = m));
  return rendererPromise.then((m) => m.loadMotif(motif));
}

const started = new Set<string>();

/** Everything needed to show the visual of `senseId`, as one promise (never rejects). */
function load(senseId: string): Promise<unknown> {
  const img = imageFor(senseId);
  if (!img) return Promise.resolve();
  const fail = () => { started.delete(senseId); };
  if (img.kind === 'illustration') return loadRenderer(img.motif).catch(fail);
  if (img.kind === 'animation') {
    return Promise.all([
      fetch(sceneUrl(img.file)).catch(fail),
      import('./AnimatedWordVisual').catch(fail),
      img.fallbackMotif ? loadRenderer(img.fallbackMotif).catch(() => undefined) : null,
    ]);
  }
  if (img.kind === 'face') {
    return Promise.all([import('./AnimatedFace').catch(fail), img.fallbackMotif ? loadRenderer(img.fallbackMotif).catch(() => undefined) : null]);
  }
  if (img.kind === 'photo') {
    const el = new Image();
    el.decoding = 'async';
    el.src = photoUrl(img.file);
  }
  return Promise.resolve();
}

/** Start loading everything needed to show the visual of `senseId`. Safe to call repeatedly. */
export function preloadVisual(senseId: string | null | undefined): void {
  if (!senseId || started.has(senseId)) return;
  started.add(senseId);
  void load(senseId);
}

export function preloadVisuals(senseIds: Iterable<string | null | undefined>): void {
  for (const id of senseIds) preloadVisual(id);
}

/**
 * 1.20.5 (prestanda i modulerna): the visuals of a whole session or module, one at a time and each in a quiet
 * moment. Loaded all at once, the parts with the drawings arrived together and were run in the middle of the
 * first cards (40–70 ms each on a slow phone), which was felt as a stop right after a tap. The card on the
 * screen and the next one are still loaded at once with `preloadVisuals`.
 */
const waiting: string[] = [];
let pumping = false;
export function preloadVisualsIdle(senseIds: Iterable<string | null | undefined>): void {
  for (const id of senseIds) if (id && !started.has(id) && !waiting.includes(id)) waiting.push(id);
  if (pumping) return;
  pumping = true;
  void (async () => {
    try {
      while (waiting.length) {
        await idle(1500);
        const id = waiting.shift()!;
        if (started.has(id)) continue;
        started.add(id);
        await load(id);
      }
    } finally { pumping = false; }
  })();
}

/** Every sense an exercise may show a picture for: the target and the options. */
export function exerciseSenseIds(ex: { senseId: string; options?: { senseId: string | null }[] } | null | undefined): string[] {
  if (!ex) return [];
  return [ex.senseId, ...(ex.options ?? []).map((o) => o.senseId).filter((x): x is string => !!x)];
}

/** For tests. */
export function resetPreloadForTests(): void { started.clear(); waiting.length = 0; }
