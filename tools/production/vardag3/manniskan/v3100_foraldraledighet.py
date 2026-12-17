import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Kenji är pappaledig', [
 'I Sverige har föräldrar tillsammans 480 föräldradagar för varje barn. Karin var mammaledig det första året. Nu är det Kenjis tur att vara föräldraledig.',
 'Under föräldraledigheten får man föräldrapenning, och den ansöker man om hos Försäkringskassan. Föräldrapenningen är knappt 80 procent av lönen, upp till en viss nivå. Kenji tar ut fem dagar i veckan. Tre av hans månader är pappamånader, och de kan Karin inte få. Efter födseln tog de dubbeldagar i två veckor, och Karin har också överlåtit några av sina dagar till Kenji.',
 'Kenjis kollegor i Tokyo blir förvånade. Där är det fortfarande ovanligt att vara pappaledig så länge. Men Karin och Kenji vill dela lika på tiden med barnet, och Kenjis svenska chef tycker att det är självklart.',
 'På dagarna går Kenji och Mika till BVC och träffar andra föräldrar. Efteråt sitter flera pappor med barnvagnar på kaféet och dricker kaffe. Mika charmar alla med sitt stora leende.',
 'När Kenji börjar jobba igen ska han gå ner i tid, så att han kan hämta Mika tidigt. Familjen får också barnbidrag varje månad, och det hjälper.'],
 [ch('q1', 'detail', 'Hur många föräldradagar har föräldrar tillsammans för varje barn?', ['480', '90', '365', '240'],
     'I Sverige har föräldrar tillsammans 480 föräldradagar för varje barn.', 'スウェーデンでは、{両親|りょうしん}で{子|こ}ども1{人|り}につき{合計|ごうけい}480{日|にち}の{育休|いくきゅう}があります。'),
 tf('q2', 'detail', 'Karin kan få Kenjis pappamånader.', False,
     'Tre av hans månader är pappamånader, och de kan Karin inte få.', '{父親|ちちおや}{専用|せんよう}の{育休|いくきゅう}はカリンには{譲|ゆず}れません。'),
 ch('q3', 'inference', 'Varför ska Kenji gå ner i tid?', ['Så att han kan hämta Mika tidigt', 'För att han är trött på jobbet', 'För att chefen vill det', 'För att han ska studera'],
     'När Kenji börjar jobba igen ska han gå ner i tid, så att han kan hämta Mika tidigt.', 'ケンジは、ミカを{早|はや}くお{迎|むか}えに{行|い}けるようにするためです。'),
 ch('q4', 'usage', 'Vad betyder det att Mika charmar alla?', ['Alla tycker att hon är söt och trevlig', 'Alla blir arga på henne', 'Hon sover hela tiden', 'Hon gråter mycket'],
     'Mika charmar alla med sitt stora leende.', '「charma」は「{魅了|みりょう}する」という{意味|いみ}です。ミカの{大|おお}きな{笑顔|えがお}に、みんながうっとりします。'),
 tf('q5', 'inference', 'I Japan är det lika vanligt som i Sverige att pappor är lediga länge.', False,
     'Där är det fortfarande ovanligt att vara pappaledig så länge.', '{日本|にほん}では、{父親|ちちおや}が{長|なが}く{育休|いくきゅう}を{取|と}るのはまだめずらしいです。')])
conv = ('Ni pratar om föräldraledighet i Sverige och i Japan.',
 ['Hur länge borde föräldrar vara lediga med sina barn, tycker du?', 'Vad tycker du om pappamånader?', 'Är det vanligt med pappalediga pappor i ditt land?', 'Vad skulle du göra om du var föräldraledig?'])
v3(100, 'foraldraledighet', 'Föräldraledighet', '{育児休業|いくじきゅうぎょう}',
   'Lär dig hur föräldraledigheten fungerar i Sverige och hur du pratar om föräldradagar, föräldrapenning och att vara hemma med barn.',
   'スウェーデンの{育児休業|いくじきゅうぎょう}のしくみを{知|し}り、{育休|いくきゅう}の{日数|にっすう}や{給付金|きゅうふきん}、{子|こ}どもと{家|いえ}で{過|す}ごすことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'föräldraledighet', 'arbete'],
   factSources=[('Föräldrar har tillsammans 480 dagar med föräldrapenning per barn, 90 dagar är reserverade för varje förälder, och ersättningen är knappt 80 procent av lönen upp till ett tak', 'Försäkringskassan, forsakringskassan.se', 'årligen')])
