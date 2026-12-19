/**
 * 1.4.1 (produktägarens önskemål 11 december): word class in the question, "att"/"en"/"ett" in front of
 * a typed answer is never wrong (spelling mistakes still are), Urara in the home header, and the
 * developer buttons "Rätt svar"/"Fel svar".
 */
import { act, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { updateDevState } from './dev/devTools';
import { setDevToolsOn } from './dev/devSwitch';
import { checkTypedAnswer } from './learning/answerCheck';
import type { ChoiceExercise, TypedExercise } from './learning/exercises/types';
import { homeMoment } from './ui/avatar/moments';
import { ExerciseView } from './ui/exercises/ExerciseView';

const P = ['att', 'en', 'ett'];

describe('att, en, ett in front of the answer', () => {
  it('accepts any of them in front of a verb or noun', () => {
    expect(checkTypedAnswer('att springa', ['springa'], [], P).correct).toBe(true);
    expect(checkTypedAnswer('Att springa', ['springa'], [], P).correct).toBe(true);
    expect(checkTypedAnswer('en bil', ['bil', 'en bil'], [], P).correct).toBe(true);
    expect(checkTypedAnswer('ett hus', ['hus', 'ett hus'], [], P).correct).toBe(true);
    expect(checkTypedAnswer('ett bil', ['bil', 'en bil'], [], P).correct).toBe(true);
  });
  it('still counts a spelling mistake as wrong, and keeps the near-miss feedback', () => {
    expect(checkTypedAnswer('att springga', ['springa'], [], P)).toMatchObject({ correct: false, nearMiss: 'typo' });
    expect(checkTypedAnswer('att spranga', ['springa'], [], P).correct).toBe(false);
    expect(checkTypedAnswer('en bat', ['båt', 'en båt'], [], P)).toMatchObject({ correct: false, nearMiss: 'diacritics' });
    expect(checkTypedAnswer('att sprang', ['springa'], ['sprang'], P)).toMatchObject({ correct: false, nearMiss: 'other-form' });
  });
  it('only where the exercise allows it, and never the prefix alone', () => {
    expect(checkTypedAnswer('att springa', ['springa']).correct).toBe(false);
    expect(checkTypedAnswer('att', ['att'], [], P).correct).toBe(true);
    expect(checkTypedAnswer('ett', ['springa'], [], P).correct).toBe(false);
  });
});

describe('Urara in the home header', () => {
  it('greets, pep-talks and says good night as Urara, and stands still otherwise', () => {
    const none = { waved: null, night: null, freeze: null, freezeShown: null };
    expect(homeMoment('2026-12-11', 9, false, none).name).toBe('urara-peace');
    expect(homeMoment('2026-12-11', 9, false, { ...none, waved: '2026-12-11' }).name).toBe('urara');
    expect(homeMoment('2026-12-11', 22, true, { ...none, waved: '2026-12-11' }).name).toBe('urara-vilar');
    expect(homeMoment('2026-12-11', 9, false, { ...none, freeze: '2026-12-10' }).name).toBe('urara-ganbaru');
  });
});

const typed: TypedExercise = {
  type: 'spelling', senseId: 's.springa.1', dimension: 'spelling', pos: 'verb', prompt: '走る', promptLang: 'ja',
  instructionSv: 'Skriv ordet på svenska.', instructionJa: '書いて', accepted: ['springa'], otherForms: [], optionalPrefixes: P, hint: 'Börjar på s',
};
const choice: ChoiceExercise = {
  type: 'reverse_choice', senseId: 's.springa.1', dimension: 'meaning', pos: 'verb', prompt: '走る', promptLang: 'ja',
  instructionSv: 'Välj', instructionJa: '選んで', correctIndex: 1,
  options: [{ senseId: 's.gå.1', label: 'gå', lang: 'sv' }, { senseId: 's.springa.1', label: 'springa', lang: 'sv' }, { senseId: 's.äta.1', label: 'äta', lang: 'sv' }],
};

describe('the question', () => {
  // 1.19 (B10): the test buttons are off by default.
  beforeEach(async () => { setDevToolsOn(true); await updateDevState({ answerButtons: true }); });
  afterEach(async () => { await updateDevState({ answerButtons: false }); setDevToolsOn(false); });
  it('shows the word class', () => {
    render(<ExerciseView exercise={typed} onDone={() => {}} />);
    expect(screen.getByLabelText('Ordklass: verb')).toBeTruthy();
  });
  it('developer buttons answer right or wrong in a typed question', async () => {
    const onDone = vi.fn();
    render(<ExerciseView exercise={typed} onDone={onDone} />);
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Test: rätt' })); });
    expect((screen.getByLabelText('Ditt svar') as HTMLInputElement).value).toBe('springa');
    expect(screen.queryByRole('button', { name: 'Test: rätt' })).toBeNull();
  });
  it('developer buttons answer wrong, then right, in a choice question', async () => {
    render(<ExerciseView exercise={choice} onDone={() => {}} />);
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Test: fel' })); });
    expect(screen.getByText(/Inte riktigt/)).toBeTruthy();
    await act(async () => { fireEvent.click(screen.getByRole('button', { name: 'Test: rätt' })); });
    expect(screen.queryByRole('button', { name: 'Test: fel' })).toBeNull();
  });
});
