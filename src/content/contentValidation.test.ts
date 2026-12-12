import { toolingRepository as getContent } from './tooling';
import { validateContent, visualMissingAllowed } from './validateContent';
import { allPlannedVisuals } from './visualPlan';
import { imageFor } from './images';

describe('content validation', () => {
  it('all bundled content passes schema and quality checks', () => {
    const repo = getContent();
    const issues = validateContent(repo);
    if (issues.length) console.error(issues.map((i) => `${i.where}: ${i.message}`).join('\n'));
    expect(issues).toEqual([]);
  });

  it('has at least three complete modules with 15–20 words, or ten words (tiomoduler, Studiesvenska 1.8)', () => {
    const repo = getContent();
    expect(repo.modules.length).toBeGreaterThanOrEqual(3);
    for (const m of repo.modules) {
      const n = m.words.length;
      expect(n === 10 || (n >= 15 && n <= 20), `${m.id}: ${n} ord`).toBe(true);
    }
  });

  it('every module word has a picture, animation or symbol – or is a text word, or waits in the manual track (kvalitetsplanen A5)', () => {
    const repo = getContent();
    const plan = allPlannedVisuals();
    const missing = repo.modules
      .flatMap((m) => m.words.map((w) => w.senseId))
      .filter((id) => !imageFor(id) && !visualMissingAllowed(id) && plan[id]?.kind !== 'text');
    expect(missing).toEqual([]);
    // no module word is planned as "none", and a word in the manual track really lacks a picture
    for (const m of repo.modules) for (const w of m.words) expect(allPlannedVisuals()[w.senseId]?.kind, w.senseId).not.toBe('none');
    for (const [id, p] of Object.entries(allPlannedVisuals())) if (p.status === 'manual') expect(imageFor(id), id).toBeUndefined();
    // a text word (function word, 1.8) never has a picture
    for (const [id, p] of Object.entries(plan)) if (p.kind === 'text') expect(imageFor(id), id).toBeUndefined();
  });
});
