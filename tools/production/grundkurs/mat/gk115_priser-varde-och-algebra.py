import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.jämfört-med.1', examples=[{'sv': 'Jämfört med förra året är det varmt i år.', 'ja': '{去年|きょねん}と{比|くら}べて、{今年|ことし}は{暖|あたた}かいです。'}],
    explanation={'sv': 'Jämfört med använder man när man ställer två saker bredvid varandra för att se skillnaden: Jämfört med förra året är det varmt i år.',
                 'ja': '「jämfört med」は、{違|ちが}いを{見|み}るために{二|ふた}つのものを{並|なら}べるときに{使|つか}います。「{去年|きょねん}と{比|くら}べて、{今年|ことし}は{暖|あたた}かい」のように。'})
fix('s.värdeökning.1', explanation={
    'sv': 'Värdeökning betyder att något blir mer värt än förut. Man talar om värdeökning på bostäder eller aktier. Om man säljer något som har ökat i värde kan man behöva betala skatt på skillnaden mellan det nya och det gamla priset.',
    'ja': '「värdeökning」は、{何|なに}かが{前|まえ}より{価値|かち}が{高|たか}くなることです。{住宅|じゅうたく}や{株|かぶ}などについて{使|つか}います。{価値|かち}が{上|あ}がったものを{売|う}ると、{新|あたら}しい{値段|ねだん}と{古|ふる}い{値段|ねだん}の{差|さ}に{税金|ぜいきん}がかかることがあります。'})
# s.prisökning.1 och s.värdeminskning.1: utan plånboken, inflationen, fonder
fix('s.prisökning.1', examples=[{'sv': 'Prisökningen på kaffe märks när man handlar.', 'ja': 'コーヒーの{値上|ねあ}がりは、{買|か}い{物|もの}のときに{感|かん}じます。'}])
fix('s.värdeminskning.1',
    examples=[{'sv': 'En ny bil har en snabb värdeminskning de första åren.', 'ja': '{新車|しんしゃ}は、{最初|さいしょ}の{数年|すうねん}で{価値|かち}が{速|はや}く{下|さ}がります。'},
              {'sv': 'När allt blir dyrare, blir det en värdeminskning av pengarna på kontot.', 'ja': '{物価|ぶっか}が{上|あ}がると、{口座|こうざ}のお{金|かね}の{価値|かち}が{目減|めべ}りします。'}],
    explanation={'sv': 'Värdeminskning betyder att något blir mindre värt. En ny bil eller en ny telefon får snabbt en värdeminskning, eftersom den blir gammal. Aktier kan också få en värdeminskning när kurserna går ner.',
                 'ja': '「värdeminskning」は、{何|なに}かの{価値|かち}が{下|さ}がることです。{新|あたら}しい{車|くるま}や{電話|でんわ}は{古|ふる}くなるので、すぐに{価値|かち}が{下|さ}がります。{株|かぶ}も、{値段|ねだん}が{下|さ}がると{価値|かち}が{減|へ}ります。'})
# s.algebra.1 (från m.islamisk-vetenskapshistoria): förklaringen utan algoritm
fix('s.algebra.1', explanation={
    'sv': 'Ordet algebra kommer från titeln på en bok av al-Khwarizmi, som skrevs i Bagdad omkring år 820. I boken förklarade han hur man löser svåra uppgifter i matematik steg för steg.',
    'ja': '「algebra」という{言葉|ことば}は、820{年|ねん}ごろにバグダッドで{書|か}かれたアル＝フワーリズミーの{本|ほん}の{題名|だいめい}から{来|き}ています。その{本|ほん}で{彼|かれ}は、{数学|すうがく}の{難|むずか}しい{問題|もんだい}を{一歩|いっぽ}ずつ{解|と}く{方法|ほうほう}を{説明|せつめい}しました。'})
