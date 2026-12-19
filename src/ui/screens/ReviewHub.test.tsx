/** 1.3.2: Repetition never crashes when today's session is missing (the white screen after "Simulera studier"). */
import { act, cleanup, render, screen } from '@testing-library/react';
import { simulateStudyHistory } from '../../dev/devTools';
import { getDb } from '../../storage/db';
import { setupTestEnv } from '../../test/helpers';
import { ErrorBoundary } from '../app/ErrorBoundary';
import { DictionarySheetProvider } from '../dictionary/DictionarySheet';
import { ReviewHub } from './ReviewHub';

const wait = (ms: number) => act(() => new Promise((r) => setTimeout(r, ms)));

describe('Repetition (1.3.2)', () => {
  afterEach(cleanup);
  it('visas utan krasch när dagens pass saknas och efter "Simulera studier"', async () => {
    await setupTestEnv();
    const errors: string[] = [];
    const onError = (e: ErrorEvent) => { errors.push(String(e.error ?? e.message)); e.preventDefault(); };
    window.addEventListener('error', onError);
    render(<DictionarySheetProvider><ReviewHub /></DictionarySheetProvider>);
    await wait(800);
    expect(await screen.findByRole('heading', { name: 'Repetition' }, { timeout: 8000 })).toBeTruthy();
    await act(async () => { await simulateStudyHistory({ days: 6, seed: 2 }); });
    await wait(800);
    await act(async () => { await getDb().dailySessions.clear(); });
    await wait(800);
    window.removeEventListener('error', onError);
    expect(errors.filter((e) => /ReadOnlyError|Readwrite transaction/.test(e))).toEqual([]);
    expect(await screen.findByRole('heading', { name: 'Repetition' }, { timeout: 8000 })).toBeTruthy();
    expect(await getDb().dailySessions.count()).toBe(1);
  }, 30_000);

  it('ett fel i en skärm ger en felruta i stället för en vit skärm', () => {
    const Boom = () => { throw new Error('test'); };
    const orig = console.error; console.error = () => undefined;
    render(<ErrorBoundary resetKey="a"><Boom /></ErrorBoundary>);
    console.error = orig;
    expect(screen.getByRole('alert')).toHaveTextContent('Något gick fel');
    expect(screen.getByRole('button', { name: 'Ladda om' })).toBeTruthy();
  });
});
