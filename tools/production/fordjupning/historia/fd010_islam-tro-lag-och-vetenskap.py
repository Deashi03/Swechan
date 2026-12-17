import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.läkekonst.1', defSv='Kunskapen om hur man gör sjuka människor friska.')
reading = ('Tro, lag och vetenskap i islam', [
 'Islam är inte en enda grupp. Redan efter Muhammeds död år 632 var muslimerna inte överens om vem som skulle leda dem. Så uppstod de två största riktningarna. Ungefär 85–90 procent av alla muslimer i dag är sunnimuslimer. De flesta andra är shiamuslimer, som anser att Ali, Muhammeds svärson, borde ha blivit ledare direkt. Många shiamuslimer bor i Iran och Irak.',
 'Båda grupperna följer sharia, de regler som muslimer anser att Gud har gett. Men sharia är inte en enda bok med lagar. Lärda har i många hundra år diskuterat hur reglerna ska tolkas. Därför finns det olika rättsskolor. Bland sunnimuslimer finns fyra stora, och de svarar ibland olika på samma fråga, till exempel om hur man ska be.',
 'Vissa muslimer vill inte bara följa regler. De vill känna Gud i sitt eget hjärta. En sådan mystiker söker Gud genom bön, musik och ett enkelt liv. Den mest kända är kanske Rumi, som levde på 1200-talet och skrev dikter om kärlek.',
 'Under 800-talet blev Bagdad en stad för vetenskap. Där översatte man gamla böcker från grekiska och från Indien till arabiska. Muslimska matematiker lärde sig de indiska siffrorna och spred dem. I Europa kallar vi dem i dag arabiska siffror. Man gjorde också bättre astrolabier. Med ett astrolabium kunde man mäta var solen och stjärnorna stod, räkna ut tiden och hitta riktningen mot Mecka.',
 'Läkekonsten utvecklades också. Ibn Sina skrev omkring år 1025 en stor bok om läkekonst, som man läste vid universitet i Europa i flera hundra år. Andra arbetade med alkemi och försökte göra guld av andra metaller. Det lyckades de aldrig med, men de lärde sig mycket om olika ämnen. Ordet kemi kommer från alkemi.',
 ], [
  ch('q1', 'detail', 'Vilken riktning inom islam är störst?', ['Sunnimuslimerna', 'Shiamuslimerna', 'Mystikerna', 'Rättsskolorna'],
     'Ungefär 85–90 procent av alla muslimer i dag är sunnimuslimer.', '{今日|こんにち}のムスリムの{約|やく}85〜90パーセントがスンナ{派|は}です。'),
  tf('q2', 'detail', 'Sharia är en enda bok med lagar.', False,
     'Men sharia är inte en enda bok med lagar.', 'シャリーアは{一冊|いっさつ}の{法律|ほうりつ}の{本|ほん}ではありません。'),
  ch('q3', 'usage', 'Vilket ord passar? Med ett … kunde man räkna ut tiden.', ['astrolabium', 'alkemi', 'rättsskola', 'riktning'],
     'Med ett astrolabium kunde man mäta var solen och stjärnorna stod, räkna ut tiden och hitta riktningen mot Mecka.', 'アストロラーベを{使|つか}うと、{太陽|たいよう}や{星|ほし}の{位置|いち}を{測|はか}り、{時刻|じこく}を{計算|けいさん}し、メッカの{方角|ほうがく}を{知|し}ることができました。'),
  tf('q4', 'inference', 'De siffror vi kallar arabiska kommer egentligen från Indien.', True,
     'Muslimska matematiker lärde sig de indiska siffrorna och spred dem.', 'ムスリムの{数学者|すうがくしゃ}はインドの{数字|すうじ}を{学|まな}び、それを{広|ひろ}めました。'),
  ch('q5', 'inference', 'Varför var alkemin viktig, trots att ingen gjorde guld?', ['Man lärde sig mycket om olika ämnen', 'Den gjorde människor friska', 'Den hjälpte sjömän att hitta rätt', 'Den förklarade sharia'],
     'Det lyckades de aldrig med, men de lärde sig mycket om olika ämnen.', '{金|きん}を{作|つく}ることはできませんでしたが、さまざまな{物質|ぶっしつ}について{多|おお}くを{学|まな}びました。'),
 ])
conv = ('Ni pratar om religion och vetenskap förr och i dag.',
 ['Känner du till olika riktningar inom någon religion?', 'Varför tror du att människor tolkar samma regler på olika sätt?',
  'Vilka siffror och tecken använder man i Japan, och var kommer de ifrån?', 'Vilken gammal uppfinning tycker du är mest intressant? Varför?'])
fd(10, 'islam-tro-lag-och-vetenskap', 'Islam: tro, lag och vetenskap', 'イスラム：{信仰|しんこう}、{法|ほう}、{科学|かがく}',
   'Lär dig förklara varför islam har olika riktningar, hur muslimer tolkar sina regler och vad muslimska forskare gjorde för matematik, medicin och kemi.',
   'イスラム{教|きょう}にさまざまな{宗派|しゅうは}がある{理由|りゆう}、ムスリムが{規則|きそく}をどう{解釈|かいしゃく}するか、そしてムスリムの{学者|がくしゃ}が{数学|すうがく}、{医学|いがく}、{化学|かがく}のために{何|なに}をしたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'islam', 'vetenskap'])
