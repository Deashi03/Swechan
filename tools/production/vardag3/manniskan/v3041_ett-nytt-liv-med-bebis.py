import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.förlika-sig-med.1', usageNote={'sv': 'Gilla läget är vardagligt och används om små saker. Släppa taget är att sluta tänka på det man har förlorat, och bearbeta är att arbeta med känslorna. Förlika sig med är att lära sig acceptera något svårt, lite i taget.', 'ja': '「gilla läget」は{日常的|にちじょうてき}な{言|い}い{方|かた}で、{小|ちい}さなことに{使|つか}います。「släppa taget」は、{失|うしな}ったものについて{考|かんが}えるのをやめることで、「bearbeta」は{気持|きも}ちに{向|む}き{合|あ}って{整理|せいり}することです。「förlika sig med」は、つらいことを{少|すこ}しずつ{受|う}け{入|い}れられるようになることです。'}, synonyms=[{'senseId': 's.försona-sig-med.1', 'relation': 'near'}])
fix('s.gilla-läget.1', examples=[{'sv': 'Tåget går inte i dag, så vi får gilla läget.', 'ja': '{今日|きょう}は{電車|でんしゃ}が{走|はし}らないので、{受|う}け{入|い}れるしかありません。'}])
reading = ('Ny stad med en bebis', [
 'När Annas sambo fick ett nytt jobb i Umeå flyttade familjen dit från Malmö. Dottern Elsa var bara fem månader. Anna var ledsen. Hon fick lämna sina vänner, sin familj och staden där hon hade bott hela livet.',
 'De första veckorna kände hon sig ensam. Hon var rädd för det okända: en ny stad, en lång och mörk vinter och inga vänner. – Tiden läker alla sår, sa hennes mamma i telefon. Men Anna trodde inte på det.',
 'På biblioteket finns en öppen förskola, där föräldrar träffas med sina bebisar varje tisdag. Anna gick dit, och det blev en fast punkt i hennes vecka. Där ligger de minsta barnen i ett babygym och tittar på leksakerna, medan de vuxna dricker kaffe.',
 'Elsa växte snabbt. Hon började åla över golvet hemma, och när hon fyllde ett år fick hon en gåvagn. Varje kväll brukade Anna leka tittut med henne, och Elsa skrattade så att hela kroppen skakade.',
 'Långsamt började Anna förlika sig med det nya livet. Hon släppte taget om drömmen att flytta tillbaka. – Jag får gilla läget, sa hon till sin nya vän Karin. Och nu tycker jag faktiskt om det här.'],
 [ch('q1', 'detail', 'Varför flyttade familjen till Umeå?', ['Annas sambo fick ett nytt jobb där', 'Anna ville bo nära sin mamma', 'Elsa skulle börja i förskolan', 'De ville bo där det är kallt'],
     'När Annas sambo fick ett nytt jobb i Umeå flyttade familjen dit från Malmö.', 'アンナのパートナーがウメオで{新|あたら}しい{仕事|しごと}を{見|み}つけたので、{家族|かぞく}はマルメから{引|ひ}っ{越|こ}しました。'),
  ch('q2', 'usage', 'Vad menar Annas mamma med ”tiden läker alla sår”?', ['Det blir lättare med tiden', 'Anna måste gå till läkaren', 'Anna har ont någonstans', 'De måste vänta på ett nytt jobb'],
     '– Tiden läker alla sår, sa hennes mamma i telefon.', '「tiden läker alla sår」は「{時|とき}がすべての{傷|きず}を{癒|い}やす」、つまり{悲|かな}しみは{時間|じかん}がたつと{軽|かる}くなるという{意味|いみ}のことわざです。'),
  tf('q3', 'detail', 'Föräldrarna på den öppna förskolan träffas en gång i veckan.', True,
     'På biblioteket finns en öppen förskola, där föräldrar träffas med sina bebisar varje tisdag.', '{親|おや}たちは{毎週火曜日|まいしゅうかようび}に、{図書館|としょかん}の{子育|こそだ}てひろばで{赤|あか}ちゃんと{集|あつ}まります。'),
  tf('q4', 'inference', 'Elsa kunde gå själv när familjen flyttade.', False,
     'Dottern Elsa var bara fem månader.', 'エルサはまだ5か{月|げつ}だったので、{一人|ひとり}で{歩|ある}けませんでした。'),
  ch('q5', 'inference', 'Hur känner Anna sig i slutet av texten?', ['Hon tycker om sitt nya liv', 'Hon vill flytta tillbaka', 'Hon är fortfarande ensam', 'Hon är arg på sin sambo'],
     'Och nu tycker jag faktiskt om det här.', 'アンナは「{今|いま}は{本当|ほんとう}にここが{気|き}に{入|い}っている」と{言|い}っています。')])
conv = ('Ni pratar om stora förändringar i livet och om små barn.',
 ['Har du flyttat till en ny stad? Hur kändes det?', 'Vad är en fast punkt i din vecka?', 'Tror du att tiden läker alla sår?',
  'Vilka lekar leker man med bebisar i Japan?'])
v3(41, 'ett-nytt-liv-med-bebis', 'Ett nytt liv med bebis', '{赤|あか}ちゃんとの{新|あたら}しい{生活|せいかつ}',
   'Lär dig prata om att acceptera en stor förändring i livet och berätta vad en bebis lär sig och leker under det första året.',
   '{人生|じんせい}の{大|おお}きな{変化|へんか}を{受|う}け{入|い}れることや、{赤|あか}ちゃんが{最初|さいしょ}の1{年|ねん}に{覚|おぼ}えることや{遊|あそ}びについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'förändring', 'bebis'])
