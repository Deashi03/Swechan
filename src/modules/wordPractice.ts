/**
 * 1.17 (del 3, punkt 12): "Välj ord" in the dictionary, "Öva på valda ord" and "Mina listor".
 *
 * Practising a choice of words splits it in two: words that already have a review card are repeated (an extra
 * review that counts like any other), and words that are new are learned from the start, as in a module but
 * without the text (word introduction + exercises), and then go into the review. After the learning the whole
 * choice is repeated once. A long choice learns at most LEARN_BATCH new words per round; the rest wait for the
 * next "Öva".
 */
import { getContent } from '../content/repository';
import { newLearnSession, wordsFromLearn } from '../learning/learnPlan';
import { excludedSet } from '../learning/excluded';
import { now as clockNow, todayStudyDate } from '../lib/clock';
import { hashString } from '../lib/random';
import { addWordsToReview } from '../repetition/reviewService';
import { getDb, getMeta, setMeta } from '../storage/db';
import { getSettings } from '../storage/settings';
import type { LearnSessionState, WordListRecord } from '../storage/types';

/** New words learned in one round (a module teaches at most ten new words a day). */
export const LEARN_BATCH = 10;
/** Known words repeated in one round, the ones due soonest first. */
export const REVIEW_BATCH = 30;
export const LIST_NAME_MAX = 40;
/** 1.21: the standing list. Every word chosen for practice is collected here; it cannot be renamed or deleted. */
export const WANTED_LIST_ID = 'list.wanted';
export const WANTED_LIST_NAME = 'Ord jag vill kunna';
/** 1.21: with this few new words every word comes twice in the round (as in the five-word modules). */
export const FEW_WORDS = 2;

export type WordPractice = {
  /** Every sense of the choice, in order. */
  senseIds: string[];
  listId?: string;
  /** 1.21: started with "Lär dig ordet nu" or "Öva på valda ord": the words are already in the standing list. */
  wanted?: boolean;
  phase: 'learn' | 'review';
  /** The new words of this round and their learning session (phase learn). */
  learnIds: string[];
  learn: LearnSessionState | null;
  /** Card ids repeated in the review phase; learned in this round = no change to their schedule. */
  reviewIds: string[];
  freshIds: string[];
  index: number;
  retries: string[];
  rIndex: number;
  startedAt: number;
};

export type PracticeSplit = { known: string[]; fresh: string[]; excluded: string[] };

/** Which of the chosen senses are already in the review, which are new and which the learner took out. */
export async function splitChoice(senseIds: string[]): Promise<PracticeSplit> {
  const db = getDb();
  const ids = [...new Set(senseIds)].filter((id) => !!getContent().getLex(id));
  const [cards, excluded] = await Promise.all([db.cards.bulkGet(ids), excludedSet()]);
  const out: PracticeSplit = { known: [], fresh: [], excluded: [] };
  ids.forEach((id, i) => {
    if (cards[i]) out.known.push(id);
    else if (excluded.has(id)) out.excluded.push(id);
    else out.fresh.push(id);
  });
  return out;
}

/** Starts a round for `senseIds` (replacing any unfinished one). Returns null if nothing can be practised. */
export async function startWordPractice(senseIds: string[], listId?: string, at: Date = clockNow()): Promise<WordPractice | null> {
  // 1.21: a round that is replaced keeps what was learned in it.
  await commitLearnedWords(at);
  const split = await splitChoice(senseIds);
  const learnIds = split.fresh.slice(0, LEARN_BATCH);
  const base = { senseIds: [...new Set(senseIds)], listId, learnIds, freshIds: learnIds, index: 0, retries: [], rIndex: 0, startedAt: at.getTime() };
  let wp: WordPractice;
  if (learnIds.length) {
    const learn = newLearnSession(learnIds.map((senseId) => ({ senseId, active: true })), getContent(), hashString(`words:${at.getTime()}`), undefined, learnIds.length <= FEW_WORDS ? 2 : 1);
    wp = { ...base, phase: 'learn', learn, reviewIds: [] };
  } else {
    const reviewIds = await reviewOrder(split.known);
    if (!reviewIds.length) return null;
    wp = { ...base, phase: 'review', learn: null, reviewIds };
  }
  await setMeta('wordPractice', wp);
  if (listId) {
    const list = await getDb().wordLists.get(listId);
    if (list) await getDb().wordLists.put({ ...list, lastPracticedAt: at.getTime() });
  }
  return wp;
}

/** Known words: due soonest first, at most REVIEW_BATCH. */
async function reviewOrder(senseIds: string[]): Promise<string[]> {
  const cards = (await getDb().cards.bulkGet(senseIds)).filter((c): c is NonNullable<typeof c> => !!c);
  return cards.sort((a, b) => a.due - b.due).slice(0, REVIEW_BATCH).map((c) => c.id);
}

export async function getWordPractice(): Promise<WordPractice | null> {
  return (await getMeta<WordPractice>('wordPractice')) ?? null;
}
export async function saveWordPractice(wp: WordPractice): Promise<void> {
  await setMeta('wordPractice', wp);
}
export async function clearWordPractice(): Promise<void> {
  await getDb().meta.delete('wordPractice');
}

/**
 * 1.21: the words chosen without a list ("Lär dig ordet nu", "Öva på valda ord") are put in the standing list and
 * practised at once. Returns null if nothing can be practised (the words are still in the list).
 */
export async function practiseNow(senseIds: string[], at: Date = clockNow()): Promise<WordPractice | null> {
  await addToWanted(senseIds, at);
  const wp = await startWordPractice(senseIds, undefined, at);
  if (!wp) return null;
  const next = { ...wp, wanted: true };
  await saveWordPractice(next);
  return next;
}

