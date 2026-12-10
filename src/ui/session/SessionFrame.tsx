/**
 * Övningsvyns ram (1.0, rapporten "Vad Swechan bör ta efter från japanska appen", etapp 3).
 * Skärmen är låst i tre zoner: en topprad med kryss, ett framstegsfält för hela passet och en
 * meny; en mitt med bara frågan (den enda delen som rullar); och en fot där allt som händer
 * efter svaret landar. Under toppraden finns en rad med fast höjd för sviten, så att inget
 * hoppar när den dyker upp.
 *
 * Övningarna lägger sitt innehåll i foten med <FrameFoot> (en portal), så att logiken för
 * försök, ledtråd och resultat kan ligga kvar i samma komponent som frågan.
 */
import { createContext, useContext, useEffect, useLayoutEffect, useRef, useState, type ReactNode } from 'react';
import { createPortal } from 'react-dom';
import { devConfig } from '../../config/appConfig';
import { subscribe } from '../../feedback/events';
import { fx } from '../../feedback/fx';
import { clearToast, useTally } from '../../feedback/sessionFx';
import { updateSettings } from '../../storage/settings';
import { useSettings } from '../app/hooks';
import { Icon } from '../components/Icon';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { setNoListen, useNoListen } from './listening';

const FootContext = createContext<HTMLElement | null>(null);

/** Render children in the frame's foot. Outside a frame (tests of a single exercise) they render in place. */
export function FrameFoot({ children }: { children: ReactNode }) {
  const el = useContext(FootContext);
  const inFrame = useContext(InFrame);
  if (!inFrame) return <div className="frame-foot-inline">{children}</div>;
  return el ? createPortal(children, el) : null;
}
const InFrame = createContext(false);

/** iPhone pushes the page up for the keyboard instead of shrinking it. Fit the frame to the visible area instead (japanska appen, useViewportFit). */
function useViewportFit(ref: React.RefObject<HTMLDivElement | null>) {
  useEffect(() => {
    const vv = window.visualViewport;
    const el = ref.current;
    if (!vv || !el) return;
    const fit = () => {
      el.style.height = `${vv.height}px`;
      el.style.transform = vv.offsetTop ? `translateY(${vv.offsetTop}px)` : '';
      el.classList.toggle('kb', vv.height < window.innerHeight - 120);
    };
    const keepTop = () => { if (window.scrollY) window.scrollTo(0, 0); };
    fit();
    vv.addEventListener('resize', fit);
    vv.addEventListener('scroll', fit);
    window.addEventListener('scroll', keepTop);
    return () => {
      vv.removeEventListener('resize', fit);
      vv.removeEventListener('scroll', fit);
      window.removeEventListener('scroll', keepTop);
      el.style.height = '';
      el.style.transform = '';
    };
  }, [ref]);
}

export type FrameProps = {
  onExit: () => void;
  exitLabel?: string;
  /** Share of the whole session that is done, 0–1. Shown monotonically: it never moves back. */
  progress: number;
  /** Tunna skåror i fältet (t.ex. delarna i modulens steg 1), som andelar 0–1. */
  notches?: number[];
  /** Changes when a new question is shown: the middle scrolls back to the top. */
  stepKey?: string | number;
  /** Developer-only extra entries in the menu. */
  devItems?: { label: string; onSelect: () => void }[];
  /** "Kan inte lyssna nu" is only offered where listening exercises can appear. */
  listening?: boolean;
  /** Retry banner etc. shown at the top of the middle. */
  notice?: ReactNode;
  /** The menu (dictionary, sound, listening, Japanese line). Off in the placement test. */
  menu?: boolean;
  children: ReactNode;
};

