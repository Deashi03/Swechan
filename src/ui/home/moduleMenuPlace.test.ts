import { describe, expect, it } from 'vitest';
import { placeMenu } from './ModuleMenu';

/** 1.20.7 (produktägaren: modulens "Börja" hamnade utanför skärmen): the menu always fits above the tab bar. */
describe('placeMenu', () => {
  const area = { top: 12, bottom: 700 };
  const fits = (p: { top: number; maxH: number }, h: number) => {
    expect(p.top).toBeGreaterThanOrEqual(area.top);
    expect(p.top + Math.min(h, p.maxH)).toBeLessThanOrEqual(area.bottom);
  };

  it('goes below the module when there is room', () => {
    const p = placeMenu({ x: 200, y: 100, r: 32 }, 340, 300, 390, area);
    expect(p.top).toBe(142);
    fits(p, 300);
  });

  it('goes above the module when there is no room below', () => {
    const p = placeMenu({ x: 200, y: 600, r: 32 }, 340, 300, 390, area);
    expect(p.top).toBe(600 - 32 - 10 - 300);
    fits(p, 300);
  });

  it('never reaches under the tab bar, wherever the module is and however tall the menu is (large text)', () => {
    for (const y of [-50, 0, 40, 200, 350, 500, 690, 800]) {
      for (const h of [200, 420, 640, 688, 900, 1400]) {
        const p = placeMenu({ x: 200, y, r: 32 }, 340, h, 390, area);
        expect(p.maxH).toBe(area.bottom - area.top);
        fits(p, h);
      }
    }
  });

  it('stays inside the screen sideways', () => {
    for (const x of [0, 30, 195, 380, 500]) {
      const p = placeMenu({ x, y: 100, r: 32 }, 340, 300, 390, area);
      expect(p.left).toBeGreaterThanOrEqual(12);
      expect(p.left + 340).toBeLessThanOrEqual(390 - 12);
    }
  });
});
