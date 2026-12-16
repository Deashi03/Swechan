import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ljus i små paket', [
 'Länge trodde man att ljus bara var vågor. Men i början av 1900-talet visade forskare att ljus också består av små paket med energi. Ett sådant paket kallas en foton. Den minsta mängd energi som kan tas upp eller sändas ut på en gång kallas ett kvantum.',
 'Ett viktigt bevis var den fotoelektriska effekten. När ljus träffar en metall kan det slå ut elektroner ur den. Med vissa metaller hjälper det inte att lysa med rött ljus, hur starkt det än är. Blått ljus kan däremot slå ut elektroner direkt. Förklaringen är att varje foton måste ha tillräckligt med energi, och fotoner av blått ljus har mer energi än fotoner av rött ljus. Einstein fick Nobelpriset för att han förklarade detta.',
 'Energin i en atom är diskret: den kommer i bestämda steg och inte i alla värden däremellan. När en elektron faller från en högre nivå till en lägre, sänder atomen ut en foton med precis den energin. Därför ger varje grundämne ljus med bara vissa färger. Om man delar upp ljuset ser man smala streck, spektrallinjer, som visar vilket ämne ljuset kommer från.',
 'Det här ser vi i vardagen. I ett lysrör sänder en gas ut ljus när ström går genom den. Färgerna i ett fyrverkeri kommer från olika ämnen: natrium ger gult och koppar ger blått eller grönt. Elektronerna har också en annan egenskap, som kallas spinn. Den gör att de beter sig som små magneter.',
 'Inte all strålning från atomer är ljus. Vissa atomkärnor är instabila och sänder ut alfastrålning, små tunga partiklar. Alfastrålning är farlig om ämnet kommer in i kroppen, men den stoppas redan av ett papper eller av huden.'],
 [ch('q1', 'detail', 'Vad är en foton?', ['Ett litet paket med energi i ljuset', 'En sorts elektron', 'Ett smalt streck i ett spektrum', 'En tung partikel från en atomkärna'],
     'Ett sådant paket kallas en foton.', 'そのような{光|ひかり}のエネルギーの{小|ちい}さなかたまりを{光子|こうし}と{言|い}います。'),
  tf('q2', 'inference', 'Rött ljus kan slå ut elektroner ur alla metaller, bara det är tillräckligt starkt.', False,
     'Med vissa metaller hjälper det inte att lysa med rött ljus, hur starkt det än är.', 'ある{金属|きんぞく}では、{赤|あか}い{光|ひかり}をどれだけ{強|つよ}く{当|あ}てても{電子|でんし}は{飛|と}び{出|だ}しません。'),
  ch('q3', 'usage', 'Vad betyder det att energin i en atom är diskret?', ['Den kommer i bestämda steg', 'Den syns inte utifrån', 'Den är en hemlighet', 'Den försvinner snabbt'],
     'Energin i en atom är diskret: den kommer i bestämda steg och inte i alla värden däremellan.', '{原子|げんし}のエネルギーは{離散的|りさんてき}で、{決|き}まった{段階|だんかい}になっており、その{間|あいだ}の{値|あたい}はとりません。'),
  ch('q4', 'detail', 'Var kommer färgerna i ett fyrverkeri från?', ['Från olika ämnen', 'Från lysrör', 'Från alfastrålning', 'Från elektronernas spinn'],
     'Färgerna i ett fyrverkeri kommer från olika ämnen: natrium ger gult och koppar ger blått eller grönt.', '{花火|はなび}の{色|いろ}はさまざまな{物質|ぶっしつ}から{来|き}ます。ナトリウムは{黄色|きいろ}、{銅|どう}は{青|あお}や{緑|みどり}になります。'),
  tf('q5', 'detail', 'Alfastrålning stoppas redan av ett papper.', True,
     'Alfastrålning är farlig om ämnet kommer in i kroppen, men den stoppas redan av ett papper eller av huden.', 'アルファ{線|せん}は、{紙|かみ}{一枚|いちまい}や{皮膚|ひふ}で{止|と}まります。')])
conv = ('Ni pratar om ljus, färger och strålning.',
 ['Vilka färger brukar du se i ett fyrverkeri? Var har du sett ett?', 'Vilka sorters lampor har du hemma?',
  'Varför tror du att det tog så lång tid att förstå vad ljus är?', 'Vad tänker du på när du hör ordet strålning?'])
fd(289, 'fotoner-och-kvanta', 'Fotoner och kvanta', '{光子|こうし}と{量子|りょうし}',
   'Lär dig förklara att ljus består av små paket med energi, varför varje ämne ger ljus med egna färger och hur man ser det i vardagen.',
   '{光|ひかり}がエネルギーの{小|ちい}さなかたまりからできていること、なぜそれぞれの{物質|ぶっしつ}が{決|き}まった{色|いろ}の{光|ひかり}を{出|だ}すのか、そしてそれが{日常|にちじょう}でどう{見|み}られるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'ljus', 'kvantfysik'])