export function SessionFrame({ onExit, exitLabel = 'Pausa och gå tillbaka', progress, notches, stepKey, devItems, listening, notice, menu: withMenu = true, children }: FrameProps) {
  const root = useRef<HTMLDivElement>(null);
  const body = useRef<HTMLDivElement>(null);
  const [foot, setFoot] = useState<HTMLElement | null>(null);
  const [menu, setMenu] = useState(false);
  const best = useRef(0);
  best.current = Math.max(best.current, Math.min(1, Math.max(0, progress)));
  const pct = Math.round(best.current * 1000) / 10;
  const tally = useTally();
  useViewportFit(root);
  useLayoutEffect(() => { body.current?.scrollTo?.(0, 0); }, [stepKey]);
  // A wrong answer nudges the whole middle sideways once (japanska appen).
  const [nudge, setNudge] = useState(0);
  useEffect(() => subscribe((e) => { if (e.type === 'answer_incorrect') setNudge((n) => n + 1); }), []);
  useEffect(() => {
    if (!nudge) return;
    const t = setTimeout(() => setNudge(0), 420);
    return () => clearTimeout(t);
  }, [nudge]);

  return (
    <InFrame.Provider value={true}>
      <FootContext.Provider value={foot}>
        <div className="frame" ref={root}>
          <header className="frame-top">
            <button className="icon-btn" onClick={onExit} aria-label={exitLabel}><Icon name="close" /></button>
            <div className="frame-progress" role="progressbar" aria-label="Framsteg i passet" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(pct)}>
              <div className="frame-progress-fill" style={{ transform: `scaleX(${pct / 100})` }}>
                {tally.combo > 0 && <i className="shine" key={tally.combo} />}
              </div>
              {notches?.map((n, i) => <i key={i} className="frame-notch" style={{ left: `${n * 100}%` }} aria-hidden />)}
            </div>
            {withMenu ? <button className="icon-btn" onClick={() => { fx.tap(); setMenu(true); }} aria-label="Meny" aria-haspopup="dialog"><Icon name="menu" /></button> : <span className="icon-btn-space" />}
            <div className="frame-combo" aria-live="polite">
              {tally.combo >= 2 && <span className="combo" key={tally.combo}><Icon name="flame" size={14} /> {tally.combo} i rad</span>}
            </div>
          </header>
          {tally.toast && (
            <div className={`combo-toast${tally.toast.level ? ` milestone l${Math.min(tally.toast.level, 6)}` : ''}`} key={tally.toast.id} onAnimationEnd={clearToast} role="status">
              <Icon name="flame" size={26} /> {tally.toast.n} i rad!
            </div>
          )}
          <div className={`frame-body${nudge ? ' nudge' : ''}`} ref={body}>
            {notice}
            {children}
          </div>
          <footer className="frame-foot" ref={setFoot} />
          {menu && <FrameMenu onClose={() => setMenu(false)} devItems={devItems} listening={listening} />}
        </div>
      </FootContext.Provider>
    </InFrame.Provider>
  );
}

function FrameMenu({ onClose, devItems, listening }: { onClose: () => void; devItems?: FrameProps['devItems']; listening?: boolean }) {
  const s = useSettings();
  const dict = useDictionarySheet();
  const noListen = useNoListen();
  const first = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    first.current?.focus({ preventScroll: true });
    // Keys must not reach the session behind the menu (Enter would continue the exercise).
    const onKey = (e: KeyboardEvent) => { e.stopPropagation(); if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', onKey, true);
    return () => window.removeEventListener('keydown', onKey, true);
  }, [onClose]);
  return (
    <>
      <div className="frame-menu-scrim" onClick={onClose} />
      <div className="frame-menu" role="dialog" aria-modal="true" aria-label="Meny">
        <button ref={first} className="frame-menu-item" onClick={() => { onClose(); dict.open(); }}><Icon name="book" /> <span>Öppna ordboken</span></button>
        <label className="frame-menu-item">
          <input type="checkbox" checked={s.sound} onChange={(e) => void updateSettings({ sound: e.target.checked })} /> <span>Ljud</span>
        </label>
        <label className="frame-menu-item">
          <input type="checkbox" checked={s.haptics} onChange={(e) => void updateSettings({ haptics: e.target.checked })} /> <span>Vibration</span>
        </label>
        {listening && (
          <label className="frame-menu-item">
            <input type="checkbox" checked={noListen} onChange={(e) => setNoListen(e.target.checked)} />
            <span>Kan inte lyssna nu<small>Lyssningsövningar byts mot andra övningar tills appen stängs.</small></span>
          </label>
        )}
        <label className="frame-menu-item">
          <input type="checkbox" checked={s.jaInstruction} onChange={(e) => void updateSettings({ jaInstruction: e.target.checked })} />
          <span>Instruktion på japanska<small>Visar en rad på japanska under uppgiften.</small></span>
        </label>
        {devConfig.toolsEnabled && devItems?.map((d) => (
          <button key={d.label} className="frame-menu-item dev" onClick={() => { onClose(); d.onSelect(); }} aria-label={d.label}>⏭ <span>{d.label}</span></button>
        ))}
        <button className="btn block" onClick={onClose}>Stäng</button>
      </div>
    </>
  );
}