/** The words of the learning phase whose every step is behind (a failed exercise comes back later in the plan). */
export function learnedSoFar(wp: WordPractice): string[] {
  if (wp.phase !== 'learn' || !wp.learn) return [];
  const { plan, index } = wp.learn;
  const last = new Map<string, number>();
  plan.forEach((it, i) => last.set(it.senseId, i));
  return wp.learnIds.filter((id) => last.has(id) && last.get(id)! < index);
}

/**
 * 1.21 (förslag 7): the words that are learned so far get their review cards now, also when the round is left
 * before its end. Words that already have a card are left alone, so this can be called any number of times.
 */
export async function commitLearnedWords(at: Date = clockNow()): Promise<number> {
  const wp = await getWordPractice();
  if (!wp || wp.phase !== 'learn' || !wp.learn) return 0;
  const done = learnedSoFar(wp);
  if (!done.length) return 0;
  const today = await todayStudyDate(at);
  const words = wordsFromLearn(done.map((senseId) => ({ senseId, active: true })), wp.learn, getContent());
  return addWordsToReview(words, 'personal', at, today, (await getSettings()).timeZone);
}

/** The new words are learned: they get review cards, and the whole choice is repeated once. */
export async function finishPracticeLearning(at: Date = clockNow()): Promise<WordPractice | null> {
  const wp = await getWordPractice();
  if (!wp || wp.phase !== 'learn' || !wp.learn) return wp;
  const repo = getContent();
  const today = await todayStudyDate(at);
  const words = wordsFromLearn(wp.learnIds.map((senseId) => ({ senseId, active: true })), wp.learn, repo);
  await addWordsToReview(words, 'personal', at, today, (await getSettings()).timeZone);
  const split = await splitChoice(wp.senseIds);
  const fresh = new Set(wp.learnIds);
  // The words just learned first, then the older ones (due soonest first).
  const known = await reviewOrder(split.known.filter((id) => !fresh.has(id)));
  const learned = wp.learnIds.filter((id) => split.known.includes(id));
  const next: WordPractice = { ...wp, phase: 'review', learn: null, reviewIds: [...learned, ...known].slice(0, Math.max(REVIEW_BATCH, learned.length)), index: 0, retries: [], rIndex: 0 };
  await saveWordPractice(next);
  return next;
}

// ---- Mina listor ----

const newId = (at: number) => `list.${at.toString(36)}${Math.floor(Math.random() * 1e6).toString(36)}`;
export const cleanName = (name: string) => name.replace(/\s+/g, ' ').trim().slice(0, LIST_NAME_MAX);

/** 1.21: the standing list, made the first time it is needed. */
export async function ensureWantedList(at: Date = clockNow()): Promise<WordListRecord> {
  const db = getDb();
  const old = await db.wordLists.get(WANTED_LIST_ID);
  if (old) return old;
  const t = at.getTime();
  const rec: WordListRecord = { id: WANTED_LIST_ID, name: WANTED_LIST_NAME, senseIds: [], createdAt: t, updatedAt: t };
  await db.wordLists.put(rec);
  return rec;
}

/** Puts the senses last in the standing list (those already there keep their place). Returns how many were new. */
export async function addToWanted(senseIds: string[], at: Date = clockNow()): Promise<number> {
  const list = await ensureWantedList(at);
  const have = new Set(list.senseIds);
  const add = [...new Set(senseIds)].filter((id) => !have.has(id) && !!getContent().getLex(id));
  if (add.length) await getDb().wordLists.put({ ...list, senseIds: [...list.senseIds, ...add], updatedAt: at.getTime() });
  return add.length;
}

/** 1.21 (förslag 13): the word is moved first in the list, so that it is learned in the next round. */
export async function moveFirstInList(listId: string, senseId: string, at: Date = clockNow()): Promise<void> {
  const list = await getDb().wordLists.get(listId);
  if (!list || !list.senseIds.includes(senseId)) return;
  await getDb().wordLists.put({ ...list, senseIds: [senseId, ...list.senseIds.filter((x) => x !== senseId)], updatedAt: at.getTime() });
}

/** The standing list first, then the newest. */
export function sortLists(lists: WordListRecord[]): WordListRecord[] {
  return [...lists].sort((a, b) => Number(b.id === WANTED_LIST_ID) - Number(a.id === WANTED_LIST_ID) || b.updatedAt - a.updatedAt);
}

/** Suggested name for a new list: "Lista 1", "Lista 2" … (the first number not in use). */
export async function suggestListName(): Promise<string> {
  const names = new Set((await getDb().wordLists.toArray()).map((l) => l.name));
  for (let n = 1; ; n++) if (!names.has(`Lista ${n}`)) return `Lista ${n}`;
}

export async function createWordList(name: string, senseIds: string[], at: Date = clockNow()): Promise<WordListRecord> {
  const t = at.getTime();
  const rec: WordListRecord = { id: newId(t), name: cleanName(name) || (await suggestListName()), senseIds: [...new Set(senseIds)], createdAt: t, updatedAt: t };
  await getDb().wordLists.put(rec);
  return rec;
}

export async function updateWordList(id: string, patch: Partial<Pick<WordListRecord, 'name' | 'senseIds'>>, at: Date = clockNow()): Promise<void> {
  const db = getDb();
  const list = await db.wordLists.get(id);
  if (!list) return;
  const name = id === WANTED_LIST_ID ? list.name : patch.name !== undefined ? cleanName(patch.name) || list.name : list.name;
  const senseIds = patch.senseIds ? [...new Set(patch.senseIds)] : list.senseIds;
  await db.wordLists.put({ ...list, name, senseIds, updatedAt: at.getTime() });
}

export async function deleteWordList(id: string): Promise<void> {
  if (id === WANTED_LIST_ID) return;
  await getDb().wordLists.delete(id);
}
