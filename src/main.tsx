import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { getContent } from './content/repository';
import { App } from './ui/app/App';
import { loadTrackPath } from './content/trackPathRuntime';
import { markStarted, watchFrames } from './dev/perfMeter';
import { startMeasuring } from './dev/measure';
import { getSpeech } from './audio/speech';
import { APP_VERSION } from './config/appConfig';
import { primeStart } from './ui/app/hooks';
import { applyVersionReset, loadDevState } from './dev/devTools';
import './ui/styles/global.css';
import './ui/styles/session.css';

function renderFatal(message: string) {
  document.getElementById('root')!.innerHTML = `<div style="padding:24px;font-family:sans-serif"><h1>Swechan kunde inte starta</h1><p>${message}</p><p>Din sparade progression påverkas inte.</p></div>`;
}

// 1.5: Safari on iPhone only shows :active (the pressed state) on pages that listen for touchstart.
document.addEventListener('touchstart', () => {}, { passive: true });

async function start() {
  try {
    getContent(); // validate bundled content once at startup
  } catch (e) {
    console.error(e);
    renderFatal('Innehållsfilerna är ogiltiga. Kör "npm run validate:content" för detaljer.');
    return;
  }
  // 1.16: the path's order is a chunk of its own; fetch it while the database answers.
  void loadTrackPath().catch(() => undefined);
  try {
    await applyVersionReset(); // development phase: new version = fresh start (restore point kept)
    await loadDevState();
    await primeStart();
  } catch (e) {
    console.error('startup data step failed', e);
  }
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      <App />
    </StrictMode>,
  );
  markStarted();
  watchFrames();
  // 1.18 (del 1): the measurement report (Inställningar → Mätrapport).
  startMeasuring(APP_VERSION, () => getSpeech().state?.() ?? { asked: 0, started: 0 });
  // 1.16: read the lexicon when the first screen has been drawn (two frames later), not before it.
  requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => { void getContent().lexicon; }, 0)));
}
void start();

if ('serviceWorker' in navigator && import.meta.env.PROD) {
  window.addEventListener('load', () => {
    navigator.serviceWorker
      .register('./sw.js', { updateViaCache: 'none' })
      .then((reg) => {
        // Look for a new app version when the app returns to the foreground (PWA on iPhone stays open for days).
        document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') reg.update().catch(() => {}); });
      })
      .catch((err) => console.warn('Service worker registration failed', err));
  });
}
