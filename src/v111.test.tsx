/**
 * Swechan 1.11 – etapp 8 (docs/TRACKS_PLAN.md): courses, the inriktning, chapters with chests, trophies and the
 * optional chapter conversation.
 */
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { beforeEach, describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import { getContent } from './content/repository';
import { loadTrackPath } from './content/trackPathRuntime';
import { focusOrder, TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import { buildChapterPrompt, CHAPTER_FOCUS_PER_MODULE } from './conversation/promptBuilder';
import { recommendedModule } from './modules/moduleService';
import { chapterState, CHEST_MOMENTS, nextChestMoment, pendingRewards, seedChapters, staleChapters } from './rewards/chapters';
import { getPendingRewards, markChapterTalk, openReward, unlockedMoments } from './rewards/rewards';
import { exportBackup, importBackup, migrateBackup } from './storage/backup';
import { DATA_VERSION, getDb, setMeta } from './storage/db';
import { getSettings, updateSettings } from './storage/settings';
import type { ModuleProgressRecord } from './storage/types';
import { setupTestEnv } from './test/helpers';
import { parseHash, href } from './ui/app/router';
import { homeMoment, type HomeMemory } from './ui/avatar/moments';
import { SystemScreen } from './ui/screens/Courses';
import { RewardScreen } from './ui/screens/Rewards';

const repo = getContent();
const config = TrackConfig.parse(configJson);
const order = TrackOrderFile.parse(orderJson);
const isLead = (id: string) => (repo.getModule(id)?.categoryId ?? '').startsWith('R08-A07');
const path = new TrackPath(config, order);
const UNI_TRACKS = config.systems.find((s) => s.id === 'universitet')!.tracks.map((t) => t.id);

const done = (ids: string[], start = 1_000): ModuleProgressRecord[] => ids.map((moduleId, i) => ({
  moduleId, contentVersion: 1, status: 'completed', startedAt: start + i, completedAt: start + i, completedDate: `2026-03-${String(1 + Math.floor(i / 2)).padStart(2, '0')}`,
  steps: { learn: 'completed', read: 'completed', converse: 'not_started' },
}));

describe('etapp 8: courses', () => {
  it('each system is cut into its courses; the last course takes the rest', () => {
    const uni = path.coursesOf('universitet');
    expect(uni.map((c) => [c.id, c.to - c.from])).toEqual([['grundkurs', 274], ['fortsattning', 274], ['fordjupning', path.modulesOf('universitet').length - 548]]);
    const vardag = path.coursesOf('vardag');
    expect(vardag.map((c) => c.titleSv)).toEqual(['Vardag 1', 'Vardag 2', 'Vardag 3', 'Vardag 4']);
    expect(vardag.at(-1)!.to).toBe(path.modulesOf('vardag').length);
  });

  it('a module belongs to one course, and the current course is the first one not finished', () => {
    const U = path.modulesOf('universitet');
    expect(path.courseOf(U[0]!)?.id).toBe('grundkurs');
    expect(path.courseOf(U[273]!)?.id).toBe('grundkurs');
    expect(path.courseOf(U[274]!)?.id).toBe('fortsattning');
    expect(path.currentCourse('universitet', new Set())?.id).toBe('grundkurs');
    expect(path.currentCourse('universitet', new Set(U.slice(0, 274)))?.id).toBe('fortsattning');
  });

  it('the Japanese titles carry furigana', () => {
    for (const s of config.systems) for (const c of s.courses) expect(c.titleJa).toMatch(/\{[^|]+\|[^}]+\}/);
  });
});

describe('etapp 8: the inriktning', () => {
  const U = order.systems.universitet;

  it.each(UNI_TRACKS)('%s: nothing is lost or doubled, lead days stay, ladders keep their order', (focus) => {
    const out = focusOrder(U, focus, isLead);
    expect(out).toHaveLength(U.length);
    expect(new Set(out.map((r) => r[0])).size).toBe(U.length);
    U.forEach((r, i) => { if (isLead(r[0])) expect(out[i]).toBe(r); });
    // within each track (Studiesvenska apart, it keeps its days) the modules come in the same order
    const seq = (rows: readonly (readonly [string, string])[], t: string) => rows.filter((r) => r[1] === t && !isLead(r[0])).map((r) => r[0]);
    for (const t of UNI_TRACKS) expect(seq(out, t)).toEqual(seq(U, t));
  });

  it.each(UNI_TRACKS.filter((t) => t !== 'matematik'))('%s gets half of the days that are not Studiesvenska in the Grundkurs', (focus) => {
    const first = focusOrder(U, focus, isLead).slice(0, 274).filter((r) => !isLead(r[0]));
    const mine = first.filter((r) => r[1] === focus).length;
    expect(Math.abs(mine - first.length / 2)).toBeLessThanOrEqual(1);
    // without an inriktning the same track has about a sixth
    expect(U.slice(0, 274).filter((r) => !isLead(r[0]) && r[1] === focus).length).toBeLessThan(mine / 2);
  });

  it('a track that runs out (Matematik) leaves its days to the others', () => {
    const out = focusOrder(U, 'matematik', isLead);
    const lastMath = out.map((r) => r[1]).lastIndexOf('matematik');
    expect(lastMath).toBeLessThan(250);
    expect(out.slice(lastMath + 1).some((r) => r[1] !== 'matematik')).toBe(true);
  });

  it('the path follows the setting; an unknown track means no inriktning', async () => {
    await setupTestEnv();
    expect((await loadTrackPath()).focus).toBeNull();
    await updateSettings({ focusTrack: 'natur' });
    const p = await loadTrackPath();
    expect(p.focus).toBe('natur');
    expect(p.modulesOf('universitet').slice(0, 20).filter((id) => p.placeOf(id)?.trackId === 'natur').length).toBeGreaterThan(5);
    expect((await loadTrackPath('nonsense')).focus).toBeNull();
    // the vardag order is untouched
    expect(p.modulesOf('vardag')).toEqual(path.modulesOf('vardag'));
  });

  it('the recommended university module comes from the inriktning on its days', async () => {
    await setupTestEnv();
    await updateSettings({ focusTrack: 'teknik' });
    const p = await loadTrackPath();
    const V = p.modulesOf('vardag');
    const firstNonLead = p.modulesOf('universitet').find((id) => !isLead(id))!;
    expect(p.placeOf(firstNonLead)?.trackId).toBe('teknik');
    // Vardagssvenska first, then Universitetsord: a lead day (Studiesvenska) comes first, then the inriktning
    await getDb().moduleProgress.bulkPut(done([V[0]!]));
    const rec = await recommendedModule();
    expect(p.placeOf(rec!.id)?.systemId).toBe('universitet');
  });
});

describe('etapp 8: chapters, chests and trophies (pure)', () => {
  const V = path.modulesOf('vardag');

  it('ten completed modules make a chapter', () => {
    expect(chapterState(0)).toEqual({ chapter: 1, done: 0, finished: 0 });
    expect(chapterState(9)).toEqual({ chapter: 1, done: 9, finished: 0 });
    expect(chapterState(10)).toEqual({ chapter: 2, done: 0, finished: 1 });
    expect(chapterState(37)).toEqual({ chapter: 4, done: 7, finished: 3 });
  });

  it('only the newest finished chapter is due; older ones are recorded silently', () => {
    const p = done(V.slice(0, 25));
    const due = pendingRewards(p, new Set(), null);
    expect(due).toHaveLength(1);
    expect(due[0]).toMatchObject({ kind: 'chapter', number: 2, moduleIds: V.slice(10, 20) });
    expect(staleChapters(p, new Set(), 5).map((r) => r.id)).toEqual(['chapter:1']);
    expect(pendingRewards(p, new Set(['chapter:2']), null)).toEqual([]);
  });

  it('a course is due when all its modules are done', () => {
    const vardag1 = path.modulesOfCourse(path.coursesOf('vardag')[0]!);
    const p = done([...vardag1]);
    const due = pendingRewards(p, new Set(), path);
    expect(due.map((d) => d.id)).toContain('course:vardag1');
    expect(pendingRewards(done(vardag1.slice(1)), new Set(), path).map((d) => d.id)).not.toContain('course:vardag1');
  });

  it('chapters finished before 1.11 are seeded as opened', () => {
    const seeded = seedChapters(done(V.slice(0, 23)), 9);
    expect(seeded.map((r) => [r.id, r.seeded, r.moduleIds.length])).toEqual([['chapter:1', true, 10], ['chapter:2', true, 10]]);
  });

  it('each chest gives a new Urara moment, once, then none', () => {
    expect(nextChestMoment([])?.name).toBe(CHEST_MOMENTS[0].name);
    expect(nextChestMoment(CHEST_MOMENTS.map((m) => m.name))).toBeUndefined();
  });
});

describe('etapp 8: opening rewards (storage)', () => {
  beforeEach(async () => { await setupTestEnv(); });
  const V = path.modulesOf('vardag');

  it('a chest is opened once, with its figures and the next moment', async () => {
    await getDb().moduleProgress.bulkPut(done(V.slice(0, 10)));
    await setMeta('streak', { current: 6, longest: 6, freezes: 0, lastSettledDate: '2026-03-05', completedTowardFreeze: 0, totalCompletedDays: 6, history: {} });
    const [due] = await getPendingRewards(null);
    const rec = await openReward(due!);
    expect(rec).toMatchObject({ id: 'chapter:1', number: 1, streak: 6, moment: CHEST_MOMENTS[0].name, days: 5 });
    expect(rec.words).toBe(V.slice(0, 10).reduce((n, id) => n + repo.getModule(id)!.words.length, 0));
    expect(await getPendingRewards(null)).toEqual([]);
    expect((await openReward(due!)).openedAt).toBe(rec.openedAt);
    // the second chest gives the second moment
    await getDb().moduleProgress.bulkPut(done(V.slice(10, 20), 5_000));
    const [due2] = await getPendingRewards(null);
    await openReward(due2!);
    expect(await unlockedMoments()).toEqual([CHEST_MOMENTS[0].name, CHEST_MOMENTS[1].name]);
  });

  it('when several chapters finish at once, the older ones are recorded without a moment', async () => {
    await getDb().moduleProgress.bulkPut(done(V.slice(0, 30)));
    const due = await getPendingRewards(null);
    expect(due.map((d) => d.id)).toEqual(['chapter:3']);
    await openReward(due[0]!);
    const all = await getDb().rewards.orderBy('id').toArray();
    expect(all.map((r) => [r.id, !!r.seeded, r.moment ?? null])).toEqual([['chapter:1', true, null], ['chapter:2', true, null], ['chapter:3', false, CHEST_MOMENTS[0].name]]);
  });

  it('the chapter conversation is noted and can be undone; it changes nothing else', async () => {
    await getDb().moduleProgress.bulkPut(done(V.slice(0, 10)));
    await openReward((await getPendingRewards(null))[0]!);
    await markChapterTalk(1);
    expect((await getDb().rewards.get('chapter:1'))!.talkDoneAt).toBeTypeOf('number');
    await markChapterTalk(1, false);
    expect((await getDb().rewards.get('chapter:1'))!.talkDoneAt).toBeUndefined();
    expect(await getDb().dailySessions.count()).toBe(0);
  });

  it('backups carry the rewards; a 1.10 backup (v4) gets its finished chapters seeded', async () => {
    await getDb().moduleProgress.bulkPut(done(V.slice(0, 12)));
    await openReward((await getPendingRewards(null))[0]!);
    const b = await exportBackup();
    expect(b.backupVersion).toBe(DATA_VERSION);
    expect(b.data.rewards).toHaveLength(1);
    const old = JSON.parse(JSON.stringify(b));
    old.backupVersion = 4;
    delete old.data.rewards;
    const m = migrateBackup(old) as typeof b;
    expect(m.backupVersion).toBe(5);
    expect(m.data.rewards.map((r) => [r.id, r.seeded])).toEqual([['chapter:1', true]]);
    expect((await importBackup(JSON.stringify(old))).ok).toBe(true);
    expect(await getPendingRewards(null)).toEqual([]);
  });

  it('the inriktning is a setting (in the backup with the other settings), none by default', async () => {
    expect((await getSettings()).focusTrack).toBeNull();
    await updateSettings({ focusTrack: 'historia' });
    const b = await exportBackup();
    expect((b.data.meta.find((x) => x.key === 'settings')!.value as { focusTrack: string }).focusTrack).toBe('historia');
  });
});

describe('etapp 8: Urara moments from the chests', () => {
  const none: HomeMemory = { waved: null, night: null, freeze: null, freezeShown: null };
  it('a new moment is shown once, first; then the greeting picks among the unlocked ones', () => {
    expect(homeMoment('2026-12-13', 9, false, none, ['urara-forvanad'])).toMatchObject({ name: 'urara-forvanad', play: true, mark: 'shown' });
    const shown = { ...none, shown: 'urara-forvanad' };
    const greet = homeMoment('2026-12-13', 9, false, shown, ['urara-forvanad']);
    expect(['urara-peace', 'urara-forvanad']).toContain(greet.name);
    expect(greet.mark).toBe('waved');
    // the freeze and good night still come first
    expect(homeMoment('2026-12-13', 22, true, none, ['urara-forvanad']).name).toBe('urara-vilar');
    // without chests nothing changes
    expect(homeMoment('2026-12-13', 9, false, none).name).toBe('urara-peace');
  });
});

describe('etapp 8: the chapter conversation prompt', () => {
  it('names the chapter, its modules and a few active words from each', async () => {
    const V = path.modulesOf('vardag').slice(0, 10);
    const bodies = await Promise.all(V.map((id) => repo.loadModuleBody(id)));
    const p = buildChapterPrompt(3, bodies, repo, { estimatedLevel: null, knownWordCount: 120 });
    expect(p).toContain('kapitel 3');
    for (const b of bodies) expect(p).toContain(b.titleSv);
    const listed = p.split('## Ord som jag ska träna aktivt')[1]!.split('## Min nivå')[0]!.trim().split('\n').filter((l) => l.startsWith('- '));
    expect(listed.length).toBeGreaterThan(0);
    expect(listed.length).toBeLessThanOrEqual(10 * CHAPTER_FOCUS_PER_MODULE);
    expect(p).toContain('Korrigera viktiga grammatiska fel');
  });
});

describe('etapp 8: routes and screens', () => {
  it('routes round-trip', () => {
    for (const r of [{ name: 'system', id: 'universitet' }, { name: 'track', system: 'vardag', track: 'hem' }, { name: 'chapters' }, { name: 'reward' }, { name: 'chapterTalk', chapter: 4 }] as const) {
      expect(parseHash(href(r))).toEqual(r);
    }
    expect(parseHash('#/courses/nope')).toEqual({ name: 'explore' });
  });

  it('Universitetsord shows the courses, the inriktning and the six tracks; choosing one is saved', async () => {
    await setupTestEnv();
    render(<SystemScreen id="universitet" />);
    await screen.findByText(/inte vald/);
    expect(screen.getByRole('list', { name: 'Spår' }).querySelectorAll('li')).toHaveLength(6);
    expect(screen.getByRole('list', { name: 'Kurser' }).textContent).toContain('Grundkurs');
    fireEvent.click(screen.getByText(/inte vald/));
    fireEvent.click(await screen.findByRole('radio', { name: /Naturvetenskap/ }));
    await waitFor(() => expect(screen.getAllByText(/moduler i ämnet i stället för/).length).toBeGreaterThan(0));
    fireEvent.click(screen.getByRole('button', { name: 'Spara' }));
    await waitFor(async () => expect((await getSettings()).focusTrack).toBe('natur'));
  });

  it('the chest after ten modules: Urara, three figures, the moment and the conversation link', async () => {
    await setupTestEnv();
    await getDb().moduleProgress.bulkPut(done(path.modulesOf('vardag').slice(0, 10)));
    render(<RewardScreen />);
    await screen.findByText('Kapitel 1 klart!');
    await screen.findByText('I kistan');
    expect(screen.getByText('nya ord')).toBeTruthy();
    expect(screen.getByText(/Prata om kapitlets ord/)).toBeTruthy();
    await waitFor(async () => expect(await getDb().rewards.get('chapter:1')).toBeTruthy());
  });
});
