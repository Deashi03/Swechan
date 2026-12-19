/**
 * 1.19 (julklappen, planen "Plan: julhälsning och rundtur i Swechan", B5–B6): the guided tour. The app presents
 * itself like a game introduces its features: one thing at a time, on the real screens, with a spotlight on the
 * thing that is shown and Jonathan beside it with a speech bubble in Swedish and Japanese.
 *
 * The steps are data, so the same engine (ui/tour/TourOverlay.tsx) can introduce new features later.
 */
import type { Route } from '../ui/app/router';
import type { AvatarName } from '../ui/avatar/moments';

export type TourStep = {
  id: string;
  /** The screen the step is shown on. The engine goes there if the tap before did not. */
  route: Route;
  /** CSS selectors for the element in the spotlight, the first that exists wins. None = a bubble in the middle. */
  target?: string[];
  sv: string;
  /** Japanese with furigana markup ({漢字|かんじ}). */
  ja: string;
  avatar: AvatarName;
  /**
   * How the step goes on:
   * - 'next': a button in the bubble (nothing in the spotlight can be tapped);
   * - 'tap': a tap on the spotlit element, which does nothing else;
   * - 'pass': a tap on the spotlit element, which also does what it always does (opens the menu, changes tab).
   */
  advance: 'next' | 'tap' | 'pass';
  /** Text of the button for 'next'. */
  nextLabel?: string;
};

const tab = (hash: string) => [`.tabbar a[href="${hash}"]`];

