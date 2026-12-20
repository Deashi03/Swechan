/**
 * 1.20.1 (planen "Plan för introduktion och tutorial i Swechan", akt 2): the tutorial module "Så fungerar en modul".
 * Three words – god jul, jag älskar dig, välkommen hem – in a FIXED order of exercises, so that every kind of
 * exercise the three phrases can show comes once, from the easiest to the hardest; then the letter as the reading
 * text and its two questions. Coach marks (ui/tour/Spotlight.tsx) pause the module the first time something new is
 * on the screen and point at it, in Japanese.
 *
 * The module lives outside the catalogue on purpose: three words, two questions and a question where every answer
 * is right break the module schema (5, 10 or 15–20 words, at least three questions, one right answer). So the
 * published modules, the stigar, the chests and the quality contract are untouched. The words are real dictionary
 * entries (data/dictionary/x-introduktion.json and "jag älskar dig"), and they become review cards.
 */
import { getContent } from '../content/repository';
import type { ModuleWord } from '../content/schema';
import { DIMENSION_OF, type ExerciseType } from '../learning/exercises/types';
import { wordsFromLearn } from '../learning/learnPlan';
import { now as clockNow, todayStudyDate } from '../lib/clock';
import { addWordsToReview } from '../repetition/reviewService';
import { getMeta, setMeta } from '../storage/db';
import { getSettings } from '../storage/settings';
import type { LearnPlanItem, LearnSessionState } from '../storage/types';
import { markDayCompleted } from '../streak/streakService';
import type { AvatarName } from '../ui/avatar/moments';

const JUL = 's.god-jul.1';
const ALSKAR = 's.jag-älskar-dig.1';
const HEM = 's.välkommen-hem.1';

export const TUTORIAL_WORDS: ModuleWord[] = [JUL, ALSKAR, HEM].map((senseId) => ({ senseId, active: true }));
/** The three words, and a few everyday phrases for the wrong options (never taught here). */
export const TUTORIAL_POOL = [JUL, ALSKAR, HEM, 's.god-morgon.1', 's.god-natt.1', 's.välkommen-in.1', 's.lycka-till.1', 's.hej-då.1'];
const SEED = 20261224;

const intro = (senseId: string): LearnPlanItem => ({ kind: 'intro', senseId, batch: 0 });
const ex = (senseId: string, exerciseType: ExerciseType, partners?: string[]): LearnPlanItem =>
  ({ kind: 'exercise', senseId, exerciseType, dimension: DIMENSION_OF[exerciseType], batch: 0, ...(partners ? { partners } : {}) });

/** The fixed order: the numbers are the rows of the plan's table (3–17). */
export function buildTutorialPlan(): LearnPlanItem[] {
  return [
    intro(JUL), ex(JUL, 'meaning_choice'),
    intro(ALSKAR), ex(ALSKAR, 'image_choice'),
    intro(HEM), ex(HEM, 'meaning_choice'),
    ex(JUL, 'match', [ALSKAR, HEM]),
    ex(JUL, 'listen_choice'),
    ex(HEM, 'reverse_choice'),
    ex(ALSKAR, 'image_pick'),
    ex(JUL, 'context_choice'),
    ex(HEM, 'listen_sentence'),
    ex(HEM, 'spelling'),
    ex(JUL, 'dictation'),
    ex(ALSKAR, 'sentence_write'),
  ];
}

export type TutorialPhase = 'module' | 'learn' | 'later' | 'letter' | 'questions' | 'done';
export type TutorialState = {
  phase: TutorialPhase;
  learn: LearnSessionState;
  /** Coach marks already shown (keys). */
  seen: string[];
  /** The first time it was finished. A later run is a replay: no cards, no streak. */
  doneAt?: number;
  replay?: boolean;
};

const fresh = (prev?: TutorialState): TutorialState => ({
  phase: 'module', learn: { seed: SEED, plan: buildTutorialPlan(), index: 0, results: {} }, seen: [],
  ...(prev?.doneAt ? { doneAt: prev.doneAt, replay: true } : {}),
});

/** Goes on where it was; a finished tutorial starts again from the beginning, as a replay. */
export async function startOrResumeTutorial(): Promise<TutorialState> {
  const saved = await getMeta<TutorialState>('tutorial');
  if (saved && saved.phase !== 'done') return saved;
  const next = fresh(saved);
  await setMeta('tutorial', next);
  return next;
}
/** Always from the beginning (the introduction is shown again). */
export async function restartTutorial(): Promise<TutorialState> {
  const next = fresh(await getMeta<TutorialState>('tutorial'));
  await setMeta('tutorial', next);
  return next;
}
export const saveTutorial = (s: TutorialState): Promise<void> => setMeta('tutorial', s);

