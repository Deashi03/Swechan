/**
 * Home ("Hem") – Fjord layout (0.3):
 *   header (Urara + greeting) → "Dagens pass" hero card with both parts and ONE primary action →
 *   tomorrow's forecast → week (the streak) → "Dagens svenska ord".
 * 1.5: either part completes the day (Q3); the forecast for tomorrow (Q2); a backup reminder every 60 days
 * (Q5); the version badge and the reset notice moved to Inställningar, the streak is shown once, no emoji (U4, U10).
 * 11c: the path is Vardagssvenska only, straight; the blue Universitetssvenska card opens the university paths.
 */
import { useEffect, useMemo, useState } from 'react';
import { getContent } from '../../content/repository';
import { now as clockNow } from '../../lib/clock';
import { ensureDailySession, reviewLoad } from '../../daily/dailySession';
import { computeForecast } from '../../stats/forecast';
import { backupDue, saveBackupFile } from '../../storage/backup';
import { toast } from '../components/Toast';
import { wordOfTheDay } from '../../daily/wordOfTheDay';
import { getModuleProgress, isStepUnlocked, learnPartLabel, learnPartWaiting, recommendedModule } from '../../modules/moduleService';
import { openModuleQueue } from '../../modules/moduleQueue';
import { pathWindow, type PathWindowInput } from '../../modules/pathWindow';
import { learnConfig } from '../../config/appConfig';
import { PathView } from '../home/PathView';
import { StigView } from '../home/StigView';
import { homeStigar } from '../home/stigar';
import { modulePlace } from '../../content/trackPathRuntime';
import { chapterState } from '../../rewards/chapters';
import { getPendingRewards, unlockedMoments } from '../../rewards/rewards';
import { ensureTextReview, getTextReview } from '../../daily/textReview';
import { calendarDays } from '../../streak/streak';
import { getDb, getMeta } from '../../storage/db';
import type { ModuleProgressRecord, StepId } from '../../storage/types';
import { weekOf, weekdayShortSv } from '../../lib/date';
import { href, navigate, type Route } from '../app/router';
import { useCachedLiveQuery, useSettings, useStreak, useToday, useTrackPath } from '../app/hooks';
import { homeMoment, markHomeMoment, readHomeMemory, type HomeMoment } from '../avatar/moments';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { ProgressBar } from '../components/Progress';
import { useDictionarySheet } from '../dictionary/DictionarySheet';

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
  const settings = useSettings();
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
  const queue = useCachedLiveQuery('home.queue', () => openModuleQueue((id) => !!getContent().getModule(id)), [rec?.id]);
  const learnedSenses = useCachedLiveQuery('home.learned', async () => new Set((await getDb().cards.orderBy('senseId').uniqueKeys()) as string[]), [day?.reviewIndex, day?.learnPartsDone?.length, day?.modulesCompleted.length]);
  // 1.11 (etapp 8): the chapter (ten completed modules) and rewards that are due.
  const chapter = progressList ? chapterState(progressList.filter((p) => p.status === 'completed').length) : null;
  const pending = useCachedLiveQuery('home.pending', () => (path ? getPendingRewards(path) : []), [path, progressList]);
  const completedIds = useMemo(() => new Set((progressList ?? []).filter((p) => p.status === 'completed').map((p) => p.moduleId)), [progressList]);
  const newWordsOf = (id: string) => (getContent().getModule(id)?.words ?? []).filter((w) => !learnedSenses?.has(w.senseId)).length;
  const daysOf = (id: string) => Math.max(1, Math.ceil(newWordsOf(id) / learnConfig.maxNewWordsPerDay));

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
  const forecast = useCachedLiveQuery('home.forecast', () => (ready && day ? computeForecast(day) : undefined), [ready, day]);
  // Wrapped, so that "not loaded yet" (undefined) differs from "never saved" ({ at: undefined }).
  const backup = useCachedLiveQuery('home.backup', async () => ({ at: await getMeta<number>('lastBackupAt') }), []);
  const [backupLater, setBackupLater] = useState(false);
  const installedAt = installDate ? new Date(`${installDate}T12:00:00`).getTime() : undefined;
  const showBackup = !!backup && !backupLater && backupDue(backup.at, installedAt, now.getTime());

  // ONE primary action: continue with whatever comes next. 1.5 (Q3): once the day is done, the other part is
  // offered as optional.
  const reviewRoute: Route = { name: 'reviewSession', mode: 'daily' };
  const moduleRoute: Route | null = rec && !waiting ? { name: nextModuleStep(recProgress), id: rec.id } : null;
  const reviewOpen = !reviewDone && !day?.noReviewMaterial;
  // 1.6: the day in three parts – the word review, the text review, the recommended module.
  const textRoute: Route = { name: 'textReview' };
  const textLabel = text && text.index > 0 ? 'Fortsätt med dagens text' : 'Läs dagens text (3 frågor)';
  const moduleLabel = recProgress ? 'Fortsätt med modulen' : 'Starta dagens modul';
  const nextBase: { label: string; route: Route } | null = !allDone
    ? reviewOpen
      ? { label: (day?.reviewIndex ?? 0) > 0 ? 'Fortsätt där du slutade' : 'Starta dagens pass', route: reviewRoute }
      : textOpen ? { label: textLabel, route: textRoute }
      : moduleRoute ? { label: moduleLabel, route: moduleRoute } : null
    : reviewOpen
      ? { label: (day?.reviewIndex ?? 0) > 0 ? 'Fortsätt med repetitionen' : 'Repetera också (frivilligt)', route: reviewRoute }
      : textOpen ? { label: textLabel, route: textRoute }
      : !moduleDone && !partDone && moduleRoute ? { label: moduleLabel, route: moduleRoute } : null;
  // 1.7 (etapp 4): the button also says what it leads to.
  const next = nextBase && {
    ...nextBase,
    sub: nextBase.route === moduleRoute && rec
      ? `${rec.titleSv} · ${recPlace?.systemTitle ? `${recPlace.systemTitle} · ` : ''}${newWordsOf(rec.id)} nya ord`
      : nextBase.route === reviewRoute ? `Repetition · ${day?.reviewTarget ?? 0} ord`
      : text ? `${getContent().getModule(text.moduleId)?.titleSv ?? ''}` : undefined,
  };

  // 1.7 (etapp 4): the path – completed modules below, the recommended one in the middle, coming ones above.
  const partLabel = learnPartLabel(recProgress);
  const currentDays = !rec ? 0 : recProgress?.learnParts && recProgress.steps.learn !== 'completed'
    ? Math.max(1, recProgress.learnParts.parts.length - recProgress.learnParts.index)
    : recProgress?.steps.learn === 'completed' ? 1 : daysOf(rec.id);
  const windowInput = useMemo(
    () => (path && progressList && queue ? ({
      completed: progressList.filter((p) => p.status === 'completed').map((p) => ({ moduleId: p.moduleId, completedAt: p.completedAt, recommended: p.recommended })),
      focusSince: settings.focusPathSince,
      current: rec?.id,
      currentDays,
      queue,
      exists: (id) => !!getContent().getModule(id),
      daysOf,
    } satisfies PathWindowInput) : null),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [path, progressList, queue, rec?.id, currentDays, learnedSenses, settings.focusPathSince],
  );
  // 11c: "I morgon" follows the whole order (both systems); the path on the home screen shows Vardagssvenska only.
  const steps = useMemo(() => (path && windowInput ? pathWindow(path, { ...windowInput, after: 1 }) : []), [path, windowInput]);
  const vardagSteps = useMemo(() => (path && windowInput ? pathWindow(path, { ...windowInput, only: 'vardag' }) : []), [path, windowInput]);
  const firstAhead = steps.find((st) => st.state === 'upcoming');
  const tomorrowModule = currentDays > 1 ? rec : firstAhead ? getContent().getModule(firstAhead.moduleId) : undefined;
  const tomorrowPlace = tomorrowModule && path?.placeOf(tomorrowModule.id);
  const tomorrow = tomorrowModule ? `${tomorrowPlace ? `${tomorrowPlace.systemTitle} · ` : ''}${tomorrowModule.titleSv}${currentDays > 1 ? ' · nästa del' : ''}` : null;

  // 1.16 (etapp 3): which stig the home screen draws (remembered on this phone; Vardagssvenska by default).
  const [stig, setStig] = useState<string>(() => { try { return localStorage.getItem('swechan.homeStig') ?? 'vardag'; } catch { return 'vardag'; } });
  const chooseStig = (id: string) => { setStig(id); try { localStorage.setItem('swechan.homeStig', id); } catch { /* private mode */ } };
  const ownStig = useMemo(() => (path && stig !== 'vardag' ? homeStigar(path).find((st) => st.id === stig && st.pathId) : undefined), [path, stig]);

  // 1.16 (etapp 5): Urara hops from the module finished today to her next place, once per module
  // (remembered on this phone, like the home moments).
  const hopFrom = day?.modulesCompleted[day.modulesCompleted.length - 1];
  const [streakTick, setStreakTick] = useState(false);
  const hop = useMemo(() => {
    if (!hopFrom) return undefined;
    try { if (localStorage.getItem('swechan.hopSeen') === hopFrom) return undefined; } catch { return undefined; }
    return {
      from: hopFrom,
      onStart: () => { try { localStorage.setItem('swechan.hopSeen', hopFrom); } catch { /* private mode */ } },
      onLand: () => setStreakTick(true),
    };
  }, [hopFrom]);

  // 1.16: the word of the day needs the lexicon, which is read after the first screen is drawn (main.tsx).
  const [wotd, setWotd] = useState(() => (today && getContent().lexiconReady ? wordOfTheDay(today) : undefined));
  useEffect(() => {
    if (!today) return;
    if (getContent().lexiconReady) { setWotd(wordOfTheDay(today)); return; }
    const t = setTimeout(() => setWotd(wordOfTheDay(today)), 60);
    return () => clearTimeout(t);
  }, [today]);

  return (
    <div className="stack">
      <header className="row home-top" style={{ gap: 8 }}>
        {streak && (
          <span className={`pill streak${streakTick ? ' tick' : ''}`} aria-label={`Streak: ${streak.current} ${streak.current === 1 ? 'dag' : 'dagar'}`}><Icon name="flame" size={16} />{streak.current}</span>
        )}
        {learnedSenses && <span className="pill">{learnedSenses.size} ord</span>}
        <span className="grow" />
        {chapter && (
          <a className="pill chapter-pill" href={href({ name: 'chapters' })} aria-label={`Kapitel ${chapter.chapter}, modul ${chapter.done + 1} av 10. Kapitel och pokaler`}>
            Kapitel {chapter.chapter} · dag {chapter.done + 1}
          </a>
        )}
        <a className="icon-btn" href={href({ name: 'settings' })} aria-label="Inställningar"><Icon name="gear" /></a>
      </header>

      {path && (
        <div className="system-bars three" role="group" aria-label="Stigar">
          {homeStigar(path).map((st) => {
            // 1.11 (etapp 8): the course the learner is in (Vardag 1, Grundkurs …), not the whole system.
            const course = st.system && st.id !== 'universitet' ? path.currentCourse(st.system, completedIds) : undefined;
            const ids = course ? path.modulesOfCourse(course) : st.ids;
            const total = ids.length;
            const doneN = ids.filter((id) => completedIds.has(id)).length;
            const label = `${st.titleSv}${course ? `, ${course.titleSv}` : ''}: ${doneN} av ${total} moduler`;
            const body = (
              <>
                <strong>{st.titleSv}</strong>
                <ProgressBar value={doneN} max={total} label={st.titleSv} onPrimary />
                <span className="xsmall">{course ? `${course.titleSv} · ` : ''}{doneN} av {total}</span>
              </>
            );
            // 1.16 (etapp 3): Vardagssvenska and Grundsvenska are drawn here; Universitet has several stigar and opens its own view.
            return st.id === 'universitet'
              ? <a key={st.id} className={`system-bar ${st.tone}`} href={href(st.route)} aria-label={`${label}. Öppna Universitet`}>{body}</a>
              : <button key={st.id} type="button" className={`system-bar ${st.tone}${stig === st.id ? ' on' : ''}`} aria-pressed={stig === st.id} aria-label={label} onClick={() => chooseStig(st.id)}>{body}</button>;
          })}
        </div>
      )}

      {pending && pending.length > 0 && (
        <button className="card clickable reward-card row" onClick={() => navigate({ name: 'reward' })}>
          <span className="icon-circle chest-circle" aria-hidden><Icon name={pending[0]!.kind === 'chapter' ? 'chest' : 'trophy'} size={20} /></span>
          <span className="grow small" style={{ textAlign: 'left' }}>
            <strong>{pending[0]!.kind === 'chapter' ? `Kapitel ${pending[0]!.number} är klart!` : `${pending[0]!.course.titleSv} är klar!`}</strong><br />
            <span className="muted">{pending[0]!.kind === 'chapter' ? 'Öppna kistan' : 'Hämta pokalen'}</span>
          </span>
          <Icon name="chevron" size={18} />
        </button>
      )}

      {showBackup && (
        <section className="card tint-primary stack-sm" aria-label="Säkerhetskopia">
          <div className="row" style={{ gap: 10, alignItems: 'flex-start' }}>
            <span className="icon-circle"><Icon name="share" size={18} /></span>
            <span className="grow small"><strong>Dags att spara en säkerhetskopia</strong><br /><span className="muted">Din progression finns bara på den här telefonen. Spara filen i Filer, så kan du återställa den under Inställningar.</span></span>
          </div>
          <div className="row" style={{ gap: 8 }}>
            <button className="btn small grow" onClick={async () => { if (await saveBackupFile()) toast('Säkerhetskopian är sparad'); }}>Spara säkerhetskopia</button>
            <button className="btn ghost small" onClick={() => setBackupLater(true)}>Senare</button>
          </div>
        </section>
      )}

      {path && ownStig && (
        <StigView path={path} ids={ownStig.ids} done={completedIds} tone={ownStig.tone} title={ownStig.titleSv} newWordsOf={newWordsOf} hop={hop} />
      )}
      {path && !ownStig && vardagSteps.length > 0 && (
        <PathView path={path} steps={vardagSteps} only="vardag" tone="vardag" newWordsOf={newWordsOf} hop={hop} urara={{ name: moment?.name ?? 'urara', play: moment?.play ?? false, label: HOME_LABEL[moment?.name ?? 'urara'] ?? 'Urara' }} />
      )}

      <section className="card today-card stack-sm" aria-labelledby="today-title">
        <div className="xsmall muted" style={{ fontWeight: 800, letterSpacing: '0.08em' }}>DAGENS PASS</div>
        <h2 id="today-title" className="row" style={{ margin: 0, gap: 8, fontSize: 'var(--fs-lg)' }}>
          {allDone ? <><span className="ok-dot"><Icon name="check" size={16} /></span> Dagen är klar</> : `${capitalize(DATE_FMT.format(now))}`}
        </h2>
        <div className="xsmall muted">
          {allDone ? `Sviten är ${streak?.current ?? 0} ${streak?.current === 1 ? 'dag' : 'dagar'}. Resten är frivilligt.` : day?.noReviewMaterial ? 'I dag räknas dagen när modulen är klar.' : 'Repetitionen eller modulen räcker för dagen. Båda ger mest.'}
        </div>
        <ul className="today-rows">
          <li>
            <span className={`ok-dot ${reviewDone || day?.noReviewMaterial ? '' : 'todo'}`}>{(reviewDone || day?.noReviewMaterial) && <Icon name="check" size={14} />}</span>
            <span className="grow small">
              {day?.noReviewMaterial ? <>Repetition · <span className="muted">Inga tidigare ord ännu</span></>
                : reviewDone ? <>Repetitionen är klar · <span className="muted">{day?.reviewTarget ?? 0} ord</span></>
                : <>Repetition · <span className="muted">{day?.reviewIndex ?? 0} av {day?.reviewTarget ?? 0} ord</span></>}
            </span>
          </li>
          {text && (
            <li>
              <span className={`ok-dot ${text.completedAt ? '' : 'todo'}`}>{text.completedAt && <Icon name="check" size={14} />}</span>
              <a href={href(textRoute)} className="grow small" aria-label="Dagens textrepetition" style={{ color: 'inherit' }}>
                Dagens text · <span className="muted">{getContent().getModule(text.moduleId)?.titleSv} · {Object.keys(text.answers).length} av {text.questionIds.length} frågor</span>
              </a>
            </li>
          )}
          <li>
            <span className={`ok-dot ${moduleDone || partDone ? '' : 'todo'}`}>{(moduleDone || partDone) && <Icon name="check" size={14} />}</span>
            <span className="grow small">
              {moduleDone ? <>Modul klar · <span className="muted">{doneModule?.titleSv}</span></>
                : partDone ? <>Dagens ord klara · <span className="muted">{rec?.titleSv}{waiting ? ' · nästa del i morgon' : ''}</span></>
                : rec ? <>{recPlace?.systemTitle ?? 'Ny modul'} · <span className="muted">{rec.titleSv}{partLabel ? ` · del ${partLabel.part} av ${partLabel.parts}` : ''}</span></>
                : <span className="muted">Alla moduler klara</span>}
            </span>
          </li>
        </ul>
        {next ? (
          <button className={`btn block today-go ${allDone ? 'secondary' : ''}`} onClick={() => navigate(next.route)}>
            <span className="today-go-main">{next.label}</span>
            {next.sub && <span className="today-go-sub">{next.sub}</span>}
          </button>
        ) : (
          <div className="small muted">Allt för i dag är gjort. Vill du göra mer? Prova extra repetition under Repetition.</div>
        )}
        {!allDone && !moduleDone && rec && !waiting && reviewOpen && (
          <a href={href({ name: 'module', id: rec.id })} className="xsmall" style={{ textAlign: 'center' }}>Gå direkt till modulen</a>
        )}
        {tomorrow && <div className="xsmall muted" style={{ textAlign: 'center' }}>I morgon: {tomorrow}</div>}
      </section>

      {load && load.debt > 0 && reviewDone && (
        <div className={`card ${load.warn ? 'tint-warning' : ''} small row between`}>
          <span><strong>{load.debt} förfallna ord</strong> ryms inte i dagens repetition.</span>
          <a className="btn secondary small" href={href({ name: 'review' })}>Extra</a>
        </div>
      )}

      {forecast && forecast.tomorrow.words + forecast.tomorrow.waiting > 0 && (
        <a className="card clickable row" style={{ gap: 12, textDecoration: 'none', color: 'inherit' }} href={href({ name: 'stats' })} aria-label="Prognos för i morgon">
          <span className="icon-circle"><Icon name="clock" size={18} /></span>
          <span className="grow small">
            <strong>I morgon väntar {forecast.tomorrow.words} {forecast.tomorrow.words === 1 ? 'ord' : 'ord'}</strong>, ungefär {forecast.tomorrow.minutes} min
            {forecast.tomorrow.waiting > 0 && <><br /><span className="muted xsmall">{forecast.tomorrow.waiting} ord till får vänta till dagen efter.</span></>}
          </span>
          <Icon name="chevron" size={18} />
        </a>
      )}

      <div>
        <div className="section-head"><span>Veckan</span><a href={href({ name: 'stats' })}>Statistik</a></div>
        {streak && today && (
          <section className="card row between" aria-label="Veckans streak">
            <div className="week" style={{ flex: 1, maxWidth: 250 }}>
              {calendarDays(streak, weekOf(today), today, installDate ?? today).map((d) => (
                <div key={d.date} className="day">
                  <span className={`dot ${d.mark}`} aria-label={`${d.date}: ${MARK_SV[d.mark]}`}>{d.mark === 'frozen' ? <Icon name="snow" size={15} /> : d.mark === 'completed' || d.mark === 'today-done' ? <Icon name="check" size={15} /> : ''}</span>
                  {weekdayShortSv(d.date)}
                </div>
              ))}
            </div>
            <div style={{ textAlign: 'right' }}>
              <div className="row" style={{ gap: 4, justifyContent: 'flex-end', fontSize: 22, fontWeight: 800, lineHeight: 1, color: 'var(--c-streak)' }} aria-label={`Streak: ${streak.current} ${streak.current === 1 ? 'dag' : 'dagar'}`}><Icon name="flame" size={20} />{streak.current}</div>
              <div className="xsmall muted row" style={{ gap: 3, justifyContent: 'flex-end' }}>{streak.current === 1 ? 'dag' : 'dagar'} · <Icon name="snow" size={12} label="Freezes" /> {streak.freezes}</div>
            </div>
          </section>
        )}
      </div>

      {wotd && (
        <button className="card clickable word-of-day" style={{ display: "flex", alignItems: "center", gap: 12 }} onClick={() => dict.open({ senseId: wotd.sense.id })}>
          <span className="flag-mini" aria-hidden />
          <span className="grow">
            <strong>Dagens svenska ord: {wotd.entry.lemma}</strong><br />
            <Ja text={wotd.sense.ja} className="small ja-gloss" />
          </span>
          <Icon name="chevron" size={18} />
        </button>
      )}
    </div>
  );
}
