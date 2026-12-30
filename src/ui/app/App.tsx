import { BonusScreen, ChapterTestScreen, QuickRoundScreen } from '../screens/ChapterTest';
import { SubjectTestScreen } from '../screens/SubjectTest';
import { useLiveQuery } from 'dexie-react-hooks';
import { TourOverlay } from '../tour/TourOverlay';
import { loadTour } from '../../tour/tourState';
import { memo, startTransition, useEffect, useLayoutEffect, useRef, useState } from 'react';
import { getMeta, requestPersistentStorage } from '../../storage/db';
import { DictionarySheetProvider } from '../dictionary/DictionarySheet';
import { TabBar } from '../components/TabBar';
import { Icon } from '../components/Icon';
import { ToastHost } from '../components/Toast';
import { ConfirmHost } from '../components/Confirm';
import { ConverseStep } from '../screens/ConverseStep';
import { DictionaryScreen } from '../screens/DictionaryScreen';
import { CatalogModuleView, Explore } from '../screens/Explore';
import { Home } from '../screens/Home';
import { ModuleLearnScreen } from '../screens/ModuleSteps';
import { ModuleOverview } from '../screens/ModuleOverview';
import { PersonalLearnScreen } from '../screens/PersonalLearn';
import { MissingWordsScreen } from '../screens/MissingWords';
import { WordPracticeScreen } from '../screens/WordPractice';
import { ListScreen, ListsScreen } from '../screens/MyLists';
import { GreetingScreen, PlacementScreen, WelcomeScreen } from '../screens/Placement';
import { greetingDue, markGreeted } from '../avatar/greeting';
import { introEveryStart } from '../../config/intro';
import { previewGift } from '../../config/gift';
import { TutorialScreen } from '../screens/Tutorial';
import { HelpScreen } from '../screens/Help';
import { ReadStep } from '../screens/ReadStep';
import { ReviewHub } from '../screens/ReviewHub';
import { ReviewSession } from '../screens/ReviewSession';
import { TextReviewScreen } from '../screens/TextReview';
import { SettingsScreen } from '../screens/Settings';
import { StatsScreen } from '../screens/Stats';
import { setFxSettings } from '../../feedback/fx';
import { loadAcceptedAnswers } from '../../learning/acceptedAnswers';
import { startOnboarded, useSettings, useToday } from './hooks';
import { ErrorBoundary } from './ErrorBoundary';
import { prefetchAfterStart } from './prefetch';
import { PairDrillScreen } from '../screens/PairDrill';
import { DictToolScreen } from '../screens/DictTools';
import { UraraPage } from '../home/UraraMenu';
import { MissedDrillScreen } from '../screens/MissedDrill';
import { CourseScreen, PathScreen, SystemScreen, TrackScreen } from '../screens/Courses';
import { ChapterTalk, ChaptersScreen, RewardScreen } from '../screens/Rewards';
import { isFocusRoute, navigate, useRoute, type Route } from './router';
import { PANES, paneOf, TabActiveContext, type PaneKey } from './tabActive';

function Screen({ route }: { route: Route }) {
  switch (route.name) {
    case 'home': return <Home />;
    case 'explore': return <Explore key={route.categoryId ?? 'root'} categoryId={route.categoryId} />;
    case 'module': return <ModuleOverview id={route.id} />;
    case 'catalogModule': return <CatalogModuleView key={route.id} id={route.id} />;
    case 'learn': return <ModuleLearnScreen id={route.id} />;
    case 'read': return <ReadStep id={route.id} />;
    case 'converse': return <ConverseStep id={route.id} />;
    case 'review': return <ReviewHub />;
    case 'reviewSession': return <ReviewSession key={route.mode} mode={route.mode} />;
    case 'textReview': return <TextReviewScreen />;
    case 'personalLearn': return <PersonalLearnScreen />;
    case 'tutorial': return <TutorialScreen />;
    case 'help': return <HelpScreen />;
    case 'wordPractice': return <WordPracticeScreen />;
    case 'lists': return <ListsScreen />;
    case 'list': return <ListScreen key={route.id} id={route.id} />;
    case 'pairDrill': return <PairDrillScreen key={`${route.a}|${route.b}`} a={route.a} b={route.b} />;
    case 'missedDrill': return <MissedDrillScreen />;
    case 'chapterTest': return <ChapterTestScreen key={route.chapter} chapter={route.chapter} />;
    case 'subjectTest': return <SubjectTestScreen key={route.id} id={route.id} />;
    case 'quickRound': return <QuickRoundScreen />;
    case 'bonus': return <BonusScreen />;
    case 'dictionary': return route.tool ? <DictToolScreen key={route.tool} tool={route.tool} /> : route.tab === 'missing' ? <MissingWordsScreen /> : <DictionaryScreen key={`${route.entryId}${route.tab}`} entryId={route.entryId} tab={route.tab} />;
    case 'urara': return <UraraPage />;
    case 'settings': return <SettingsScreen />;
    case 'stats': return <StatsScreen />;
    case 'placement': return <PlacementScreen />;
    case 'welcome': return <WelcomeScreen />;
    case 'greeting': return <GreetingScreen />;
    case 'system': return <SystemScreen key={route.id} id={route.id} />;
    case 'track': return <TrackScreen key={`${route.system}/${route.track}`} system={route.system} track={route.track} />;
    case 'course': return <CourseScreen key={route.id} id={route.id} />;
    case 'studyPath': return <PathScreen key={`${route.id}/${route.section ?? ''}`} id={route.id} section={route.section} />;
    case 'chapters': return <ChaptersScreen />;
    case 'reward': return <RewardScreen />;
    case 'chapterTalk': return <ChapterTalk key={route.chapter} chapter={route.chapter} />;
  }
}