/** Step 1 is done: the three words become review cards, with the ratings from the exercises. Not in a replay. */
export async function finishTutorialLearn(s: TutorialState, at: Date = clockNow()): Promise<TutorialState> {
  if (!s.replay) {
    const today = await todayStudyDate(at);
    await addWordsToReview(wordsFromLearn(TUTORIAL_WORDS, s.learn, getContent()), 'personal', at, today, (await getSettings()).timeZone);
  }
  const next: TutorialState = { ...s, phase: 'later' };
  await saveTutorial(next);
  return next;
}

/**
 * The module is done: the day counts for the streak (the first day), but not as the day's module and not among
 * the day's ten new words, so the first real module can be done the same day. Not in a replay, and not when the
 * module was skipped.
 */
export async function finishTutorial(s: TutorialState, opts: { skipped?: boolean } = {}, at: Date = clockNow()): Promise<TutorialState> {
  const first = !s.replay && !s.doneAt && !opts.skipped;
  if (first) await markDayCompleted(await todayStudyDate(at));
  const next: TutorialState = { ...s, phase: 'done', ...(first ? { doneAt: at.getTime() } : {}) };
  await saveTutorial(next);
  return next;
}

// ---------------------------------------------------------------------------------------------------------------
// The letter (the reading text) and its two questions. The product owner's own words, 19 December.

export const LETTER = {
  titleSv: 'Ett brev till dig',
  paragraphs: [
    'God jul Urara,',
    'Det här är min julklapp till dig. Den tog lite över två månader att skapa och jag hoppas verkligen att du får användning för den.',
    'Välkommen hem, jag älskar dig,',
    'Jonathan',
  ],
  /** Beslut B4 (rekommendationen): shown when she asks for it. A draft, to be checked by the product owner. */
  ja: [
    'メリークリスマス、ウララ。',
    'これは{私|わたし}からあなたへのクリスマスプレゼントです。{作|つく}るのに２か{月|げつ}ちょっとかかりました。たくさん{使|つか}ってもらえたら、{本当|ほんとう}にうれしいです。',
    'おかえりなさい。{愛|あい}してるよ。',
    'ジョナサン',
  ],
};

export type TutorialQuestion = { id: string; promptSv: string; promptJa: string; options: string[]; /** null: every answer is right. */ correctIndex: number | null; explanationSv: string; explanationJa: string };
export const LETTER_QUESTIONS: TutorialQuestion[] = [
  {
    id: 'q1', promptSv: 'Vad använder man den här appen för?', promptJa: 'このアプリは{何|なに}に{使|つか}いますか。',
    options: ['För att lära sig svenska', 'För att beställa pizza', 'För att se vädret', 'För att räkna får'], correctIndex: 0,
    explanationSv: 'Swechan är till för att lära sig svenska, lite varje dag.',
    explanationJa: 'Swechanは、{毎日|まいにち}{少|すこ}しずつスウェーデン{語|ご}を{学|まな}ぶためのアプリです。',
  },
  {
    id: 'q2', promptSv: 'Är du älskad?', promptJa: 'あなたは{愛|あい}されていますか。',
    options: ['Ja', 'Jättemycket', 'Ja jätte jätte mycket', 'Jag är jätteälskad'], correctIndex: null,
    explanationSv: 'Alla svar är rätt. Du är jätteälskad.',
    explanationJa: 'どれも{正解|せいかい}。あなたはとても{愛|あい}されています。',
  },
];

// ---------------------------------------------------------------------------------------------------------------
// "Kommer senare": the kinds of exercise the three phrases cannot show.

export const LATER_TYPES: { sv: string; ja: string; example: string }[] = [
  { sv: 'Böjning', ja: '{言葉|ことば}の{形|かたち}を{変|か}えて{書|か}く{問題|もんだい}（{活用|かつよう}）。', example: 'en bil → två bilar' },
  { sv: 'En eller ett', ja: '{名詞|めいし}が en か ett かを{選|えら}ぶ{問題|もんだい}。', example: 'en bok · ett hus' },
  { sv: 'Preposition', ja: '{言葉|ことば}と{一緒|いっしょ}に{使|つか}う{前置詞|ぜんちし}を{選|えら}ぶ{問題|もんだい}。', example: 'tänka på · på golvet' },
  { sv: 'Synonymer', ja: '{似|に}ている{言葉|ことば}の{違|ちが}いを{選|えら}ぶ{問題|もんだい}。', example: 'stor · enorm' },
  { sv: 'Svenska till japanska', ja: 'よく{覚|おぼ}えた{言葉|ことば}は、{復習|ふくしゅう}で{日本語|にほんご}の{意味|いみ}を{書|か}きます。', example: 'hund → いぬ' },
];

