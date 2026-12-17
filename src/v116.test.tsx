/**
 * 1.16: the drawn stig for a list of modules, Urara's hop (förslag 2A) and the remembered live queries.
 */
import { act, render, screen, waitFor } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { getContent } from './content/repository';
import { loadTrackPath } from './content/trackPathRuntime';
import { HOP } from './feedback/fx';
import { perf, perfSummary, resetPerf, markNavigation } from './dev/perfMeter';
import { setupTestEnv } from './test/helpers';
import { clearLiveCache, useCachedLiveQuery } from './ui/app/hooks';
import { StigView } from './ui/home/StigView';
import { homeStigar } from './ui/home/stigar';

describe('1.16: stigar', () => {
  beforeEach(async () => { await setupTestEnv(); clearLiveCache(); });

  it('the three stigar: Vardagssvenska, Grundsvenska and Universitet share every module exactly once', async () => {
    const path = await loadTrackPath();
    const st = homeStigar(path);
    expect(st.map((s) => s.titleSv)).toEqual(['Vardagssvenska', 'Grundsvenska', 'Universitet']);
    const all = st.flatMap((s) => s.ids);
    expect(new Set(all).size).toBe(all.length);
    expect(all.length).toBe(path.modulesOf('vardag').length + path.modulesOf('universitet').length);
  });

  it('a drawn stig shows finished modules, marks the next one, and draws more on request', async () => {
    const path = await loadTrackPath();
    const ids = path.modulesOfPath('studiesvenska').filter((id) => getContent().getModule(id));
    const done = new Set(ids.slice(0, 5));
    render(<StigView path={path} ids={ids} done={done} tone="grund" title="Grundsvenska" newWordsOf={() => 5} />);
    const stig = screen.getByRole('region', { name: 'Stigen' });
    expect(stig.querySelectorAll('.path-step.done')).toHaveLength(3);
    expect(stig.querySelectorAll('.path-step.next')).toHaveLength(1);
    const before = stig.querySelectorAll('.path-step').length;
    act(() => { screen.getByRole('button', { name: /^Visa fler/ }).click(); });
    expect(stig.querySelectorAll('.path-step').length).toBeGreaterThan(before);
    act(() => { screen.getByRole('button', { name: /^Visa tidigare/ }).click(); });
    expect(stig.querySelectorAll('.path-step.done')).toHaveLength(5);
  });

  it('Urara hops once from the module just finished: the scene starts, lands and ends', async () => {
    vi.useFakeTimers();
    try {
      const path = await vi.waitFor(() => loadTrackPath());
      const ids = path.modulesOfPath('studiesvenska').filter((id) => getContent().getModule(id));
      const onStart = vi.fn(), onLand = vi.fn();
      const { container } = render(<StigView path={path} ids={ids} done={new Set(ids.slice(0, 2))} tone="grund" newWordsOf={() => 5} hop={{ from: ids[1]!, onStart, onLand }} />);
      expect(onStart).toHaveBeenCalledTimes(1);
      expect(container.querySelector('.path-panel.hopping')).toBeTruthy();
      expect(container.querySelector('.path-step.hop-from.done')).toBeTruthy();
      expect(container.querySelector('.path-step.hop-to.next .hop-body')).toBeTruthy();
      act(() => { vi.advanceTimersByTime(HOP.land * 1000 + 5); });
      expect(onLand).toHaveBeenCalledTimes(1);
      act(() => { vi.advanceTimersByTime(1000); });
      expect(container.querySelector('.path-panel.hopping')).toBeNull();
    } finally { vi.useRealTimers(); }
  });
});

describe('1.16: remembered live queries and the meter', () => {
  it('a screen opened again starts with the latest answer', async () => {
    clearLiveCache();
    let value = 1;
    function Probe() { const v = useCachedLiveQuery('probe', async () => value, []); return <p>{v === undefined ? 'tom' : `v${v}`}</p>; }
    const first = render(<Probe />);
    expect(first.container.textContent).toBe('tom');
    await screen.findByText('v1');
    first.unmount();
    value = 2;
    const second = render(<Probe />);
    expect(second.container.textContent).toBe('v1');
    await waitFor(() => expect(second.container.textContent).toBe('v2'));
  });

  it('the meter records page changes', async () => {
    resetPerf();
    markNavigation('/stats');
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 0))));
    expect(perf.navs).toHaveLength(1);
    expect(perf.navs[0]!.to).toBe('/stats');
    expect(perfSummary().navCount).toBe(1);
  });
});
