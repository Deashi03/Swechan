/**
 * 1.20.3 (produktägaren 19 december: varje knapp ska svara och göra sitt direkt efter trycket, också vid snabba
 * tryck i följd, och svepen likaså). Mätningen görs i en emulerad telefon med `npm run e2e:taps`
 * (scripts/tap-audit.mjs); här hålls reglerna som mätningen ledde till.
 */
import fs from 'node:fs';
import { act, fireEvent, render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { getContent } from './content/repository';
import type { TrackPath } from './content/tracks';
import { genReverseChoice } from './learning/exercises/generate';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { ExerciseView, LISTEN_PAUSE_MS } from './ui/exercises/ExerciseView';
import { WordIntro } from './ui/exercises/WordIntro';
import { StigButtons } from './ui/screens/Courses';

const css = (name: string) => fs.readFileSync(`src/ui/styles/${name}.css`, 'utf8');
/** The declarations of every rule whose selector is exactly `selector` (comments removed). */
const rule = (sheet: string, selector: string) => {
  const plain = sheet.replace(/\/\*[\s\S]*?\*\//g, '');
  const esc = selector.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  return [...plain.matchAll(new RegExp(`(?:^|[}\\n])\\s*${esc}\\s*\\{([^}]*)\\}`, 'g'))].map((m) => m[1]).join(' ');
};

describe('a tap is never read as half a double tap', () => {
  it('double-tap zoom is off for the whole page, so the second of two quick taps reaches its button', () => {
    expect(rule(css('global'), 'html')).toMatch(/touch-action:\s*manipulation/);
  });
  it('what is dragged keeps its own touch-action', () => {
    expect(rule(css('session'), '.match-chip')).toMatch(/touch-action:\s*none/);
    expect(rule(css('global'), '.sheet-drag')).toMatch(/touch-action:\s*none/);
  });
});

describe('the answer shows at once, not when the sound is heard', () => {
  it('the answer box with Fortsätt does not wait for --lag and does not start below the screen', () => {
    const box = rule(css('session'), '.answer-box');
    expect(box).toMatch(/animation:\s*answer-in/);
    expect(box).not.toMatch(/--lag/);
    const from = /@keyframes answer-in \{ from \{([^}]*)\}/.exec(css('session'))?.[1] ?? '';
    // Fortsätt (52 px tall) is under the finger from the first frame: the box moves less than half of that.
    const px = Number(/translateY\((\d+)px\)/.exec(from)?.[1]);
    expect(px).toBeGreaterThan(0);
    expect(px).toBeLessThan(26);
  });
  it('the right and wrong colours do not wait for --lag', () => {
    expect(rule(css('global'), '.option.correct, .option.wrong')).not.toMatch(/--lag|transition-delay/);
  });
  it('a closing module menu lets the next tap through', () => {
    expect(rule(css('global'), '.menu-backdrop.closing')).toMatch(/pointer-events:\s*none/);
    expect(rule(css('global'), '.module-menu.closing')).toMatch(/pointer-events:\s*none/);
  });
});

describe('quick taps in a row', () => {
  const repo = getContent();
  it('every tap on Nästa is one step, and the last one leaves the card exactly once', () => {
    const onNext = vi.fn();
    render(<DictionarySheetProvider><WordIntro senseId="s.rynka-pannan.1" compact={false} onNext={onNext} /></DictionarySheetProvider>);
    const dots = () => document.querySelectorAll('.intro-dots i').length;
    const on = () => document.querySelectorAll('.intro-dots i.on').length;
    const parts = dots();
    expect(parts).toBeGreaterThan(1);
    // Taps with no pause between them, as a fast thumb does: each is counted, none is dropped.
    for (let i = 1; i < parts; i++) {
      fireEvent.click(screen.getByRole('button', { name: 'Nästa' }));
      expect(on()).toBe(i + 1);
    }
    const last = screen.getByRole('button', { name: 'Öva på ordet' });
    fireEvent.click(last);
    expect(onNext).toHaveBeenCalledTimes(1);
  });
  it('an answer and Fortsätt in the same breath: the box is there in the same render, and two taps on Fortsätt count once', () => {
    const pool = repo.modules[0]!.words.map((w) => w.senseId);
    const ex = genReverseChoice(repo.getSense(pool[0]!)!, { repo, poolSenseIds: pool, seed: 3 })!;
    const onDone = vi.fn();
    render(<DictionarySheetProvider><ExerciseView exercise={ex} onDone={onDone} /></DictionarySheetProvider>);
    const options = screen.getAllByRole('button').filter((b) => b.classList.contains('option'));
    fireEvent.click(options[ex.correctIndex]!);
    expect(options[ex.correctIndex]!.classList.contains('correct')).toBe(true);
    const go = screen.getByRole('button', { name: 'Fortsätt' });
    fireEvent.click(go);
    fireEvent.click(go);
    expect(onDone).toHaveBeenCalledTimes(1);
    expect(onDone.mock.calls[0]![0].outcome).toBe('first');
  });
});

describe('the stig buttons in Kurser', () => {
  const stigar = [
    { id: 'vardag', titleSv: 'Vardagssvenska', tone: 'vardag', ids: ['a', 'b'] },
    { id: 'universitet', titleSv: 'Universitet', tone: 'universitet', ids: ['c'] },
  ] as unknown as Parameters<typeof StigButtons>[0]['stigar'];
  it('the tapped button is marked at once, before the stig it opens has been drawn', () => {
    const choose = vi.fn();
    render(<StigButtons stigar={stigar} shownId="vardag" path={{} as TrackPath} done={new Set(['a'])} choose={choose} />);
    const uni = screen.getByRole('button', { name: /Universitet/ });
    expect(uni.getAttribute('aria-pressed')).toBe('false');
    act(() => { fireEvent.click(uni); });
    // The parent has not changed the stig yet (shownId is still vardag): the button answers by itself.
    expect(uni.getAttribute('aria-pressed')).toBe('true');
    expect(screen.getByRole('button', { name: /Vardagssvenska/ }).getAttribute('aria-pressed')).toBe('false');
    expect(choose).toHaveBeenCalledWith('universitet');
  });
  it('follows the stig that is shown when it changes from outside', () => {
    const { rerender } = render(<StigButtons stigar={stigar} shownId="vardag" path={{} as TrackPath} done={new Set()} choose={() => undefined} />);
    fireEvent.click(screen.getByRole('button', { name: /Universitet/ }));
    rerender(<StigButtons stigar={stigar} shownId="universitet" path={{} as TrackPath} done={new Set()} choose={() => undefined} />);
    rerender(<StigButtons stigar={stigar} shownId="vardag" path={{} as TrackPath} done={new Set()} choose={() => undefined} />);
    expect(screen.getByRole('button', { name: /Vardagssvenska/ }).getAttribute('aria-pressed')).toBe('true');
  });
});

describe('sounds come at once', () => {
  it('the options of a listening question come a moment after the reading, not a full second', () => {
    expect(LISTEN_PAUSE_MS).toBeLessThanOrEqual(400);
    expect(LISTEN_PAUSE_MS).toBeGreaterThanOrEqual(200);
  });
});
