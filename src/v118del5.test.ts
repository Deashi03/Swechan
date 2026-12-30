/** 1.18 del 5: vacation mode, the backup preview, the study data, the error-report reminder and letter by letter. */
import { beforeEach, describe, expect, it } from 'vitest';
import { settleStreak } from './streak/streak';
import { activeVacation, endVacation, getVacation, isAway, spreadDue, startVacation, SPREAD_DAYS } from './daily/vacation';
import { exportBackup, previewBackup } from './storage/backup';
import { buildStudyData } from './dev/studyData';
import { reportReminderDue } from './learning/errorReports';
import { letterMarks, typedLetters, noteStep, MAX_RUN_S } from './feedback/letters';
import { setupTestEnv } from './test/helpers';
import type { ReviewCardRecord, ReviewEventRecord, StreakState } from './storage/types';

const streak = (over: Partial<StreakState> = {}): StreakState => ({ current: 5, longest: 5, freezes: 1, lastSettledDate: '2026-12-20', completedTowardFreeze: 0, totalCompletedDays: 5, history: {}, ...over });

describe('1.18 del 5: semesterläget', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('keeps the streak over the days away without using freezes', () => {
    const v = { from: '2026-12-21', until: '2026-12-27', setAt: 0 };
    const { state, events } = settleStreak(streak(), '2026-12-28', (d) => isAway(v, d));
    expect(state.current).toBe(5);
    expect(state.freezes).toBe(1);
    expect(events).toEqual([]);
    for (let d = 21; d <= 27; d++) expect(state.history[`2026-12-${d}`]).toBe('frozen');
  });

  it('a missed day after the vacation is settled as usual', () => {
    const v = { from: '2026-12-21', until: '2026-12-23', setAt: 0 };
    const { state } = settleStreak(streak(), '2026-12-26', (d) => isAway(v, d));
    // 24th uses the freeze, 25th resets.
    expect(state.history['2026-12-24']).toBe('frozen');
    expect(state.freezes).toBe(0);
    expect(state.current).toBe(0);
  });

  it('spreads the due words evenly over a week, most overdue first today', () => {
    const now = Date.UTC(2026, 11, 28, 9);
    const cards = Array.from({ length: 70 }, (_, i) => ({ id: `s.x.${i}`, senseId: `s.x.${i}`, due: now - (i + 1) * 3_600_000 }) as ReviewCardRecord);
    const later = { id: 's.y.1', senseId: 's.y.1', due: now + 5 } as ReviewCardRecord;
    const moved = spreadDue([...cards, later], now);
    expect(moved).toHaveLength(60);
    expect(moved.some((c) => c.id === 's.y.1')).toBe(false);
    const perDay = new Map<number, number>();
    for (const c of moved) { const d = Math.round((c.due - now) / 86_400_000); perDay.set(d, (perDay.get(d) ?? 0) + 1); }
    expect([...perDay.keys()].sort()).toEqual([1, 2, 3, 4, 5, 6].slice(0, SPREAD_DAYS - 1));
    for (const n of perDay.values()) expect(n).toBe(10);
    // The most overdue (the last ones created here) stay due today.
    expect(moved.some((c) => c.id === 's.x.69')).toBe(false);
  });

  it('is stored, shown while it lasts and can end early', async () => {
    await startVacation('2026-12-21', '2027-01-04');
    expect(activeVacation(await getVacation(), '2026-12-30')?.until).toBe('2027-01-04');
    expect(activeVacation(await getVacation(), '2027-01-05')).toBeUndefined();
    await endVacation('2026-12-25');
    expect((await getVacation())?.until).toBe('2026-12-24');
    expect(JSON.stringify(await exportBackup())).toContain('"vacation"');
  });
});

describe('1.18 del 5: säkerhetskopia, studiedata, rapporter, bokstäver', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('Ö10: previews a backup without writing anything', async () => {
    const text = JSON.stringify(await exportBackup());
    const p = previewBackup(text);
    expect(p.ok).toBe(true);
    if (p.ok) expect(p.preview).toMatchObject({ cards: 0, modulesDone: 0, savedWords: 0 });
    expect(previewBackup('{}').ok).toBe(false);
    expect(previewBackup('not json').ok).toBe(false);
  });

  it('Ö6: study data counts answers per type and word, and holds no notes or dates', () => {
    const ev = (o: Partial<ReviewEventRecord>) => ({ senseId: 's.kök.1', dimension: 'meaning', exerciseType: 'meaning_choice', phase: 'review', correct: true, attempts: 1, at: 1, date: '2026-12-18', ...o }) as ReviewEventRecord;
    const d = buildStudyData([ev({}), ev({ correct: false, attempts: 2 }), ev({ exerciseType: 'spelling', ms: 900 }), ev({ retry: true })], () => 'kök', { appVersion: 'test' });
    expect(d.answers).toBe(3);
    expect(d.perExerciseType['review:meaning_choice']).toMatchObject({ answers: 2, right: 1, wrong: 1 });
    expect(d.perWord[0]).toMatchObject({ senseId: 's.kök.1', lemma: 'kök', answers: 3 });
    expect(JSON.stringify(d)).not.toContain('2026-12-18');
  });

  it('Ö5: reminds after every ten reports', () => {
    expect(reportReminderDue(9, undefined)).toBe(false);
    expect(reportReminderDue(10, undefined)).toBe(true);
    expect(reportReminderDue(15, { at: 1, count: 10 })).toBe(false);
    expect(reportReminderDue(20, { at: 1, count: 10 })).toBe(true);
  });

  it('L6: marks each typed letter, and long answers get a faster run', () => {
    expect(letterMarks('kok', ['kök'])).toEqual([true, false, true]);
    expect(letterMarks('kkök', ['kök'])).toEqual([false, true, true, true]);
    expect(letterMarks('tvättmaskin', ['tvättmaskin', 'disk'])).toEqual(Array(11).fill(true));
    expect(noteStep(5)).toBe(0.03);
    expect(noteStep(40) * 40).toBeLessThanOrEqual(MAX_RUN_S + 1e-9);
  });
});

describe('1.21.1: the written answer in the answer box', () => {
  it('marks the wrong letters, never att/en/ett in front, and nothing in another word', () => {
    expect(typedLetters('diktatur', ['diktator'])).toEqual([{ text: 'diktat', wrong: false }, { text: 'u', wrong: true }, { text: 'r', wrong: false }]);
    expect(typedLetters('ett fonster', ['fönster'])).toEqual([{ text: 'ett f', wrong: false }, { text: 'o', wrong: true }, { text: 'nster', wrong: false }]);
    expect(typedLetters('katt', ['diktator'])).toEqual([{ text: 'katt', wrong: false }]);
  });
});
