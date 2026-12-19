/**
 * Swechan 1.7 – the path with two sides (docs/TRACKS_PLAN.md, etapp 4): the part of the path shown on the
 * home screen, the module sheet, and words in a text that the learner has not learned yet.
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { beforeEach, describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import { foreWords, isNotYetLearned, loadCoreLemmas, newWordContext } from './content/newWords';
import { getContent } from './content/repository';
import { TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import { getModuleQueue } from './modules/moduleQueue';
import type { PathStep } from './ui/home/pathStep';
import { getDb } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { PathView } from './ui/home/PathView';

const repo = getContent();
const path = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const V = path.modulesOf('vardag');
const U = path.modulesOf('universitet');

describe('etapp 4: words not learned yet', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('core vocabulary, the module\'s own words and learned words do not count', async () => {
    const core = await loadCoreLemmas();
    const m = repo.getModule(U[0]!)!;
    const own = repo.getLex(m.words[0]!.senseId)!.entry.id;
    const other = repo.getModule(V[5]!)!.words.map((w) => repo.getLex(w.senseId)!.entry).find((e) => !core.has(e.lemma.toLowerCase()))!;
    const ctx = await newWordContext(m.id);
    expect(isNotYetLearned(own, ctx)).toBe(false);
    expect(isNotYetLearned(other.id, ctx)).toBe(true);
    const coreEntry = repo.entries.find((e) => core.has(e.lemma.toLowerCase()) && e.senses.some((s) => repo.modulesForSense(s.id).length));
    if (coreEntry) expect(isNotYetLearned(coreEntry.id, ctx)).toBe(false);
    expect(isNotYetLearned(other.id, { ...ctx, learned: new Set([other.id]) })).toBe(false);
  });

  it('the fore-words of a module far ahead: taught elsewhere, not its own words, and gone once learned', async () => {
    const id = U[30]!;
    const words = await foreWords(id);
    expect(words.length).toBeGreaterThan(0);
    const own = new Set(repo.getModule(id)!.words.map((w) => repo.getLex(w.senseId)!.entry.id));
    for (const w of words) {
      expect(own.has(w.entryId)).toBe(false);
      expect(repo.getLexEntry(w.entryId)!.senses.some((s) => repo.modulesForSense(s.id).length > 0)).toBe(true);
      expect(w.ja).not.toBe('');
    }
    // a card for the first word's sense makes it learned
    const first = repo.getLexEntry(words[0]!.entryId)!;
    await getDb().cards.put({ id: `${first.senses[0]!.id}:test`, senseId: first.senses[0]!.id } as never);
    expect((await foreWords(id)).map((w) => w.entryId)).not.toContain(first.id);
  });
});

describe('etapp 4: the path view', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('lists every step as a button with its state, and a coming module opens its menu', async () => {
    const steps: PathStep[] = [
      { moduleId: V[0]!, state: 'done', systemId: 'vardag' },
      { moduleId: V[1]!, state: 'current', systemId: 'vardag' },
      { moduleId: V[2]!, state: 'upcoming', systemId: 'vardag', inDays: 2 },
    ];
    render(<PathView path={path} steps={steps} newWordsOf={() => 10} />);
    const list = screen.getByRole('region', { name: 'Stigen' });
    expect(list).toBeTruthy();
    const title = (id: string) => repo.getModule(id)!.titleSv;
    expect(screen.getByRole('button', { name: new RegExp(`^${title(V[0]!)}, Vardagssvenska, klar$`) })).toBeTruthy();
    const cur = screen.getByRole('button', { name: new RegExp(`^${title(V[1]!)}, Vardagssvenska, rekommenderad i dag$`) });
    expect(cur.getAttribute('aria-current')).toBe('step');
    const next = screen.getByRole('button', { name: new RegExp(`^${title(V[2]!)}, Vardagssvenska, om 2 dagar$`) });
    fireEvent.click(next);
    const dialog = await screen.findByRole('dialog', { name: title(V[2]!) });
    // 1.16 (etapp 4): the module menu (förslag 1A) replaces the sheet.
    expect(dialog.textContent).toContain('10 nya ord');
    expect(dialog.textContent).toContain('Om 2 dagar');
    await waitFor(() => expect(dialog.textContent).toContain('Förhandsord'));
    expect(screen.getByRole('button', { name: 'Gör den här nu' })).toBeTruthy();
    expect(screen.getByRole('button', { name: 'Mer om modulen' })).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Lägg i Min kö' }));
    await waitFor(async () => expect(await getModuleQueue()).toEqual([V[2]]));
  });
});
