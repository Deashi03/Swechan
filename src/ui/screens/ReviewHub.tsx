import { useLiveQuery } from 'dexie-react-hooks';
import { PageSkeleton } from '../components/Skeleton';
import { useEffect, useState } from 'react';
import { useToday } from '../app/hooks';
import { getContent } from '../../content/repository';
import { ensureDailySession, reviewLoad } from '../../daily/dailySession';
import { confusedPairs, difficultItems } from '../../learning/knowledge';
import { pendingPersonalWords } from '../../modules/savedWords';
import { getDb } from '../../storage/db';
import { sessionConfig } from '../../config/appConfig';
import { href, navigate } from '../app/router';
import { ensureTextReview, getTextReview } from '../../daily/textReview';
import { Ja } from '../components/Ja';
import { DevReviewTools } from './DevTools';
import { ProgressBar } from '../components/Progress';
import { ComparisonView } from '../dictionary/ComparisonView';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { Icon } from '../components/Icon';
import { Avatar } from '../avatar/Avatar';
import { isBonusDue } from '../../rewards/bonus';
import { getMeta } from '../../storage/db';
import { useTabVisit } from '../app/tabActive';

const SKILL_SV: Record<string, string> = { text: 'betydelse', listen: 'hörförståelse', write: 'stavning', inflect: 'böjning' };

