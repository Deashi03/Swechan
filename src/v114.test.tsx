/**
 * Swechan 1.14 – etapp 11a–b (docs/TRACKS_PLAN_ETAPP11.md): Universitetssvenska in paths with a focus. Vardagssvenska
 * and Universitetssvenska still take turns; with a path in focus two of three university days come from it, the
 * third is the module that comes naturally next, and Studiesvenska keeps its days. Free study is allowed and moves
 * neither the turn nor the focus pattern.
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import mixedJson from './content/data/tracks/mixed.json';
import { recommendedBefore } from './content/newWords';
import { getContent } from './content/repository';
import { loadTrackPath } from './content/trackPathRuntime';
import { MixedFile, NO_COUNTERS, TrackConfig, TrackOrderFile, TrackPath, type CompletedModule } from './content/tracks';
import { completeStep, outsideOrder, recommendedModule } from './modules/moduleService';
import { pathWindow } from './modules/pathWindow';
import { pendingRewards } from './rewards/chapters';
import { exportBackup, migrateBackup } from './storage/backup';
import { DATA_VERSION, getDb, migrateFocusSettings, SwechanDB } from './storage/db';
import { getSettings, updateSettings } from './storage/settings';
import type { ModuleProgressRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { href, parseHash } from './ui/app/router';
import { PathScreen, SystemsOverview } from './ui/screens/Courses';

const repo = getContent();
const config = TrackConfig.parse(configJson);
const order = TrackOrderFile.parse(orderJson);
const mixed = MixedFile.parse(mixedJson);
const areaOf = (id: string) => repo.getModule(id)?.categoryId.slice(0, 7);
const plain = new TrackPath(config, order, null, mixed, areaOf);
const focused = (f: string) => new TrackPath(config, order, f, mixed, areaOf);
const U = plain.modulesOf('universitet');
const V = plain.modulesOf('vardag');

const rec = (ids: string[], start = 1_000, recommended?: boolean): ModuleProgressRecord[] => ids.map((moduleId, i) => ({
  moduleId, contentVersion: 1, status: 'completed', startedAt: start + i, completedAt: start + i, completedDate: '2026-03-01',
  steps: { learn: 'completed', read: 'completed', converse: 'not_started' }, ...(recommended === undefined ? {} : { recommended }),
}));

/** The university modules of a path's sequence, in order. */
const uniSeq = (p: TrackPath) => p.sequence().filter((id) => p.placeOf(id)?.systemId === 'universitet');