// ---------------------------------------------------------------------------------------------------------------
// The pauses.

export type CoachMark = {
  key: string;
  /** CSS selectors of what is pointed at; the first that exists wins. None: a bubble in the middle. */
  target?: string[];
  ja: string;
  sv: string;
  avatar: AvatarName;
  /** 'next': a button in the bubble; 'pass': a tap on the target, which also does what it always does. */
  advance: 'next' | 'pass';
  /** The mark waits, unseen, until its target is on the screen (the answer box comes after the answer). */
  wait?: boolean;
  /** Escape is sent when the mark is left (closes the menu it explained). */
  escape?: boolean;
};

const M = (key: string, avatar: AvatarName, target: string[] | undefined, ja: string, sv: string, more: Partial<CoachMark> = {}): CoachMark =>
  ({ key, avatar, ...(target ? { target } : {}), ja, sv, advance: 'next', ...more });

export const MODULE_MARKS: CoachMark[] = [
  M('module-steps', 'jonathan-vinkar', ['.tutorial-steps'],
    'モジュールは３ステップ：{言葉|ことば}、{文章|ぶんしょう}、{会話|かいわ}。',
    'En modul har tre steg: orden, texten och samtalet.'),
];

const CARD_MARKS: CoachMark[] = [
  M('card-speak', 'jonathan', ['.intro-card .icon-btn'],
    'スピーカーで{発音|はつおん}が{聞|き}けます。{長押|ながお}しでゆっくり。',
    'Högtalaren läser upp ordet. Håll inne för långsamt.', { advance: 'pass' }),
  M('card-next', 'jonathan-funderar', ['.frame-foot .btn.block'],
    '「Nästa」（{次|つぎ}へ）で、カードの{続|つづ}きが{見|み}られます。',
    'Nästa visar fler delar av kortet.'),
  M('card-more', 'jonathan', ['.more-btn'],
    '「⋯」はメニュー。{知|し}っている{言葉|ことば}は、ここから{外|はず}せます。',
    'Fler val. Ett ord du redan kan tar du bort här.'),
];

const FRAME_MARKS: CoachMark[] = [
  M('frame-exit', 'jonathan', ['.frame-top .icon-btn'],
    '×でいつでも{中断|ちゅうだん}できます。{進|すす}んだところは{保存|ほぞん}されます。',
    'Krysset avbryter när du vill. Platsen sparas.'),
  M('frame-dots', 'jonathan-peppar', ['.frame-dots', '.frame-progress'],
    'ここで{進|すす}み{具合|ぐあい}が{分|わ}かります。{丸|まる}ひとつが{言葉|ことば}ひとつです。',
    'Här syns hur långt du har kommit. En prick är ett ord.'),
  M('frame-menu', 'jonathan', ['.frame-top .icon-btn[aria-label="Meny"]'],
    'ここはメニュー。{開|ひら}いてみよう。',
    'Här är menyn. Vi öppnar den.', { advance: 'pass' }),
  M('frame-menu-items', 'jonathan-funderar', ['.frame-menu'],
    '{辞書|じしょ}、{音|おと}、{日本語|にほんご}の{説明|せつめい}はここにあります。',
    'Ordboken, ljudet och instruktion på japanska finns här.', { wait: true, escape: true }),
];

