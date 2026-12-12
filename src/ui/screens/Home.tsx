/**
 * Home ("Hem") – Fjord layout (0.3):
 *   header (Urara + greeting) → "Dagens pass" hero card with both parts and ONE primary action →
 *   tomorrow's forecast → week (the streak) → "Dagens svenska ord".
 * 1.5: either part completes the day (Q3); the forecast for tomorrow (Q2); a backup reminder every 60 days
 * (Q5); the version badge and the reset notice moved to Inställningar, the streak is shown once, no emoji (U4, U10).
 */
import { useLiveQuery } from 'dexie-react-hooks';
import { useEffect, useState } from 'react';
import { getContent } from '../../content/repository';
import { now as clockNow } from '../../lib/clock';
import { ensureDailySession, reviewLoad } from '../../daily/dailySession';
import { computeForecast } from '../../stats/forecast';
import { backupDue, saveBackupFile } from '../../storage/backup';
import { toast } from '../components/Toast';
import { wordOfTheDay } from '../../daily/wordOfTheDay';
import { getModuleProgress, isStepUnlocked, learnPartWaiting, recommendedModule } from '../../modules/moduleService';
import { modulePlace } from '../../content/trackPathRuntime';
import { ensureTextReview, getTextReview } from '../../daily/textReview';
import { calendarDays } from '../../streak/streak';
import { getDb, getMeta } from '../../storage/db';
import type { ModuleProgressRecord, StepId } from '../../storage/types';
import { weekOf, weekdayShortSv } from '../../lib/date';
import { href, navigate, type Route } from '../app/router';
import { useStreak, useToday } from '../app/hooks';
import { Avatar } from '../avatar/Avatar';
import { homeMoment, markHomeMoment, readHomeMemory, type HomeMoment } from '../avatar/moments';
import { Icon } from '../components/Icon';
import { Ja } from '../components/Ja';
import { ProgressBar } from '../components/Progress';
import { useDictionarySheet } from '../dictionary/DictionarySheet';

const MARK_SV = { completed: 'klar', frozen: 'skyddad av freeze', missed: 'missad', today: 'idag, inte klar än', 'today-done': 'idag, klar', future: 'kommande', 'before-start': 'före start' } as const;
const DATE_FMT = new Intl.DateTimeFormat('sv-SE', { weekday: 'long', day: 'numeric', month: 'long' });

const HOME_LABEL: Partial<Record<HomeMoment['name'], string>> = { 'urara-peace': 'Urara hälsar', 'urara-ganbaru': 'Urara peppar dig', 'urara-vilar': 'Urara säger god natt' };

const capitalize = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);

function greeting(hour: number): string {
  if (hour < 10) return 'God morgon!';
  if (hour < 17) return 'Hej!';
  return 'God kväll!';
}

function nextModuleStep(p: ModuleProgressRecord | undefined): StepId {
  for (const s of ['learn', 'read'] as StepId[]) if (p?.steps[s] !== 'completed' && isStepUnlocked(p, s)) return s;
  return 'learn';
}

