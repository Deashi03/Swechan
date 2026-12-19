/**
 * 1.17 del 2 (planen "Plan för Swechan 1.17", punkt 1, 2, 3, 9, 10 och välkomsten): startsidan som dagens rutin,
 * Uraras meny, stigarna i Kurser, den dagliga hälsningen från kl. 03.00 och temabilder från ordkorten.
 */
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { sessionConfig } from './config/appConfig';
import { getContent } from './content/repository';
import { toStudyDate } from './lib/date';
import { setupTestEnv } from './test/helpers';
import { clearLiveCache } from './ui/app/hooks';
import { TABS } from './ui/app/tabSlide';
import { artFor } from './ui/art/Art';
import { themeWordFor } from './ui/art/themeWord';
import { greetingDue, markGreeted } from './ui/avatar/greeting';
import { DictionarySheetProvider } from './ui/dictionary/DictionarySheet';
import { Home } from './ui/screens/Home';
import { UraraPage } from './ui/home/UraraMenu';
import { SystemsOverview } from './ui/screens/Courses';

describe('1.17 del 2: startsidan', () => {
  beforeEach(async () => { await setupTestEnv(); clearLiveCache(); localStorage.clear(); });
  // Let the home screen's database work finish before the next test closes the database.
  afterEach(async () => { cleanup(); await new Promise((r) => setTimeout(r, 300)); });

  it('shows the day as two cards – review and module – with no stig, and Urara opens her menu', async () => {
    const { container } = render(<DictionarySheetProvider><Home /></DictionarySheetProvider>);
    await screen.findByRole('heading', { name: 'Dagens repetition' });
    await screen.findByText('Dagens modul', { exact: false });
    expect(screen.getAllByRole('button', { name: 'Börja' }).length).toBeGreaterThan(0);
    expect(container.querySelector('.path-panel')).toBeNull();
    expect(container.querySelector('.system-bars')).toBeNull();
    expect(screen.queryByRole('link', { name: 'Inställningar' })).toBeNull();
    // 1.18.8 (val 9): her face opens her own page.
    fireEvent.click(screen.getByRole('button', { name: /^Uraras sida/ }));
    expect(location.hash).toBe('#/urara');
  });

  it('1.18.8: Urara\'s page has her picture, three numbers and one list with the backup in it', async () => {
    render(<UraraPage />);
    const menu = await screen.findByRole('list', { name: 'Uraras meny' });
    expect([...menu.querySelectorAll('strong')].map((s) => s.textContent)).toEqual(['Mina listor', 'Statistik', 'Prov, kistor och pokaler', 'Säkerhetskopia', 'Inställningar', 'Hjälp']); // 1.20.2: Hjälp
    expect(screen.getByRole('img', { name: 'Uraras profilbild' })).toBeTruthy();
    expect(screen.getByRole('list', { name: 'Dina siffror' }).textContent).toContain('inlärda ord');
    expect(screen.getAllByText('Urara').length).toBe(1);
  });

  it('the tab bar is Hem, Kurser, Repetition, Ordbok (D2)', () => {
    expect(TABS.map((t) => t.label)).toEqual(['Hem', 'Kurser', 'Repetition', 'Ordbok']);
  });
});

describe('1.17 del 2: stigarna i Kurser', () => {
  beforeEach(async () => { await setupTestEnv(); clearLiveCache(); localStorage.clear(); });

  it('Kurser draws Vardagssvenska with Urara; Grundsvenska is a button away; Universitet opens its view', async () => {
    const { container } = render(<SystemsOverview />);
    await screen.findByRole('region', { name: 'Stigen' });
    expect(container.querySelector('.path-urara')).toBeTruthy();
    fireEvent.click(screen.getByRole('button', { name: /^Grundsvenska/ }));
    await waitFor(() => expect(container.querySelector('.path-panel.tone-grund')).toBeTruthy());
    expect(localStorage.getItem('swechan.homeStig')).toBe('studiesvenska');
    // 1.18.1: Universitet opens in place, under the same three buttons.
    fireEvent.click(screen.getByRole('button', { name: /^Universitet/ }));
    expect(await screen.findByRole('tablist', { name: 'Universitetets stigar' })).toBeTruthy();
    expect(screen.getByRole('button', { name: /^Vardagssvenska/ })).toBeTruthy();
  });
});

describe('1.17 del 2: den dagliga hälsningen och studiedagen (D4)', () => {
  beforeEach(() => localStorage.clear());

  it('greets once per study day; the study day starts at 03:00', () => {
    expect(sessionConfig.dayStartHour).toBe(3);
    expect(greetingDue('2026-12-17')).toBe(true);
    markGreeted('2026-12-17');
    expect(greetingDue('2026-12-17')).toBe(false);
    expect(greetingDue('2026-12-18')).toBe(true);
    // 02:30 in Stockholm is still yesterday; 03:00 is a new day, and a new greeting.
    expect(toStudyDate(new Date('2026-12-18T01:30:00Z'), 'Europe/Stockholm')).toBe('2026-12-17');
    expect(toStudyDate(new Date('2026-12-18T02:00:00Z'), 'Europe/Stockholm')).toBe('2026-12-18');
  });
});

describe('1.17 del 2: temabilder från ordkorten (punkt 2)', () => {
  beforeEach(async () => { await setupTestEnv(); });

  it('almost every module without a theme picture borrows one of its own words, preferring the word in the title', () => {
    const mods = getContent().modules.filter((m) => !artFor(m.id));
    expect(mods.length).toBeGreaterThan(1000);
    const borrowed = mods.filter((m) => themeWordFor(m.id));
    expect(mods.length - borrowed.length).toBeLessThan(10);
    for (const m of borrowed) expect(m.words.map((w) => w.senseId)).toContain(themeWordFor(m.id)!.senseId);
    const sol = mods.find((m) => m.titleSv === 'Sol och solsken');
    if (sol) expect(themeWordFor(sol.id)!.senseId).toMatch(/^s\.sol\./);
  });

});
