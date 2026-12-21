import { describe, expect, it } from 'vitest';
import { wordOfTheDay } from './wordOfTheDay';

describe('word of the day (1.20.13)', () => {
  it('is god jul on julafton, every year', () => {
    expect(wordOfTheDay('2026-12-24')?.sense.id).toBe('s.god-jul.1');
    expect(wordOfTheDay('2027-12-24')?.sense.id).toBe('s.god-jul.1');
  });
  it('is picked from the dictionary on other days, the same all day', () => {
    expect(wordOfTheDay('2026-12-23')).toBeDefined();
    expect(wordOfTheDay('2026-12-23')?.sense.id).toBe(wordOfTheDay('2026-12-23')?.sense.id);
  });
});