export const TOUR_STEPS: TourStep[] = [
  {
    id: 'hello', route: { name: 'home' }, avatar: 'jonathan-vinkar', advance: 'next', nextLabel: 'Visa mig',
    sv: 'Det här är Swechan, din app för svenska. Jag visar dig runt. Tryck där det lyser.',
    ja: 'これがSwechan、あなたのスウェーデン{語|ご}アプリです。{案内|あんない}するね。{光|ひか}っているところを{押|お}してください。',
  },
  {
    id: 'day', route: { name: 'home' }, target: ['.day-card'], avatar: 'jonathan', advance: 'tap',
    sv: 'Dagens pass. Varje dag repeterar du ord du har lärt dig och lär dig tio nya i en modul.',
    ja: '{今日|きょう}のレッスン。{毎日|まいにち}、{覚|おぼ}えた{言葉|ことば}を{復習|ふくしゅう}して、モジュールで{新|あたら}しい{言葉|ことば}を10{個|こ}{覚|おぼ}えます。',
  },
  {
    id: 'wotd', route: { name: 'home' }, target: ['.wotd'], avatar: 'jonathan-funderar', advance: 'pass',
    sv: 'Dagens ord. Tryck på kortet för att vända det.',
    ja: '{今日|きょう}の{言葉|ことば}。カードを{押|お}して{裏返|うらがえ}してみて。',
  },
  {
    id: 'streak', route: { name: 'home' }, target: ['.home-week', '.pill.streak'], avatar: 'jonathan-peppar', advance: 'tap',
    sv: 'Sviten. Varje dag du gör passet fylls en prick, och sviten växer. Missar du en dag räddar en freeze sviten.',
    ja: '{連続|れんぞく}{記録|きろく}。{毎日|まいにち}レッスンをすると{丸|まる}がひとつ{埋|う}まって、{記録|きろく}が{伸|の}びます。{休|やす}んだ{日|ひ}はフリーズが{記録|きろく}を{守|まも}ってくれます。',
  },
  {
    id: 'menu', route: { name: 'home' }, target: ['.urara-face'], avatar: 'jonathan', advance: 'pass',
    sv: 'Här är din meny. Tryck på ditt ansikte.',
    ja: 'ここがあなたのメニュー。{自分|じぶん}の{顔|かお}を{押|お}してね。',
  },
  {
    id: 'menu-rows', route: { name: 'urara' }, target: ['ul[aria-label="Uraras meny"]'], avatar: 'jonathan-applad', advance: 'next', nextLabel: 'Nästa',
    sv: 'Dina egna ordlistor, statistik, kapitelproven, kistorna (en efter var tionde modul), pokalerna, säkerhetskopian och inställningarna.',
    ja: '{自分|じぶん}の{単語|たんご}リスト、{統計|とうけい}、{章|しょう}のテスト、{宝箱|たからばこ}（10モジュールごとに1つ）、トロフィー、バックアップ、そして{設定|せってい}。',
  },
  {
    id: 'courses-tab', route: { name: 'urara' }, target: tab('#/explore'), avatar: 'jonathan', advance: 'pass',
    sv: 'Kurser. Tryck här.',
    ja: 'コース。ここを{押|お}して。',
  },
  {
    id: 'courses', route: { name: 'explore' }, avatar: 'jonathan-funderar', advance: 'next', nextLabel: 'Nästa',
    sv: 'Här är stigarna: Vardagssvenska, Grundsvenska och Universitet. Appen föreslår nästa modul, men du får göra vilken du vill.',
    ja: 'ここがコースの{道|みち}：{日常|にちじょう}スウェーデン{語|ご}、{基礎|きそ}スウェーデン{語|ご}、{大学|だいがく}。アプリが{次|つぎ}のモジュールを{勧|すす}めますが、どれをやっても{大丈夫|だいじょうぶ}。',
  },
  {
    id: 'review-tab', route: { name: 'explore' }, target: tab('#/review'), avatar: 'jonathan', advance: 'pass',
    sv: 'Repetition. Tryck här.',
    ja: '{復習|ふくしゅう}。ここを{押|お}して。',
  },
  {
    id: 'review', route: { name: 'review' }, avatar: 'jonathan-peppar', advance: 'next', nextLabel: 'Nästa',
    sv: 'Orden kommer tillbaka precis när du håller på att glömma dem. Vill du öva mer än dagens pass gör du det här.',
    ja: '{言葉|ことば}は{忘|わす}れかけたころに{戻|もど}ってきます。{今日|きょう}のレッスン{以上|いじょう}に{練習|れんしゅう}したいときはここで。',
  },
  {
    id: 'dict-tab', route: { name: 'review' }, target: tab('#/dictionary'), avatar: 'jonathan', advance: 'pass',
    sv: 'Ordboken. Tryck här.',
    ja: '{辞書|じしょ}。ここを{押|お}して。',
  },
  {
    id: 'dict', route: { name: 'dictionary' }, target: ['input[aria-label="Sök i ordboken"]'], avatar: 'jonathan-funderar', advance: 'next', nextLabel: 'Nästa',
    sv: 'Sök på svenska, japanska eller kana. Spara ord du vill komma ihåg.',
    ja: 'スウェーデン{語|ご}、{日本語|にほんご}、かなで{検索|けんさく}できます。{覚|おぼ}えたい{言葉|ことば}は{保存|ほぞん}しよう。',
  },
  {
    id: 'dict-tools', route: { name: 'dictionary' }, target: ['.dict-tools'], avatar: 'jonathan-applad', advance: 'next', nextLabel: 'Nästa',
    sv: 'Fyra verktyg: böjning, jämför ord, en eller ett och fraser. Under dem ligger dina sparade ord och listor.',
    ja: '４つの{道具|どうぐ}：{活用|かつよう}、{言葉|ことば}の{比較|ひかく}、en か ett か、フレーズ。その{下|した}に{保存|ほぞん}した{言葉|ことば}とリストがあります。',
  },
  {
    id: 'home-tab', route: { name: 'dictionary' }, target: tab('#/'), avatar: 'jonathan', advance: 'pass',
    sv: 'Tillbaka hem.',
    ja: 'ホームに{戻|もど}ろう。',
  },
  {
    id: 'start', route: { name: 'home' }, target: ['.today-go'], avatar: 'jonathan-stolt', advance: 'pass',
    sv: 'Nu börjar vi! Tryck här för din första modul.',
    ja: 'さあ、{始|はじ}めよう！ここを{押|お}して{最初|さいしょ}のモジュールへ。',
  },
];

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
