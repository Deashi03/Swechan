import { describe, expect, it } from 'vitest';
import { paneOf } from './ui/app/tabActive';

describe('1.18.3: varma flikar', () => {
  it('keeps only the first page of each tab', () => {
    expect(paneOf({ name: 'home' })).toBe('home');
    expect(paneOf({ name: 'explore' })).toBe('explore');
    expect(paneOf({ name: 'explore', categoryId: 'c' })).toBeNull();
    expect(paneOf({ name: 'review' })).toBe('review');
    expect(paneOf({ name: 'dictionary' })).toBe('dictionary');
    expect(paneOf({ name: 'dictionary', entryId: 'e' })).toBeNull();
    expect(paneOf({ name: 'dictionary', tab: 'saved' })).toBeNull();
    expect(paneOf({ name: 'module', id: 'm.x' })).toBeNull();
  });
});
