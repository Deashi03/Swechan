/**
 * 1.18 del 1 (planen "Plan: rättningar efter 1.17.2"): one card for the day with one button, Dagens ord that
 * turns, the way back to the stig after a module, and the measurement report.
 */
import { cleanup, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { loadTrackPath } from './content/trackPathRuntime';
import { getContent } from './content/repository';
import { setupTestEnv } from './test/helpers';
import { clearLiveCache } from './ui/app/hooks';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { homeStigar, stigRouteFor } from './ui/home/stigar';
import { Home } from './ui/screens/Home';
import { measureNav, measureReport, startMeasuring } from './dev/measure';

describe('1.18 del 1: startsidan', () => {
  beforeEach(async () => { await setupTestEnv(); clearLiveCache(); localStorage.clear(); });
  afterEach(async () => { cleanup(); await new Promise((r) => setTimeout(r, 300)); });

  it('has one card for the day, the module and the review side by side, and no time estimate or "I morgon"', async () => {
    const { container } = render(<DictionarySheetProvider><Home /></DictionarySheetProvider>);
    await screen.findByText(/Dagens modul/, {}, { timeout: 4000 });
    expect(container.querySelectorAll('.day-card')).toHaveLength(1);
    // 1.18.1: two equal parts; on the first day only the module has a button (no words to review yet).
    expect(container.querySelectorAll('.day-card .day-part')).toHaveLength(2);
    for (const part of container.querySelectorAll('.day-card .day-part')) expect(part.querySelectorAll('.today-go').length).toBeLessThanOrEqual(1);
    expect(container.querySelector('.day-part[data-state="open"] .today-go')).toBeTruthy();
    expect(container.textContent).not.toMatch(/Samtalsövning/);
    expect(container.textContent).not.toMatch(/ungefär \d+ min|I morgon:|En av dem räcker/);
  });

  it('Dagens ord turns over to the Japanese', async () => {
    render(<DictionarySheetProvider><Home /></DictionarySheetProvider>);
    const card = await screen.findByRole('button', { name: /^Dagens ord: .*Vänd kortet$/ }, { timeout: 3000 });
    fireEvent.click(card);
    expect(card.getAttribute('aria-pressed')).toBe('true');
    expect(await screen.findByRole('button', { name: 'Öppna i ordboken' })).toBeTruthy();
  });
});

describe('1.18 del 1: tillbaka till stigen', () => {
  beforeEach(() => localStorage.clear());
  it('a Vardagssvenska or Grundsvenska module opens Kurser with its stig chosen, a university module its stig', async () => {
    const path = await vi.waitFor(() => loadTrackPath());
    const [vardag, grund] = homeStigar(path);
    expect(stigRouteFor(path, vardag!.ids[3]!)).toEqual({ name: 'explore' });
    expect(localStorage.getItem('swechan.homeStig')).toBe('vardag');
    stigRouteFor(path, grund!.ids[1]!);
    expect(localStorage.getItem('swechan.homeStig')).toBe(grund!.id);
    const up = path.universityPaths().find((p) => !p.standalone)!;
    const mod = path.modulesOfPath(up.id).find((id) => getContent().getModule(id))!;
    // 1.18.1: Universitet is in Kurser, on the module's page.
    expect(stigRouteFor(path, mod)).toEqual({ name: 'explore' });
    expect(localStorage.getItem('swechan.homeStig')).toBe('universitet');
    expect(localStorage.getItem('swechan.uniPage')).toBe(up.id);
  });
});

describe('1.18 del 1: mätrapporten', () => {
  it('collects page changes per page and writes a report', async () => {
    startMeasuring('test', () => ({ asked: 3, started: 2, retried: 1, lost: 0 }));
    measureNav('/review', 120); measureNav('/review', 80); measureNav('/explore', 40);
    const text = await measureReport({ 'Klara moduler': 4 });
    expect(text).toContain('Klara moduler: 4');
    expect(text).toMatch(/review \| 2 \| /);
    expect(text).toContain('Uppläsning: 3 begärda, 2 startade, 1 omförsök, 0 uteblev');
  });
});
