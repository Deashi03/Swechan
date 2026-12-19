/**
 * 1.19 (julklappen, B7 A): like a game that explains a new mechanic the first time it appears, the first module
 * explains each kind of step once: the word card, a choice question, a typed question, a listening question and
 * the drag question. One tap closes the tip, and it never comes again.
 */
import type { AvatarName } from '../ui/avatar/moments';

export type Tip = { key: string; sv: string; ja: string; avatar: AvatarName };

export const TIPS: Record<string, Tip> = {
  wordcard: {
    key: 'wordcard', avatar: 'jonathan-vinkar',
    sv: 'Ett nytt ord. Det läses upp, och högtalaren läser det igen. Nästa visar fler delar av kortet, som exempel och böjning. Kan du ordet redan: ⋯ nere till vänster.',
    ja: '{新|あたら}しい{言葉|ことば}。{読|よ}み{上|あ}げられます。スピーカーでもう{一度|いちど}。「Nästa」（{次|つぎ}へ）で{例文|れいぶん}や{活用|かつよう}が{見|み}られます。もう{知|し}っている{言葉|ことば}なら{左下|ひだりした}の⋯から。',
  },
  choice: {
    key: 'choice', avatar: 'jonathan-funderar',
    sv: 'Välj rätt svar. Efter svaret visar rutan nere rätt ord med ett exempel. Fel gör inget: ordet kommer igen.',
    ja: '{正|ただ}しい{答|こた}えを{選|えら}んで。{答|こた}えると{下|した}に{正解|せいかい}と{例文|れいぶん}が{出|で}ます。{間違|まちが}えても{大丈夫|だいじょうぶ}、また{出|で}てきます。',
  },
  typed: {
    key: 'typed', avatar: 'jonathan-peppar',
    sv: 'Skriv ordet på svenska. Byt till det svenska tangentbordet med jordgloben, så att du kan skriva å, ä och ö.',
    ja: 'スウェーデン{語|ご}で{書|か}いて。{地球|ちきゅう}ボタンでスウェーデン{語|ご}キーボードに{切|き}り{替|か}えると、å・ä・öが{打|う}てます。',
  },
  listen: {
    key: 'listen', avatar: 'jonathan',
    sv: 'Lyssna och välj. Tryck på högtalaren igen för att höra en gång till, håll inne för långsamt.',
    ja: '{聞|き}いて{選|えら}んで。もう{一度|いちど}{聞|き}くにはスピーカーを{押|お}して。{長押|ながお}しでゆっくり。',
  },
  match: {
    key: 'match', avatar: 'jonathan-applad',
    sv: 'Dra varje svenskt ord till sin betydelse.',
    ja: 'スウェーデン{語|ご}の{言葉|ことば}を、それぞれの{意味|いみ}までドラッグして。',
  },
};

const LISTEN = ['listen_choice', 'listen_sentence', 'dictation'];
const TYPED = ['spelling', 'inflection', 'sentence_write'];

/** The tip for a step of the learn session, by the kind of step. */
export function tipFor(item: { kind: 'intro' } | { kind: 'exercise'; exerciseType: string } | undefined): Tip | null {
  if (!item) return null;
  if (item.kind === 'intro') return TIPS.wordcard!;
  const t = item.exerciseType;
  if (t === 'match') return TIPS.match!;
  if (LISTEN.includes(t)) return TIPS.listen!;
  if (TYPED.includes(t)) return TIPS.typed!;
  return TIPS.choice!;
}
