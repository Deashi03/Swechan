/**
 * 1.17 del 1 (planen "Plan för Swechan 1.17"): kurschipsen, ⋯-knappen i foten, ljudet i läsfrågorna,
 * avslutningen på alla skärmar, välkomsttexten, Jonathan vid femtal och de säkra fellänkarna (punkt 7, steg 1).
 */
import { act, fireEvent, render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { loadTrackPath } from './content/trackPathRuntime';
import { getDictionaryIndex } from './dictionary/dictionaryService';
import { segmentText } from './dictionary/segmentText';
import { fx } from './feedback/fx';
import { setupTestEnv } from './test/helpers';
import { href, parseHash } from './ui/app/router';
import { Questions } from './ui/screens/ReadStep';
import { SessionFrame } from './ui/session/SessionFrame';
import { EdgeDrawer } from './ui/session/EdgeDrawer';
import { FrameFoot } from './ui/session/SessionFrame';
import guard from './content/data/core/linkGuard.json';

const ids = (text: string, word: string) => segmentText(text, getDictionaryIndex()).find((s) => s.text === word)?.entryIds;

describe('1.17: rätt ord i texterna (punkt 7, steg 1)', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('a risky word without a note is never one guessed word (del 4: the notes give the sense)', () => {
    // Without a note: plain text, or the list of every headword it can be. Never just one of them.
    for (const [text, word] of [['Vad gjorde de fria männen?', 'Vad'], ['Vad gjorde de fria männen?', 'fria'], ['Det var svårt att resa.', 'var'], ['Hon åker till jobbet.', 'åker']] as const) {
      expect(ids(text, word)!.length).not.toBe(1);
    }
  });

  it('real words keep their links, and a form of several headwords keeps them all', () => {
    expect(ids('Antiken är en tid i historien.', 'Antiken')).toEqual(['e.antiken']);
    expect(ids('Han kör bil.', 'kör')!.length).toBeGreaterThan(1);
  });

  it('the guard lists are disjoint and lower-case', () => {
    const all = [...guard.auto, ...guard.manual];
    expect(new Set(all).size).toBe(all.length);
    for (const w of [...all, ...guard.allow]) expect(w).toBe(w.toLowerCase());
    for (const w of guard.allow) expect(guard.auto).not.toContain(w);
  });

  it('the reading opens a list when a form is several headwords', async () => {
    const { DictionarySheetProvider } = await import('./ui/dictionary/DictionarySheet');
    const { SvText } = await import('./ui/components/SvText');
    getDictionaryIndex();
    render(<DictionarySheetProvider><SvText text="Han kör bil." /></DictionarySheetProvider>);
    fireEvent.click(await screen.findByRole('button', { name: 'kör – slå upp' }));
    expect(await screen.findByText(/kan vara flera ord/)).toBeTruthy();
  });
});

describe('1.17: kurserna går att öppna (punkt 4)', () => {
  it('a course has its own address', async () => {
    await setupTestEnv();
    const path = await loadTrackPath();
    const c = path.pathCourses('samhalle')[1] ?? path.coursesOf('vardag')[1]!;
    const h = href({ name: 'course', id: c.id });
    expect(parseHash(h)).toEqual({ name: 'course', id: c.id });
    expect(path.modulesOfCourse(c).length).toBeGreaterThan(0);
  });
});

describe('1.17: ljud i läsfrågorna (punkt 8)', () => {
  beforeEach(async () => { await setupTestEnv(); });
  it('a right and a wrong answer make their sounds', async () => {
    const right = vi.spyOn(fx, 'correct').mockImplementation(() => {});
    const wrong = vi.spyOn(fx, 'wrong').mockImplementation(() => {});
    const qs = [
      { kind: 'truefalse', id: 'q1', focus: 'detail', statementSv: 'Det är sant.', correct: true, explanationSv: 'Ja.' },
      { kind: 'truefalse', id: 'q2', focus: 'detail', statementSv: 'Det är falskt.', correct: false, explanationSv: 'Nej.' },
    ] as never;
    render(<Questions questions={qs} onAnswer={async () => {}} onFinish={async () => {}} finishLabel="Klar" />);
    fireEvent.click(screen.getByRole('button', { name: 'Sant' }));
    expect(right).toHaveBeenCalled();
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Fortsätt' })); });
    fireEvent.click(screen.getByRole('button', { name: 'Sant' }));
    expect(wrong).toHaveBeenCalled();
  });
});

describe('1.17: ⋯-knappen ligger i foten (punkt 5)', () => {
  it('the button is in the same row as the main button, not fixed to the screen', async () => {
    await setupTestEnv();
    render(
      <SessionFrame onExit={() => {}} progress={0.2}>
        <p>Fråga</p>
        <FrameFoot><button className="btn block">Nästa</button></FrameFoot>
        <EdgeDrawer label="Fler val för ordet" items={[{ key: 'a', title: 'Jag kan redan', onSelect: () => {} }]} />
      </SessionFrame>,
    );
    const more = await screen.findByRole('button', { name: 'Fler val för ordet' });
    const row = more.closest('.frame-foot-row');
    expect(row).toBeTruthy();
    expect(row!.querySelector('.frame-foot')!.textContent).toContain('Nästa');
  });
});

describe('1.17: välkomsttexten', () => {
  it('says ten words (five in Grundsvenska), not 15–20', async () => {
    await setupTestEnv();
    const { WelcomeScreen } = await import('./ui/screens/Placement');
    // 1.19: in the Christmas season the first screen is the present (config/gift.ts), so outside it.
    vi.useFakeTimers({ toFake: ['Date'], now: new Date('2026-11-10T10:00:00') });
    const { container } = render(<WelcomeScreen />);
    vi.useRealTimers();
    expect(container.textContent).toContain('tio nya ord (fem i Grundsvenska)');
    expect(container.textContent).not.toContain('15–20');
  });
});

