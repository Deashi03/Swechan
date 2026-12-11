import { act, render, screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';
import { emit } from '../../feedback/events';
import { Avatar } from './Avatar';
import { AVATARS, TOGETHER, homeMoment, markHomeMoment, nextTogether, pickTogether, readHomeMemory, type HomeMemory } from './moments';

const none: HomeMemory = { waved: null, night: null, freeze: null, freezeShown: null };

describe('avatar files', () => {
  it('every animation has a strip and a still image, and a time list inside the strip', () => {
    for (const [name, info] of Object.entries(AVATARS)) {
      expect(fs.existsSync(path.resolve('public/avatar', `${name}.still.webp`)), name).toBe(true);
      if (info.frames > 1) expect(fs.existsSync(path.resolve('public/avatar', `${name}.webp`)), name).toBe(true);
      for (const [frame, ms] of info.seq) { expect(frame).toBeLessThan(info.frames); expect(ms).toBeGreaterThanOrEqual(0); }
    }
  });
  it('figures have the same canvas in all single-figure files', () => {
    const singles = Object.entries(AVATARS).filter(([n]) => !n.startsWith('tillsammans') && n !== 'jonathan-valkommen');
    for (const [, info] of singles) expect([info.w, info.h]).toEqual([256, 276]);
  });
});

describe('pickTogether', () => {
  it('never repeats the last animation', () => {
    for (const last of TOGETHER) for (const r of [0, 0.3, 0.5, 0.99, 1]) expect(pickTogether(last, r)).not.toBe(last);
  });
  it('can pick any of the three the first time', () => {
    expect(new Set([0, 0.4, 0.9].map((r) => pickTogether(null, r))).size).toBe(3);
  });
  it('remembers the choice between passes', () => {
    localStorage.clear();
    let prev: string | null = null;
    for (let i = 0; i < 12; i++) { const n = nextTogether(); expect(n).not.toBe(prev); prev = n; }
  });
});

describe('homeMoment', () => {
  it('waves at the first opening of the day and then stands still', () => {
    expect(homeMoment('2026-12-11', 9, false, none)).toMatchObject({ name: 'jonathan-vinkar', play: true });
    expect(homeMoment('2026-12-11', 9, false, { ...none, waved: '2026-12-11' })).toEqual({ name: 'jonathan', play: false });
    expect(homeMoment('2026-12-12', 9, false, { ...none, waved: '2026-12-11' }).name).toBe('jonathan-vinkar');
  });
  it('says good night once, after 21 when the day is done', () => {
    const m = { ...none, waved: '2026-12-11' };
    expect(homeMoment('2026-12-11', 21, true, m).name).toBe('jonathan-god-natt');
    expect(homeMoment('2026-12-11', 20, true, m).name).toBe('jonathan');
    expect(homeMoment('2026-12-11', 22, false, m).name).toBe('jonathan');
    expect(homeMoment('2026-12-11', 22, true, { ...m, night: '2026-12-11' }).name).toBe('jonathan');
  });
  it('cheers the learner on once when a freeze has saved the streak', () => {
    localStorage.clear();
    emit({ type: 'streak_freeze_used', date: '2026-12-10' });
    const first = homeMoment('2026-12-11', 9, false, readHomeMemory());
    expect(first.name).toBe('jonathan-peppar');
    markHomeMoment(first, '2026-12-11');
    expect(homeMoment('2026-12-11', 9, false, readHomeMemory()).name).toBe('jonathan');
  });
});

describe('Avatar', () => {
  let loaded: (() => void)[] = [];
  beforeEach(() => {
    loaded = [];
    vi.useFakeTimers();
    vi.stubGlobal('Image', class { onload: (() => void) | null = null; onerror: (() => void) | null = null; set src(_: string) { loaded.push(() => this.onload?.()); } });
    document.documentElement.className = 'full-motion';
  });
  afterEach(() => { vi.useRealTimers(); vi.unstubAllGlobals(); document.documentElement.className = ''; });

  it('shows the still image until the strip is loaded, plays once and stops on the last frame', () => {
    const onEnd = vi.fn();
    render(<Avatar name="jonathan-stolt" size={138} label="Jonathan är stolt" onEnd={onEnd} />);
    const el = screen.getByRole('img', { name: 'Jonathan är stolt' });
    expect(el.style.backgroundImage).toContain('jonathan-stolt.still.webp');
    expect(el.style.width).toBe('128px');
    act(() => { loaded.forEach((f) => f()); vi.advanceTimersByTime(0); });
    expect(el.dataset.playing).toBe('true');
    expect(el.style.backgroundImage).toContain('jonathan-stolt.webp');
    act(() => { vi.advanceTimersByTime(60000); });
    const last = AVATARS['jonathan-stolt'].seq.at(-1)![0]!;
    expect(el.style.backgroundPosition).toMatch(new RegExp(`^${(last / (AVATARS['jonathan-stolt'].frames - 1)) * 100}% 0`));
    expect(onEnd).toHaveBeenCalledTimes(1);
  });

  it('with reduced motion only the still image is shown and nothing is fetched', () => {
    document.documentElement.className = 'reduce-motion';
    render(<Avatar name="jonathan-skylt" size={118} label="Skylt" text="20" />);
    expect(loaded).toHaveLength(0);
    expect(screen.getByRole('img', { name: 'Skylt' }).dataset.playing).toBe('false');
    expect(screen.getByText('20')).toBeInTheDocument();
  });

  it('the number is written on the sign only when the sign is up', () => {
    render(<Avatar name="jonathan-skylt" size={118} label="Skylt" text="10" />);
    act(() => { loaded.forEach((f) => f()); vi.advanceTimersByTime(0); });
    expect(screen.queryByText('10')).toBeNull();
    act(() => { vi.advanceTimersByTime(2500); });
    expect(screen.getByText('10')).toBeInTheDocument();
  });
});
