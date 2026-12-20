import { beforeEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { generateExercise } from './learning/exercises/generate';
import { isLearnSessionDone, advanceLearnSession } from './learning/learnPlan';
import { getDb, getMeta } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { TOUR_STEPS } from './tour/steps';
import { getTour, loadTour, nextTourStep, resetTourForTests, resumeTourAfterTutorial, startTour } from './tour/tourState';
import {
  ALL_MARKS, LETTER, LETTER_QUESTIONS, LATER_TYPES, TUTORIAL_POOL, TUTORIAL_WORDS, buildTutorialPlan, coachFor,
  finishTutorial, finishTutorialLearn, startOrResumeTutorial,
} from './tour/tutorial';

const bare = (ja: string) => ja.replace(/\{[^|}]+\|[^}]+\}/g, '');
const KANJI = /[\u4e00-\u9fff]/;

describe('1.20.1: the tutorial module', () => {
  beforeEach(async () => { await setupTestEnv(); resetTourForTests(); });

  it('teaches god jul, jag älskar dig and välkommen hem, which are in the dictionary', async () => {
    const repo = getContent();
    await repo.ensureSenses?.(TUTORIAL_POOL);
    expect(TUTORIAL_WORDS.map((w) => repo.getLex(w.senseId)?.entry.lemma)).toEqual(['god jul', 'jag älskar dig', 'välkommen hem']);
    for (const id of TUTORIAL_POOL) expect(repo.getLex(id), id).toBeTruthy();
  });

  it('has a fixed order where every exercise is the kind the plan says, with voice', async () => {
    const repo = getContent();
    await repo.ensureSenses?.(TUTORIAL_POOL);
    const plan = buildTutorialPlan();
    expect(plan.filter((it) => it.kind === 'intro')).toHaveLength(3);
    const exercises = plan.flatMap((it, i) => (it.kind === 'exercise' ? [{ it, i }] : []));
    expect(exercises).toHaveLength(12);
    for (const { it, i } of exercises) {
      const made = generateExercise(it.exerciseType as never, it.senseId, { repo, poolSenseIds: TUTORIAL_POOL, seed: 20261224 + i * 7919, canListen: true, partners: it.partners });
      expect(made?.type, `${it.senseId} ${it.exerciseType}`).toBe(it.exerciseType);
    }
    // Every kind comes at most twice, and eleven kinds are shown.
    expect(new Set(exercises.map((e) => e.it.exerciseType)).size).toBe(11);
  });

  it('pauses once for each new thing, in Japanese with furigana on every kanji', () => {
    const marks = ALL_MARKS();
    expect(new Set(marks.map((m) => m.key)).size).toBe(marks.length);
    expect(marks.length).toBeGreaterThanOrEqual(15);
    for (const m of marks) {
      expect(KANJI.test(bare(m.ja)), `${m.key}: kanji without furigana in "${bare(m.ja)}"`).toBe(false);
      expect(m.sv.length).toBeGreaterThan(5);
    }
    for (const t of [...LETTER.ja, ...LETTER_QUESTIONS.flatMap((q) => [q.promptJa, q.explanationJa]), ...LATER_TYPES.map((t) => t.ja)]) expect(KANJI.test(bare(t)), t).toBe(false);
    // The second time a kind of exercise comes there is nothing new to say.
    const plan = buildTutorialPlan();
    expect(coachFor(plan[1]).map((m) => m.key)).toEqual(coachFor(plan[5]).map((m) => m.key));
  });

  it('has the letter as its text, and a question where every answer is right', () => {
    expect(LETTER.paragraphs[0]).toBe('God jul Urara,');
    expect(LETTER.paragraphs.join(' ')).toContain('Den tog lite över två månader att skapa och jag hoppas verkligen att du får användning för den.');
    expect(LETTER.paragraphs.slice(-2)).toEqual(['Välkommen hem, jag älskar dig,', 'Jonathan']);
    expect(LETTER_QUESTIONS.map((q) => q.promptSv)).toEqual(['Vad använder man den här appen för?', 'Är du älskad?']);
    expect(LETTER_QUESTIONS[1]).toMatchObject({ correctIndex: null, options: ['Ja', 'Jättemycket', 'Ja jätte jätte mycket', 'Jag är jätteälskad'] });
  });

  it('makes the three words review cards and counts for the streak the first time, and not in a replay', async () => {
    let s = await startOrResumeTutorial();
    let learn = s.learn;
    while (!isLearnSessionDone(learn)) learn = advanceLearnSession(learn, learn.plan[learn.index]!.kind === 'intro' ? 'seen' : 'first');
    s = await finishTutorialLearn({ ...s, learn });
    expect(s.phase).toBe('later');
    const cards = await getDb().cards.toArray();
    expect(new Set(cards.map((c) => c.senseId))).toEqual(new Set(TUTORIAL_WORDS.map((w) => w.senseId)));
    s = await finishTutorial(s);
    expect(s.doneAt).toBeTruthy();
    expect((await getMeta<{ current: number }>('streak'))?.current).toBe(1);
    // Not the day's module: the first real module can still be done today.
    expect((await getDb().dailySessions.toArray()).every((d) => d.modulesCompleted.length === 0)).toBe(true);

    const again = await startOrResumeTutorial();
    expect(again).toMatchObject({ phase: 'module', replay: true });
    await finishTutorialLearn(again);
    expect(await getDb().cards.count()).toBe(cards.length);
  });

  it('gives no cards and no streak when it is skipped', async () => {
    const s = await finishTutorial(await startOrResumeTutorial(), { skipped: true });
    expect(s).toMatchObject({ phase: 'done' });
    expect(s.doneAt).toBeUndefined();
    expect(await getDb().cards.count()).toBe(0);
  });

  it('sits between the overview and the rest of the tour, which goes on where it was at the next start', async () => {
    const at = TOUR_STEPS.findIndex((s) => s.id === 'tutorial');
    expect(TOUR_STEPS[at]).toMatchObject({ act: 2, open: { name: 'tutorial' } });
    expect(TOUR_STEPS[at - 1]!.act).toBe(1);
    expect(TOUR_STEPS[at + 1]!.act).toBe(3);
    await startTour();
    for (let i = 0; i < at; i++) await nextTourStep();
    await resumeTourAfterTutorial();
    expect(getTour()).toMatchObject({ active: true, step: at + 1 });
    resetTourForTests();
    expect(await loadTour()).toMatchObject({ active: true, step: at + 1 });
  });

  it('1.20.2: shows the rest of the app as eight stations, each of which can be shown again by itself', async () => {
    const { STATIONS, tourRange } = await import('./tour/steps');
    const { startTourPart } = await import('./tour/tourState');
    const act3 = TOUR_STEPS.filter((s) => s.act === 3);
    expect([...new Set(act3.map((s) => s.station))]).toEqual([1, 2, 3, 4, 5, 6, 7, 8]);
    expect(STATIONS.map((s) => s.n)).toEqual([1, 2, 3, 4, 5, 6, 7, 8]);
    for (const s of [...act3.map((x) => x.ja), ...STATIONS.map((x) => x.ja)]) expect(KANJI.test(bare(s)), s).toBe(false);
    // Every station is one unbroken run of steps, and the very last step (start the first module) is not replayed.
    let covered = 0;
    for (const st of STATIONS) {
      const r = tourRange({ station: st.n });
      expect(r.until).toBeGreaterThan(r.from);
      expect(TOUR_STEPS.slice(r.from, r.until).every((s) => s.station === st.n && s.id !== 'start')).toBe(true);
      covered += r.until - r.from;
    }
    expect(covered).toBe(act3.length - 1);
    expect(tourRange({ act: 1 })).toEqual({ from: 0, until: 4 });

    const r = tourRange({ station: 6 });
    await startTourPart(r);
    expect(getTour()).toMatchObject({ active: true, step: r.from, again: true });
    for (let i = r.from; i < r.until - 1; i++) await nextTourStep();
    expect(getTour().active).toBe(true);
    await nextTourStep();
    expect(getTour()).toMatchObject({ active: false, skipped: false });
    expect(getTour().until).toBeUndefined();
  });

  it('1.20.3: every bubble is short – at most two sentences and 64 characters without the readings', async () => {
    const { ALL_MARKS } = await import('./tour/tutorial');
    for (const m of [...TOUR_STEPS.map((s) => ({ key: s.id, ja: s.ja })), ...ALL_MARKS()]) {
      const bare = m.ja.replace(/\{([^|}]+)\|[^}]+\}/g, '$1');
      expect(bare.length, `${m.key}: ${bare}`).toBeLessThanOrEqual(64);
      expect((bare.match(/。/g) ?? []).length, `${m.key}: ${bare}`).toBeLessThanOrEqual(2);
    }
  });

  it('1.20.6: a bubble breaks its lines between clauses, and every clause keeps its furigana markup whole', async () => {
    const { clauses } = await import('./ui/tour/Spotlight');
    const { ALL_MARKS } = await import('./tour/tutorial');
    expect(clauses('{下|した}のタブは４つ。あとでひとつずつ{案内|あんない}するね。')).toEqual(['{下|した}のタブは４つ。', 'あとでひとつずつ{案内|あんない}するね。']);
    for (const m of [...TOUR_STEPS.map((s) => s.ja), ...ALL_MARKS().map((x) => x.ja)]) {
      expect(clauses(m).join('')).toBe(m);
      for (const c of clauses(m)) expect((c.match(/\{/g) ?? []).length, c).toBe((c.match(/\}/g) ?? []).length);
      // A clause fits on one line of the bubble on a narrow phone: under 16 full-width characters (a Latin letter is about half).
      for (const c of clauses(m)) {
        const bare = c.replace(/\{([^|}]+)\|[^}]+\}/g, '$1');
        expect([...bare].reduce((n, ch) => n + (ch.charCodeAt(0) < 0x2000 ? 0.55 : 1), 0), bare).toBeLessThan(15.9);
      }
    }
  });
});