export function ReviewHub() {
  const repo = getContent();
  const dict = useDictionarySheet();
  // 1.18.8: Urara's idea plays each time the tab is opened (the warm tab had played it while hidden).
  const tab = useTabVisit();
  // 1.3.2: the day's session is created outside the live query (writes are not allowed inside one, and
  // creating it there gave a white screen after "Simulera studier"); the query only reads.
  const today = useToday();
  const [ready, setReady] = useState(false);
  useEffect(() => { if (today) void ensureDailySession().then(() => setReady(true)); }, [today]);
  const extras = useLiveQuery(async () => (today ? { bonus: await isBonusDue(today), best: (await getMeta<number>('quickBest')) ?? 0 } : undefined), [today]);
  const data = useLiveQuery(async () => {
    if (!today || !ready) return undefined;
    const db = getDb();
    const day = await db.dailySessions.get(today);
    if (!day) return null;
    const [events, cards] = await Promise.all([db.reviewEvents.toArray(), db.cards.toArray()]);
    const pairs = confusedPairs(events);
    // Kvalitetsplanen A4b: the pairs show definitions – load their full entries first.
    await getContent().ensureSenses(pairs.flatMap((p) => [p.a, p.b])).catch(() => undefined);
    return { day, text: await getTextReview(today), load: await reviewLoad(undefined, day), difficult: difficultItems(cards).slice(0, 12), pairs, pending: await pendingPersonalWords(), cardCount: cards.length };
  }, [today, ready]);
  useEffect(() => { if (data === null) void ensureDailySession(); }, [data]);
  // 1.18.8: the day's text questions live here now (Hem has no Dagens text row); chosen once the word review is done.
  const reviewFinished = !!data?.day.reviewCompletedAt || !!data?.day.noReviewMaterial;
  useEffect(() => { if (ready && reviewFinished) void ensureTextReview(); }, [ready, reviewFinished]);
  if (!data) return <PageSkeleton />;
  const { day, load, difficult, pairs, pending, text } = data;

  return (
    <div className="stack">
      <h1>Repetition</h1>
      <section className="card tint-review stack-sm">
        <strong>Dagens repetition</strong>
        {day.noReviewMaterial ? (
          <div className="empty-state" style={{ padding: 0 }}>
            <Avatar key={tab.visit} name="urara-tanker" size={96} play={tab.active} label="Urara tänker" />
            <p className="small muted" style={{ margin: 0 }}>Inga ord att repetera ännu. Orden från dagens modul kommer hit i morgon.</p>
            <button className="btn secondary small" onClick={() => navigate({ name: 'home' })}>Till dagens modul</button>
          </div>
        ) : (
          <>
            <div className="small">{day.reviewIndex}/{day.reviewTarget} uppgifter</div>
            <ProgressBar value={day.reviewIndex} max={day.reviewTarget} label="Dagens repetition" />
            {day.reviewCompletedAt ? <span className="chip done"><Icon name="check" size={14} /> Klar</span> : <button className="btn block" onClick={() => navigate({ name: 'reviewSession', mode: 'daily' })}>{day.reviewIndex ? 'Fortsätt' : 'Starta'}</button>}
          </>
        )}
      </section>

      {text && (
        <a className="card row" href={href({ name: 'textReview' })} style={{ gap: 12, textDecoration: 'none', color: 'inherit' }} aria-label="Dagens textfrågor">
          <span className={`icon-circle${text.completedAt ? ' done' : ''}`} aria-hidden><Icon name={text.completedAt ? 'check' : 'book'} size={18} /></span>
          <span className="grow"><strong>Dagens textfrågor</strong><br /><span className="xsmall muted">{repo.getModule(text.moduleId)?.titleSv ?? ''} · {Object.keys(text.answers).length} av {text.questionIds.length} frågor</span></span>
          <Icon name="chevron" size={18} />
        </a>
      )}

      {data.cardCount > 0 && (
        <section className="card stack-sm">
          <strong>Extra repetition (frivilligt)</strong>
          <div className="small">Förfallna ord idag: {load.dueToday}. {load.debt > 0 ? `${load.debt} ryms inte i dagens obligatoriska repetition.` : 'Alla förfallna ord ryms i dagens repetition.'}</div>
          {load.warn && (
            <div className="card tint-warning small" style={{ boxShadow: 'none' }}>
              Repetitionsskulden växer. Du kan göra extra repetitioner, höja det dagliga antalet i inställningarna, eller ta en dag med färre nya ord. Swechan ändrar aldrig din takt utan ditt godkännande.
            </div>
          )}
          <button className="btn secondary block" onClick={() => navigate({ name: 'reviewSession', mode: 'extra' })}>Repetera 10 ord till</button>
        </section>
      )}

      {/* 1.18 (del 4, R10 + R4): the week's bonus question, and the 60-second quick round. Neither affects the schedule. */}
      {extras?.bonus && data.cardCount >= 4 && (
        <button type="button" className="card row bonus-row" onClick={() => navigate({ name: 'bonus' })}>
          <span className="icon-circle" aria-hidden><Icon name="trophy" size={18} /></span>
          <span className="grow" style={{ textAlign: 'left' }}><strong>Veckans bonusfråga</strong><br /><span className="xsmall muted">En fråga, en gång i veckan</span></span>
          <Icon name="chevron" size={18} />
        </button>
      )}
      {data.cardCount >= 4 && (
        <button type="button" className="card row bonus-row" onClick={() => navigate({ name: 'quickRound' })}>
          <span className="icon-circle" aria-hidden><Icon name="flame" size={18} /></span>
          <span className="grow" style={{ textAlign: 'left' }}><strong>Snabbrunda på 60 sekunder</strong><br /><span className="xsmall muted">{extras?.best ? `Ditt rekord: ${extras.best} rätt` : 'Så många rätt du hinner på en minut'}</span></span>
          <Icon name="chevron" size={18} />
        </button>
      )}

      {pending.length > 0 && (
        <section className="card stack-sm">
          <strong>Egna ord att lära ({pending.length})</strong>
          <div className="small muted">Ord du har lagt till från ordboken. De introduceras först, och hamnar sedan i repetitionen.</div>
          <button className="btn secondary block" onClick={() => navigate({ name: 'personalLearn' })}>Lär dig {Math.min(5, pending.length)} ord</button>
        </section>
      )}

      <section>
        <div className="section-title">Svåra ord</div>
        {difficult.length === 0 ? <p className="small muted">Inga svåra ord just nu. Ord som du ofta svarar fel på visas här, med det du missade senast: betydelse, hörförståelse, stavning eller böjning.</p> : (
          <ul className="list card" style={{ padding: '0 16px' }}>
            {difficult.map((d) => {
              const ref = repo.getLex(d.senseId);
              if (!ref) return null;
              return (
                <li key={d.senseId}>
                  <button className="list-item" onClick={() => dict.open({ senseId: d.senseId })}>
                    <span className="grow"><strong lang="sv">{ref.entry.lemma}</strong> <Ja text={ref.sense.ja} className="small ja-gloss" /></span>
                    {d.skill && <span className="badge">{SKILL_SV[d.skill]}</span>}
                    <span className="xsmall muted">glömt {d.failures} av {d.total}</span>
                  </button>
                </li>
              );
            })}
          </ul>
        )}
        {difficult.length > 0 && <p className="xsmall faint">Svåra ord kommer tillbaka inom tre dagar tills du har klarat dem tre gånger i rad, och du ser ordkortet igen innan omprovet.</p>}
      </section>

      {pairs.length > 0 && (
        <section className="stack-sm">
          <div className="section-title">Ord du blandar ihop</div>
          {pairs.map((p) => {
            const a = repo.getSense(p.a), b = repo.getSense(p.b);
            if (!a || !b) return null;
            const shared = repo.comparisonsForSense(p.a).find((c) => c.items.some((i) => i.senseId === p.b));
            const drill = <button className="btn secondary small" onClick={() => navigate({ name: 'pairDrill', a: p.a, b: p.b })}>Träna paret</button>;
            if (shared) return <div key={`${p.a}${p.b}`} className="stack-sm"><ComparisonView cmp={shared} onOpenSense={(id) => dict.open({ senseId: id })} />{drill}</div>;
            return (
              <div key={`${p.a}${p.b}`} className="card stack-sm small">
                <strong>{a.entry.lemma} ↔ {b.entry.lemma}</strong>
                {[a, b].map((r) => <div key={r.sense.id}><strong lang="sv">{r.entry.lemma}</strong>: <Ja text={r.sense.ja} className="ja-gloss" /> — {r.sense.defSv}</div>)}
                <div>{drill}</div>
              </div>
            );
          })}
        </section>
      )}

      <p className="xsmall faint">I dag: {day.reviewTarget || '—'} ord (bara de som ska repeteras, högst {sessionConfig.maxDailyReviewCount}). Ändra taket i inställningarna. Siffror och prognos finns under <a href="#/stats">Statistik</a>.</p>
      <DevReviewTools />
    </div>
  );
}
