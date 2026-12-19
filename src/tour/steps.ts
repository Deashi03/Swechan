/**
 * 1.19 (julklappen, planen "Plan: julhälsning och rundtur i Swechan", B5–B6): the guided tour. The app presents
 * itself like a game introduces its features: one thing at a time, on the real screens, with a spotlight on the
 * thing that is shown and Jonathan beside it with a speech bubble in Japanese (1.20; Swedish and Japanese in 1.19).
 *
 * The steps are data, so the same engine (ui/tour/TourOverlay.tsx) can introduce new features later.
 */
import type { Route } from '../ui/app/router';
import type { AvatarName } from '../ui/avatar/moments';

export type TourStep = {
  id: string;
  /**
   * 1.20: the act of the introduction the step belongs to. 1 = the overview (a minute, before the tutorial module),
   * 3 = the rest of the app's systems (after it). Act 2 is the tutorial module itself.
   */
  act: 1 | 2 | 3;
  /** 1.20.2: the station of act 3 the step belongs to (1–8). */
  station?: number;
  /** The screen the step is shown on. The engine goes there if the tap before did not. */
  route: Route;
  /** CSS selectors for the element in the spotlight, the first that exists wins. None = a bubble in the middle. */
  target?: string[];
  /**
   * 1.20 (beslut B1): the bubble speaks Japanese, with furigana markup ({漢字|かんじ}). Swedish appears in it only as
   * the names of the things on the screen (「Kurser」), so that she ties the word to the button.
   */
  ja: string;
  /** The same in Swedish: shown small under the Japanese only while the introduction is being developed (config/intro.ts). */
  sv: string;
  avatar: AvatarName;
  /**
   * How the step goes on:
   * - 'next': a button in the bubble (nothing in the spotlight can be tapped);
   * - 'tap': a tap on the spotlit element, which does nothing else;
   * - 'pass': a tap on the spotlit element, which also does what it always does (opens the menu, changes tab).
   */
  advance: 'next' | 'tap' | 'pass';
  /** 1.20.1: the button opens this screen instead of going to the next step (the tutorial module). */
  open?: Route;
};

const tab = (hash: string) => [`.tabbar a[href="${hash}"]`];

