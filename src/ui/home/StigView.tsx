/**
 * 1.16 (etapp 3): a drawn stig for any ordered list of modules – a university stig (Naturvetenskap, Matematik …),
 * Grundsvenska, a track of Vardagssvenska. Finished modules lie below with a check, the next open module is
 * large with Urara beside it, and the coming ones lie above. Long stigar (hundreds of modules) are drawn a
 * part at a time around the next module; "Visa fler" and "Visa tidigare" draw more.
 */
import { useMemo, useState } from 'react';
import { getContent } from '../../content/repository';
import type { TrackPath } from '../../content/tracks';
import type { PathStep } from '../../modules/pathWindow';
import { PathView } from './PathView';

const BEFORE = 3;
const AFTER = 12;
const MORE = 15;

export function StigView({ path, ids, done, tone, title, newWordsOf, hop }: { path: TrackPath; ids: readonly string[]; done: ReadonlySet<string>; tone: string; title?: string; newWordsOf: (id: string) => number; hop?: { from: string; onStart?: () => void; onLand?: () => void } }) {
  const repo = getContent();
  const mods = useMemo(() => ids.filter((id) => repo.getModule(id)), [ids, repo]);
  const nextIndex = useMemo(() => { const i = mods.findIndex((id) => !done.has(id)); return i < 0 ? mods.length - 1 : i; }, [mods, done]);
  const [extra, setExtra] = useState({ before: 0, after: 0 });
  const from = Math.max(0, nextIndex - BEFORE - extra.before);
  const to = Math.min(mods.length, nextIndex + 1 + AFTER + extra.after);
  const allDone = mods.length > 0 && mods.every((id) => done.has(id));
  const steps: PathStep[] = useMemo(() => mods.slice(from, to).map((id, k) => {
    const i = from + k;
    const systemId = path.placeOf(id)?.systemId ?? null;
    if (done.has(id)) return { moduleId: id, state: 'done' as const, systemId };
    return { moduleId: id, state: 'upcoming' as const, systemId, ...(i === nextIndex && !allDone ? { next: true as const } : {}) };
  }), [mods, from, to, done, nextIndex, allDone, path]);
  if (!mods.length) return null;
  return (
    <PathView
      path={path} steps={steps} newWordsOf={newWordsOf} plain tone={tone} title={title} hop={hop}
      above={to < mods.length ? <div className="path-more"><button className="btn secondary small" onClick={() => setExtra((e) => ({ ...e, after: e.after + MORE }))}>Visa fler ({mods.length - to} kvar)</button></div> : undefined}
      below={from > 0 ? <div className="path-more"><button className="btn secondary small" onClick={() => setExtra((e) => ({ ...e, before: e.before + MORE }))}>Visa tidigare ({from})</button></div> : undefined}
    />
  );
}
