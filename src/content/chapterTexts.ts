/**
 * Kapitelprov per underämne: the longer text of a chapter test and its reading questions (from 24 December, the
 * plan "Kapitelprov per underämne"). One file per chapter, `data/chapterTexts/<chapter id>.json`, e.g.
 * `R06-A03.1.json`. Each file is its own lazy chunk. A chapter without a file has only the word questions.
 */
import { z } from 'zod';
import { ReadingQuestion } from './schema';

export const ChapterText = z.object({
  chapterId: z.string().regex(/^R\d\d-A\d\d\.\d+$/),
  titleSv: z.string(),
  /** 400–600 words (B3). */
  paragraphs: z.array(z.string()).min(1),
  /** 8 reading questions (B3). */
  questions: z.array(ReadingQuestion).min(1),
});
export type ChapterText = z.infer<typeof ChapterText>;

const files = import.meta.glob<{ default: unknown }>('./data/chapterTexts/*.json');

export function hasChapterText(chapterId: string): boolean {
  return `./data/chapterTexts/${chapterId}.json` in files;
}

export async function loadChapterText(chapterId: string): Promise<ChapterText | null> {
  const load = files[`./data/chapterTexts/${chapterId}.json`];
  if (!load) return null;
  return ChapterText.parse((await load()).default);
}
