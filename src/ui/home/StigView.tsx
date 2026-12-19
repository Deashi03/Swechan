/**
 * 1.16 (etapp 3): a drawn stig for any ordered list of modules – a university stig (Naturvetenskap, Matematik …),
 * Grundsvenska, a track of Vardagssvenska. Finished modules lie below with a check, the next open module is
 * large with Urara beside it, and the coming ones lie above.
 * 1.17 (del 2, punkt 1 och 3): the whole stig is there, from the first module to the last, and scrolls freely;
 * PathView draws only the part near the screen. No "Visa fler".
 */
import { useMemo } from 'react';
import { getContent } from '../../content/repository';
import { chapterTitleSv } from '../../content/chapters';
import type { TrackPath } from '../../content/tracks';
import type { PathStep } from '../../modules/pathWindow';
import type { AvatarName } from '../avatar/moments';
import { PathView } from './PathView';

/** Where Urara stands on a stig: today's recommended module when it is on it, otherwise the first one not done. */
export function stigNextIndex(mods: readonly string[], done: ReadonlySet<string>, currentId?: string): number {
  const rec = currentId && !done.has(currentId) ? mods.indexOf(currentId) : -1;
  if (rec >= 0) return rec;
  const i = mods.findIndex((id) => !done.has(id));
  return i < 0 ? mods.length - 1 : i;
}

/** Kapitel per underämne (2026-12-19): a module that ends a chapter is followed by the chapter's test. */
export function withChapterTest(step: PathStep, path: TrackPath, done: ReadonlySet<string>): PathStep[] {
  const c = path.chapters?.endingWith(step.moduleId);
  if (!c || !path.chapters) return [step];
  const open = path.chapters.isOpen(c, done);
  return [step, { moduleId: `prov:${c.id}`, state: 'upcoming', systemId: step.systemId, test: { chapterId: c.id, titleSv: chapterTitleSv(path.chapters.titleOf(c), c), open } }];
}

export function StigView({ path, ids, done, tone, title, newWordsOf, hop, currentId, urara, compact, page, alignBelow, autoScroll, pager, shown, above }: {
  path: TrackPath; ids: readonly string[]; done: ReadonlySet<string>; tone: string; title?: string; newWordsOf: (id: string) => number;
  hop?: { from: string; onStart?: () => void; onLand?: () => void };
  /** 1.17: today's recommended module; drawn as "Rekommenderad i dag" when it is on this stig. */
  currentId?: string;
  urara?: { name: AvatarName; play: boolean; label: string };
  compact?: boolean;
  /** 1.17.1: see PathView. */
  page?: boolean; alignBelow?: number; autoScroll?: boolean;
  /** 1.18.10: see PathView. `above` lies above the stig, inside its scroller. */
  pager?: boolean; shown?: boolean; above?: React.ReactNode;
}) {
  const repo = getContent();
  const mods = useMemo(() => ids.filter((id) => repo.getModule(id)), [ids, repo]);
  const nextIndex = useMemo(() => stigNextIndex(mods, done, currentId), [mods, done, currentId]);
  const allDone = mods.length > 0 && mods.every((id) => done.has(id));
  const steps: PathStep[] = useMemo(() => mods.map((id, i) => {
    const systemId = path.placeOf(id)?.systemId ?? null;
    if (done.has(id)) return { moduleId: id, state: 'done' as const, systemId };
    if (i === nextIndex && id === currentId) return { moduleId: id, state: 'current' as const, systemId };
    return { moduleId: id, state: 'upcoming' as const, systemId, ...(i === nextIndex && !allDone ? { next: true as const } : {}) };
  }).flatMap((step) => withChapterTest(step, path, done)), [mods, done, nextIndex, allDone, path, currentId]);
  if (!mods.length) return null;
  return <PathView path={path} steps={steps} newWordsOf={newWordsOf} plain tone={tone} title={title} hop={hop} urara={urara} compact={compact} page={page} alignBelow={alignBelow} autoScroll={autoScroll} pager={pager} shown={shown} above={above} />;
}
