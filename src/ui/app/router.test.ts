import { beforeEach, describe, expect, it, vi } from 'vitest';
import { goBack, navigate, resetTrailForTests } from './router';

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
    navigate({ name: 'reviewSession', mode: 'daily' });
    navigate({ name: 'review' });
    goBack({ name: 'home' });
    expect(location.hash).toBe('#/');
    expect(back).not.toHaveBeenCalled();
    back.mockRestore();
  });
});