describe('etapp 11: the paths', () => {
  it('every university module belongs to exactly one path; Studiesvenska is R08-A07 and Ordklasser', () => {
    const all = plain.studyPaths.flatMap((p) => plain.modulesOfPath(p.id));
    expect(all.length).toBe(U.length);
    expect(new Set(all).size).toBe(U.length);
    expect(plain.studyPaths.map((p) => p.id)).toEqual(['studiesvenska', 'stem', 'humaniora', 'samhalle']);
    const sv = plain.modulesOfPath('studiesvenska');
    expect(sv).toContain('m.ordklasser-och-satsdelar');
    for (const id of sv) expect(id === 'm.ordklasser-och-satsdelar' || areaOf(id) === 'R08-A07', id).toBe(true);
    for (const id of plain.modulesOfPath('stem')) expect(['natur', 'matematik', 'teknik']).toContain(plain.placeOf(id)!.trackId);
    expect(plain.focusablePaths().map((p) => p.id)).toEqual(['stem', 'humaniora', 'samhalle']);
    // within a path, the modules keep the order of the system
    for (const p of plain.studyPaths) {
      const ids = plain.modulesOfPath(p.id);
      expect([...ids].sort((a, b) => plain.placeOf(a)!.position - plain.placeOf(b)!.position)).toEqual(ids);
    }
  });

  it('without focus the path is exactly the order of etapp 10', () => {
    const old = new TrackPath(config, order, null, mixed);
    expect(plain.sequence()).toEqual(old.sequence());
    expect(focused('nonsense').focus).toBeNull();
    expect(focused('studiesvenska').focus).toBeNull(); // the lead path cannot be the focus
  });

  it.each(['stem', 'humaniora', 'samhalle'])('%s in focus: every module comes once, the Vardagssvenska order is untouched', (f) => {
    const p = focused(f);
    const seq = p.sequence();
    expect(new Set(seq).size).toBe(seq.length);
    expect(seq.length).toBe(plain.sequence().length);
    expect(seq.filter((id) => p.placeOf(id)!.systemId === 'vardag')).toEqual(V);
    // Vardagssvenska and Universitetssvenska still alternate while both have modules
    const sys = seq.slice(0, 400).map((id) => p.placeOf(id)!.systemId);
    sys.forEach((s, i) => expect(s, `${i}`).toBe(i % 2 === 0 ? 'vardag' : 'universitet'));
  });

  it.each(['stem', 'humaniora', 'samhalle'])('%s in focus: Studiesvenska every third university day, otherwise focus, focus, natural', (f) => {
    const p = focused(f);
    const u = uniSeq(p);
    const sv = new Set(p.modulesOfPath('studiesvenska'));
    // Studiesvenska on day 1, 4, 7 … until it is done
    const svDays = u.map((id, i) => (sv.has(id) ? i + 1 : 0)).filter(Boolean);
    expect(svDays.length).toBe(sv.size);
    svDays.forEach((d, i) => expect(d).toBe(1 + 3 * i));
    // the other days: two of three in the focus path while it lasts
    const rest = u.filter((id) => !sv.has(id)).slice(0, 270);
    const mine = rest.filter((id) => p.pathOf(id)?.id === f).length;
    expect(mine).toBeGreaterThanOrEqual(Math.floor(rest.length * 2 / 3));
    // the third day is the next module in the order without focus (it may lie in the focus path)
    const done = new Set<string>();
    let c = NO_COUNTERS;
    let last: string | undefined;
    for (let i = 0; i < 120; i++) {
      const s = p.step(done, last, undefined, c)!;
      if (p.placeOf(s.pick)!.systemId === 'universitet' && !sv.has(s.pick) && c.patternDays % 3 === 2) {
        expect(s.pick).toBe(U.find((id) => !done.has(id) && !sv.has(id)));
      }
      done.add(s.pick); last = s.pick; c = s.counters;
    }
  });

  it('a focus path that runs out leaves the days to the order without focus', () => {
    const p = focused('samhalle');
    const u = uniSeq(p);
    const lastMine = u.map((id) => p.pathOf(id)?.id).lastIndexOf('samhalle');
    expect(lastMine).toBeLessThan(u.length - 1);
    // after it, the modules come in the order without focus
    const after = u.slice(lastMine + 1);
    expect(after).toEqual(U.filter((id) => after.includes(id)));
  });

  it('the counters come from the history: only recommended modules, the pattern from when the focus was chosen', () => {
    const p = focused('stem');
    const hist: CompletedModule[] = [
      { moduleId: V[0]!, completedAt: 1 }, { moduleId: U[0]!, completedAt: 2 }, { moduleId: U[1]!, completedAt: 3 },
      { moduleId: U[2]!, completedAt: 4, recommended: false }, { moduleId: V[1]!, completedAt: 5, recommended: false },
    ];
    const lead = U.filter((id) => p.isLeadModule(id)).length;
    expect(lead).toBe(p.modulesOfPath('studiesvenska').length);
    const c = p.countersFrom(hist, 0);
    expect(c.uniDays).toBe(2);
    expect(c.patternDays).toBe([U[0]!, U[1]!].filter((id) => !p.isLeadModule(id)).length);
    expect(p.countersFrom(hist, 3).patternDays).toBe(p.isLeadModule(U[1]!) ? 0 : 1);
    // free study does not decide the turn
    expect(p.lastRecommended(hist)).toBe(U[1]);
  });
});

