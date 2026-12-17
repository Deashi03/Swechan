import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kommun.1', defSv='Ett område med egna folkvalda politiker som ansvarar för till exempel skolor och vård av äldre. Sverige har 290 kommuner.')
reading = ('Ett möte i kommunfullmäktige', [
 'Varje kommun i Sverige styrs av politiker som invånarna väljer vart fjärde år. Det högsta organet i kommunen är kommunfullmäktige. Där fattas de stora besluten, till exempel om skatten och om hur kommunens pengar ska användas.',
 'Kommunfullmäktige väljer i sin tur en kommunstyrelse. Den leder kommunens arbete, håller koll på ekonomin och förbereder de frågor som kommunfullmäktige ska besluta om. Man kan säga att kommunstyrelsen är kommunens regering.',
 'De flesta förtroendevalda i kommunerna är fritidspolitiker. De arbetar som till exempel lärare eller sjuksköterskor på dagen och går på möten på kvällen. För varje möte får de ett arvode, men det är inte en vanlig lön.',
 'Mötena hålls ofta i kommunhuset och är öppna för alla. Före mötet skickas en dagordning ut, så att alla vet vilka frågor som ska tas upp. Ordföranden går sedan igenom dagordningen punkt för punkt.',
 'När en fråga diskuteras kan ledamöterna lägga fram yrkanden. En ledamot kan till exempel yrka att förslaget ska antas, medan en annan vill att det ska ändras. Finns det flera yrkanden får ledamöterna rösta. Om en ledamot slutar under mandatperioden får en ny person från samma parti efterträda henne eller honom.'],
 [ch('q1', 'detail', 'Vad gör kommunstyrelsen?', ['Leder arbetet i kommunen', 'Väljer kommunfullmäktige', 'Betalar ut lön till alla invånare', 'Bestämmer över riksdagen'],
     'Den leder kommunens arbete, håller koll på ekonomin och förbereder de frågor som kommunfullmäktige ska besluta om.', '{執行|しっこう}{委員会|いいんかい}は{自治体|じちたい}の{仕事|しごと}を{指揮|しき}し、{議会|ぎかい}が{決|き}める{問題|もんだい}を{準備|じゅんび}します。'),
  tf('q2', 'detail', 'Fritidspolitiker får en vanlig lön för sitt politiska arbete.', False,
     'För varje möte får de ett arvode, men det är inte en vanlig lön.', '{会議|かいぎ}ごとに{報酬|ほうしゅう}をもらいますが、{普通|ふつう}の{給料|きゅうりょう}ではありません。'),
  ch('q3', 'usage', 'Vad kallas listan över de frågor som ett möte ska ta upp?', ['Dagordning', 'Yrkande', 'Arvode', 'Kommunhus'],
     'Före mötet skickas en dagordning ut, så att alla vet vilka frågor som ska tas upp.', '{会議|かいぎ}で{扱|あつか}う{問題|もんだい}の{一覧|いちらん}は「dagordning」と{言|い}います。'),
  tf('q4', 'inference', 'Vem som helst kan gå och lyssna på ett möte i kommunfullmäktige.', True,
     'Mötena hålls ofta i kommunhuset och är öppna för alla.', '{会議|かいぎ}は{公開|こうかい}されているので、だれでも{傍聴|ぼうちょう}できます。'),
  ch('q5', 'inference', 'Varför får ledamöterna ibland rösta i en fråga?', ['Det finns flera yrkanden', 'Dagordningen saknas', 'Ordföranden har slutat', 'Mötet hålls i kommunhuset'],
     'Finns det flera yrkanden får ledamöterna rösta.', '{動議|どうぎ}がいくつもあるときは、{採決|さいけつ}で{決|き}めます。')])
conv = ('Du och en vän läser dagordningen inför ett möte i kommunfullmäktige i er kommun.',
 ['Vilken fråga i din kommun skulle du vilja att politikerna tog upp?', 'Skulle du kunna tänka dig att bli fritidspolitiker? Varför eller varför inte?',
  'Är det bra att de flesta politiker i kommunerna har ett annat arbete?', 'Hur styrs en kommun i ditt land jämfört med i Sverige?'])
fo(82, 'kommunfullmaktige', 'Kommunfullmäktige', '{市町村議会|しちょうそんぎかい}',
   'Lär dig förklara hur en svensk kommun styrs och följa vad som händer på ett möte i kommunfullmäktige.',
   'スウェーデンの{自治体|じちたい}がどう{運営|うんえい}されているかを{説明|せつめい}し、{市町村議会|しちょうそんぎかい}の{会議|かいぎ}の{流|なが}れを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'kommun'])
