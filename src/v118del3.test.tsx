import { cleanup, render, screen } from '@testing-library/react';
import { setupTestEnv } from './test/helpers';
import { sentencesOf } from './ui/screens/ReadStep';
import { getWordNote, setWordNote } from './learning/wordNotes';
import { getSettings, updateSettings } from './storage/settings';
import { exportBackup } from './storage/backup';
import { SelfRecord } from './ui/components/SelfRecord';
import { Ja } from './ui/components/Ja';

describe('1.18 del 3', () => {
  beforeEach(async () => { await setupTestEnv(); });
  afterEach(cleanup);

  it('P9: delar texten i meningar, med varje bit i rätt mening', () => {
    const w = (text: string) => ({ text, isWord: true });
    const p = (text: string) => ({ text, isWord: false });
    const r = sentencesOf([[w('Jag'), p(' '), w('läser'), p('. '), w('Du'), p(' '), w('skriver'), p('!')], [w('Sedan'), p(' '), w('fika')]]);
    expect(r.texts).toEqual(['Jag läser.', 'Du skriver!', 'Sedan fika']);
    expect(r.of[0]).toEqual([0, 0, 0, 0, 1, 1, 1, 1]);
    expect(r.of[1]).toEqual([2, 2, 2]);
  });

  it('P8: en anteckning sparas, följer med säkerhetskopian och tas bort när den töms', async () => {
    await setWordNote('s.kök.1', '  Köket hemma hos mormor  ', 5);
    expect(await getWordNote('s.kök.1')).toEqual({ text: 'Köket hemma hos mormor', at: 5 });
    const backup = await exportBackup();
    expect(JSON.stringify(backup)).toContain('Köket hemma hos mormor');
    await setWordNote('s.kök.1', '   ');
    expect(await getWordNote('s.kök.1')).toBeUndefined();
  });

  it('Q9: textstorlekarna har standard 1 och hålls inom 90–130 %', async () => {
    const s = await getSettings();
    expect([s.textSv, s.textJa, s.textRuby]).toEqual([1, 1, 1]);
    const n = await updateSettings({ textSv: 2, textJa: 0.5, textRuby: 1.15 });
    expect([n.textSv, n.textJa, n.textRuby]).toEqual([1.3, 0.9, 1.15]);
  });

  it('Q9: japansk text har en inre del som skalas', () => {
    const { container } = render(<Ja text="{飲|の}む" />);
    expect(container.querySelector('.ja > .ja-in ruby rt')?.textContent).toBe('の');
  });

  it('P5: inspelningen visas inte utan mikrofonstöd', () => {
    const { container } = render(<SelfRecord text="kök" />);
    expect(container.textContent).toBe('');
    expect(screen.queryByText(/Spela in/)).toBeNull();
  });
});