describe('etapp 11: courses per path', () => {
  it('each focusable path has Grundkurs, Fortsättning and Fördjupning; a module keeps the course of the order without focus', () => {
    for (const sp of plain.focusablePaths()) {
      const cs = plain.pathCourses(sp.id);
      expect(cs.map((c) => c.id)).toEqual([`${sp.id}-grundkurs`, `${sp.id}-fortsattning`, `${sp.id}-fordjupning`]);
      expect(cs[0]!.titleSv).toBe(`Grundkurs i ${sp.titleSv}`);
      expect(cs.flatMap((c) => plain.modulesOfCourse(c))).toEqual(plain.modulesOfPath(sp.id));
      for (const c of cs) for (const id of plain.modulesOfCourse(c)) expect(plain.courseOf(id)!.id).toBe(c.id.split('-')[1]);
    }
    expect(plain.pathCourses('studiesvenska').map((c) => c.titleSv)).toEqual(['Grundsvenska']);
    expect(plain.modulesOfCourse(plain.pathCourses('studiesvenska')[0]!)).toEqual(plain.modulesOfPath('studiesvenska'));
    // the courses are the same with a focus
    expect(focused('humaniora').pathCourses('stem').map((c) => focused('humaniora').modulesOfCourse(c))).toEqual(plain.pathCourses('stem').map((c) => plain.modulesOfCourse(c)));
  });

  it("a trophy comes when the path's modules of the course are done; trophies already won stay", () => {
    const sv = plain.modulesOfPath('studiesvenska');
    const got = pendingRewards(rec([...sv]), new Set(), plain).filter((r) => r.kind === 'course');
    expect(got.map((r) => r.id)).toEqual(['course:studiesvenska']);
    const g = plain.pathCourses('humaniora')[0]!;
    const ids = plain.modulesOfCourse(g);
    const won = pendingRewards(rec([...ids]), new Set(['course:grundkurs']), plain).filter((r) => r.kind === 'course');
    expect(won.map((r) => r.id)).toEqual(['course:humaniora-grundkurs']);
  });
});

describe('etapp 11: free study, the recommended flag and the app', () => {
  it('a module done as recommended is marked so; a module outside the order is not and does not move the turn', async () => {
    await setupTestEnv();
    await updateSettings({ focusPath: 'stem', focusPathSince: 0 });
    const db = getDb();
    const first = (await recommendedModule())!.id;
    expect(first).toBe(V[0]);
    expect(await outsideOrder(first)).toBe(false);
    // free study far ahead in a path without focus
    const free = plain.modulesOfPath('humaniora')[40]!;
    expect(await outsideOrder(free)).toBe(true);
    for (const id of [first, free]) {
      await db.moduleProgress.put({ ...rec([id])[0]!, status: 'in_progress', completedAt: undefined, steps: { learn: 'completed', read: 'in_progress', converse: 'not_started' } });
      await completeStep(id, 'read');
    }
    expect((await db.moduleProgress.get(first))!.recommended).toBe(true);
    expect((await db.moduleProgress.get(free))!.recommended).toBe(false);
    // it is Universitetssvenska's turn now (the free module was a university module, but it does not count)
    const next = (await recommendedModule())!.id;
    expect((await loadTrackPath()).placeOf(next)!.systemId).toBe('universitet');
    expect((await loadTrackPath()).isLeadModule(next)).toBe(true); // university day 1 is Studiesvenska
  });

  it('a module done in advance is skipped when the path comes there', async () => {
    await setupTestEnv();
    const ahead = plain.recommend(new Set(), undefined, undefined, 3)!;
    await getDb().moduleProgress.bulkPut([...rec([V[0]!], 10), ...rec([ahead], 20, false)]);
    const seq = new Set<string>();
    const p = await loadTrackPath();
    let state = { done: new Set([V[0]!, ahead]), last: V[0] as string | undefined, c: NO_COUNTERS };
    for (let i = 0; i < 6; i++) { const s = p.step(state.done, state.last, undefined, state.c)!; seq.add(s.pick); state = { done: new Set([...state.done, s.pick]), last: s.pick, c: s.counters }; }
    expect(seq.has(ahead)).toBe(false);
  });

  it('the path window follows the recommended modules only', () => {
    const p = focused('stem');
    const steps = pathWindow(p, {
      completed: [{ moduleId: V[0]!, completedAt: 1 }, { moduleId: U[30]!, completedAt: 2, recommended: false }],
      current: p.recommend(new Set([V[0]!, U[30]!]), V[0], undefined, 0, p.countersFrom([{ moduleId: V[0]!, completedAt: 1 }], 0)),
      currentDays: 1, queue: [], exists: () => true, daysOf: () => 1, focusSince: 0,
    });
    const cur = steps.find((s) => s.state === 'current')!;
    expect(cur.systemId).toBe('universitet');
    expect(p.isLeadModule(cur.moduleId)).toBe(true);
    expect(steps.filter((s) => s.state === 'upcoming').slice(0, 4).map((s) => s.systemId)).toEqual(['vardag', 'universitet', 'vardag', 'universitet']);
  });

  it('"Rekommenderad före denna": the not-done modules that teach the words, earliest on the path first', () => {
    const target = U[300]!;
    const m = repo.getModule(U[5]!)!;
    const w = m.words.slice(0, 3).map((x) => { const e = repo.getLex(x.senseId)!.entry; return { entryId: e.id, lemma: e.lemma, ja: '' }; });
    const before = recommendedBefore(target, w, new Set(), (id) => plain.sequenceIndex(id));
    expect(before.length).toBeGreaterThan(0);
    const ranks = before.map((b) => plain.sequenceIndex(b.moduleId));
    expect([...ranks].sort((a, b) => a - b)).toEqual(ranks);
    expect(before.flatMap((b) => b.words).length).toBe(3);
    // done modules are not recommended
    const done = new Set(before.map((b) => b.moduleId));
    expect(recommendedBefore(target, w, done, (id) => plain.sequenceIndex(id)).some((b) => done.has(b.moduleId))).toBe(false);
  });
});