/** The pauses of one step of the session, by what the step is. Shown once each (TutorialState.seen). */
export function coachFor(item: LearnPlanItem | undefined): CoachMark[] {
  if (!item) return [];
  if (item.kind === 'intro') return item.senseId === JUL ? CARD_MARKS : [];
  switch (item.exerciseType as ExerciseType) {
    case 'meaning_choice': return [
      M('choice', 'jonathan-funderar', ['.exercise'],
        '{言葉|ことば}の{意味|いみ}を{選|えら}んでね。{間違|まちが}えても{大丈夫|だいじょうぶ}。',
        'Välj vad ordet betyder. Fel gör inget.'),
      M('answer', 'jonathan-applad', ['.answer-box'],
        '{正解|せいかい}と{例文|れいぶん}がここに{出|で}ます。「Ångra」で{答|こた}え{直|なお}せます。',
        'Rätt svar och ett exempel visas här. Ångra låter dig svara om.', { wait: true }),
    ];
    case 'image_choice': return [M('image', 'jonathan', ['.picture-prompt', '.exercise'],
      '{絵|え}が{問題|もんだい}になることもあります。この{絵|え}はどの{言葉|ことば}？',
      'Ibland är bilden frågan. Vilket ord visar bilden?')];
    case 'match': return [M('match', 'jonathan-applad', ['.exercise'],
      '{言葉|ことば}を{押|お}してから{意味|いみ}を{押|お}すか、ドラッグしてね。',
      'Tryck på ordet och sedan på betydelsen, eller dra.')];
    case 'listen_choice': return [...FRAME_MARKS, M('listen', 'jonathan', ['.listen-btn', '.exercise'],
      '{聞|き}こえた{言葉|ことば}の{意味|いみ}を{選|えら}びます。スピーカーでもう{一度|いちど}。',
      'Välj vad ordet du hör betyder. Högtalaren spelar igen.')];
    case 'reverse_choice': return [M('reverse', 'jonathan-funderar', ['.exercise'],
      '{今度|こんど}は{逆|ぎゃく}。{日本語|にほんご}を{見|み}て、スウェーデン{語|ご}を{選|えら}びます。',
      'Nu åt andra hållet: du ser japanskan och väljer det svenska ordet.')];
    case 'image_pick': return [M('pick', 'jonathan', ['.options', '.exercise'],
      '{答|こた}えは{日本語|にほんご}つきの{絵|え}。{言葉|ことば}に{合|あ}う{絵|え}を{選|えら}んでね。',
      'Ibland är svaren bilder, med japanskan under. Välj bilden som passar ordet.')];
    case 'context_choice': return [M('context', 'jonathan-funderar', ['.exercise'],
      '{空|あ}いているところに、{入|はい}る{言葉|ことば}を{選|えら}んでね。',
      'Välj ordet som passar i luckan.')];
    case 'spelling': return [M('typed', 'jonathan-peppar', ['.exercise .input', '.exercise'],
      'スウェーデン{語|ご}で{書|か}く{問題|もんだい}。{地球|ちきゅう}ボタンで、å・ä・öのキーボードに。',
      'Skriv på svenska. Jordgloben byter till tangentbordet med å, ä och ö.')];
    default: return [];
  }
}

export const LETTER_MARKS: CoachMark[] = [
  M('letter-word', 'jonathan', ['.reading'],
    '{言葉|ことば}を{押|お}すと{辞書|じしょ}が{開|ひら}きます。あとで{試|ため}してみて。',
    'Tryck på ett ord så öppnas ordboken. Prova efteråt.'),
  M('letter-listen', 'jonathan-peppar', ['.tutorial-listen'],
    '「Lyssna」（{聞|き}く）で、{文章|ぶんしょう}を{読|よ}み{上|あ}げます。',
    'Lyssna läser upp texten.'),
  M('letter-ja', 'jonathan-funderar', ['.tutorial-ja-btn'],
    'この{手紙|てがみ}だけは、ここから{日本語|にほんご}でも{読|よ}めます。',
    'Just det här brevet kan du också läsa på japanska här.'),
];
export const QUESTION_MARKS: CoachMark[] = [
  M('questions', 'jonathan-funderar', ['.tutorial-question'],
    '{読|よ}んだあとは、{内容|ないよう}についての{質問|しつもん}に{答|こた}えます。',
    'Efter läsningen svarar du på frågor om texten.'),
];
export const DONE_MARKS: CoachMark[] = [
  M('talk', 'jonathan', undefined,
    'ふつうはこのあと、{会話|かいわ}の{練習|れんしゅう}があります。{今日|きょう}はなしです。',
    'Vanligtvis kommer ett samtal efteråt. Inte i dag.'),
];

/** Every pause, in the order they come (a kind of exercise that comes twice is explained once). */
export const ALL_MARKS = (): CoachMark[] => {
  const all = [...MODULE_MARKS, ...buildTutorialPlan().flatMap(coachFor), ...LETTER_MARKS, ...QUESTION_MARKS, ...DONE_MARKS];
  return all.filter((m, i) => all.findIndex((x) => x.key === m.key) === i);
};
