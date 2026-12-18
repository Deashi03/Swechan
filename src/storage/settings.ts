import { sessionConfig } from '../config/appConfig';
import { getMeta, setMeta } from './db';
import type { Settings } from './types';

export const DEFAULT_SETTINGS: Settings = {
  dailyReviewCount: sessionConfig.defaultDailyReviewCount,
  furigana: true,
  reducedMotion: 'system',
  timeZone: null,
  ttsRate: 0.9,
  sound: true,
  haptics: true,
  audioLag: 0,
  jaInstruction: true,
  avatarJonathan: true,
  avatarUrara: true,
  theme: 'system',
  focusPath: null,
  focusPathSince: null,
  textSv: 1,
  textJa: 1,
  textRuby: 1,
};

export async function getSettings(): Promise<Settings> {
  return { ...DEFAULT_SETTINGS, ...((await getMeta<Partial<Settings>>('settings')) ?? {}) };
}

export async function updateSettings(patch: Partial<Settings>): Promise<Settings> {
  const next = { ...(await getSettings()), ...patch };
  next.dailyReviewCount = Math.round(
    Math.min(sessionConfig.maxDailyReviewCount, Math.max(sessionConfig.minDailyReviewCount, next.dailyReviewCount)),
  );
  for (const k of ['textSv', 'textJa', 'textRuby'] as const) next[k] = Math.round(Math.min(1.3, Math.max(0.9, Number(next[k]) || 1)) * 100) / 100;
  next.audioLag = Math.round(Math.min(300, Math.max(0, next.audioLag || 0)));
  await setMeta('settings', next);
  return next;
}