export const TOUR_STEPS: TourStep[] = [
  // Act 1: the overview. Four steps, nothing in depth.
  {
    id: 'hello', act: 1, route: { name: 'home' }, avatar: 'jonathan-vinkar', advance: 'next',
    ja: 'これがSwechan。あなたのスウェーデン{語|ご}アプリです。',
    sv: 'Det här är Swechan, din app för svenska.',
  },
  {
    id: 'day', act: 1, route: { name: 'home' }, target: ['.day-card'], avatar: 'jonathan', advance: 'next',
    ja: '{毎日|まいにち}やることは２つだけ。{新|あたら}しい{言葉|ことば}と{復習|ふくしゅう}です。',
    sv: 'Varje dag gör du bara två saker: nya ord och repetition.',
  },
  {
    id: 'tabs', act: 1, route: { name: 'home' }, target: ['.tabbar'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{下|した}のタブは４つ。あとでひとつずつ{案内|あんない}するね。',
    sv: 'Fyra flikar längst ner. Jag visar dem en i taget senare.',
  },
  {
    id: 'face', act: 1, route: { name: 'home' }, target: ['.urara-face'], avatar: 'jonathan-peppar', advance: 'next',
    ja: 'この{顔|かお}の{奥|おく}があなたのページ。リストや{設定|せってい}はここです。',
    sv: 'Bakom ansiktet finns din egen sida, med listor och inställningar.',
  },
  // Act 2: the tutorial module (tour/tutorial.ts, ui/screens/Tutorial.tsx). The tour waits on this step while
  // she does it; left half-way, the step is where she finds her way back in.
  {
    id: 'tutorial', act: 2, route: { name: 'home' }, avatar: 'jonathan-stolt', advance: 'next', open: { name: 'tutorial' },
    ja: 'まずは{一緒|いっしょ}にやってみよう。{言葉|ことば}３つの{小|ちい}さなモジュールです。',
    sv: 'Nu provar vi tillsammans: en liten modul med tre ord.',
  },
  // Act 3: the rest of the systems, as eight stations on the real screens (1.20.2). The order follows the tabs
  // from left to right and ends where she is to begin.
  // Station 1 – Hem: dagens Swechan.
  {
    id: 'today', act: 3, station: 1, route: { name: 'home' }, target: ['.day-card'], avatar: 'jonathan', advance: 'next',
    ja: '{左|ひだり}が{今日|きょう}のモジュール、{右|みぎ}が{今日|きょう}の{復習|ふくしゅう}。{新|あたら}しい{言葉|ことば}は１{日|にち}10{個|こ}まで。',
    sv: 'Till vänster dagens modul, till höger dagens repetition. Högst tio nya ord om dagen.',
  },
  {
    id: 'wotd', act: 3, station: 1, route: { name: 'home' }, target: ['.wotd'], avatar: 'jonathan-funderar', advance: 'pass',
    ja: '「Dagens ord」は{今日|きょう}の{言葉|ことば}。カードは{裏返|うらがえ}せます。',
    sv: 'Dagens ord. Kortet går att vända.',
  },
  // Station 2 – Hem: sviten.
  {
    id: 'streak', act: 3, station: 2, route: { name: 'home' }, target: ['.home-week', '.pill.streak'], avatar: 'jonathan-peppar', advance: 'next',
    ja: '{連続|れんぞく}{記録|きろく}。{毎日|まいにち}やると{丸|まる}がひとつ{埋|う}まります。',
    sv: 'Sviten. Varje dag du gör passet fylls en prick.',
  },
  {
    id: 'vacation', act: 3, station: 2, route: { name: 'home' }, avatar: 'jonathan', advance: 'next',
    ja: '{休|やす}んだ{日|ひ}はフリーズが{記録|きろく}を{守|まも}ります。{長|なが}く{休|やす}むときは「Semester」（{休暇|きゅうか}）で{止|と}められます。',
    sv: 'Missar du en dag räddar en freeze sviten. Är du borta länge pausar du den med Semester.',
  },
  // Station 3 – Kurser: stigarna.
  {
    id: 'courses-tab', act: 3, station: 3, route: { name: 'home' }, target: tab('#/explore'), avatar: 'jonathan', advance: 'pass',
    ja: '「Kurser」はコース。',
    sv: 'Kurser.',
  },
  {
    id: 'courses', act: 3, station: 3, route: { name: 'explore' }, target: ['.system-bars'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{道|みち}は３つ：「Vardagssvenska」（{日常|にちじょう}）、「Grundsvenska」（{基礎|きそ}）、「Universitet」（{大学|だいがく}）。',
    sv: 'Tre stigar: Vardagssvenska, Grundsvenska och Universitet.',
  },
  {
    id: 'path', act: 3, station: 3, route: { name: 'explore' }, target: ['.path-scroll', '.path-panel'], avatar: 'jonathan', advance: 'next',
    ja: 'これが{道|みち}で、{丸|まる}ひとつがモジュールひとつ。{好|す}きなモジュールを{選|えら}んでも{大丈夫|だいじょうぶ}。',
    sv: 'Det här är stigen. En cirkel är en modul. Du får välja vilken du vill.',
  },
  // Station 4 – Kurser: ämnena.
  {
    id: 'subjects', act: 3, station: 4, route: { name: 'explore' }, target: ['.system-bar.universitet'], avatar: 'jonathan', advance: 'pass',
    ja: '「Universitet」を{見|み}てみよう。',
    sv: 'Vi tittar på Universitet.',
  },
  {
    id: 'subjects-swipe', act: 3, station: 4, route: { name: 'explore' }, target: ['.path-sides'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{分野|ぶんや}は３つ：「STEM」「Humaniora」「Samhälle」。{横|よこ}にスワイプで{切|き}り{替|か}えます。',
    sv: 'Tre områden: STEM, Humaniora och Samhälle. Svep i sidled för att byta.',
  },
  // Station 5 – Kurser: prov och belöningar.
  {
    id: 'tests', act: 3, station: 5, route: { name: 'explore' }, avatar: 'jonathan-peppar', advance: 'next',
    ja: '{章|しょう}の{最後|さいご}に「Kapitelprov」（テスト）があります。{成績|せいせき}はAからF。',
    sv: 'Sist i varje kapitel finns ett kapitelprov. Betygen går från A till F.',
  },
  {
    id: 'rewards', act: 3, station: 5, route: { name: 'explore' }, avatar: 'jonathan-applad', advance: 'next',
    ja: 'モジュール10{個|こ}ごとに{宝箱|たからばこ}。コースを{終|お}えるとトロフィー。',
    sv: 'En kista efter var tionde modul. En pokal när en kurs är klar.',
  },
  // Station 6 – Repetition.
  {
    id: 'review-tab', act: 3, station: 6, route: { name: 'explore' }, target: tab('#/review'), avatar: 'jonathan', advance: 'pass',
    ja: '「Repetition」は{復習|ふくしゅう}。',
    sv: 'Repetition.',
  },
  {
    id: 'review', act: 3, station: 6, route: { name: 'review' }, avatar: 'jonathan-peppar', advance: 'next',
    ja: '{覚|おぼ}えた{言葉|ことば}は、{忘|わす}れかけたころに{戻|もど}ってきます。{明日|あした}は３つの{言葉|ことば}がここに。',
    sv: 'Orden kommer tillbaka när du håller på att glömma dem. I morgon väntar dina tre ord här.',
  },
  {
    id: 'review-more', act: 3, station: 6, route: { name: 'review' }, avatar: 'jonathan', advance: 'next',
    ja: 'もっと{練習|れんしゅう}したいときも、ここからできます。',
    sv: 'Vill du öva mer gör du det här.',
  },
  // Station 7 – Ordbok och listor.
  {
    id: 'dict-tab', act: 3, station: 7, route: { name: 'review' }, target: tab('#/dictionary'), avatar: 'jonathan', advance: 'pass',
    ja: '「Ordbok」は{辞書|じしょ}。',
    sv: 'Ordboken.',
  },
  {
    id: 'dict', act: 3, station: 7, route: { name: 'dictionary' }, target: ['input[aria-label="Sök i ordboken"]'], avatar: 'jonathan-funderar', advance: 'next',
    ja: 'スウェーデン{語|ご}、{日本語|にほんご}、かなで{検索|けんさく}できます。',
    sv: 'Sök på svenska, japanska eller kana.',
  },
  {
    id: 'dict-tools', act: 3, station: 7, route: { name: 'dictionary' }, target: ['.dict-tools'], avatar: 'jonathan-applad', advance: 'next',
    ja: '{道具|どうぐ}が４つ：{活用|かつよう}、{言葉|ことば}の{比較|ひかく}、en/ett、フレーズ。',
    sv: 'Fyra verktyg: böjning, jämför ord, en eller ett och fraser.',
  },
  {
    id: 'dict-lists', act: 3, station: 7, route: { name: 'dictionary' }, target: ['.dict-lists'], avatar: 'jonathan', advance: 'next',
    ja: '{覚|おぼ}えたい{言葉|ことば}は{保存|ほぞん}して、{自分|じぶん}のリストにできます。',
    sv: 'Spara ord du vill komma ihåg i egna listor.',
  },
  // Station 8 – Uraras sida.
  {
    id: 'home-tab', act: 3, station: 8, route: { name: 'dictionary' }, target: tab('#/'), avatar: 'jonathan', advance: 'pass',
    ja: '「Hem」でホームに{戻|もど}ろう。',
    sv: 'Tillbaka hem.',
  },
  {
    id: 'menu', act: 3, station: 8, route: { name: 'home' }, target: ['.urara-face'], avatar: 'jonathan', advance: 'pass',
    ja: '{最後|さいご}はあなたのページ。{顔|かお}を{押|お}します。',
    sv: 'Sist din egen sida, bakom ansiktet.',
  },
  {
    id: 'menu-rows', act: 3, station: 8, route: { name: 'urara' }, target: ['ul[aria-label="Uraras meny"]'], avatar: 'jonathan-applad', advance: 'next',
    ja: 'リスト、{統計|とうけい}、{設定|せってい}など。この{案内|あんない}は「Hjälp」（ヘルプ）でまた{見|み}られます。',
    sv: 'Listor, statistik, inställningar med mera. Introduktionen kan du se igen under Hjälp.',
  },
  {
    id: 'backup', act: 3, station: 8, route: { name: 'urara' }, target: ['.backup-row'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{大事|だいじ}：{記録|きろく}はこのスマホの{中|なか}だけ。ときどき「Säkerhetskopia」で{保存|ほぞん}してね。',
    sv: 'Viktigt: allt sparas bara på den här telefonen. Spara en säkerhetskopia ibland.',
  },
  {
    id: 'report', act: 3, station: 8, route: { name: 'urara' }, avatar: 'jonathan', advance: 'next',
    ja: 'おかしいところを{見|み}つけたら、「Rapportera fel」で{教|おし}えてね。',
    sv: 'Hittar du något fel: berätta med Rapportera fel.',
  },
  {
    id: 'start', act: 3, station: 8, route: { name: 'home' }, target: ['.today-go'], avatar: 'jonathan-stolt', advance: 'pass',
    sv: 'Nu börjar vi! Tryck här för din första modul.',
    ja: 'さあ、{始|はじ}めよう！ここを{押|お}して{最初|さいしょ}のモジュールへ。',
  },
];

/** 1.20: the steps of one act, for the dots in the bubble. */
export const actSteps = (act: TourStep['act']): TourStep[] => TOUR_STEPS.filter((s) => s.act === act);

/**
 * 1.19: the words of a step for this showing. The last step says "din första modul" the first time and "dagens
 * modul" when the tour is shown again, and wishes a merry Christmas only on Christmas Eve.
 */
export function tourText(step: TourStep, when: { again: boolean; christmas: boolean }): { sv: string; ja: string } {
  if (step.id !== 'start') return { sv: step.sv, ja: step.ja };
  const sv = when.again ? 'Nu börjar vi! Tryck här för dagens modul.' : step.sv;
  const ja = when.again ? 'さあ、{始|はじ}めよう！ここを{押|お}して{今日|きょう}のモジュールへ。' : step.ja;
  return when.christmas ? { sv: `${sv} God jul!`, ja: `${ja}メリークリスマス！` } : { sv, ja };
}

/** 1.20.2: the eight stations of act 3, for the help page (ui/screens/Help.tsx). */
export const STATIONS: { n: number; sv: string; ja: string }[] = [
  { n: 1, sv: 'Hem: dagens Swechan', ja: '{今日|きょう}のレッスン' },
  { n: 2, sv: 'Hem: sviten', ja: '{連続|れんぞく}{記録|きろく}' },
  { n: 3, sv: 'Kurser: stigarna', ja: 'コースの{道|みち}' },
  { n: 4, sv: 'Kurser: ämnena', ja: '{分野|ぶんや}と{章|しょう}' },
  { n: 5, sv: 'Kurser: prov och belöningar', ja: 'テストと{宝箱|たからばこ}' },
  { n: 6, sv: 'Repetition', ja: '{復習|ふくしゅう}' },
  { n: 7, sv: 'Ordbok och listor', ja: '{辞書|じしょ}とリスト' },
  { n: 8, sv: 'Uraras sida', ja: 'あなたのページ' },
];
/** The first step and the step after the last one of a part of the tour: act 1, or a station of act 3. */
export function tourRange(part: { act: 1 } | { station: number }): { from: number; until: number } {
  const is = (s: TourStep) => ('act' in part ? s.act === 1 : s.station === part.station && s.id !== 'start');
  const from = TOUR_STEPS.findIndex(is);
  let until = from;
  while (until < TOUR_STEPS.length && is(TOUR_STEPS[until]!)) until++;
  return { from, until };
}