describe('etapp 11: data', () => {
  it('db v6 turns the old inriktning into the path it belongs to', async () => {
    expect(DATA_VERSION).toBeGreaterThanOrEqual(6);
    expect(migrateFocusSettings({ focusTrack: 'natur', sound: true })).toMatchObject({ focusPath: 'stem', sound: true });
    expect(migrateFocusSettings({ focusTrack: 'historia' }).focusPath).toBe('humaniora');
    expect(migrateFocusSettings({ focusTrack: 'studier' }).focusPath).toBe('samhalle');
    expect(migrateFocusSettings({ focusTrack: null })).toMatchObject({ focusPath: null, focusPathSince: null });
    expect('focusTrack' in migrateFocusSettings({ focusTrack: 'teknik' })).toBe(false);
    expect(migrateFocusSettings({ sound: false })).toEqual({ sound: false });
    // a real database at version 5 with an inriktning
    const name = `swechan-v5-${Math.random().toString(36).slice(2)}`;
    const Dexie = (await import('dexie')).default;
    const old = new Dexie(name);
    old.version(5).stores({ meta: 'key', cards: 'id, senseId, due, createdDate', reviewEvents: '++id, senseId, cardId, date, at', moduleProgress: 'moduleId, status, completedDate', dailySessions: 'date', savedWords: 'senseId, savedAt', textReviews: 'date, moduleId', readTexts: 'moduleId', rewards: 'id, kind' });
    await old.open();
    await old.table('meta').put({ key: 'settings', value: { focusTrack: 'matematik', sound: false } });
    await old.table('moduleProgress').put(rec([V[0]!])[0]);
    old.close();
    const db = new SwechanDB(name);
    await db.open();
    expect((await db.meta.get('settings'))!.value).toMatchObject({ focusPath: 'stem', sound: false });
    expect((await db.moduleProgress.get(V[0]!))!.recommended).toBeUndefined();
    db.close();
    await Dexie.delete(name);
  });

  it('a backup from before etapp 11 is read without loss; the focus and the flag are in new backups', async () => {
    await setupTestEnv();
    await updateSettings({ focusPath: 'humaniora', focusPathSince: 5 });
    await getDb().moduleProgress.bulkPut([...rec([V[0]!]), ...rec([U[9]!], 2000, false)]);
    const b = await exportBackup();
    expect(b.backupVersion).toBe(DATA_VERSION);
    expect((b.data.meta.find((x) => x.key === 'settings')!.value as { focusPath: string }).focusPath).toBe('humaniora');
    expect(b.data.moduleProgress.find((p) => p.moduleId === U[9])!.recommended).toBe(false);
    const old = JSON.parse(JSON.stringify(b));
    old.backupVersion = 5;
    const s = old.data.meta.find((x: { key: string }) => x.key === 'settings');
    delete s.value.focusPath; delete s.value.focusPathSince; s.value.focusTrack = 'teknik';
    const m = migrateBackup(old) as typeof b;
    expect(m.backupVersion).toBe(DATA_VERSION);
    expect(m.data.meta.find((x) => x.key === 'settings')!.value).toMatchObject({ focusPath: 'stem' });
    expect(m.data.moduleProgress).toHaveLength(2);
  });
});

