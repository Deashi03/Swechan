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
import { pathWindow, type PathWindowInput } from './modules/pathWindow';
import { getDb } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { PathView } from './ui/home/PathView';

const repo = getContent();
const path = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const V = path.modulesOf('vardag');
const U = path.modulesOf('universitet');
const base = (over: Partial<PathWindowInput> = {}): PathWindowInput => ({
  completed: [], current: V[0], currentDays: 2, queue: [], exists: (id) => !!repo.getModule(id), daysOf: () => 2, ...over,
});

describe('etapp 4: the part of the path on the home screen', () => {
  it('at the start: the recommended module, then fifteen coming modules taking turns between the systems', () => {
    const steps = pathWindow(path, base());
    expect(steps[0]).toMatchObject({ moduleId: V[0], state: 'current', systemId: 'vardag' });
    const ahead = steps.slice(1);
    expect(ahead).toHaveLength(15);
    expect(ahead.every((s) => s.state === 'upcoming')).toBe(true);
    expect(ahead.slice(0, 4).map((s) => s.moduleId)).toEqual([U[0], V[1], U[1], V[2]]);
    // the current module needs two more days, every coming module two days
    expect(ahead.slice(0, 3).map((s) => s.inDays)).toEqual([2, 4, 6]);
  });

  it('completed modules lie below (at most four, oldest first), and the path continues in the other system', () => {
    const completed = [V[0], U[0], V[1], U[1], V[2]].map((moduleId, i) => ({ moduleId: moduleId!, completedAt: 1000 + i }));
    const steps = pathWindow(path, base({ completed: [...completed].reverse(), current: U[2], currentDays: 1 }));
    expect(steps.slice(0, 4).map((s) => [s.moduleId, s.state])).toEqual([[U[0], 'done'], [V[1], 'done'], [U[1], 'done'], [V[2], 'done']]);
    expect(steps[4]).toMatchObject({ moduleId: U[2], state: 'current' });
    expect(steps[5]).toMatchObject({ moduleId: V[3], state: 'upcoming', inDays: 1 });
    expect(steps.length).toBe(4 + 1 + 15);
  });

  it('the learner\'s own queue comes first among the coming modules', () => {
    const steps = pathWindow(path, base({ queue: [V[40]!, V[0]!] }));
    expect(steps[1]!.moduleId).toBe(V[40]);
    // the current module is not repeated, and after the queued Vardagssvenska module comes Universitetsord
    expect(steps.filter((s) => s.moduleId === V[0])).toHaveLength(1);
    expect(steps[2]!.moduleId).toBe(U[0]);
  });

  it('with nothing recommended (all done) only the completed modules are shown', () => {
    const steps = pathWindow(path, base({ current: undefined, completed: [{ moduleId: V[0]!, completedAt: 1 }] }));
    expect(steps.map((s) => s.state)).toEqual(['done']);
  });
});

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
    const steps = pathWindow(path, base({ completed: [{ moduleId: V[0]!, completedAt: 1 }], current: U[0], after: 3 }));
    render(<PathView path={path} steps={steps} newWordsOf={() => 10} />);
    const list = screen.getByRole('region', { name: 'Stigen' });
    expect(list).toBeTruthy();
    const title = (id: string) => repo.getModule(id)!.titleSv;
    expect(screen.getByRole('button', { name: new RegExp(`^${title(V[0]!)}, Vardagssvenska, klar$`) })).toBeTruthy();
    const cur = screen.getByRole('button', { name: new RegExp(`^${title(U[0]!)}, Universitetsord, rekommenderad i dag$`) });
    expect(cur.getAttribute('aria-current')).toBe('step');
    const next = screen.getByRole('button', { name: new RegExp(`^${title(V[1]!)}, Vardagssvenska, om 2 dagar$`) });
    fireEvent.click(next);
    const dialog = await screen.findByRole('dialog', { name: title(V[1]!) });
    // 1.16 (etapp 4): the module menu (förslag 1A) replaces the sheet.
    expect(dialog.textContent).toContain('10 nya ord');
    expect(dialog.textContent).toContain('Om 2 dagar');
    await waitFor(() => expect(dialog.textContent).toContain('Förhandsord'));
    expect(screen.getByRole('button', { name: 'Gör den här nu' })).toBeTruthy();
    expect(screen.getByRole('button', { name: 'Mer om modulen' })).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: 'Lägg i Min kö' }));
    await waitFor(async () => expect(await getModuleQueue()).toEqual([V[1]]));
  });
});
