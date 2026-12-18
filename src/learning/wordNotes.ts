/** 1.18 (P8): the learner's own note on a word sense, written from the word's buttons. Stored in meta (follows the backup). */
import { getMeta, setMeta } from '../storage/db';

export type WordNote = { text: string; at: number };
export const NOTE_MAX = 500;

export async function getWordNotes(): Promise<Record<string, WordNote>> {
  return (await getMeta<Record<string, WordNote>>('wordNotes')) ?? {};
}

export async function getWordNote(senseId: string): Promise<WordNote | undefined> {
  return (await getWordNotes())[senseId];
}

/** An empty text removes the note. */
export async function setWordNote(senseId: string, text: string, now = Date.now()): Promise<void> {
  const notes = { ...(await getWordNotes()) };
  const clean = text.trim().slice(0, NOTE_MAX);
  if (clean) notes[senseId] = { text: clean, at: now };
  else delete notes[senseId];
  await setMeta('wordNotes', notes);
}
