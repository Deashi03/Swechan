import { beforeEach, describe, expect, it } from 'vitest';
import { getContent } from './content/repository';
import { generateExercise } from './learning/exercises/generate';
import { isLearnSessionDone, advanceLearnSession } from './learning/learnPlan';
import { getDb, getMeta } from './storage/db';
import { setupTestEnv } from './test/helpers';
import { TOUR_STEPS } from './tour/steps';
import { getTour, loadTour, nextTourStep, pauseTourForLater, resetTourForTests, resumeTourAfterTutorial, startTour } from './tour/tourState';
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

  it('sits between the overview and the rest of the tour, which can wait until the next start', async () => {
    const at = TOUR_STEPS.findIndex((s) => s.id === 'tutorial');
    expect(TOUR_STEPS[at]).toMatchObject({ act: 2, open: { name: 'tutorial' } });
    expect(TOUR_STEPS[at - 1]!.act).toBe(1);
    expect(TOUR_STEPS[at + 1]!.act).toBe(3);
    await startTour();
    for (let i = 0; i < at; i++) await nextTourStep();
    await resumeTourAfterTutorial();
    expect(getTour()).toMatchObject({ active: true, step: at + 1 });
    await pauseTourForLater();
    expect(getTour()).toMatchObject({ paused: true, step: at + 1 });
    resetTourForTests();
    expect(await loadTour()).toMatchObject({ active: true, paused: false, step: at + 1 });
  });
});
