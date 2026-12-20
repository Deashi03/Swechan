import { beforeEach, describe, expect, it, vi } from 'vitest';
import { goBack, leaveTo, navigate, resetTrailForTests } from './router';

/** 1.16 (etapp 2): the back arrow returns to the page the learner came from. */
describe('goBack', () => {
  beforeEach(() => { history.replaceState(null, '', '#/'); resetTrailForTests(); });

  it('goes back in history when the previous page is known', () => {
    const back = vi.spyOn(history, 'back').mockImplementation(() => {});
    navigate({ name: 'system', id: 'universitet' });
    goBack({ name: 'explore' });
    expect(back).toHaveBeenCalledTimes(1);
    expect(location.hash).toBe('#/courses/universitet');
    back.mockRestore();
  });

  it('uses the fallback when there is no page behind', () => {
    const back = vi.spyOn(history, 'back').mockImplementation(() => {});
    goBack({ name: 'explore' });
    expect(back).not.toHaveBeenCalled();
    expect(location.hash).toBe('#/explore');
    back.mockRestore();
  });

  it('uses the fallback after a tab switch and never reopens a session', () => {
    const back = vi.spyOn(history, 'back').mockImplementation(() => {});
    navigate({ name: 'module', id: 'm.x' }, { viaTab: true });
    goBack({ name: 'explore' });
    expect(location.hash).toBe('#/explore');
    const go = vi.spyOn(history, 'go').mockImplementation(() => {});
    navigate({ name: 'reviewSession', mode: 'daily' });
    navigate({ name: 'review' });
    goBack({ name: 'home' });
    // 1.20.9: Hem lies behind in the history, so the arrow goes back to it instead of putting it on top.
    expect(go).toHaveBeenCalledWith(-3);
    expect(back).not.toHaveBeenCalled();
    back.mockRestore();
    go.mockRestore();
  });
});

/** 1.20.9 (produktägaren: tillbaka-knappen gick ibland runt i en loop): the rules in ARCHITECTURE.md beslut 69. */
describe('the ways back never loop', () => {
  beforeEach(() => { history.replaceState(null, '', '#/'); resetTrailForTests(); });
  const settle = () => new Promise((r) => setTimeout(r, 30));
  const cat = { name: 'explore', categoryId: 'R06-A03' } as const;
  const mod = { name: 'module', id: 'm.x' } as const;

  it('leaving a session never leaves it behind, so back from the module goes on to where the learner came from', async () => {
    navigate({ name: 'studyPath', id: 'samhalle' });
    navigate({ name: 'learn', id: 'm.x' });
    leaveTo(mod); // the cross in the session
    expect(location.hash).toBe('#/module/m.x');
    goBack(cat);
    await settle();
    expect(location.hash).toBe('#/courses/universitet/stig/samhalle');
  });

  it('the fallback takes the place of the page, so the arrow can never come back to it (the loop from the recording)', async () => {
    // The module page with an exercise session behind it (an old history entry, or a session left the old way).
    navigate({ name: 'learn', id: 'm.x' });
    navigate(mod);
    goBack(cat);
    await settle();
    expect(location.hash).toBe('#/explore/R06-A03');
    goBack({ name: 'explore' });
    await settle();
    expect(location.hash).not.toBe('#/module/m.x');
    for (let i = 0; i < 4; i += 1) { goBack({ name: 'explore' }); await settle(); }
    expect(location.hash).not.toBe('#/module/m.x');
  });

  it('the fallback goes back to the page above when it lies behind in the history', async () => {
    navigate(cat);
    navigate({ name: 'learn', id: 'm.x' });
    navigate(mod);
    goBack(cat);
    await settle();
    expect(location.hash).toBe('#/explore/R06-A03');
    expect(history.state).toMatchObject({ idx: 1 });
  });

  it('leaveTo goes back when the target is the page behind the session', async () => {
    navigate(mod);
    navigate({ name: 'learn', id: 'm.x' });
    leaveTo(mod);
    await settle();
    expect(location.hash).toBe('#/module/m.x');
    expect(history.state).toMatchObject({ idx: 1 });
  });
});
