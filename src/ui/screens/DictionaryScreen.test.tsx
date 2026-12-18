import { cleanup, fireEvent, render, screen } from '@testing-library/react';
import { DictionarySheetProvider } from '../dictionary/DictionarySheet';
import { setupTestEnv } from '../../test/helpers';
import { DictionaryScreen, LIST_PAGE } from './DictionaryScreen';

describe('Ordboken (1.2)', () => {
  beforeEach(async () => { await setupTestEnv(); });
  afterEach(cleanup);
  it('visar en bokstav i taget, högst en sida, och fler på begäran', () => {
    const { container } = render(<DictionarySheetProvider><DictionaryScreen /></DictionarySheetProvider>);
    // 1.18 (U10): the dictionary opens on the search; the A–Ö list is behind a button.
    expect(container.querySelector('.letter-row')).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: /Bläddra A–Ö/ }));
    expect(container.querySelectorAll('.list-item').length).toBeLessThanOrEqual(LIST_PAGE);
    fireEvent.click(screen.getByRole('tab', { name: 'K' }));
    const rows = [...container.querySelectorAll('.list-item strong')].map((e) => e.textContent!.toLowerCase());
    expect(rows.length).toBe(LIST_PAGE);
    expect(rows.every((w) => w.startsWith('k'))).toBe(true);
    fireEvent.click(screen.getByRole('button', { name: /Visa fler/ }));
    expect(container.querySelectorAll('.list-item').length).toBe(2 * LIST_PAGE);
  });
  it('sökningen visar träffar direkt', () => {
    render(<DictionarySheetProvider><DictionaryScreen /></DictionarySheetProvider>);
    fireEvent.change(screen.getByLabelText('Sök i ordboken'), { target: { value: 'kök' } });
    expect(screen.getByRole('list', { name: 'Sökresultat' })).toHaveTextContent('kök');
  });
});
