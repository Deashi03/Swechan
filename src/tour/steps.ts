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
  // Act 3: the rest of the systems, as eight stations on the real screens (1.20.2). The order follows the tabs
  // from left to right and ends where she is to begin.
  // Station 1 – Hem: dagens Swechan.
  {
    id: 'today', act: 3, station: 1, route: { name: 'home' }, target: ['.day-card'], avatar: 'jonathan', advance: 'next',
    ja: '「Hem」は{毎日|まいにち}の{出発点|しゅっぱつてん}。{左|ひだり}が{今日|きょう}のモジュール、{右|みぎ}が{今日|きょう}の{復習|ふくしゅう}です。{新|あたら}しい{言葉|ことば}は１{日|にち}10{個|こ}まで。',
    sv: 'Hem är där dagen börjar. Till vänster dagens modul, till höger dagens repetition. Högst tio nya ord om dagen.',
  },
  {
    id: 'wotd', act: 3, station: 1, route: { name: 'home' }, target: ['.wotd'], avatar: 'jonathan-funderar', advance: 'pass',
    ja: '「Dagens ord」は{今日|きょう}の{言葉|ことば}。カードを{押|お}して{裏返|うらがえ}してみて。',
    sv: 'Dagens ord. Tryck på kortet för att vända det.',
  },
  // Station 2 – Hem: sviten.
  {
    id: 'streak', act: 3, station: 2, route: { name: 'home' }, target: ['.home-week', '.pill.streak'], avatar: 'jonathan-peppar', advance: 'tap',
    ja: '{連続|れんぞく}{記録|きろく}。{毎日|まいにち}レッスンをすると{丸|まる}がひとつ{埋|う}まって、{記録|きろく}が{伸|の}びます。{休|やす}んだ{日|ひ}はフリーズが{記録|きろく}を{守|まも}ってくれます。',
    sv: 'Sviten. Varje dag du gör passet fylls en prick, och sviten växer. Missar du en dag räddar en freeze sviten.',
  },
  {
    id: 'vacation', act: 3, station: 2, route: { name: 'home' }, avatar: 'jonathan', advance: 'next',
    ja: '{旅行|りょこう}などで{長|なが}く{休|やす}むときは、「Inställningar」（{設定|せってい}）の「Semester」（{休暇|きゅうか}）で{記録|きろく}を{止|と}めておけます。',
    sv: 'Är du borta länge, till exempel på resa, kan du pausa sviten med Semester i Inställningar.',
  },
  // Station 3 – Kurser: stigarna.
  {
    id: 'courses-tab', act: 3, station: 3, route: { name: 'home' }, target: tab('#/explore'), avatar: 'jonathan', advance: 'pass',
    ja: '「Kurser」はコース。ここを{押|お}して。',
    sv: 'Kurser. Tryck här.',
  },
  {
    id: 'courses', act: 3, station: 3, route: { name: 'explore' }, target: ['.system-bars'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{道|みち}が３つあります。「Vardagssvenska」は{日常|にちじょう}のスウェーデン{語|ご}、「Grundsvenska」は{基礎|きそ}、「Universitet」は{大学|だいがく}の{言葉|ことば}。',
    sv: 'Det finns tre stigar: Vardagssvenska, Grundsvenska och Universitet.',
  },
  {
    id: 'path', act: 3, station: 3, route: { name: 'explore' }, target: ['.path-scroll', '.path-panel'], avatar: 'jonathan', advance: 'next',
    ja: 'これが{道|みち}。{丸|まる}ひとつがモジュールひとつです。アプリが{次|つぎ}のモジュールを{勧|すす}めて、３つの{道|みち}を{順番|じゅんばん}に{進|すす}みますが、{好|す}きなモジュールを{選|えら}んでも{大丈夫|だいじょうぶ}。',
    sv: 'Det här är stigen. En cirkel är en modul. Appen föreslår nästa modul och stigarna turas om, men du får välja vilken du vill.',
  },
  // Station 4 – Kurser: ämnena.
  {
    id: 'subjects', act: 3, station: 4, route: { name: 'explore' }, target: ['.system-bar.universitet'], avatar: 'jonathan', advance: 'pass',
    ja: '「Universitet」を{押|お}してみて。',
    sv: 'Tryck på Universitet.',
  },
  {
    id: 'subjects-swipe', act: 3, station: 4, route: { name: 'explore' }, target: ['.path-sides'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '「Universitet」には３つの{分野|ぶんや}：「STEM」（{理系|りけい}）、「Humaniora」（{人文|じんぶん}）、「Samhälle」（{社会|しゃかい}）。{横|よこ}にスワイプして{切|き}り{替|か}えます。モジュールは{章|しょう}ごとに{並|なら}んでいます。',
    sv: 'Universitet har tre områden: STEM, Humaniora och Samhälle. Svep i sidled för att byta. Modulerna är ordnade i kapitel.',
  },
  // Station 5 – Kurser: prov och belöningar.
  {
    id: 'tests', act: 3, station: 5, route: { name: 'explore' }, avatar: 'jonathan-peppar', advance: 'next',
    ja: '{章|しょう}の{最後|さいご}には「Kapitelprov」（{章|しょう}のテスト）があります。{成績|せいせき}はAからF。Fでも、もう{一度|いちど}{受|う}けられます。',
    sv: 'Sist i varje kapitel finns ett kapitelprov. Betygen går från A till F. Vid F får du göra om provet.',
  },
  {
    id: 'rewards', act: 3, station: 5, route: { name: 'explore' }, avatar: 'jonathan-applad', advance: 'next',
    ja: 'モジュールを10{個|こ}{終|お}えるごとに{宝箱|たからばこ}がひとつ{開|ひら}きます。コースを{終|お}えるとトロフィーがもらえます。',
    sv: 'Efter var tionde modul öppnas en kista. När en kurs är klar får du en pokal.',
  },
  // Station 6 – Repetition.
  {
    id: 'review-tab', act: 3, station: 6, route: { name: 'explore' }, target: tab('#/review'), avatar: 'jonathan', advance: 'pass',
    ja: '「Repetition」は{復習|ふくしゅう}。ここを{押|お}して。',
    sv: 'Repetition. Tryck här.',
  },
  {
    id: 'review', act: 3, station: 6, route: { name: 'review' }, avatar: 'jonathan-peppar', advance: 'next',
    ja: '{覚|おぼ}えた{言葉|ことば}は、{忘|わす}れかけたころに{戻|もど}ってきます。{明日|あした}は、さっきの３つの{言葉|ことば}がここで{待|ま}っています。',
    sv: 'Orden du har lärt dig kommer tillbaka precis när du håller på att glömma dem. I morgon väntar dina tre ord här.',
  },
  {
    id: 'review-more', act: 3, station: 6, route: { name: 'review' }, avatar: 'jonathan', advance: 'next',
    ja: '{今日|きょう}の{分|ぶん}より{多|おお}く{練習|れんしゅう}したいときも、{間違|まちが}えた{言葉|ことば}だけ{練習|れんしゅう}したいときも、ここからできます。',
    sv: 'Vill du öva mer än dagens pass, eller bara på orden du missade, gör du det här.',
  },
  // Station 7 – Ordbok och listor.
  {
    id: 'dict-tab', act: 3, station: 7, route: { name: 'review' }, target: tab('#/dictionary'), avatar: 'jonathan', advance: 'pass',
    ja: '「Ordbok」は{辞書|じしょ}。ここを{押|お}して。',
    sv: 'Ordboken. Tryck här.',
  },
  {
    id: 'dict', act: 3, station: 7, route: { name: 'dictionary' }, target: ['input[aria-label="Sök i ordboken"]'], avatar: 'jonathan-funderar', advance: 'next',
    ja: 'スウェーデン{語|ご}、{日本語|にほんご}、かなで{検索|けんさく}できます。アプリの{中|なか}のスウェーデン{語|ご}は、どこでも{押|お}せば{辞書|じしょ}が{開|ひら}きます。',
    sv: 'Sök på svenska, japanska eller kana. Tryck på ett svenskt ord var som helst i appen, så öppnas ordboken.',
  },
  {
    id: 'dict-tools', act: 3, station: 7, route: { name: 'dictionary' }, target: ['.dict-tools'], avatar: 'jonathan-applad', advance: 'next',
    ja: '{道具|どうぐ}が４つ：「Böjning」は{活用|かつよう}、「Jämför ord」は{言葉|ことば}の{比較|ひかく}、「En eller ett」、「Fraser」はフレーズ。',
    sv: 'Fyra verktyg: Böjning, Jämför ord, En eller ett och Fraser.',
  },
  {
    id: 'dict-lists', act: 3, station: 7, route: { name: 'dictionary' }, target: ['.dict-lists'], avatar: 'jonathan', advance: 'next',
    ja: '{覚|おぼ}えたい{言葉|ことば}は{保存|ほぞん}して、{自分|じぶん}のリストにまとめられます。リストの{言葉|ことば}だけを{練習|れんしゅう}することもできます。',
    sv: 'Spara ord du vill komma ihåg och samla dem i egna listor. Du kan öva på bara orden i en lista.',
  },
  // Station 8 – Uraras sida.
  {
    id: 'home-tab', act: 3, station: 8, route: { name: 'dictionary' }, target: tab('#/'), avatar: 'jonathan', advance: 'pass',
    ja: '「Hem」でホームに{戻|もど}ろう。',
    sv: 'Tillbaka hem.',
  },
  {
    id: 'menu', act: 3, station: 8, route: { name: 'home' }, target: ['.urara-face'], avatar: 'jonathan', advance: 'pass',
    ja: '{最後|さいご}はあなたのページ。{自分|じぶん}の{顔|かお}を{押|お}してね。',
    sv: 'Sist din egen sida. Tryck på ditt ansikte.',
  },
  {
    id: 'menu-rows', act: 3, station: 8, route: { name: 'urara' }, target: ['ul[aria-label="Uraras meny"]'], avatar: 'jonathan-applad', advance: 'next',
    ja: '{自分|じぶん}のリスト、{統計|とうけい}、テストと{宝箱|たからばこ}とトロフィー、バックアップ、{設定|せってい}、そして「Hjälp」（ヘルプ）。この{案内|あんない}は「Hjälp」からいつでも{見直|みなお}せます。',
    sv: 'Dina listor, statistik, prov, kistor och pokaler, säkerhetskopian, inställningarna och Hjälp. Den här introduktionen kan du alltid se igen under Hjälp.',
  },
  {
    id: 'backup', act: 3, station: 8, route: { name: 'urara' }, target: ['.backup-row'], avatar: 'jonathan-funderar', advance: 'next',
    ja: '{大事|だいじ}なこと：{学習|がくしゅう}の{記録|きろく}はこのスマホの{中|なか}だけにあります。ときどき「Säkerhetskopia」（バックアップ）で{保存|ほぞん}してね。',
    sv: 'Viktigt: allt du har lärt dig sparas bara på den här telefonen. Spara en säkerhetskopia ibland.',
  },
  {
    id: 'report', act: 3, station: 8, route: { name: 'urara' }, avatar: 'jonathan', advance: 'next',
    ja: '{言葉|ことば}や{訳|やく}におかしいところを{見|み}つけたら、カードの「Rapportera fel」（{間違|まちが}いを{報告|ほうこく}）から{教|おし}えてね。',
    sv: 'Hittar du något som är fel i ett ord eller en översättning: berätta med Rapportera fel på kortet.',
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
