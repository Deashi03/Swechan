/**
 * Swechan 1.12 – etapp 9 (docs/TRACKS_PLAN.md): blandmoduler. The reviewed list, the requirements, the lock, the
 * path with and without an inriktning, Min kö, and the screens.
 */
import { render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import mixedJson from './content/data/tracks/mixed.json';
import { getContent } from './content/repository';
import { MixedFile, TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import { MIXED_MIN_WORDS } from './content/tools/mixedModules';
import { moduleLock, recommendedModule } from './modules/moduleService';
import { addToModuleQueue } from './modules/moduleQueue';
import { pathWindow } from './modules/pathWindow';
import { getDb } from './storage/db';
import type { ModuleProgressRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { ModuleOverview } from './ui/screens/ModuleOverview';

const repo = getContent();
const config = TrackConfig.parse(configJson);
const order = TrackOrderFile.parse(orderJson);
const mixed = MixedFile.parse(mixedJson);
const lead = new Set(config.systems.flatMap((s) => s.tracks.flatMap((t) => t.areas.filter((a) => a.lead).map((a) => a.area))));
const isLead = (id: string) => lead.has(repo.getModule(id)?.categoryId.slice(0, 7) ?? '');
const areaOf = (id: string) => repo.getModule(id)?.categoryId.slice(0, 7);
const plain = new TrackPath(config, order);
const path = new TrackPath(config, order, null, mixed);
const UNI_TRACKS = config.systems.find((s) => s.id === 'universitet')!.tracks.map((t) => t.id);
const first = path.mixedModules()[0]!;

const done = (ids: string[], start = 1_000): ModuleProgressRecord[] => ids.map((moduleId, i) => ({
  moduleId, contentVersion: 1, status: 'completed', startedAt: start + i, completedAt: start + i, completedDate: '2026-03-01',
  steps: { learn: 'completed', read: 'completed', converse: 'not_started' },
}));

describe('etapp 9: the reviewed list', () => {
  it('every blandmodul is a university module that builds on at least six words of another ämnesspår', () => {
    expect(mixed.modules.length).toBeGreaterThan(100);
    for (const m of mixed.modules) {
      const place = path.placeOf(m.moduleId);
      expect(place?.systemId, m.moduleId).toBe('universitet');
      expect(isLead(m.moduleId)).toBe(false);
      for (const r of m.requires) {
        expect(UNI_TRACKS).toContain(r.track);
        expect(r.track).not.toBe(place!.trackId);
        expect(r.words.length).toBeGreaterThanOrEqual(MIXED_MIN_WORDS);
        expect(r.step).toBeLessThanOrEqual(path.trackLength(r.track));
        for (const w of r.words) expect(repo.getSense(w), w).toBeTruthy();
      }
    }
  });

  it('a module is either approved or rejected with a reason, never both', () => {
    const ok = new Set(mixed.modules.map((m) => m.moduleId));
    expect(ok.size).toBe(mixed.modules.length);
    for (const r of mixed.rejected) { expect(ok.has(r.moduleId)).toBe(false); expect(r.reason.length).toBeGreaterThan(20); }
  });
});

describe('etapp 9: requirements and the lock (pure)', () => {
  it('a blandmodul is locked until enough modules of the other track are done', () => {
    const [req] = path.requirementsOf(first);
    expect(path.isLocked(first, new Set())).toBe(true);
    expect(path.unmetRequirements(first, new Set())[0]).toMatchObject({ track: req!.track, step: req!.step, reached: 0 });
    const theirs = path.modulesOfTrack('universitet', req!.track);
    const allReqs = path.requirementsOf(first).flatMap((r) => path.modulesOfTrack('universitet', r.track).slice(0, r.step));
    expect(path.isLocked(first, new Set(theirs.slice(0, req!.step - 1)))).toBe(true);
    expect(path.isLocked(first, new Set(allReqs))).toBe(false);
    expect(path.stepReached(req!.track, new Set(theirs.slice(0, 3)))).toBe(3);
  });

  it('other modules are never locked', () => {
    const plainId = path.modulesOf('universitet').find((id) => !path.isMixed(id))!;
    expect(path.requirementsOf(plainId)).toEqual([]);
    expect(path.isLocked(plainId, new Set())).toBe(false);
  });

  it('without an inriktning the path is unchanged, and no blandmodul is locked when the path reaches it', () => {
    const seq = path.sequence();
    expect(seq).toEqual(plain.sequence());
    const seen = new Set<string>();
    for (const id of seq) { expect(path.isLocked(id, seen), id).toBe(false); seen.add(id); }
  });

  it('with an inriktning a blandmodul waits until it is open, and every module still comes once', () => {
    // Etapp 11: the focus is a path of Universitetssvenska.
    for (const t of ['humaniora', 'stem', 'samhalle']) {
      const focused = new TrackPath(config, order, t, mixed, areaOf);
      const seq = focused.sequence();
      expect(new Set(seq).size).toBe(seq.length);
      expect(seq.length).toBe(plain.sequence().length);
      const seen = new Set<string>();
      for (const id of seq) { expect(focused.isLocked(id, seen), `${t}: ${id}`).toBe(false); seen.add(id); }
    }
  });

  it('says about how many modules remain until a locked blandmodul opens', () => {
    const n = path.modulesUntilOpen(first, new Set(), undefined);
    expect(n).toBeGreaterThan(0);
    const seq = path.sequence();
    const seen = new Set(seq.slice(0, n));
    expect(path.isLocked(first, seen)).toBe(false);
    expect(path.isLocked(first, new Set(seq.slice(0, n! - 1)))).toBe(true);
    expect(path.modulesUntilOpen(first, seen, seq[n! - 1])).toBe(0);
  });

  it('the path window skips a locked blandmodul in the queue', () => {
    const steps = pathWindow(path, { completed: [], current: path.modulesOf('vardag')[0], currentDays: 1, queue: [first], exists: () => true, daysOf: () => 1, after: 5 });
    expect(steps.map((s) => s.moduleId)).not.toContain(first);
  });
});

describe('etapp 9: the app', () => {
  it('a locked blandmodul in Min kö waits; the recommendation follows the path', async () => {
    await setupTestEnv();
    await addToModuleQueue(first);
    const rec = await recommendedModule();
    expect(rec?.id).not.toBe(first);
    expect((await moduleLock(first)).locked).toBe(true);
  });

  it('a blandmodul that is already started stays open', async () => {
    await setupTestEnv();
    await getDb().moduleProgress.put({ moduleId: first, contentVersion: 1, status: 'in_progress', startedAt: 1, steps: { learn: 'in_progress', read: 'not_started', converse: 'not_started' } });
    expect((await moduleLock(first)).locked).toBe(false);
  });

  it('opens when the requirements are met', async () => {
    await setupTestEnv();
    const ids = path.requirementsOf(first).flatMap((r) => path.modulesOfTrack('universitet', r.track).slice(0, r.step));
    await getDb().moduleProgress.bulkPut(done(ids));
    expect((await moduleLock(first)).locked).toBe(false);
  });

  it('the module page shows the requirements and keeps the steps closed', async () => {
    await setupTestEnv();
    render(<ModuleOverview id={first} />);
    await waitFor(() => expect(screen.getByLabelText('Blandmodul')).toBeTruthy(), { timeout: 5000 });
    expect(screen.getByText('Låst')).toBeTruthy();
    expect((screen.getByRole('button', { name: 'Starta: Lär dig orden' }) as HTMLButtonElement).disabled).toBe(true);
    expect(screen.queryByText('Lägg i min kö')).toBeNull();
  });
});
