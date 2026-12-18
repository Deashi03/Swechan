/**
 * Home ("Hem") – Fjord layout (0.3):
 *   header (Urara + greeting) → "Dagens pass" hero card with both parts and ONE primary action →
 *   tomorrow's forecast → week (the streak) → "Dagens svenska ord".
 * 1.5: either part completes the day (Q3); the forecast for tomorrow (Q2); a backup reminder every 60 days
 * (Q5); the version badge and the reset notice moved to Inställningar, the streak is shown once, no emoji (U4, U10).
 * 11c: the path is Vardagssvenska only, straight; the blue Universitetssvenska card opens the university paths.
 * 1.17 (del 2, punkt 9 och 10): the home screen is the day's routine in one place – Urara's face (a button that
 * opens her menu), today's review and today's module as two cards with one "Börja" each, and after every pass
 * the learner comes back here with the next step on top. The stigar moved to Kurser; the gear and the chapter
 * pill are in Urara's menu.
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { activeVacation, getVacation, isAway } from '../../daily/vacation';
import { dateSv } from '../components/VacationSetting';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { now as clockNow } from '../../lib/clock';
import { ensureDailySession, reviewLoad } from '../../daily/dailySession';
import { backupDue, saveBackupFile } from '../../storage/backup';
import { toast } from '../components/Toast';
import { wordOfTheDay } from '../../daily/wordOfTheDay';
import { getModuleProgress, isStepUnlocked, learnPartLabel, learnPartWaiting, recommendedModule } from '../../modules/moduleService';
import { modulePlace } from '../../content/trackPathRuntime';
import { chapterState } from '../../rewards/chapters';
import { getPendingRewards, unlockedMoments } from '../../rewards/rewards';
import { ensureTextReview, getTextReview } from '../../daily/textReview';
import { calendarDays } from '../../streak/streak';
import { getDb, getMeta } from '../../storage/db';
import type { ModuleProgressRecord, StepId } from '../../storage/types';
import { addDays, weekOf, weekdayShortSv } from '../../lib/date';
import { href, navigate, type Route } from '../app/router';
import { useCachedLiveQuery, useStreak, useToday, useTrackPath } from '../app/hooks';
import { homeMoment, markHomeMoment, readHomeMemory, type HomeMoment } from '../avatar/moments';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { useDictionarySheet } from '../dictionary/DictionarySheet';
import { Avatar } from '../avatar/Avatar';
import { Art } from '../art/LazyArt';
import { UraraMenu } from '../home/UraraMenu';
import { WordImage } from '../components/WordImage';
import { imageFor } from '../../content/images';
import { fx } from '../../feedback/fx';
import { getSpeech } from '../../audio/speech';
import { useSettings } from '../app/hooks';

const MARK_SV = { completed: 'klar', frozen: 'skyddad av freeze', missed: 'missad', today: 'idag, inte klar än', 'today-done': 'idag, klar', future: 'kommande', 'before-start': 'före start' } as const;
const DATE_FMT = new Intl.DateTimeFormat('sv-SE', { weekday: 'long', day: 'numeric', month: 'long' });

const HOME_LABEL: Partial<Record<HomeMoment['name'], string>> = {
  'urara-peace': 'Urara hälsar', 'urara-ganbaru': 'Urara peppar dig', 'urara-vilar': 'Urara säger god natt',
  // 1.11 (etapp 8): moments from the chests
  'urara-beslutsam': 'Urara knyter näven', 'urara-forvanad': 'Urara blir förvånad', 'urara-rodnar': 'Urara rodnar',
  'urara-tanker': 'Urara får en idé', 'urara-ratt-svar': 'Urara blir glad', 'urara-jubel': 'Urara jublar',
};

const capitalize = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);

function nextModuleStep(p: ModuleProgressRecord | undefined): StepId {
  for (const s of ['learn', 'read'] as StepId[]) if (p?.steps[s] !== 'completed' && isStepUnlocked(p, s)) return s;
  return 'learn';
}

let readyDay: string | null = null;

export function Home() {
  const today = useToday();
  // 1.16: a later visit the same day starts as ready, so the screen draws complete at once.
  const [ready, setReady] = useState(() => !!today && readyDay === today);
  useEffect(() => { if (today) ensureDailySession().then(() => { readyDay = today; setReady(true); }); }, [today]);
  const day = useCachedLiveQuery('home.day', () => (today ? getDb().dailySessions.get(today) : undefined), [today, ready]);
  const streak = useStreak();
  const installDate = useCachedLiveQuery('home.installDate', () => getMeta<string>('installDate'), []);
  const path = useTrackPath();
  const rec = useCachedLiveQuery('home.rec', () => recommendedModule(), [day?.modulesCompleted.length, day?.learnPartsDone?.length, path]);
  const recProgress = useCachedLiveQuery('home.recProgress', () => (rec ? getModuleProgress(rec.id) : undefined), [rec?.id, day?.learnPartsDone?.length]);
  // 1.6 (etapp 1): which system and track the recommended module belongs to.
  const [recPlace, setRecPlace] = useState<Awaited<ReturnType<typeof modulePlace>>>(null);
  useEffect(() => { if (rec) modulePlace(rec.id).then(setRecPlace).catch(() => setRecPlace(null)); else setRecPlace(null); }, [rec, path]);
  // 1.6 (etapp 3): the day's text review is chosen once the word review is done (outside the live query: it writes).
  const reviewFinished = !!day?.reviewCompletedAt || !!day?.noReviewMaterial;
  useEffect(() => { if (ready && reviewFinished) void ensureTextReview(); }, [ready, reviewFinished]);
  const text = useCachedLiveQuery('home.text', () => (today ? getTextReview(today) : undefined), [today, reviewFinished]);
  // 1.3.2: read-only inside the live query – the day's session is created in the effect above.
  const load = useCachedLiveQuery('home.load', () => (ready && day ? reviewLoad(clockNow(), day) : undefined), [ready, day]);
  // The session can disappear (developer tools plan the day again): create it again outside the query.
  useEffect(() => { if (ready && today && day === undefined) void ensureDailySession(); }, [ready, today, day]);
  const dict = useDictionarySheet();
  // 1.7 (etapp 4): data for the path.
  const progressList = useCachedLiveQuery('home.progress', () => getDb().moduleProgress.toArray(), []);
  const learnedSenses = useCachedLiveQuery('home.learned', async () => new Set((await getDb().cards.orderBy('senseId').uniqueKeys()) as string[]), [day?.reviewIndex, day?.learnPartsDone?.length, day?.modulesCompleted.length]);
  // 1.11 (etapp 8): the chapter (ten completed modules) and rewards that are due.
  const chapter = progressList ? chapterState(progressList.filter((p) => p.status === 'completed').length) : null;
  const pending = useCachedLiveQuery('home.pending', () => (path ? getPendingRewards(path) : []), [path, progressList]);
  const newWordsOf = (id: string) => (getContent().getModule(id)?.words ?? []).filter((w) => !learnedSenses?.has(w.senseId)).length;

  const reviewDone = !!day?.reviewCompletedAt;
  const moduleDone = (day?.modulesCompleted.length ?? 0) > 0;
  const partDone = !moduleDone && (day?.learnPartsDone?.length ?? 0) > 0;
  const waiting = !!today && learnPartWaiting(recProgress, today);
  const textOpen = !!text && !text.completedAt;
  const allDone = !!day?.completedAt;
  // 1.4: the avatar in the header (Urara from 1.4.1). The moment is chosen once per visit, when the day's session is known.
  const [moment, setMoment] = useState<HomeMoment | null>(null);
  // 1.11 (etapp 8): the moments the learner's chests have unlocked.
  const unlocked = useCachedLiveQuery('home.unlocked', () => unlockedMoments(), []);
  useEffect(() => {
    if (moment || !today || !day || !unlocked) return;
    const m = homeMoment(today, clockNow().getHours(), allDone, readHomeMemory(), unlocked);
    markHomeMoment(m, today);
    setMoment(m);
  }, [moment, today, day, allDone, unlocked]);
  const doneModule = day?.modulesCompleted[0] ? getContent().getModule(day.modulesCompleted[0]) : undefined;
  const now = clockNow();
  // Wrapped, so that "not loaded yet" (undefined) differs from "never saved" ({ at: undefined }).
  const backup = useCachedLiveQuery('home.backup', async () => ({ at: await getMeta<number>('lastBackupAt') }), []);
  const [backupLater, setBackupLater] = useState(false);
  const installedAt = installDate ? new Date(`${installDate}T12:00:00`).getTime() : undefined;
  const showBackup = !!backup && !backupLater && backupDue(backup.at, installedAt, now.getTime());

  const reviewRoute: Route = { name: 'reviewSession', mode: 'daily' };
  const moduleRoute: Route | null = rec && !waiting ? { name: nextModuleStep(recProgress), id: rec.id } : null;
  const reviewOpen = !reviewDone && !day?.noReviewMaterial;
  // 1.6: the day in three parts – the word review, the text review, the recommended module.
  const textRoute: Route = { name: 'textReview' };
  // 1.18 (del 1, B3 + U2 + U3): what the card shows. No time estimate (produktägaren).
  const reviewLeft = Math.max(0, (day?.reviewTarget ?? 0) - (day?.reviewIndex ?? 0));
  const partLabel = learnPartLabel(recProgress);
  const [menuOpen, setMenuOpen] = useState(false);
  // 1.18 (L3): the day after a missed day that a freeze saved, a short sound of ice, once.
  const vacation = useLiveQuery(() => getVacation(), []);
  const away = today ? activeVacation(vacation, today) : undefined;
  const frozeYesterday = !!today && streak?.history?.[addDays(today, -1)] === 'frozen' && !isAway(vacation, addDays(today, -1));
  useEffect(() => {
    if (!frozeYesterday || !today) return;
    try { if (localStorage.getItem('swechan.freezeHeard') === today) return; } catch { return; }
    const t = setTimeout(() => { try { localStorage.setItem('swechan.freezeHeard', today); } catch { /* private mode */ } fx.freeze(); }, 500);
    return () => clearTimeout(t);
  }, [frozeYesterday, today]);

  // 1.16: the word of the day needs the lexicon, which is read after the first screen is drawn (main.tsx).
  const [wotd, setWotd] = useState(() => (today && getContent().lexiconReady ? wordOfTheDay(today) : undefined));
  useEffect(() => {
    if (!today) return;
    if (getContent().lexiconReady) { setWotd(wordOfTheDay(today)); return; }
    const t = setTimeout(() => setWotd(wordOfTheDay(today)), 60);
    return () => clearTimeout(t);
  }, [today]);

  const hour = now.getHours();
  const hello = hour >= 3 && hour < 10 ? 'God morgon' : hour < 18 && hour >= 10 ? 'Hej' : 'God kväll';

  // 1.18.1: the two parts of the day, equal. Each has its own button while it is open; a finished part says so.
  type Part = { key: 'module' | 'review'; kicker: string; title: string; sub: string; state: 'done' | 'open' | 'wait'; route: Route | null; go: string; art?: string };
  const modulePart: Part | null = moduleDone && doneModule
    ? { key: 'module', kicker: 'Dagens modul', title: doneModule.titleSv, sub: 'Klar för i dag', state: 'done', route: null, go: '', art: doneModule.id }
    : rec ? {
      key: 'module', kicker: 'Dagens modul', title: rec.titleSv, art: rec.id,
      state: partDone || waiting ? 'done' : 'open', route: partDone || waiting ? null : moduleRoute,
      sub: partDone || waiting ? `Dagens ord är klara${waiting ? ' · nästa del i morgon' : ''}` : `${recPlace?.systemTitle ? `${recPlace.systemTitle} · ` : ''}${newWordsOf(rec.id)} nya ord${partLabel ? ` · del ${partLabel.part} av ${partLabel.parts}` : ''}`,
      go: recProgress ? 'Fortsätt' : 'Börja',
    } : null;
  const reviewPart: Part = {
    key: 'review', kicker: 'Dagens repetition', title: !day ? 'Dagens repetition' : day.noReviewMaterial ? 'Inga ord än' : reviewDone ? 'Klar för i dag' : `${reviewLeft} ord`, route: reviewOpen ? reviewRoute : null,
    state: !day || day.noReviewMaterial ? 'wait' : reviewDone ? 'done' : 'open',
    sub: !day ? 'Förbereds …' : day.noReviewMaterial ? 'Börjar när du har lärt dig dina första ord' : reviewDone ? `${day.reviewTarget ?? 0} ord repeterade` : 'att repetera',
    go: (day?.reviewIndex ?? 0) > 0 ? 'Fortsätt' : 'Börja',
  };
  const textSub = text ? `${getContent().getModule(text.moduleId)?.titleSv ?? ''} · ${Object.keys(text.answers).length} av ${text.questionIds.length} frågor` : '';

  return (
    <div className="stack home">
      {/* 1.18 (del 1, B3): one card for the day with one button, the week right under the greeting, Dagens ord last. */}
      <header className="home-head">
        <button type="button" className="urara-face" onClick={() => setMenuOpen(true)} aria-label="Uraras meny: Statistik, Kapitel och pokaler, Inställningar" aria-haspopup="dialog">
          <Avatar name={moment?.name ?? 'urara'} size={56} play={moment?.play ?? false} always label={HOME_LABEL[moment?.name ?? 'urara'] ?? 'Urara'} />
        </button>
        <div className="home-hello" aria-live="polite">
          <div className="xsmall muted home-date">{capitalize(DATE_FMT.format(now))}</div>
          <h1 id="today-title" className="home-title">{allDone ? 'Dagen är klar' : `${hello}!`}</h1>
        </div>
        {streak && streak.current > 0 && (
          <span className="pill streak" aria-label={`Streak: ${streak.current} ${streak.current === 1 ? 'dag' : 'dagar'}`}><Icon name="flame" size={16} />{streak.current}</span>
        )}
      </header>
      {wotd && <WordOfDayCard key={wotd.sense.id} senseId={wotd.sense.id} lemma={wotd.entry.lemma} ja={wotd.sense.ja} onOpen={() => dict.open({ senseId: wotd.sense.id })} />}
      {/* 1.18 (Q3): vacation mode is shown, with a way back. */}
      {away && today && today >= away.from && (
        <a className="home-away small" href={href({ name: 'settings' })}><Icon name="snow" size={14} /> Semesterläge till och med {dateSv(away.until)} · sviten står kvar</a>
      )}
      {menuOpen && <UraraMenu chapter={chapter} onClose={() => setMenuOpen(false)} />}

      {streak && today && (
        <a className="home-week" href={href({ name: 'stats' })} aria-label={`Veckans streak: ${streak.current} ${streak.current === 1 ? 'dag' : 'dagar'}. Statistik`}>
          {calendarDays(streak, weekOf(today), today, installDate ?? today).map((d) => (
            <span key={d.date} className="day">
              <span className={`dot ${d.mark}`} aria-label={`${d.date}: ${MARK_SV[d.mark]}`}>{d.mark === 'frozen' ? <Icon name="snow" size={12} /> : d.mark === 'completed' || d.mark === 'today-done' ? <Icon name="check" size={12} /> : ''}</span>
              {weekdayShortSv(d.date)}
            </span>
          ))}
        </a>
      )}

      <section className="card day-card" aria-labelledby="day-card-title">
        {pending && pending.length > 0 && (
          <button className="day-reward row" onClick={() => navigate({ name: 'reward' })}>
            <span className="icon-circle chest-circle" aria-hidden><Icon name={pending[0]!.kind === 'chapter' ? 'chest' : 'trophy'} size={18} /></span>
            <span className="grow small"><strong>{pending[0]!.kind === 'chapter' ? `Kapitel ${pending[0]!.number} är klart!` : `${pending[0]!.course.titleSv} är klar!`}</strong> <span className="muted">{pending[0]!.kind === 'chapter' ? 'Öppna kistan' : 'Hämta pokalen'}</span></span>
            <Icon name="chevron" size={16} />
          </button>
        )}
        <span id="day-card-title" className="xsmall muted today-kicker">Dagens pass</span>
        {/* 1.18.1 (produktägaren 18 december): the module and the review side by side, equal, each with its own
            button – no order is suggested. They grow to fill the screen together. */}
        <div className="day-parts">
          {[modulePart, reviewPart].map((p) => p && (
            <div key={p.key} className={`day-part ${p.state}`} data-state={p.state}>
              <span className="day-part-art" aria-hidden={!p.art}>
                {p.art
                  ? <a className="today-art" href={href({ name: 'module', id: p.art })} aria-label={`Om modulen ${p.title}`}><Art id={p.art} size={64} /></a>
                  : <span className={`icon-circle big${p.state === 'done' ? ' done' : ''}`}><Icon name={p.state === 'wait' ? 'clock' : 'review'} size={26} /></span>}
                {p.state === 'done' && <span className="day-part-check"><Icon name="check" size={14} /></span>}
              </span>
              <h2 id={p.key === 'module' ? 'module-title' : 'review-title'} className="day-part-kicker">{p.kicker}</h2>
              <strong className="today-card-title day-part-title">{p.title}</strong>
              <span className="xsmall muted day-part-sub">{p.sub}</span>
              {p.route
                ? <button className={`btn block today-go${p.state === 'done' ? ' secondary' : ''}`} data-part={p.key} onClick={() => navigate(p.route!)}><span className="today-go-main">{p.go}</span></button>
                : <span className="day-part-done xsmall">{p.state === 'done' ? 'Klar' : p.state === 'wait' ? 'Väntar' : ''}</span>}
            </div>
          ))}
        </div>
        {text && (
          <ul className="day-rows" aria-label="Resten av dagen">
            <li>
              {textOpen
                ? <a className="day-row" data-part="text" href={href(textRoute)} aria-label={`Dagens text: ${textSub}`}><span className="day-mark open" aria-hidden><Icon name="book" size={13} /></span><span className="grow small"><strong>Dagens text</strong><br /><span className="xsmall muted">{textSub}</span></span><Icon name="chevron" size={16} /></a>
                : <div className="day-row"><span className="day-mark done" aria-hidden><Icon name="check" size={13} /></span><span className="grow small"><strong>Dagens text</strong><br /><span className="xsmall muted">{textSub}</span></span></div>}
            </li>
          </ul>
        )}
        {load && load.debt > 0 && reviewDone && (
          <a className="day-row day-extra" href={href({ name: 'review' })}>
            <span className="day-mark extra" aria-hidden>+</span>
            <span className="grow small"><strong>{load.debt} förfallna ord</strong> <span className="muted">ryms inte i dagens repetition</span></span>
            <Icon name="chevron" size={16} />
          </a>
        )}
      </section>

      {showBackup && (
        <section className="card tint-primary stack-sm" aria-label="Säkerhetskopia">
          <span className="small"><strong>Dags att spara en säkerhetskopia</strong><br /><span className="muted">Din progression finns bara på den här telefonen.</span></span>
          <div className="row" style={{ gap: 8 }}>
            <button className="btn small grow" onClick={async () => { if (await saveBackupFile()) toast('Säkerhetskopian är sparad'); }}>Spara säkerhetskopia</button>
            <button className="btn ghost small" onClick={() => setBackupLater(true)}>Senare</button>
          </div>
        </section>
      )}

    </div>
  );
}