reading = ('Priser, värde och algebra', [
 'I affären står det ofta ett ordinarie pris och ett nytt pris. Om en jacka har ordinarie pris 800 kronor och nu kostar 600 kronor, är prissänkningen 200 kronor. Jämfört med ordinarie pris är det 25 procent billigare.',
 'Motsatsen är en prisökning. Om kaffet går upp från 50 till 55 kronor, är prisökningen 5 kronor, alltså 10 procent.',
 'Även saker som man äger kan ändra värde. En lägenhet kan få en värdeökning, så att den är mer värd i dag än när man köpte den. En ny bil får i stället en värdeminskning, eftersom den blir äldre.',
 'När man sparar pengar på banken får man ränta. Det blir ränta på ränta: nästa år får man ränta även på den ränta som man redan har fått. Om man sparar 1 000 kronor med 10 procents ränta, har man 1 100 kronor efter ett år och 1 210 kronor efter två år.',
 'I algebra räknar man med bokstäver i stället för bara siffror. Om man inte vet ett pris, kan man kalla det x. Om x har värdet 50, blir 2x lika med 100. En prisökning med 10 procent kan man skriva som 1,1x, och det gäller för alla priser.'],
 [ch('q1', 'detail', 'Hur stor är prissänkningen på jackan?', ['200 kronor', '600 kronor', '800 kronor', '25 kronor'],
     'Om en jacka har ordinarie pris 800 kronor och nu kostar 600 kronor, är prissänkningen 200 kronor.', '800クローナから600クローナになったので、{値下|ねさ}げは200クローナです。'),
  tf('q2', 'inference', 'En ny bil är oftast mer värd efter några år.', False,
     'En ny bil får i stället en värdeminskning, eftersom den blir äldre.', '{新|あたら}しい{車|くるま}は{古|ふる}くなるので、{価値|かち}が{下|さ}がります。'),
  ch('q3', 'inference', 'Hur mycket har man efter ett år, om man sparar 2 000 kronor med 10 procents ränta?', ['2 200 kronor', '2 010 kronor', '2 100 kronor', '2 420 kronor'],
     'Om man sparar 1 000 kronor med 10 procents ränta, har man 1 100 kronor efter ett år och 1 210 kronor efter två år.', '2000クローナの10パーセントは200クローナなので、1{年後|ねんご}は2200クローナです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Om x har … 4, blir 3x lika med 12.”', ['värdet', 'bokstaven', 'algebran', 'priset'],
     'Om x har värdet 50, blir 2x lika med 100.', '{文字|もじ}が{表|あらわ}す{数|かず}は「värde（{値|あたい}）」です。'),
  tf('q5', 'detail', 'I algebra räknar man bara med siffror.', False,
     'I algebra räknar man med bokstäver i stället för bara siffror.', '{代数学|だいすうがく}では、{数字|すうじ}だけでなく{文字|もじ}も{使|つか}って{計算|けいさん}します。')])
conv = ('Ni pratar om priser som ändras och om att spara pengar.',
 ['Brukar du vänta på en prissänkning innan du köper något dyrt?', 'Vilka prisökningar har du märkt under det senaste året?',
  'Vad tror du är bäst: att spara pengar på banken eller att köpa något som kan få en värdeökning?', 'Tyckte du om algebra i skolan? Varför eller varför inte?'])
gk(115, 'priser-varde-och-algebra', 'Priser, värde och algebra', '{値段|ねだん}、{価値|かち}、{代数|だいすう}',
   'Lär dig beskriva hur priser och värden ändras, förklara hur ränta på ränta fungerar och skriva en sådan förändring med en bokstav.',
   '{値段|ねだん}や{価値|かち}がどう{変|か}わるかを{説明|せつめい}し、{複利|ふくり}のしくみを{理解|りかい}して、その{変化|へんか}を{文字|もじ}を{使|つか}って{書|か}けるようになります。',
   'B2', reading, conv, tags=['matematik', 'procent', 'algebra'])
