/**
 * 1.16 (etapp 4, förslag 1A): the module menu. Tapping a module on a stig opens a small menu that grows out of
 * the module itself and shows briefly what it holds: level, new words, when it comes, four of its word pictures,
 * and what the learner can do with it. It replaces the bottom sheet of 1.7 and is the same for every module on
 * every stig (done, today's, coming). Fore-words in detail, the order and the blandmodul's requirements are on
 * the module's own page ("Mer om modulen").
 * Motion: 220 ms, the menu scales up from the module, its rows follow 30 ms apart; with "Minska rörelse" it fades.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { imageFor } from '../../content/images';
import { foreWords } from '../../content/newWords';
import { getContent } from '../../content/repository';
import type { TrackPath } from '../../content/tracks';
import { addToModuleQueue, getModuleQueue } from '../../modules/moduleQueue';
import { getModuleProgress, isStepUnlocked, learnPartWaiting } from '../../modules/moduleService';
import type { StepId } from '../../storage/types';
import { useToday } from '../app/hooks';
import { chapterLabelSv } from '../../content/chapters';
import { navigate } from '../app/router';
import { morphFromCircle } from '../app/artMorph';
import { Art } from '../art/LazyArt';
import { Icon } from '../components/Icon';
import { toast } from '../components/Toast';
import { WordImage } from '../components/WordImage';
import { mixedClasses, useMixedState } from './MixedPanel';

export type MenuTarget = {
  moduleId: string;
  state: 'done' | 'current' | 'upcoming';
  /** Coming modules on the day path: in how many days the module is reached. */
  inDays?: number;
  /** The module's place on the screen when it was tapped: the menu grows out of it. */
  anchor: { x: number; y: number; r: number };
};

const inDaysSv = (n: number) => (n <= 1 ? 'I morgon' : `Om ${n} dagar`);
const MARGIN = 12;

/**
 * 1.20.9 (produktägaren: "Börja" hamnade utanför skärmen): the part of the screen the menu may use – the visible
 * viewport (iPhone's toolbars and the keyboard excluded) above the tab bar.
 */
export function menuArea(): { top: number; bottom: number } {
  const vv = window.visualViewport;
  const top = (vv?.offsetTop ?? 0) + MARGIN;
  let bottom = (vv ? vv.offsetTop + vv.height : window.innerHeight) - MARGIN;
  const bar = document.querySelector('.tabbar');
  if (bar) { const r = bar.getBoundingClientRect(); if (r.height > 0 && r.top > top) bottom = Math.min(bottom, r.top - MARGIN); }
  return { top, bottom: Math.max(bottom, top + 120) };
}

/**
 * Where the menu goes: below the module when it fits, otherwise above, otherwise as low as it fits. It is never
 * taller than the area (the rest scrolls, and the buttons stay at its bottom edge), so it can never reach under
 * the tab bar or off the screen.
 */
export function placeMenu(anchor: MenuTarget['anchor'], w: number, h: number, vw: number, area: { top: number; bottom: number }): { left: number; top: number; maxH: number } {
  const maxH = area.bottom - area.top;
  const hh = Math.min(h, maxH);
  const left = Math.max(MARGIN, Math.min(anchor.x - w / 2, vw - w - MARGIN));
  const below = anchor.y + anchor.r + 10;
  const above = anchor.y - anchor.r - 10 - hh;
  const top = below >= area.top && below + hh <= area.bottom ? below : above >= area.top && above + hh <= area.bottom ? above : Math.max(area.top, area.bottom - hh);
  return { left, top, maxH };
}

