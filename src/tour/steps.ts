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
  /** Text of the button for 'next' (Japanese). */
  nextLabel?: string;
  /** 1.20.1: the button opens this screen instead of going to the next step (the tutorial module). */
  open?: Route;
};

const tab = (hash: string) => [`.tabbar a[href="${hash}"]`];

export const TOUR_STEPS: TourStep[] = [
  // Act 1: the overview. Four steps, nothing in depth.
  {
    id: 'hello', act: 1, route: { name: 'home' }, avatar: 'jonathan-vinkar', advance: 'next', nextLabel: '{見|み}せて',
    ja: 'これがSwechan、あなたのスウェーデン{語|ご}アプリです。まずは{全体|ぜんたい}をさっと{見|み}てみよう。',
    sv: 'Det här är Swechan, din app för svenska. Först en snabb titt på helheten.',
  },
  {
    id: 'day', act: 1, route: { name: 'home' }, target: ['.day-card'], avatar: 'jonathan', advance: 'tap',
    ja: '{毎日|まいにち}やることは２つだけ。{新|あたら}しい{言葉|ことば}を{覚|おぼ}えるモジュールと、{覚|おぼ}えた{言葉|ことば}の{復習|ふくしゅう}です。{光|ひか}っているところを{押|お}してね。',
    sv: 'Varje dag gör du bara två saker: en modul med nya ord och en repetition av ord du har lärt dig. Tryck där det lyser.',
  },
  {
    id: 'tabs', act: 1, route: { name: 'home' }, target: ['.tabbar'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{下|した}にタブが４つ。「Hem」はホーム、「Kurser」はコース、「Repetition」は{復習|ふくしゅう}、「Ordbok」は{辞書|じしょ}。あとでひとつずつ{案内|あんない}するね。',
    sv: 'Fyra flikar längst ner: Hem, Kurser, Repetition och Ordbok. Jag visar dem en i taget senare.',
  },
  {
    id: 'face', act: 1, route: { name: 'home' }, target: ['.urara-face'], avatar: 'jonathan-peppar', advance: 'tap',
    ja: 'この{顔|かお}の{奥|おく}があなたのページ。{単語|たんご}リストや{統計|とうけい}、{設定|せってい}はここにあります。',
    sv: 'Bakom ansiktet finns din egen sida: ordlistor, statistik och inställningar.',
  },
  // Act 2: the tutorial module (tour/tutorial.ts, ui/screens/Tutorial.tsx). The tour waits on this step while
  // she does it; left half-way, the step is where she finds her way back in.
  {
    id: 'tutorial', act: 2, route: { name: 'home' }, avatar: 'jonathan-stolt', advance: 'next', nextLabel: '{始|はじ}める', open: { name: 'tutorial' },
    ja: 'まずは{一緒|いっしょ}にやってみよう。{言葉|ことば}３つの{小|ちい}さなモジュールを{用意|ようい}しました。',
    sv: 'Nu provar vi tillsammans. Jag har gjort en liten modul med tre ord.',
  },
  // Act 3: the rest of the systems. (Etapp 3 rebuilds these steps as eight stations.)
  {
    id: 'wotd', act: 3, route: { name: 'home' }, target: ['.wotd'], avatar: 'jonathan-funderar', advance: 'pass',
    ja: '「Dagens ord」は{今日|きょう}の{言葉|ことば}。カードを{押|お}して{裏返|うらがえ}してみて。',
    sv: 'Dagens ord. Tryck på kortet för att vända det.',
  },
  {
    id: 'streak', act: 3, route: { name: 'home' }, target: ['.home-week', '.pill.streak'], avatar: 'jonathan-peppar', advance: 'tap',
    ja: '{連続|れんぞく}{記録|きろく}。{毎日|まいにち}レッスンをすると{丸|まる}がひとつ{埋|う}まって、{記録|きろく}が{伸|の}びます。{休|やす}んだ{日|ひ}はフリーズが{記録|きろく}を{守|まも}ってくれます。',
    sv: 'Sviten. Varje dag du gör passet fylls en prick, och sviten växer. Missar du en dag räddar en freeze sviten.',
  },
  {
    id: 'menu', act: 3, route: { name: 'home' }, target: ['.urara-face'], avatar: 'jonathan', advance: 'pass',
    ja: 'あなたのページを{開|ひら}いてみよう。{自分|じぶん}の{顔|かお}を{押|お}してね。',
    sv: 'Nu öppnar vi din sida. Tryck på ditt ansikte.',
  },
  {
    id: 'menu-rows', act: 3, route: { name: 'urara' }, target: ['ul[aria-label="Uraras meny"]'], avatar: 'jonathan-applad', advance: 'next',
    ja: '{自分|じぶん}の{単語|たんご}リスト、{統計|とうけい}、{章|しょう}のテスト、{宝箱|たからばこ}（10モジュールごとに1つ）、トロフィー、バックアップ、そして{設定|せってい}。',
    sv: 'Dina egna ordlistor, statistik, kapitelproven, kistorna (en efter var tionde modul), pokalerna, säkerhetskopian och inställningarna.',
  },
  {
    id: 'courses-tab', act: 3, route: { name: 'urara' }, target: tab('#/explore'), avatar: 'jonathan', advance: 'pass',
    ja: '「Kurser」はコース。ここを{押|お}して。',
    sv: 'Kurser. Tryck här.',
  },
  {
    id: 'courses', act: 3, route: { name: 'explore' }, avatar: 'jonathan-funderar', advance: 'next',
    ja: 'ここに{道|みち}が３つ：「Vardagssvenska」は{日常|にちじょう}のスウェーデン{語|ご}、「Grundsvenska」は{基礎|きそ}、「Universitet」は{大学|だいがく}。アプリが{次|つぎ}のモジュールを{勧|すす}めますが、どれをやっても{大丈夫|だいじょうぶ}。',
    sv: 'Här är de tre stigarna: Vardagssvenska, Grundsvenska och Universitet. Appen föreslår nästa modul, men du får göra vilken du vill.',
  },
  {
    id: 'review-tab', act: 3, route: { name: 'explore' }, target: tab('#/review'), avatar: 'jonathan', advance: 'pass',
    ja: '「Repetition」は{復習|ふくしゅう}。ここを{押|お}して。',
    sv: 'Repetition. Tryck här.',
  },
  {
    id: 'review', act: 3, route: { name: 'review' }, avatar: 'jonathan-peppar', advance: 'next',
    ja: '{言葉|ことば}は{忘|わす}れかけたころに{戻|もど}ってきます。{今日|きょう}のレッスン{以上|いじょう}に{練習|れんしゅう}したいときはここで。',
    sv: 'Orden kommer tillbaka precis när du håller på att glömma dem. Vill du öva mer än dagens pass gör du det här.',
  },
  {
    id: 'dict-tab', act: 3, route: { name: 'review' }, target: tab('#/dictionary'), avatar: 'jonathan', advance: 'pass',
    ja: '「Ordbok」は{辞書|じしょ}。ここを{押|お}して。',
    sv: 'Ordboken. Tryck här.',
  },
  {
    id: 'dict', act: 3, route: { name: 'dictionary' }, target: ['input[aria-label="Sök i ordboken"]'], avatar: 'jonathan-funderar', advance: 'next',
    ja: 'スウェーデン{語|ご}、{日本語|にほんご}、かなで{検索|けんさく}できます。{覚|おぼ}えたい{言葉|ことば}は{保存|ほぞん}しよう。',
    sv: 'Sök på svenska, japanska eller kana. Spara ord du vill komma ihåg.',
  },
  {
    id: 'dict-tools', act: 3, route: { name: 'dictionary' }, target: ['.dict-tools'], avatar: 'jonathan-applad', advance: 'next',
    ja: '４つの{道具|どうぐ}：{活用|かつよう}、{言葉|ことば}の{比較|ひかく}、en か ett か、フレーズ。その{下|した}に{保存|ほぞん}した{言葉|ことば}とリストがあります。',
    sv: 'Fyra verktyg: böjning, jämför ord, en eller ett och fraser. Under dem ligger dina sparade ord och listor.',
  },
  {
    id: 'home-tab', act: 3, route: { name: 'dictionary' }, target: tab('#/'), avatar: 'jonathan', advance: 'pass',
    ja: '「Hem」でホームに{戻|もど}ろう。',
    sv: 'Tillbaka hem.',
  },
  {
    id: 'start', act: 3, route: { name: 'home' }, target: ['.today-go'], avatar: 'jonathan-stolt', advance: 'pass',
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
