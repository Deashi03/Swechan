import { preloadVisualsIdle } from '../components/preloadVisual';
import { useEffect, useState } from 'react';
import { markModuleOffline } from '../../content/offlineModules';
import { getContent } from '../../content/repository';
import type { Module } from '../../content/schema';

/** Lazy-loads a published lesson body (reading text + conversation) with error/retry state. */
export function useModuleBody(id: string): { body: Module | undefined; error: string | null; retry: () => void } {
  const repo = getContent();
  const [body, setBody] = useState<Module | undefined>(() => {
    const b = repo.getLoadedModuleBody(id);
    return b && repo.sensesLoaded(repo.getModule(id)?.words.map((w) => w.senseId) ?? []) ? b : undefined;
  });
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let alive = true;
    setError(null);
    // Kvalitetsplanen A4b: the lesson also needs the full entries of its words (tap-a-word, conversation prompt).
    repo.loadModuleBody(id)
      .then((b) => repo.ensureSenses(repo.getModule(id)?.words.map((w) => w.senseId) ?? []).then(() => b))
      .then((b) => { if (!alive) return; setBody(b); markModuleOffline(id); prefetchModuleVisuals(id); })
      .catch((e: Error) => alive && setError(navigator.onLine === false ? 'Du verkar vara offline, och den här lektionen har inte laddats på enheten än.' : e.message));
    return () => { alive = false; };
  }, [id, attempt, repo]);
  return { body, error, retry: () => setAttempt((a) => a + 1) };
}

/**
 * Animations (0.12): fetch the scene files of a module's words so that the service worker caches
 * them – the word introduction and later reviews then work offline. Done per module (when the
 * module is opened), not for the whole catalogue, so the download grows with what the learner uses.
 */
const prefetchedVisuals = new Set<string>();
export function prefetchModuleVisuals(moduleId: string): void {
  if (prefetchedVisuals.has(moduleId)) return;
  prefetchedVisuals.add(moduleId);
  const m = getContent().getModule(moduleId);
  if (!m) return;
  // Kvalitetsplanen A3: every word's visual (illustrations too, not only animations).
  preloadVisualsIdle(m.words.map((w) => w.senseId));
}
