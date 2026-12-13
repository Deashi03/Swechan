import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.strategispel.1', examples=[{'sv': 'I Japan spelar många shogi, ett gammalt strategispel.', 'ja': '{日本|にほん}では、{古|ふる}い{戦略|せんりゃく}ゲームである{将棋|しょうぎ}をする{人|ひと}がたくさんいます。'}])
reading = ('Vilket spel ska vi köpa?', [
 'På lördag fyller Leo år, och Aiko och Erik vill ge honom ett datorspel. Men vilken spelgenre tycker han om? I butiken finns flera hundra spel, och de vet inte var de ska börja.',
 'Mia hjälper till. – Leo gillar actionspel och plattformsspel, där man springer och hoppar hela tiden, säger hon. Själv tycker jag bäst om äventyrsspel med en bra berättelse. Erik skrattar. Han spelar mest strategispel, och ibland ett sportspel med fotboll.',
 'Aiko berättar att hon spelade japanska rollspel när hon var ung. Nu har hon bara ett pusselspel och ett annat litet mobilspel på telefonen.',
 'På varje spel står en åldersgräns. I Europa använder man ett system som heter PEGI. Det har fem åldersgränser: 3, 7, 12, 16 och 18 år. Många skjutspel och skräckspel har 16 eller 18 och passar inte för Leo. Ett racingspel med bilar har ofta en låg åldersgräns.',
 'Till slut väljer de ett indiespel som två svenska spelutvecklare har gjort. Det kom förra året, och alla som har spelat det verkar tycka om det. – Nu blir Leo en riktig gamer, säger Mia.'],
 [ch('q1', 'detail', 'Varför ska familjen köpa ett datorspel?', ['Leo fyller år', 'Mia har bett om ett', 'Erik vill ha ett nytt strategispel', 'Det gamla spelet är trasigt'],
     'På lördag fyller Leo år, och Aiko och Erik vill ge honom ett datorspel.', '{土曜日|どようび}がレオの{誕生日|たんじょうび}で、プレゼントにゲームをあげたいからです。'),
  ch('q2', 'detail', 'Vilken spelgenre tycker Mia bäst om?', ['Äventyrsspel', 'Actionspel', 'Sportspel', 'Skräckspel'],
     'Själv tycker jag bäst om äventyrsspel med en bra berättelse.', 'ミアは、よい{物語|ものがたり}のあるアドベンチャーゲームがいちばん{好|す}きです。'),
  ch('q3', 'inference', 'Varför passar många skjutspel inte för Leo?', ['Leo är för ung för dem', 'De är för dyra', 'De finns bara på mobilen', 'De är för långa'],
     'Många skjutspel och skräckspel har 16 eller 18 och passar inte för Leo.', 'シューティングゲームの{多|おお}くは{対象年齢|たいしょうねんれい}が16{歳|さい}か18{歳|さい}{以上|いじょう}で、レオにはまだ{早|はや}いからです。'),
  tf('q4', 'detail', 'Aiko spelar fortfarande mest rollspel.', False,
     'Nu har hon bara ett pusselspel och ett annat litet mobilspel på telefonen.', '{今|いま}は、スマホにパズルゲームともう{一|ひと}つ{小|ちい}さなゲームが{入|はい}っているだけです。'),
  ch('q5', 'usage', 'Vad gör man i ett plattformsspel?', ['Man springer och hoppar', 'Man kör bil', 'Man lägger bitar som passar ihop', 'Man spelar fotboll'],
     '– Leo gillar actionspel och plattformsspel, där man springer och hoppar hela tiden, säger hon.', 'プラットフォームゲームでは、{走|はし}ったり{跳|と}んだりして{進|すす}みます。')])
conv = ('Ni pratar om vilka sorters datorspel ni tycker om och vilka ni inte tycker om.',
 ['Vilken spelgenre tycker du bäst om, och varför?', 'Vilka spel spelade du när du var barn?',
  'Tycker du att åldersgränser på spel är bra?', 'Spelar du hellre på mobilen, på en dator eller inte alls?'])
vd(202, 'spelgenrer', 'Spelgenrer', 'ゲームのジャンル',
   'Lär dig att prata om olika sorters datorspel och säga vilka spel du själv tycker om, och varför.',
   'いろいろな{種類|しゅるい}のコンピューターゲームについて{話|はな}し、{自分|じぶん}がどんなゲームを{好|す}きか、その{理由|りゆう}も{言|い}えるようになります。',
   'B1', reading, conv, tags=['spel', 'datorspel'],
   factSources=[('Åldersmärkningen PEGI används i Europa och har fem åldersgränser: 3, 7, 12, 16 och 18 år.', 'PEGI (pegi.info, ”What do the labels mean?”)', 'årligen')])
