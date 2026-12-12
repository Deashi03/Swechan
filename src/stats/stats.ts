import { getContent } from '../content/repository';
import { knowledgeLevel, type KnowledgeLevel } from '../learning/knowledge';
import { getDb } from '../storage/db';
import { addDays } from '../lib/date';
import { todayStudyDate } from '../lib/clock';
import type { Dimension, ReviewCardRecord, ReviewEventRecord } from '../storage/types';

export type Stats = {
  levels: Record<KnowledgeLevel, number>;
  modulesCompleted: number;
  reviewsDone: number;
  /** Cumulative introduced words per date (for the progress chart). */
  timeline: { date: string; introduced: number }[];
  /** 1.1: share of review answers right on the first try in the last 30 days, per dimension (FSRS aims at 90 %). */
  retention: { dimension: Dimension | 'all'; answers: number; first: number }[];
  /** 1.5 (U5): answers per study day for the last 14 days (oldest first), learning and review. */
  perDay: { date: string; learn: number; review: number }[];
};

/** Days counted in the retention figure. */
export const RETENTION_DAYS = 30;

export function groupBySense<T extends { senseId: string }>(rows: T[]): Map<string, T[]> {
  const m = new Map<string, T[]>();
  // 1.2: push instead of copying the list for every row (that was quadratic with many reviews).
  for (const r of rows) { const list = m.get(r.senseId); if (list) list.push(r); else m.set(r.senseId, [r]); }
  return m;
}

export async function computeStats(): Promise<Stats> {
  const db = getDb();
  const [cards, events, progress] = await Promise.all([db.cards.toArray(), db.reviewEvents.toArray(), db.moduleProgress.toArray()]);
  return statsFrom(cards, events, progress.filter((p) => p.status === 'completed').length, await todayStudyDate());
}

export function statsFrom(cards: ReviewCardRecord[], events: ReviewEventRecord[], modulesCompleted: number, today?: string): Stats {
  const repo = getContent();
  const cBy = groupBySense(cards);
  const eBy = groupBySense(events);
  const senses = new Set([...cBy.keys(), ...eBy.keys()].filter((id) => repo.hasSense(id)));
  const levels: Record<KnowledgeLevel, number> = { introduced: 0, understood: 0, active: 0, consolidated: 0 };
  // Cumulative counts: an "active" word is also understood and introduced.
  for (const id of senses) {
    const lv = knowledgeLevel(cBy.get(id) ?? [], eBy.get(id) ?? []);
    if (!lv) continue;
    levels.introduced++;
    if (lv !== 'introduced') levels.understood++;
    if (lv === 'active' || lv === 'consolidated') levels.active++;
    if (lv === 'consolidated') levels.consolidated++;
  }
  const firstSeen = new Map<string, string>();
  for (const e of [...events].sort((a, b) => a.at - b.at)) if (!firstSeen.has(e.senseId)) firstSeen.set(e.senseId, e.date);
  const perDate = new Map<string, number>();
  for (const d of firstSeen.values()) perDate.set(d, (perDate.get(d) ?? 0) + 1);
  let acc = 0;
  const timeline = [...perDate.entries()].sort(([a], [b]) => a.localeCompare(b)).map(([date, n]) => ({ date, introduced: (acc += n) }));
  return { levels, modulesCompleted, reviewsDone: events.filter((e) => e.phase !== 'learn').length, timeline, retention: retentionFrom(events, today), perDay: perDayFrom(events, today) };
}

/** 1.5: answers per study day for the 14 days up to `today`. */
export function perDayFrom(events: ReviewEventRecord[], today?: string): Stats['perDay'] {
  if (!today) return [];
  const days = Array.from({ length: 14 }, (_, i) => ({ date: addDays(today, i - 13), learn: 0, review: 0 }));
  const at = new Map(days.map((d) => [d.date, d]));
  for (const e of events) {
    const d = at.get(e.date);
    if (!d || e.retry) continue;
    if (e.phase === 'learn') d.learn++; else d.review++;
  }
  return days;
}

/** First answers in review (not retries, not cards passed by a spelling) in the last 30 study days. */
export function retentionFrom(events: ReviewEventRecord[], today?: string): Stats['retention'] {
  const from = today ? addDays(today, -(RETENTION_DAYS - 1)) : '';
  const rows = events.filter((e) => e.phase !== 'learn' && !e.retry && !e.implied && e.date >= from && (!today || e.date <= today));
  const of = (dim: Dimension | 'all') => {
    const r = dim === 'all' ? rows : rows.filter((e) => e.dimension === dim);
    return { dimension: dim, answers: r.length, first: r.filter((e) => e.correct && e.attempts <= 1).length };
  };
  return [of('all'), of('meaning'), of('spelling'), of('inflection')];
}
