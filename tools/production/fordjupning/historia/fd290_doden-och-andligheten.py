import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ändlighet.1', explanation={'sv': 'Ändlighet betyder att något har ett slut. Att tänka på sin ändlighet betyder att tänka på att man själv en gång ska dö. Ordet är formellt och vanligt i filosofi och religion.',
    'ja': '「ändlighet」は、{何|なに}かに{終|お}わりがあることです。「{自分|じぶん}の{有限性|ゆうげんせい}を{考|かんが}える」とは、{自分|じぶん}もいつか{死|し}ぬことを{考|かんが}えることです。かたい{言葉|ことば}で、{哲学|てつがく}や{宗教|しゅうきょう}でよく{使|つか}われます。'})
reading = ('Människan och döden', [
 'Gudarna i många myter är odödliga, men människorna är det inte. Hur man ska leva när man vet att man ska dö är en av de äldsta frågorna i både religion och filosofi.',
 'I det gamla Egypten var tron på livet efter döden mycket stark. Kungarna byggde stora gravar och tog med sig mat, smycken och möbler som de skulle behöva i det nya livet. Många religioner har på olika sätt lärt att döden inte är slutet.',
 'Filosofen Epikuros i det gamla Grekland ville i stället hjälpa människor att slippa dödsångest. Han menade att döden inte är något att vara rädd för: när vi finns, finns inte döden, och när döden kommer, finns inte vi. I buddhismen talar man om förgänglighet. Ingenting varar för evigt, och den som förstår det kan bli fri från rädslan. I Japan påminner körsbärsträdens blommor varje vår om just detta.',
 'På 1900-talet skrev filosofen Martin Heidegger om människans ändlighet. Han menade att vi inte ska fly från tanken på döden. Det är just för att tiden tar slut som den är viktig. Existentialismen tog upp samma tanke. En existentialist som Jean-Paul Sartre menade att vi själva måste ge våra liv innehåll, genom de val vi gör.',
 'Många människor tänker på dessa frågor först på sin dödsbädd. Vad har jag gjort med mitt liv? Vad efterlämnar jag? En del vill lämna något till eftervärlden, till exempel en bok, en byggnad eller barn som minns dem. För andra räcker det att ha levt ett gott liv bland människor de älskar.',
 ], [
  ch('q1', 'detail', 'Varför tog kungarna i Egypten med sig mat och möbler i graven?', ['De trodde att de skulle behöva dem i det nya livet', 'De ville visa att de var rika', 'De ville att gudarna skulle äta med dem', 'De ville ge dem till eftervärlden'],
     'Kungarna byggde stora gravar och tog med sig mat, smycken och möbler som de skulle behöva i det nya livet.', '{王|おう}たちは、{死後|しご}の{新|あたら}しい{生活|せいかつ}で{必要|ひつよう}になる{食|た}べ{物|もの}や{装飾品|そうしょくひん}、{家具|かぐ}を{墓|はか}に{持|も}っていきました。'),
  ch('q2', 'detail', 'Vad menade Epikuros om döden?', ['Att den inte är något att vara rädd för', 'Att den är början på ett nytt liv', 'Att man ska tänka på den varje dag', 'Att bara gudarna dör'],
     'Han menade att döden inte är något att vara rädd för: när vi finns, finns inte döden, och när döden kommer, finns inte vi.', 'エピクロスは、{死|し}を{恐|おそ}れる{必要|ひつよう}はないと{考|かんが}えました。{私|わたし}たちがいるとき{死|し}はなく、{死|し}が{来|く}るとき{私|わたし}たちはもういないからです。'),
  ch('q3', 'usage', 'Vad betyder förgänglighet enligt texten?', ['Att ingenting varar för evigt', 'Att gudarna är odödliga', 'Att man är rädd för döden', 'Att man lämnar något efter sig'],
     'Ingenting varar för evigt, och den som förstår det kan bli fri från rädslan.', '「förgänglighet（{無常|むじょう}）」とは、{永遠|えいえん}に{続|つづ}くものは{何|なに}もないということです。'),
  tf('q4', 'inference', 'Heidegger menade att man bör undvika att tänka på döden.', False,
     'Han menade att vi inte ska fly från tanken på döden.', 'ハイデガーは、{死|し}について{考|かんが}えることから{逃|に}げてはいけないと{考|かんが}えました。'),
  tf('q5', 'detail', 'Enligt Sartre måste vi själva ge våra liv innehåll.', True,
     'En existentialist som Jean-Paul Sartre menade att vi själva måste ge våra liv innehåll, genom de val vi gör.', 'サルトルは、{私|わたし}たちが{自分|じぶん}の{選択|せんたく}によって{自分|じぶん}の{人生|じんせい}に{中身|なかみ}を{与|あた}えなければならないと{考|かんが}えました。'),
 ])
conv = ('Ni pratar om hur människor har tänkt om döden.',
 ['Vilken av tankarna i texten håller du mest med om? Varför?', 'Vad tänker du på när du ser körsbärsträden blomma?', 'Vad skulle du vilja lämna efter dig till eftervärlden?', 'Hur pratar man om döden i Japan jämfört med i Sverige, tror du?'])
fd(290, 'doden-och-andligheten', 'Döden och ändligheten', '{死|し}と{有限性|ゆうげんせい}',
   'Lär dig berätta hur olika religioner och filosofer har tänkt om döden, från det gamla Egypten till existentialismen. Du kan också diskutera på svenska vad det betyder för livet att det har ett slut.',
   '{古代|こだい}エジプトから{実存主義|じつぞんしゅぎ}まで、さまざまな{宗教|しゅうきょう}や{哲学者|てつがくしゃ}が{死|し}についてどう{考|かんが}えてきたかを{説明|せつめい}できるようになります。また、{人生|じんせい}に{終|お}わりがあることが{生|い}き{方|かた}にとって{何|なに}を{意味|いみ}するかを、スウェーデン{語|ご}で{議論|ぎろん}できるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi', 'livsfrågor'])