/** 1.18 (del 1, A8) and 1.18.1 (produktägaren: mindre, lekfullt men synligt): Dagens ord is something Urara says –
 *  a small speech bubble under her face. A tap turns it over to the Japanese, says the word aloud and shows a tiny
 *  picture; "Öppna i ordboken" opens the whole entry. The full sense is loaded only when it is turned. */
function WordOfDayCard({ senseId, lemma, ja, onOpen }: { senseId: string; lemma: string; ja: string; onOpen: () => void }) {
  const [flipped, setFlipped] = useState(false);
  const [, setLoaded] = useState(0);
  const repo = getContent();
  const settings = useSettings();
  useEffect(() => { if (flipped && !repo.getSense(senseId)) repo.ensureSenses([senseId]).then(() => setLoaded((n) => n + 1)).catch(() => {}); }, [flipped, senseId, repo]);
  const turn = () => {
    const next = !flipped;
    setFlipped(next);
    fx.tap();
    if (next) getSpeech().speak(lemma, { rate: settings.ttsRate });
  };
  return (
    <section className={`wotd wotd-bubble${flipped ? ' flipped' : ''}`} aria-label="Dagens ord">
      <button type="button" className="wotd-inner" onClick={turn} aria-pressed={flipped} aria-label={flipped ? `Dagens ord ${lemma}: ${ja}. Vänd tillbaka` : `Dagens ord: ${lemma}. Vänd kortet`}>
        <span className="wotd-face wotd-front">
          <span className="wotd-kicker">Dagens ord</span>
          <strong className="wotd-lemma" lang="sv">{lemma}</strong>
          <span className="wotd-turn" aria-hidden><Icon name="review" size={14} /></span>
        </span>
        <span className="wotd-face wotd-back" aria-hidden={!flipped}>
          {flipped && imageFor(senseId) && <span className="wotd-art"><WordImage senseId={senseId} size={32} /></span>}
          <Ja text={ja} className="ja-gloss wotd-ja" />
        </span>
      </button>
      {flipped && <button type="button" className="wotd-open" onClick={onOpen} aria-label="Öppna i ordboken"><Icon name="book" size={16} /></button>}
    </section>
  );
}