export function ModuleMenu({ target, path, newWords, tone, onClose }: { target: MenuTarget; path: TrackPath; newWords: number; tone?: string; onClose: () => void }) {
  const repo = getContent();
  const m = repo.getModule(target.moduleId);
  const place = path.placeOf(target.moduleId);
  const chapter = path.chapters?.placeOf(target.moduleId);
  const ref = useRef<HTMLDivElement>(null);
  const [pos, setPos] = useState<{ left: number; top: number; maxH: number; ox: number; oy: number } | null>(null);
  const [closing, setClosing] = useState(false);
  const today = useToday();
  const progress = useLiveQuery(() => getModuleProgress(target.moduleId), [target.moduleId]);
  const queued = useLiveQuery(async () => (await getModuleQueue()).includes(target.moduleId), [target.moduleId]);
  const mixed = useMixedState(target.moduleId);
  const locked = !!mixed?.locked;
  const [fore, setFore] = useState<number | null>(null);
  useEffect(() => {
    if (target.state !== 'upcoming') return;
    let alive = true;
    foreWords(target.moduleId).then((w) => alive && setFore(w.length), () => undefined);
    return () => { alive = false; };
  }, [target.moduleId, target.state]);

  // Place the menu below the module when there is room, otherwise above; it grows from the module's centre.
  // 1.20.9: placed again whenever its size or the visible screen changes (pictures, fonts, the iPhone's toolbars).
  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    const place = () => {
      const p = placeMenu(target.anchor, el.offsetWidth, el.scrollHeight, window.innerWidth, menuArea());
      const hh = Math.min(el.scrollHeight, p.maxH);
      setPos((old) => (old && old.left === p.left && old.top === p.top && old.maxH === p.maxH ? old : { ...p, ox: target.anchor.x - p.left, oy: Math.min(Math.max(target.anchor.y - p.top, 0), hh) }));
    };
    place();
    const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(place) : null;
    ro?.observe(el);
    const vv = window.visualViewport;
    vv?.addEventListener('resize', place);
    window.addEventListener('resize', place);
    return () => { ro?.disconnect(); vv?.removeEventListener('resize', place); window.removeEventListener('resize', place); };
  }, [target]);

  const close = () => {
    if (closing) return;
    setClosing(true);
    setTimeout(onClose, 130);
  };
  useEffect(() => {
    const prev = document.activeElement as HTMLElement | null;
    ref.current?.focus({ preventScroll: true });
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') close(); };
    document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('keydown', onKey); prev?.focus?.({ preventScroll: true }); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  if (!m) return null;
  const pictures = m.words.filter((w) => imageFor(w.senseId)).slice(0, 4);
  const waiting = !!today && learnPartWaiting(progress, today);
  const nextStep: StepId = (['learn', 'read'] as StepId[]).find((s) => progress?.steps[s] !== 'completed' && isStepUnlocked(progress, s)) ?? 'learn';
  const go = (step: StepId | 'module') => {
    const to = () => { onClose(); navigate(step === 'module' ? { name: 'module', id: m.id } : { name: step, id: m.id }); };
    // 1.18 (A7): the circle grows into the first word picture when the word step starts.
    if (step === 'learn') morphFromCircle(ref.current?.querySelector<HTMLElement>('.sheet-art') ?? null, to);
    else to();
  };
  const started = !!progress && progress.status !== 'completed';
  const stateChip = target.state === 'done' ? 'Klar' : target.state === 'current' ? 'I dag' : target.inDays !== undefined ? inDaysSv(target.inDays) : started ? 'Påbörjad' : null;

  // 1.20.9: in a portal on <body>, so that no scrolling stig or swiped page around it can clip it or put it
  // under the tab bar (on iPhone a scroll container can trap a fixed element).
  return createPortal(
    <>
      <div className={`menu-backdrop${closing ? ' closing' : ''}`} onClick={close} />
      <div
        ref={ref}
        className={`module-menu ${tone ?? place?.systemId ?? ''}${closing ? ' closing' : ''}`}
        role="dialog" aria-modal="true" aria-label={m.titleSv} tabIndex={-1}
        style={pos ? { left: pos.left, top: pos.top, maxHeight: pos.maxH, transformOrigin: `${pos.ox}px ${pos.oy}px` } : { visibility: 'hidden' }}
      >
        <div className="menu-head">
          <span className={`path-node sheet-art ${place?.systemId ?? 'other'}${mixed ? ` mixed ${mixedClasses(path, m.id)}` : ''}`} aria-hidden><Art id={m.id} size={40} /></span>
          <div className="grow">
            <strong className="menu-title">{m.titleSv}</strong>
            {place && <div className="xsmall muted">{place.systemTitle} · {place.trackTitle}</div>}
            {chapter && <div className="xsmall chapter-mark">{chapterLabelSv(chapter)}</div>}
          </div>
          <button className="icon-btn" onClick={close} aria-label="Stäng"><Icon name="close" size={18} /></button>
        </div>
        <div className="menu-chips">
          {stateChip && <span className={`chip ${target.state === 'done' ? 'ok' : ''}`}>{stateChip}</span>}
          <span className="chip">Nivå {m.level}</span>
          <span className="chip">{target.state === 'done' ? `${m.words.length} ord` : newWords > 0 ? `${newWords} nya ord` : 'Orden kan du redan'}</span>
          {mixed && <span className="chip">Blandmodul</span>}
        </div>
        {pictures.length > 0 && (
          <ul className="menu-words" aria-label="Ord i modulen">
            {pictures.map((w) => {
              const lemma = repo.getLex(w.senseId)?.entry.lemma ?? '';
              return <li key={w.senseId}><WordImage senseId={w.senseId} size={58} label={lemma} /><span lang="sv">{lemma}</span></li>;
            })}
          </ul>
        )}
        {target.state === 'upcoming' && fore !== null && (
          <p className="xsmall muted menu-note">Förhandsord: {fore === 0 ? 'inga, du kan alla ord i texten' : `${fore} ord i texten som du inte har lärt dig än`}</p>
        )}
        <div className="menu-actions">
          {target.state === 'done'
            ? <button className="btn block" onClick={() => go('module')}>Öppna modulen</button>
            : locked
              ? <button className="btn block" disabled><Icon name="lock" size={16} /> Låst tills kraven är nådda</button>
              : waiting
                ? <button className="btn block" disabled>Nästa del kommer i morgon</button>
                : <button className="btn block" onClick={() => go(nextStep)}>{started ? 'Fortsätt' : target.state === 'current' ? 'Börja' : 'Gör den här nu'}</button>}
          {target.state === 'upcoming' && (
            <button className="btn secondary block" disabled={!!queued || locked} onClick={async () => { await addToModuleQueue(m.id); toast('Modulen ligger i Min kö'); onClose(); }}>
              {queued ? 'Ligger i Min kö' : 'Lägg i Min kö'}
            </button>
          )}
          {target.state !== 'done' && <button className="btn ghost block small" onClick={() => go('module')}>Mer om modulen</button>}
        </div>
      </div>
    </>,
    document.body,
  );
}
