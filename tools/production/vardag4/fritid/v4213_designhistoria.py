import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Hundra år av svensk formgivning', [
 'Kenji och Yuki besöker en utställning om svensk formgivning på Nationalmuseum. Den första salen handlar om 1910-talet. Där står vaser i glas, skålar och tyger: vacker brukskonst för vanliga hem.',
 'År 1919 skrev Gregor Paulsson en bok om vackra saker för vardagen. Idén var att alla, inte bara rika, skulle ha vackra saker hemma. Idén passade bra ihop med tankarna om folkhemmet.',
 'Nästa sal visar modernismen. Efter den stora utställningen i Stockholm 1930 blev funkis populärt, och formgivarna ville bryta med det gamla.',
 'På 1950-talet blev skandinavisk formgivning känd i hela världen genom utställningar och mässor. Bruno Mathsson var en av pionjärerna. Hans stolar är i dag klassiker, och en del av dem har blivit ikoniska.',
 'Den sista salen visar formgivning från i dag. Där står en modulär soffa som man kan bygga större eller mindre, och en lampa i retro stil som är gjord av restmaterial från en möbelfabrik.',
 'Kenji provar en konstig stol av metall. – Den är vacker men opraktisk, säger han. Man kan inte sitta i den länge. – Formgivare måste ofta välja mellan estetik och funktion, säger Yuki. Det bästa är när en sak är både vacker och funktionell.',
 ],
 [
  ch('q1', 'detail', 'Vad visas i den första salen?', ['Brukskonst från 1910-talet', 'Möbler från IKEA', 'Lampor i retro stil', 'Hus i funkis'],
     'Där står vaser i glas, skålar och tyger: vacker brukskonst för vanliga hem.', '{最初|さいしょ}の{部屋|へや}には1910{年代|ねんだい}の{生活工芸品|せいかつこうげいひん}があります。'),
  ch('q2', 'detail', 'Vad var idén bakom Gregor Paulssons bok?', ['Att alla skulle ha vackra saker hemma', 'Att bara rika skulle köpa konst', 'Att man skulle bygga fler museer', 'Att gamla saker var bäst'],
     'Idén var att alla, inte bara rika, skulle ha vackra saker hemma.', 'お{金持|かねも}ちだけでなく、{誰|だれ}もが{家|いえ}に{美|うつく}しい{物|もの}をもつべきだという{考|かんが}えです。'),
  ch('q3', 'detail', 'När blev skandinavisk formgivning känd i hela världen?', ['På 1950-talet', 'På 1910-talet', 'På 1930-talet', 'På 1970-talet'],
     'På 1950-talet blev skandinavisk formgivning känd i hela världen genom utställningar och mässor.', '1950{年代|ねんだい}に{世界中|せかいじゅう}で{知|し}られるようになりました。'),
  ch('q4', 'usage', 'Vad betyder det att soffan är ”modulär”?', ['Den består av delar som man kan sätta ihop på olika sätt', 'Den är mycket gammal', 'Den är gjord av metall', 'Den är mycket billig'],
     'Där står en modulär soffa som man kan bygga större eller mindre, och en lampa i retro stil som är gjord av restmaterial från en möbelfabrik.', '「modulär」は、いくつかの{部分|ぶぶん}を{組|く}み{合|あ}わせて{大|おお}きくも{小|ちい}さくもできるという{意味|いみ}です。'),
  tf('q5', 'inference', 'Kenji tycker inte att stolen av metall är skön att sitta i.', True,
     'Man kan inte sitta i den länge.', 'ケンジは、その{椅子|いす}には{長|なが}く{座|すわ}れないので、{使|つか}いにくいと{思|おも}っています。'),
 ])
conv = ('Ni har besökt en utställning om formgivning och pratar om vad ni såg.',
 ['Vilken sak från förr skulle du vilja ha hemma?', 'Vilket föremål tycker du är ikoniskt för Japan?', 'Tycker du om retro saker, eller föredrar du det helt nya?', 'Vad tror du att man kommer att tycka om vår tids formgivning om femtio år?'])
fs = [{'text': 'Gregor Paulsson gav 1919 ut skriften Vackrare vardagsvara för Svenska slöjdföreningen.', 'source': 'Nationalencyklopedin, Vackrare vardagsvara', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'Stockholmsutställningen 1930 blev genombrottet för funktionalismen i Sverige.', 'source': 'Nationalencyklopedin, Stockholmsutställningen 1930', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'Skandinavisk formgivning blev internationellt känd på 1950-talet, bland annat genom vandringsutställningen Design in Scandinavia i USA och Kanada 1954–1957.', 'source': 'Nationalencyklopedin, skandinavisk design', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(213, 'designhistoria', 'Designhistoria', 'デザインの{歴史|れきし}',
   'Lär dig berätta om hur svensk formgivning har utvecklats, från idén om vackra saker för alla till modernism och formgivning i dag, och diskutera om en sak är både vacker och praktisk.',
   'スウェーデンのデザインがどのように{発展|はってん}してきたかを{話|はな}せるようになります。{誰|だれ}もが{美|うつく}しい{物|もの}をもつべきだという{考|かんが}えから、モダニズム、そして{今|いま}のデザインまでをたどり、ある{物|もの}が{美|うつく}しくて{実用的|じつようてき}かどうかを{話|はな}し{合|あ}います。',
   'B2', reading, conv, tags=['design', 'historia', 'kultur'], factSources=fs)