/** Scroll position of each kept pane, so coming back (a tab, or back from a module) shows it where it was. */
const paneScroll = new Map<PaneKey, number>();

/** 1.18.3 (system 1): one kept first page of a tab. Hidden and inert while another page shows. */
const Pane = memo(function Pane({ k, route, active }: { k: PaneKey; route: Route; active: boolean }) {
  useLayoutEffect(() => {
    if (!active) return;
    const y = paneScroll.get(k);
    if (y !== undefined) window.scrollTo(0, y);
    const on = () => paneScroll.set(k, window.scrollY);
    window.addEventListener('scroll', on, { passive: true });
    return () => { window.removeEventListener('scroll', on); };
  }, [active, k]);
  return (
    <div className="tab-pane" data-pane={k} hidden={!active} inert={!active}>
      <TabActiveContext.Provider value={active}>
        <ErrorBoundary resetKey={k}><Screen route={route} /></ErrorBoundary>
      </TabActiveContext.Provider>
    </div>
  );
});

export function App() {
  const route = useRoute();
  const settings = useSettings();
  const onboarded = useLiveQuery(async () => (await getMeta<boolean>('onboarded')) ?? false, [], startOnboarded());

  useEffect(() => {
    const html = document.documentElement;
    html.classList.toggle('no-furigana', !settings.furigana);
    html.classList.toggle('reduce-motion', settings.reducedMotion === 'reduce');
    html.classList.toggle('full-motion', settings.reducedMotion === 'full');
  }, [settings.furigana, settings.reducedMotion]);

  // 1.18 (Q9): the three text sizes. Swedish scales the whole app (rem), Japanese and furigana on top of it.
  useEffect(() => {
    const st = document.documentElement.style;
    const set = (k: string, v: number) => (v === 1 ? st.removeProperty(k) : st.setProperty(k, String(v)));
    set('--text-sv', settings.textSv);
    set('--text-ja', settings.textJa);
    set('--text-ruby', settings.textRuby);
  }, [settings.textSv, settings.textJa, settings.textRuby]);

  // 1.5 (U7): dark mode – 'system' leaves the choice to prefers-color-scheme in tokens.css.
  useEffect(() => {
    const html = document.documentElement;
    if (settings.theme === 'system') delete html.dataset.theme;
    else html.dataset.theme = settings.theme;
    // 1.16: remembered outside the database, so the start picture (index.html) is drawn in the right theme.
    try { localStorage.setItem('swechan.theme', settings.theme); } catch { /* private mode */ }
    const sync = () => {
      const dark = settings.theme === 'dark' || (settings.theme === 'system' && window.matchMedia?.('(prefers-color-scheme: dark)').matches);
      document.querySelector('meta[name="theme-color"]')?.setAttribute('content', dark ? '#0f1421' : '#f7f8fa');
    };
    sync();
    const mq = window.matchMedia?.('(prefers-color-scheme: dark)');
    mq?.addEventListener?.('change', sync);
    return () => mq?.removeEventListener?.('change', sync);
  }, [settings.theme]);

  // 1.20: while the introduction is shown at every start it also begins from its first step every time.
  useEffect(() => { void loadAcceptedAnswers(); if (!introEveryStart()) void loadTour(); }, []);
  useEffect(() => { setFxSettings({ sound: settings.sound, audioLag: settings.audioLag }); }, [settings.sound, settings.audioLag]);

  useEffect(() => { requestPersistentStorage(); prefetchAfterStart(); }, []);

  // 1.16: the service worker has downloaded a new version in the background (public/sw.js).
  const [updateReady, setUpdateReady] = useState(false);
  useEffect(() => {
    const sw = navigator.serviceWorker;
    if (!sw) return;
    const on = (e: MessageEvent) => { if ((e.data as { type?: string } | null)?.type === 'swechan-update-ready') setUpdateReady(true); };
    sw.addEventListener('message', on);
    return () => sw.removeEventListener('message', on);
  }, []);

  // Send a brand-new user to the welcome screen ONCE, when the onboarding flag
  // first loads. (Re-checking on every route change raced with the flag being
  // saved, which bounced "Hoppa över" back to the welcome screen.)
  const onboardingChecked = useRef(false);
  useEffect(() => {
    if (onboarded === undefined || onboardingChecked.current) return;
    onboardingChecked.current = true;
    // 1.20 (config/intro.ts): under development the introduction is the first screen at every start. A phone that
    // has been started before sees it as a preview, so its progress and onboarding are left alone.
    if (introEveryStart()) {
      if (onboarded) previewGift(true);
      if (route.name !== 'welcome') navigate({ name: 'welcome' }, { replace: true });
      return;
    }
    if (!onboarded && route.name !== 'welcome' && route.name !== 'placement') navigate({ name: 'welcome' }, { replace: true });
  }, [onboarded, route.name]);

  // 1.17 (del 2): the daily greeting, the first screen once a day after 03:00. Not on top of an exercise, and not
  // on the very first start (the welcome screen greets then).
  const today = useToday();
  useEffect(() => {
    if (!onboarded || !today || document.visibilityState === 'hidden') return;
    if (route.name === 'welcome' || route.name === 'placement' || introEveryStart()) { markGreeted(today); return; }
    if (greetingDue(today) && !isFocusRoute(route)) navigate({ name: 'greeting' });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [onboarded, today]);

  // 1.18.3 (systems 1 and 2): the kept panes. A pane joins when it is shown, and Kurser, Repetition and Ordbok
  // are built ahead, hidden, a moment after the start (interruptible, so a tap is never kept waiting). A focus
  // page (a session) lets them all go: the day has changed when it ends, and nothing works in the background.
  const focusNow = isFocusRoute(route);
  const activePane = focusNow ? null : paneOf(route);
  const [kept, setKept] = useState<PaneKey[]>([]);
  useEffect(() => {
    if (focusNow) { setKept((k) => (k.length ? [] : k)); return; }
    if (activePane) setKept((k) => (k.includes(activePane) ? k : [...k, activePane]));
  }, [focusNow, activePane]);
  useEffect(() => {
    if (focusNow || !onboarded) return;
    // Built only while the learner is not touching the app (two quiet seconds), one tab at a time, so the
    // work never lands on a tap or a scroll.
    let lastInput = performance.now();
    const touch = () => { lastInput = performance.now(); };
    const evs = ['pointerdown', 'click', 'keydown', 'input', 'scroll', 'wheel'] as const;
    evs.forEach((e) => window.addEventListener(e, touch, { passive: true, capture: true }));
    const order: PaneKey[] = ['explore', 'dictionary', 'review'];
    let timer = 0;
    const tick = () => {
      if (!order.length) return;
      if (performance.now() - lastInput < 2000 || document.visibilityState === 'hidden') { timer = window.setTimeout(tick, 500); return; }
      const k = order.shift()!;
      startTransition(() => setKept((cur) => (cur.includes(k) ? cur : [...cur, k])));
      timer = window.setTimeout(tick, 800);
    };
    timer = window.setTimeout(tick, 2500);
    return () => { clearTimeout(timer); evs.forEach((e) => window.removeEventListener(e, touch, { capture: true })); };
  }, [focusNow, onboarded]);

  if (onboarded === undefined) return null;
  const focus = focusNow;
  return (
    <DictionarySheetProvider>
      <div className="app">
        <main className={`screen ${focus ? 'focus-mode' : ''}`}>
          {PANES.filter((p) => kept.includes(p.key) || p.key === activePane).map((p) => <Pane key={p.key} k={p.key} route={p.route} active={p.key === activePane} />)}
          {!activePane && <ErrorBoundary resetKey={JSON.stringify(route)}><Screen route={route} /></ErrorBoundary>}
        </main>
        {!focus && updateReady && (
          <div className="update-bar" role="status">
            <span className="grow small">En ny version av Swechan är nedladdad.</span>
            <button className="btn small" onClick={() => location.reload()}>Uppdatera</button>
            <button className="icon-btn" aria-label="Senare" onClick={() => setUpdateReady(false)}><Icon name="close" size={18} /></button>
          </div>
        )}
        {!focus && <TabBar current={route} />}
        <TourOverlay route={route} />
        <ToastHost />
        <ConfirmHost />
      </div>
    </DictionarySheetProvider>
  );
}
