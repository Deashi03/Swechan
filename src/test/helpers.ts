import { setClockForTests } from '../lib/clock';
import { setSchedulerForTests, FsrsScheduler } from '../repetition/fsrsScheduler';
import { resetDbForTests } from '../storage/db';
import { updateSettings } from '../storage/settings';

/** Fresh DB, deterministic scheduler, fixed time zone, controllable clock. */
export async function setupTestEnv(startIso = '2026-03-02T09:00:00+01:00') {
  await resetDbForTests();
  setSchedulerForTests(new FsrsScheduler({ fuzz: false }));
  let current = new Date(startIso);
  setClockForTests(() => current);
  // 1.6: the default cap is 250; the tests keep the old cap of 25 so that "more due than the cap" stays cheap to set up.
  await updateSettings({ timeZone: 'Europe/Stockholm', dailyReviewCount: 25 });
  return {
    now: () => current,
    set: (iso: string) => { current = new Date(iso); },
    advanceDays: (n: number) => { current = new Date(current.getTime() + n * 86_400_000); },
  };
}

/**
 * 1.6 (etapp 2): runs step 1 of a module through all its day parts (each answered right on the first try).
 * The parts before the last are completed; the last part's session is left finished but not completed, so
 * the caller decides when `completeStep(id, 'learn')` runs. The ten-words-a-day wait is a UI rule only.
 */
export async function finishLearnAllParts(moduleId: string): Promise<void> {
  const { advanceLearnSession, isLearnSessionDone } = await import('../learning/learnPlan');
  const { completeStep, getModuleProgress, saveLearnState, startOrResumeLearn } = await import('../modules/moduleService');
  for (;;) {
    let s = await startOrResumeLearn(moduleId);
    while (!isLearnSessionDone(s)) s = advanceLearnSession(s, s.plan[s.index]!.kind === 'intro' ? 'seen' : 'first');
    await saveLearnState(moduleId, s);
    const lp = (await getModuleProgress(moduleId))?.learnParts;
    if (!lp || lp.index >= lp.parts.length - 1) return;
    await completeStep(moduleId, 'learn');
  }
}