describe('etapp 11: screens', () => {
  it('routes round-trip', () => {
    const r = { name: 'studyPath', id: 'stem' } as const;
    expect(parseHash(href(r))).toEqual(r);
  });

  it('1.16: a stig inside a path has its own route', () => {
    const r = { name: 'studyPath', id: 'stem', section: 'natur' } as const;
    expect(parseHash(href(r))).toEqual(r);
  });

  it('1.16, 1.17.2: Universitet shows STEM, Humaniora and Samhälle, one stig each; choosing a focus saves it with the time', async () => {
    await setupTestEnv();
    // 1.18.1: Universitet is in Kurser, under the three stig buttons.
    localStorage.setItem('swechan.homeStig', 'universitet');
    render(<SystemsOverview />);
    const tabs = (await screen.findByRole('tablist', { name: 'Universitetets stigar' })).querySelectorAll('[role="tab"]');
    expect([...tabs].map((t) => t.getAttribute('aria-label'))).toEqual(['STEM', 'Humaniora', 'Samhälle']);
    // 1.17.2 (produktägaren): three stigar and no further division – no columns, no courses.
    expect(document.querySelector('.stig-columns')).toBeNull();
    expect(screen.queryByRole('list', { name: 'Kurser' })).toBeNull();
    const stig = await screen.findByRole('region', { name: 'Stigen' });
    expect(stig.querySelectorAll('.path-step.next')).toHaveLength(1);
    expect(screen.queryByText(/Öppna stigen/)).toBeNull();
    fireEvent.click(screen.getByRole('button', { name: /^Fokus: / }));
    expect(screen.queryByRole('radio', { name: /Grundsvenska/ })).toBeNull();
    fireEvent.click(await screen.findByRole('radio', { name: /Humaniora/ }));
    fireEvent.click(screen.getByRole('button', { name: 'Spara' }));
    await waitFor(async () => expect((await getSettings()).focusPath).toBe('humaniora'));
    expect((await getSettings()).focusPathSince).toBeGreaterThan(0);
    await waitFor(() => expect(document.querySelector('.uni-dot-star')).toBeTruthy());
  });

  it('1.16, 1.17.2: a path opens the university view on its page; an old link to a stig inside it opens the whole path', async () => {
    await setupTestEnv();
    // 1.18.1: an old address opens Kurser with Universitet on the path's page.
    localStorage.clear();
    const { unmount } = render(<PathScreen id="humaniora" section="matematik" />);
    await waitFor(() => expect(localStorage.getItem('swechan.uniPage')).toBe('humaniora'));
    expect(localStorage.getItem('swechan.homeStig')).toBe('universitet');
    unmount();
    render(<SystemsOverview />);
    await screen.findByRole('tab', { name: 'Humaniora', selected: true });
    const stig = await screen.findByRole('region', { name: 'Stigen' });
    expect(stig.querySelectorAll('.path-step').length).toBeGreaterThan(5);
    expect(stig.querySelectorAll('.path-step.next')).toHaveLength(1);
  });

  it('1.16: Grundsvenska is a stig of its own, and the sections of the paths cover every module once', async () => {
    await setupTestEnv();
    const path = await loadTrackPath();
    expect(path.standalonePaths().map((p) => p.id)).toEqual(['studiesvenska']);
    expect(path.universityPaths().map((p) => p.id)).toEqual(['stem', 'humaniora', 'samhalle']);
    for (const sp of path.studyPaths) {
      const ids = path.pathSections(sp.id).flatMap((x) => x.ids);
      expect([...ids].sort()).toEqual([...path.modulesOfPath(sp.id)].sort());
    }
    render(<PathScreen id="studiesvenska" />);
    await screen.findByRole('heading', { name: 'Grundsvenska' });
    expect((await screen.findByRole('region', { name: 'Stigen' })).querySelectorAll('.path-step.next')).toHaveLength(1);
  });
});
