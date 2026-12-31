import { toolingRepository as getContent } from './tooling';
import { validateContent, visualMissingAllowed } from './validateContent';
import { allPlannedVisuals } from './visualPlan';
import { imageFor } from './images';
import { checkWantedWords } from './tools/wantedWords';

describe('content validation', () => {
  it('all bundled content passes schema and quality checks', () => {
    const repo = getContent();
    const issues = validateContent(repo);
    if (issues.length) console.error(issues.map((i) => `${i.where}: ${i.message}`).join('\n'));
    expect(issues).toEqual([]);
  });

  it('every word the learner asked for has a picture, an explanation, examples and ten practice sentences (1.21.3)', () => {
    const repo = getContent();
    expect(checkWantedWords(repo)).toEqual([]);
    // and the check does stop a word that lacks them
    expect(checkWantedWords(repo, ['s.vad.1'], {}, () => false).length).toBeGreaterThanOrEqual(4);
  });

  it('has at least three complete modules with 15–20 words, ten words (tiomoduler) or five words (Studiesvenska, etapp 11c)', () => {
    const repo = getContent();
    expect(repo.modules.length).toBeGreaterThanOrEqual(3);
    for (const m of repo.modules) {
      const n = m.words.length;
      const sv = m.categoryId.startsWith('R08-A07-');
      expect(sv ? n === 5 : n === 10 || (n >= 15 && n <= 20), `${m.id}: ${n} ord`).toBe(true);
    }
  });

  it('Studiesvenska: 56 five-word modules with two practice rounds, three examples per word and an 80–120-word text using all five words (etapp 11c)', async () => {
    const repo = getContent();
    const sv = repo.modules.filter((m) => m.categoryId.startsWith('R08-A07-'));
    expect(sv.length).toBe(56);
    await repo.ensureSenses(sv.flatMap((m) => m.words.map((w) => w.senseId)));
    for (const m of sv) {
      expect(m.practiceRounds, m.id).toBe(2);
      for (const w of m.words) expect(repo.getSense(w.senseId)?.sense.examples.length ?? 0, w.senseId).toBeGreaterThanOrEqual(3);
      const body = await repo.loadModuleBody(m.id);
      const n = body.reading.paragraphs.join(' ').split(/\s+/).filter((t) => /\p{L}/u.test(t)).length;
      expect(n >= 80 && n <= 120, `${m.id}: ${n} ord i texten`).toBe(true);
    }
    // only Studiesvenska repeats a module
    expect(repo.modules.filter((m) => m.practiceRounds).every((m) => m.categoryId.startsWith('R08-A07-'))).toBe(true);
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
