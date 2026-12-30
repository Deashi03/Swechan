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
import { devToolsOn } from '../../dev/devSwitch';
import { fx } from '../../feedback/fx';
import { clearToast, useTally } from '../../feedback/sessionFx';
import { updateSettings } from '../../storage/settings';
import { useSettings } from '../app/hooks';
import { Avatar, avatarUrl } from '../avatar/Avatar';
import { fifthMoment } from '../avatar/moments';
import { Icon } from '../components/Icon';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { setNoListen, useNoListen } from './listening';

const FootContext = createContext<HTMLElement | null>(null);
/**
 * 1.17 (punkt 5): the ⋯ button sits in a slot of its own at the left of the foot, in the same row as Nästa.
 * Until 1.16 it was fixed to the bottom of the screen, and on newer iPhones only its upper edge showed above the foot.
 */
const MoreSlot = createContext<HTMLElement | null>(null);
export function FrameMore({ children }: { children: ReactNode }) {
  const el = useContext(MoreSlot);
  const inFrame = useContext(InFrame);
  if (!inFrame) return <>{children}</>;
  return el ? createPortal(children, el) : null;
}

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
    // 1.18.11 (produktägaren: man såg inte vad man skrev, och vyn hoppade när tangentbordet kom upp): as in the
    // Japanese app the frame is always placed with a transform (no jump between "none" and a translate), the
    // exercise is made compact while the keyboard is up, and the field you write in is scrolled into the visible
    // part of the exercise – inside the frame, never by moving the page.
    let raf = 0;
    const fit = () => {
      el.style.height = `${vv.height}px`;
      el.style.transform = `translate3d(0, ${vv.offsetTop}px, 0)`;
      const kb = vv.height < window.innerHeight - 120;
      el.classList.toggle('kb', kb);
      cancelAnimationFrame(raf);
      if (kb) raf = requestAnimationFrame(showField);
    };
    const showField = () => {
      const f = document.activeElement;
      const body = el.querySelector<HTMLElement>('.frame-body');
      if (!(f instanceof HTMLInputElement || f instanceof HTMLTextAreaElement) || !body || !body.contains(f)) return;
      const b = body.getBoundingClientRect(), r = f.getBoundingClientRect();
      // The field and the row of å ä ö under it stay in view, with a little air.
      const below = r.bottom + 64 - b.bottom, above = b.top + 8 - r.top;
      if (below > 0) body.scrollTop += below; else if (above > 0) body.scrollTop -= above;
    };
    const onFocus = (e: FocusEvent) => { if (el.classList.contains('kb') && el.contains(e.target as Node)) { cancelAnimationFrame(raf); raf = requestAnimationFrame(showField); } };
    el.addEventListener('focusin', onFocus);
    const keepTop = () => { if (window.scrollY) window.scrollTo(0, 0); };
    fit();
    vv.addEventListener('resize', fit);
    vv.addEventListener('scroll', fit);
    window.addEventListener('scroll', keepTop);
    return () => {
      vv.removeEventListener('resize', fit);
      vv.removeEventListener('scroll', fit);
      window.removeEventListener('scroll', keepTop);
      el.removeEventListener('focusin', onFocus);
      cancelAnimationFrame(raf);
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
  /** 1.18 (del 2, U9): one dot per word, filled when the word is done, and "Ord 3 av 10". */
  words?: { done: boolean[]; current: number };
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

export function SessionFrame({ onExit, exitLabel = 'Pausa och gå tillbaka', progress, notches, words, stepKey, devItems, listening, notice, menu: withMenu = true, children }: FrameProps) {
  const root = useRef<HTMLDivElement>(null);
  const body = useRef<HTMLDivElement>(null);
  const [foot, setFoot] = useState<HTMLElement | null>(null);
  const [more, setMore] = useState<HTMLElement | null>(null);
  const [menu, setMenu] = useState(false);
  const best = useRef(0);
  best.current = Math.max(best.current, Math.min(1, Math.max(0, progress)));
  const pct = Math.round(best.current * 1000) / 10;
  const tally = useTally();
  // 1.4: at 10, 20, 30 … in a row Jonathan holds up a sign with the number. It replaces the toast.
  // 1.4.3: at 5, 15, 25 … Urara cheers in the same place. A figure switched off in Settings gives the toast instead.
  const fs = useSettings();
  const [signDone, setSignDone] = useState(0);
  const [signOut, setSignOut] = useState(0);
  const endSign = (id: number) => { setSignOut(id); setTimeout(() => setSignDone(id), 300); };
  // The strip is fetched a few answers ahead, so the figure appears on the beat.
  useEffect(() => {
    if (tally.combo % 10 === 7 && fs.avatarJonathan) new Image().src = avatarUrl('jonathan-skylt');
    const fifth = fifthMoment(tally.combo + 2, fs);
    if (tally.combo % 10 === 3 && fifth) new Image().src = avatarUrl(fifth);
  }, [tally.combo, fs.avatarJonathan, fs.avatarUrara]);
  const t = tally.toast;
  const signName = !t ? null : t.level ? (fs.avatarJonathan ? 'jonathan-skylt' as const : null) : fifthMoment(t.n, fs);
  const sign = t && signName && t.id !== signDone ? t : null;
  // 1.5: under "Minska rörelse" there is no animation whose end clears the toast, so a timer does it too.
  useEffect(() => {
    if (!t || signName) return;
    const id = setTimeout(clearToast, 1700);
    return () => clearTimeout(id);
  }, [t?.id, signName]); // eslint-disable-line react-hooks/exhaustive-deps
  useViewportFit(root);
  useLayoutEffect(() => { body.current?.scrollTo?.(0, 0); }, [stepKey]);
  // 1.19.1: a question with a picture fits the screen. When the middle is taller than its room (the last option
  // was cut off under the ⋯ button on a phone), the picture gives up exactly what is missing, down to 96 px.
  // Measured before the first paint and again whenever the middle or its content changes size.
  useLayoutEffect(() => {
    const el = body.current;
    if (!el || typeof ResizeObserver === 'undefined') return;
    let least = Infinity;
    const fit = () => {
      // 1.21.2: after the answer the middle has room for the answer box under it; the picture keeps its size.
      if (el.dataset.answered !== undefined) return;
      // 1.20.8: in "which picture fits the word?" the pictures are the options (two rows, each with its Japanese
      // word under it), so each picture shrinks by half of what is cut off.
      const prompt = el.querySelector<HTMLElement>('.picture-prompt .word-image');
      const pic = prompt ?? el.querySelector<HTMLElement>('.image-option .word-image');
      const prop = prompt ? '--pic-fit' : '--opt-fit';
      el.style.removeProperty('--pic-fit');
      el.style.removeProperty('--opt-fit');
      if (!pic || root.current?.classList.contains('kb')) return;
      const over = el.scrollHeight - el.clientHeight;
      const rows = prompt ? 1 : Math.ceil(el.querySelectorAll('.image-option').length / 2);
      // Within one question the picture only gets smaller: it never grows back when the foot changes after an answer.
      if (over > 0) least = Math.min(least, Math.max(prompt ? 96 : 72, Math.floor(pic.offsetHeight - over / rows)));
      if (least < Infinity) el.style.setProperty(prop, `${least}px`);
    };
    fit();
    const ro = new ResizeObserver(fit);
    ro.observe(el);
    for (const c of el.children) ro.observe(c);
    return () => { ro.disconnect(); el.style.removeProperty('--pic-fit'); el.style.removeProperty('--opt-fit'); };
  }, [stepKey]);
  return (
    <InFrame.Provider value={true}>
      <FootContext.Provider value={foot}>
      <MoreSlot.Provider value={more}>
        <div className="frame" ref={root}>
          <header className="frame-top">
            <button className="icon-btn" onClick={onExit} aria-label={exitLabel}><Icon name="close" /></button>
            {words && words.done.length > 1 && words.done.length <= 20 ? (
              <div className="frame-dots" role="progressbar" aria-label="Framsteg i passet" aria-valuemin={0} aria-valuemax={words.done.length} aria-valuenow={words.done.filter(Boolean).length} aria-valuetext={`Ord ${words.current} av ${words.done.length}`}>
                <span className="frame-dots-row">{words.done.map((d, i) => <i key={i} className={`${d ? 'on' : ''}${i + 1 === words.current && !d ? ' now' : ''}`} />)}</span>
                <span className="frame-dots-label">Ord {words.current} av {words.done.length}</span>
              </div>
            ) : (
            <div className="frame-progress" role="progressbar" aria-label="Framsteg i passet" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(pct)}>
              <div className="frame-progress-fill" style={{ transform: `scaleX(${pct / 100})` }}>
                {tally.combo > 0 && <i className="shine" key={tally.combo} />}
              </div>
              {notches?.map((n, i) => <i key={i} className="frame-notch" style={{ left: `${n * 100}%` }} aria-hidden />)}
            </div>
            )}
            {withMenu ? <button className="icon-btn" onClick={() => { fx.tap(); setMenu(true); }} aria-label="Meny" aria-haspopup="dialog"><Icon name="menu" /></button> : <span className="icon-btn-space" />}
            <div className="frame-combo" aria-live="polite">
              {tally.combo >= 2 && <span className="combo" key={tally.combo}><Icon name="flame" size={14} /> {tally.combo} i rad</span>}
            </div>
          </header>
          {sign && (
            <div className={`combo-sign${signOut === sign.id ? ' out' : ''}`} key={sign.id} role="status" aria-label={`${sign.n} rätt i rad!`}>
              {signName === 'jonathan-skylt'
                ? <Avatar name="jonathan-skylt" size={118} text={String(sign.n)} label="Jonathan håller upp en skylt" onEnd={() => endSign(sign.id)} />
                : <Avatar name={signName!} size={118} label={signName === 'jonathan-applad' ? 'Jonathan applåderar' : signName === 'jonathan-stolt' ? 'Jonathan är stolt' : 'Urara jublar'} onEnd={() => endSign(sign.id)} />}
            </div>
          )}
          {t && !signName && (
            <div className="combo-toast" key={t.id} onAnimationEnd={clearToast} role="status">
              <Icon name="flame" size={16} /> {t.n} i rad!
            </div>
          )}
          <div className="frame-body" ref={body}>
            {notice}
            {children}
          </div>
          <div className="frame-foot-row">
            <div className="frame-more" ref={setMore} />
            <footer className="frame-foot" ref={setFoot} />
          </div>
          {menu && <FrameMenu onClose={() => setMenu(false)} devItems={devItems} listening={listening} />}
        </div>
      </MoreSlot.Provider>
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
        {devToolsOn() && devItems?.map((d) => (
          <button key={d.label} className="frame-menu-item dev" onClick={() => { onClose(); d.onSelect(); }} aria-label={d.label}><Icon name="chevron" size={18} /> <span>{d.label}</span></button>
        ))}
        <button className="btn block" onClick={onClose}>Stäng</button>
      </div>
    </>
  );
}
