import { addDays, dateRange, diffDays, toStudyDate, weekOf } from './date';

describe('study dates', () => {
  it('uses the given time zone to determine the study date', () => {
    const instant = new Date('2026-03-01T23:30:00Z');
    expect(toStudyDate(instant, 'Europe/Stockholm', 0)).toBe('2026-03-02');
    expect(toStudyDate(instant, 'Asia/Tokyo', 0)).toBe('2026-03-02');
    expect(toStudyDate(instant, 'America/New_York', 0)).toBe('2026-03-01');
  });
  it('1.17 (D4): the study day starts at 03:00 local time', () => {
    // 00:30 in Stockholm on 2 March still belongs to 1 March; 03:00 starts 2 March.
    expect(toStudyDate(new Date('2026-03-01T23:30:00Z'), 'Europe/Stockholm')).toBe('2026-03-01');
    expect(toStudyDate(new Date('2026-03-02T01:59:00Z'), 'Europe/Stockholm')).toBe('2026-03-01');
    expect(toStudyDate(new Date('2026-03-02T02:00:00Z'), 'Europe/Stockholm')).toBe('2026-03-02');
    expect(toStudyDate(new Date('2026-03-01T23:30:00Z'), 'Asia/Tokyo')).toBe('2026-03-02');
  });
  it('1.17 (D4): the 03:00 boundary holds on the nights the clocks change', () => {
    // Spring forward (29 March 02:00 CET → 03:00 CEST): 01:30 CET is still the 28th, 03:00 CEST starts the 29th.
    expect(toStudyDate(new Date('2026-03-29T00:30:00Z'), 'Europe/Stockholm')).toBe('2026-03-28');
    expect(toStudyDate(new Date('2026-03-29T01:00:00Z'), 'Europe/Stockholm')).toBe('2026-03-29');
    // Fall back (25 October 03:00 CEST → 02:00 CET): 02:59 CET is still the 24th, 03:00 CET starts the 25th.
    expect(toStudyDate(new Date('2026-10-25T01:59:00Z'), 'Europe/Stockholm')).toBe('2026-10-24');
    expect(toStudyDate(new Date('2026-10-25T02:00:00Z'), 'Europe/Stockholm')).toBe('2026-10-25');
  });
  it('is unaffected by DST transitions', () => {
    expect(addDays('2026-03-28', 1)).toBe('2026-03-29');
    expect(addDays('2026-03-29', 1)).toBe('2026-03-30');
    expect(addDays('2026-10-25', 1)).toBe('2026-10-26');
    expect(diffDays('2026-03-28', '2026-03-30')).toBe(2);
    expect(dateRange('2026-10-24', '2026-10-26')).toEqual(['2026-10-24', '2026-10-25', '2026-10-26']);
  });
  it('local midnight in Stockholm across DST gives consecutive dates', () => {
    expect(toStudyDate(new Date('2026-03-28T23:30:00Z'), 'Europe/Stockholm', 0)).toBe('2026-03-29');
    expect(toStudyDate(new Date('2026-03-29T22:30:00Z'), 'Europe/Stockholm', 0)).toBe('2026-03-30');
  });
  it('returns Monday-based weeks', () => {
    expect(weekOf('2026-11-04')[0]).toBe('2026-11-02');
    expect(weekOf('2026-11-08')[6]).toBe('2026-11-08');
  });
});
