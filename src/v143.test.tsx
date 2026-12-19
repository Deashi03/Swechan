/**
 * 1.4.3 (produktägarens önskemål 11 december): the word card never scrolls (small head, parts split into blocks,
 * a block that does not fit moves to the next page), developer buttons in "dra ord till betydelse" and
 * "en eller ett", Urara at 5, 15, 25 in a row, and switching off Jonathan's or Urara's animations.
 */
import { act, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { updateDevState } from './dev/devTools';
import { setDevToolsOn } from './dev/devSwitch';
import type { GenderExercise, MatchExercise } from './learning/exercises/types';
import { DEFAULT_SETTINGS } from './storage/settings';
import { avatarAllowed, celebrationFor, fifthMoment } from './ui/avatar/moments';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { ExerciseView } from './ui/exercises/ExerciseView';
import { WordIntro } from './ui/exercises/WordIntro';
import { SessionFrame } from './ui/session/SessionFrame';

describe('switching a figure off', () => {
  const both = { avatarJonathan: true, avatarUrara: true };
  it('is on by default for both', () => {
    expect(DEFAULT_SETTINGS.avatarJonathan).toBe(true);
    expect(DEFAULT_SETTINGS.avatarUrara).toBe(true);
  });
  it('hides only the switched-off figure, and "together" needs both', () => {
    const noUrara = { ...both, avatarUrara: false };
    expect(avatarAllowed('urara-jubel', noUrara)).toBe(false);
    expect(avatarAllowed('jonathan-skylt', noUrara)).toBe(true);
    expect(avatarAllowed('tillsammans-klapp', noUrara)).toBe(false);
    expect(avatarAllowed('tillsammans-klapp', both)).toBe(true);
    expect(avatarAllowed('jonathan-applad', { ...both, avatarJonathan: false })).toBe(false);
  });
  it('the end of a pass: together, the one left alone, or nothing', () => {
    expect(celebrationFor(both, () => 'tillsammans-hjarta')).toBe('tillsammans-hjarta');
    expect(celebrationFor({ ...both, avatarUrara: false }, () => 'tillsammans-hjarta')).toBe('jonathan-applad');
    expect(celebrationFor({ ...both, avatarJonathan: false }, () => 'tillsammans-hjarta')).toBe('urara-jubel');
    expect(celebrationFor({ avatarJonathan: false, avatarUrara: false }, () => 'tillsammans-hjarta')).toBeNull();
  });
});

describe('Urara at five in a row', () => {
  it('cheers at 5, 15, 25 … alternating, and leaves 10, 20 … to Jonathan', () => {
    expect(fifthMoment(5)).toBe('urara-jubel');
    expect(fifthMoment(15)).toBe('jonathan-applad');
    expect(fifthMoment(25)).toBe('urara-ratt-svar');
    expect(fifthMoment(35)).toBe('jonathan-stolt');
    expect(fifthMoment(45)).toBe('urara-jubel');
    // 1.17: a figure switched off leaves the moment to the other one; both off gives the toast.
    expect(fifthMoment(15, { avatarJonathan: false, avatarUrara: true })).toBe('urara-ratt-svar');
    expect(fifthMoment(5, { avatarJonathan: true, avatarUrara: false })).toBe('jonathan-applad');
    expect(fifthMoment(5, { avatarJonathan: false, avatarUrara: false })).toBeNull();
    for (const n of [0, 3, 10, 20, 30, 6]) expect(fifthMoment(n)).toBeNull();
  });
});

describe('developer buttons in the drag and en/ett questions', () => {
  // 1.19 (B10): the test buttons are off by default.
  beforeEach(async () => { setDevToolsOn(true); await updateDevState({ answerButtons: true }); });
  afterEach(async () => { await updateDevState({ answerButtons: false }); setDevToolsOn(false); });
  it('"Test: rätt" puts every pair in place', async () => {
    const ex: MatchExercise = {
      type: 'match', senseId: 's.springa.1', dimension: 'meaning', instructionSv: 'Dra', instructionJa: '選んで',
      words: [{ senseId: 's.springa.1', label: 'springa' }, { senseId: 's.gå.1', label: 'gå' }],
      meanings: [{ senseId: 's.gå.1', label: '歩く' }, { senseId: 's.springa.1', label: '走る' }],
    };
    render(<ExerciseView exercise={ex} onDone={() => {}} />);
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Test: fel' })); });
    expect(screen.queryByText('Alla par är klara!')).toBeNull();
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Test: rätt' })); });
    expect(screen.getByText('Alla par är klara!')).toBeTruthy();
    expect(screen.queryByRole('button', { name: 'Test: rätt' })).toBeNull();
  });
  it('"Test: fel" answers the first word wrong and the rest right', async () => {
    const ex: GenderExercise = {
      type: 'gender_choice', senseId: 's.bil.1', dimension: 'gender' as GenderExercise['dimension'], instructionSv: 'Välj', instructionJa: '選んで',
      words: [
        { senseId: 's.bil.1', label: 'bil', gender: 'en', ja: '車' },
        { senseId: 's.hus.1', label: 'hus', gender: 'ett', ja: '家' },
        { senseId: 's.båt.1', label: 'båt', gender: 'en', ja: '船' },
      ],
    };
    render(<ExerciseView exercise={ex} onDone={() => {}} />);
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Test: fel' })); });
    expect(screen.getByText('2 av 3 rätt')).toBeTruthy();
  });
});

describe('the word card never scrolls', () => {
  afterEach(() => vi.restoreAllMocks());

  it('a block that does not fit moves to the next page under the same heading', () => {
    // A fake layout: the frame holds one block; every block is 300 px high.
    vi.spyOn(HTMLElement.prototype, 'clientHeight', 'get').mockImplementation(function (this: HTMLElement) { return this.classList.contains('frame-body') ? 500 : 0; });
    vi.spyOn(HTMLElement.prototype, 'scrollHeight', 'get').mockImplementation(function (this: HTMLElement) {
      return this.classList.contains('frame-body') ? 100 + this.querySelectorAll('.intro-block').length * 300 : 0;
    });
    render(
      <DictionarySheetProvider>
        <SessionFrame onExit={() => {}} progress={0.2}>
          <WordIntro senseId="s.skjorta.1" compact onNext={() => {}} />
        </SessionFrame>
      </DictionarySheetProvider>,
    );
    const label = () => document.querySelector('.intro-part-label')?.textContent;
    expect(document.querySelectorAll('.intro-block')).toHaveLength(1);
    expect(label()).toBe('Betydelse och exempel');
    fireEvent.click(screen.getByRole('button', { name: 'Nästa' }));
    expect(document.querySelectorAll('.intro-block')).toHaveLength(1);
    expect(label()).toBe('Betydelse och exempel');
    // From the second page on, the head is one row with a small picture.
    expect(document.querySelector('.intro.small-head')).toBeTruthy();
  });

  it('shows everything at once when it fits, and moves "Fel uttal?" out of the card', () => {
    render(<DictionarySheetProvider><WordIntro senseId="s.skjorta.1" compact onNext={() => {}} /></DictionarySheetProvider>);
    expect(document.querySelectorAll('.intro-block').length).toBeGreaterThan(1);
    expect(screen.queryByRole('button', { name: /Fel uttal\?/ })).toBeNull();
  });
});
