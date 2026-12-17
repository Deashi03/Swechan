/**
 * Etapp 11c, del 3 – the home screen's path is Vardagssvenska only, straight (docs/TRACKS_PLAN_ETAPP11.md, avsnitt 7).
 * The order and the days are the same as on the two-sided path; only the university modules are left out.
 */
import { render, screen } from '@testing-library/react';
import { beforeEach, describe, expect, it } from 'vitest';
import configJson from './content/data/tracks/systems.json';
import orderJson from './content/data/tracks/order.json';
import { getContent } from './content/repository';
import { TrackConfig, TrackOrderFile, TrackPath } from './content/tracks';
import { pathWindow, type PathWindowInput } from './modules/pathWindow';
import { setupTestEnv } from './test/helpers';
import { PathView } from './ui/home/PathView';

const repo = getContent();
const path = new TrackPath(TrackConfig.parse(configJson), TrackOrderFile.parse(orderJson));
const V = path.modulesOf('vardag');
const U = path.modulesOf('universitet');
const base = (over: Partial<PathWindowInput> = {}): PathWindowInput => ({
  completed: [], current: V[0], currentDays: 1, queue: [], exists: (id) => !!repo.getModule(id), daysOf: () => 1, ...over,
});
const title = (id: string) => repo.getModule(id)!.titleSv;

describe('11c: the Vardagssvenska path', () => {
  it('on a Vardagssvenska day: today\'s module, then fifteen Vardagssvenska modules in order, every other day', () => {
    const steps = pathWindow(path, base({ only: 'vardag' }));
    expect(steps[0]).toMatchObject({ moduleId: V[0], state: 'current' });
    expect(steps.slice(1).map((s) => s.moduleId)).toEqual(V.slice(1, 16));
    expect(steps.every((s) => s.systemId === 'vardag')).toBe(true);
    // the days are those of the whole order: the university modules still take their days
    expect(steps.slice(1, 4).map((s) => s.inDays)).toEqual([2, 4, 6]);
    const all = pathWindow(path, base({ after: 40 }));
    for (const s of steps.slice(1)) expect(s.inDays).toBe(all.find((a) => a.moduleId === s.moduleId)!.inDays);
    expect(steps.some((s) => s.next)).toBe(false);
  });

  it('on a university day: today\'s module is not on the path, and the next Vardagssvenska module waits for tomorrow', () => {
    const completed = [V[0], U[0], V[1]].map((moduleId, i) => ({ moduleId: moduleId!, completedAt: 1000 + i }));
    const steps = pathWindow(path, base({ only: 'vardag', completed, current: U[1] }));
    expect(steps.map((s) => s.moduleId)).not.toContain(U[0]);
    expect(steps.map((s) => s.moduleId)).not.toContain(U[1]);
    expect(steps.slice(0, 2).map((s) => [s.moduleId, s.state])).toEqual([[V[0], 'done'], [V[1], 'done']]);
    expect(steps[2]).toMatchObject({ moduleId: V[2], state: 'upcoming', next: true, inDays: 1 });
    expect(steps.filter((s) => s.next)).toHaveLength(1);
    expect(steps.filter((s) => s.state === 'upcoming')).toHaveLength(15);
  });

  it('without `only` the path is unchanged (both systems taking turns)', () => {
    const steps = pathWindow(path, base());
    expect(steps.slice(1, 5).map((s) => s.moduleId)).toEqual([U[0], V[1], U[1], V[2]]);
    expect(steps.some((s) => s.next)).toBe(false);
  });
});

describe('11c: the path view with one system', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('shows Vardagssvenska only, and on a university day Urara waits at the next module', () => {
    const steps = pathWindow(path, base({ only: 'vardag', completed: [{ moduleId: V[0]!, completedAt: 1 }], current: U[0], after: 3 }));
    const { container } = render(<PathView path={path} steps={steps} only="vardag" newWordsOf={() => 10} />);
    expect(screen.getByRole('button', { name: new RegExp(`^${title(V[0]!)}, Vardagssvenska, klar$`) })).toBeTruthy();
    const next = screen.getByRole('button', { name: new RegExp(`^${title(V[1]!)}, Vardagssvenska, nästa på stigen, i morgon$`) });
    expect(next.getAttribute('aria-current')).toBeNull();
    expect(container.textContent).toContain('Nästa på stigen');
    expect(next.closest('li')!.querySelector('.path-urara')).toBeTruthy();
    expect(container.querySelector('.path-side.universitet')).toBeNull();
    expect(container.querySelectorAll('.path-step.universitet')).toHaveLength(0);
    // straight: every step in the middle
    const lefts = [...container.querySelectorAll<HTMLElement>('.path-step')].map((li) => li.style.left);
    expect(new Set(lefts)).toEqual(new Set(['50%']));
  });
});
