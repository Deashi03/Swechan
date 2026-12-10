/** Tester för 1.3.1: utvecklarverktygen för repetitionen. */
import { ensureDailySession } from './daily/dailySession';
import { describeCard, simulateStudyHistory } from './dev/devTools';
import { getDb } from './storage/db';
import { setupTestEnv } from './test/helpers';

describe('1.3.1 simulera studier', () => {
  it('två veckor ger moduler, repetitioner, olika kort och ord att repetera i dag', async () => {
    await setupTestEnv();
    const r = await simulateStudyHistory({ days: 14, seed: 3 });
    expect(r.modules).toBe(7);
    expect(r.reviews).toBeGreaterThan(30);
    expect(r.dueToday).toBeGreaterThan(0);
    const cards = await getDb().cards.toArray();
    expect(cards.length).toBe(r.cards);
    expect(new Set(cards.map((c) => c.reviews)).size).toBeGreaterThan(1);
    expect(cards.some((c) => c.skills.write?.ok)).toBe(true);
    const events = await getDb().reviewEvents.toArray();
    expect(events.every((e) => e.phase === 'review' && e.predicted !== undefined)).toBe(true);
    const day = await ensureDailySession();
    expect(day.reviewPlan.length).toBeGreaterThan(0);
    expect((await getDb().moduleProgress.where('status').equals('completed').count())).toBe(7);
  });
  it('kortets tillstånd beskrivs för ordboken', async () => {
    await setupTestEnv();
    await simulateStudyHistory({ days: 6, seed: 1 });
    const c = (await getDb().cards.toArray()).find((x) => x.reviews > 0)!;
    const text = describeCard(c, 'Europe/Stockholm');
    expect(text).toMatch(/kort, skapat 2026-02-2\d · förfaller 2026-0[23]-\d\d · stabilitet/);
    expect(text).toContain('repetitioner');
  });
});
