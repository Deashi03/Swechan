/**
 * 1.16: the drawn stig for a list of modules, Urara's hop (förslag 2A) and the remembered live queries.
 */
import { act, render, screen, waitFor } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { getContent } from './content/repository';
import { loadTrackPath } from './content/trackPathRuntime';
import { HOP, HOP_STAMP } from './feedback/fx';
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

  it('1.17 (punkt 1): the whole stig can be scrolled to its last module; only the part near the screen is drawn, no "Visa fler"', async () => {
    const path = await loadTrackPath();
    const ids = path.modulesOf('universitet').filter((id) => getContent().getModule(id));
    const done = new Set(ids.slice(0, 5));
    const { container } = render(<StigView path={path} ids={ids} done={done} tone="universitet" title="Universitet" newWordsOf={() => 5} />);
    const stig = screen.getByRole('region', { name: 'Stigen' });
    expect(screen.queryByRole('button', { name: /^Visa fler|^Visa tidigare/ })).toBeNull();
    expect(stig.querySelectorAll('.path-step.done').length).toBeGreaterThan(0);
    expect(stig.querySelectorAll('.path-step.next')).toHaveLength(1);
    const drawn = stig.querySelectorAll('.path-step').length;
    expect(drawn).toBeLessThan(40);
    // The canvas is as tall as the whole stig.
    const canvas = container.querySelector<HTMLElement>('.path-canvas')!;
    expect(parseInt(canvas.style.height, 10)).toBeGreaterThan(ids.length * 100);
    // Scroll to the top of the panel: the last module of the stig is drawn.
    const scroller = container.querySelector<HTMLElement>('.path-scroll')!;
    Object.defineProperty(scroller, 'clientHeight', { configurable: true, value: 500 });
    scroller.scrollTop = 0;
    await act(async () => { scroller.dispatchEvent(new Event('scroll')); await new Promise((r) => requestAnimationFrame(() => r(null))); });
    const last = getContent().getModule(ids[ids.length - 1]!)!;
    expect(stig.querySelector(`[aria-label^="${last.titleSv},"]`)).toBeTruthy();
    expect(stig.querySelectorAll('.path-step').length).toBeLessThan(40);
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
      act(() => { vi.advanceTimersByTime((HOP.land + HOP_STAMP) * 1000 + 5); /* 1.18: the stamp comes first */ });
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