export function Home() {
  const today = useToday();
  const [ready, setReady] = useState(false);
  useEffect(() => { if (today) ensureDailySession().then(() => setReady(true)); }, [today]);
  const day = useLiveQuery(() => (today ? getDb().dailySessions.get(today) : undefined), [today, ready]);
  const streak = useStreak();
  const installDate = useLiveQuery(() => getMeta<string>('installDate'), []);
  const rec = useLiveQuery(() => recommendedModule(), [day?.modulesCompleted.length, day?.learnPartsDone?.length]);
  const recProgress = useLiveQuery(() => (rec ? getModuleProgress(rec.id) : undefined), [rec?.id, day?.learnPartsDone?.length]);
  // 1.6 (etapp 1): which system and track the recommended module belongs to.
  const [recPlace, setRecPlace] = useState<Awaited<ReturnType<typeof modulePlace>>>(null);
  useEffect(() => { if (rec) modulePlace(rec.id).then(setRecPlace).catch(() => setRecPlace(null)); else setRecPlace(null); }, [rec]);
  // 1.6 (etapp 3): the day's text review is chosen once the word review is done (outside the live query: it writes).
  const reviewFinished = !!day?.reviewCompletedAt || !!day?.noReviewMaterial;
  useEffect(() => { if (ready && reviewFinished) void ensureTextReview(); }, [ready, reviewFinished]);
  const text = useLiveQuery(() => (today ? getTextReview(today) : undefined), [today, reviewFinished]);
  // 1.3.2: read-only inside the live query – the day's session is created in the effect above.
  const load = useLiveQuery(() => (ready && day ? reviewLoad(clockNow(), day) : undefined), [ready, day]);
  // The session can disappear (developer tools plan the day again): create it again outside the query.
  useEffect(() => { if (ready && today && day === undefined) void ensureDailySession(); }, [ready, today, day]);
  const dict = useDictionarySheet();

  const reviewDone = !!day?.reviewCompletedAt;
  const moduleDone = (day?.modulesCompleted.length ?? 0) > 0;
  const partDone = !moduleDone && (day?.learnPartsDone?.length ?? 0) > 0;
  const waiting = !!today && learnPartWaiting(recProgress, today);
  const textOpen = !!text && !text.completedAt;
  const allDone = !!day?.completedAt;
  // 1.4: the avatar in the header (Urara from 1.4.1). The moment is chosen once per visit, when the day's session is known.
  const [moment, setMoment] = useState<HomeMoment | null>(null);
  useEffect(() => {
    if (moment || !today || !day) return;
    const m = homeMoment(today, clockNow().getHours(), allDone, readHomeMemory());
    markHomeMoment(m, today);
    setMoment(m);
  }, [moment, today, day, allDone]);
  const doneModule = day?.modulesCompleted[0] ? getContent().getModule(day.modulesCompleted[0]) : undefined;
  const now = clockNow();
  const modSteps = recProgress ? (['learn', 'read'] as const).filter((s) => recProgress.steps[s] === 'completed').length : 0;
  const forecast = useLiveQuery(() => (ready && day ? computeForecast(day) : undefined), [ready, day]);
  // Wrapped, so that "not loaded yet" (undefined) differs from "never saved" ({ at: undefined }).
  const backup = useLiveQuery(async () => ({ at: await getMeta<number>('lastBackupAt') }), []);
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
  const next: { label: string; route: Route } | null = !allDone
    ? reviewOpen
      ? { label: (day?.reviewIndex ?? 0) > 0 ? 'Fortsätt där du slutade' : 'Starta dagens pass', route: reviewRoute }
      : textOpen ? { label: textLabel, route: textRoute }
      : moduleRoute ? { label: recProgress ? 'Fortsätt med modulen' : 'Starta dagens modul', route: moduleRoute } : null
    : reviewOpen
      ? { label: (day?.reviewIndex ?? 0) > 0 ? 'Fortsätt med repetitionen' : 'Repetera också (frivilligt)', route: reviewRoute }
      : textOpen ? { label: textLabel, route: textRoute }
      : !moduleDone && !partDone && moduleRoute ? { label: recProgress ? 'Fortsätt med modulen' : 'Starta dagens modul', route: moduleRoute } : null;

  const wotd = today ? wordOfTheDay(today) : undefined;

  return (
    <div className="stack">
      <header className="row" style={{ gap: 12 }}>
        <Avatar name={moment?.name ?? 'urara'} play={moment?.play ?? false} size={60} always label={HOME_LABEL[moment?.name ?? 'urara'] ?? 'Urara'} />
        <div className="grow">
          <div className="row" style={{ gap: 8 }}>
            <span style={{ fontWeight: 800, fontSize: 'var(--fs-lg)', lineHeight: 1.2 }}>{greeting(now.getHours())}</span>
          </div>
          <div className="small muted">{capitalize(DATE_FMT.format(now))}</div>
        </div>
        <a className="icon-btn" href={href({ name: 'settings' })} aria-label="Inställningar"><Icon name="gear" /></a>
      </header>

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

      <section className="card primary stack-sm" aria-labelledby="today-title" style={{ padding: 18, borderRadius: 'var(--r-xl)' }}>
        <span className="hero-glow" aria-hidden />
        <div className="xsmall" style={{ fontWeight: 800, letterSpacing: '0.08em', opacity: 0.85 }}>DAGENS PASS</div>
        <h2 id="today-title" style={{ margin: 0, fontSize: 'var(--fs-xl)' }}>
          {allDone ? <span className="row" style={{ gap: 8 }}><Icon name="check" size={26} /> Dagen är klar</span> : 'Repetition eller modul'}
        </h2>
        <div className="xsmall" style={{ opacity: 0.85, marginTop: -2 }}>
          {allDone ? `Sviten är ${streak?.current ?? 0} ${streak?.current === 1 ? 'dag' : 'dagar'}. Resten är frivilligt.` : day?.noReviewMaterial ? 'I dag räknas dagen när modulen är klar.' : 'En av delarna räcker för dagen. Båda ger mest.'}
        </div>
        <div className="hero-seg" style={{ marginTop: 6 }}>
          <div>
            <div className="row between"><strong className="small">Repetition</strong>{reviewDone && <Icon name="check" size={16} />}</div>
            <div className="xsmall" style={{ opacity: 0.85 }}>
              {day?.noReviewMaterial ? 'Inga tidigare ord ännu' : `${day?.reviewIndex ?? 0} av ${day?.reviewTarget ?? 0} ord`}
            </div>
            <div style={{ marginTop: 8 }}><ProgressBar value={day?.noReviewMaterial ? 1 : day?.reviewIndex ?? 0} max={day?.noReviewMaterial ? 1 : day?.reviewTarget ?? 0} label="Repetition" onPrimary /></div>
          </div>
          <div>
            <div className="row between"><strong className="small">{moduleDone ? 'Modul klar' : partDone ? 'Dagens ord klara' : recPlace?.systemTitle ?? 'Ny modul'}</strong>{(moduleDone || partDone) && <Icon name="check" size={16} />}</div>
            <div className="xsmall" style={{ opacity: 0.85 }}>{moduleDone ? doneModule?.titleSv : rec ? `${rec.titleSv}${waiting ? ' · nästa del i morgon' : ''}` : 'Alla moduler klara'}</div>
            <div style={{ marginTop: 8 }}><ProgressBar value={moduleDone ? 2 : modSteps} max={2} label="Dagens modul" onPrimary /></div>
          </div>
        </div>
        {text && (
          <a href={href(textRoute)} className="xsmall row" style={{ color: '#fff', opacity: 0.9, gap: 6, textDecoration: 'none', marginTop: 4 }} aria-label="Dagens textrepetition">
            {text.completedAt ? <Icon name="check" size={14} /> : <Icon name="chevron" size={14} />}
            <span>Dagens text: {getContent().getModule(text.moduleId)?.titleSv} · {Object.keys(text.answers).length} av {text.questionIds.length} frågor</span>
          </a>
        )}
        {next ? (
          <button className={`btn block ${allDone ? 'on-primary-ghost' : 'light'}`} style={{ marginTop: 10 }} onClick={() => navigate(next.route)}>{next.label}</button>
        ) : (
          <div className="small" style={{ marginTop: 6, opacity: 0.9 }}>Båda delarna är gjorda. Vill du göra mer? Prova extra repetition under Repetition.</div>
        )}
        {!allDone && !moduleDone && rec && !waiting && reviewOpen && (
          <a href={href({ name: 'module', id: rec.id })} className="xsmall" style={{ color: '#fff', opacity: 0.85, textAlign: 'center' }}>Gå direkt till modulen</a>
        )}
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
