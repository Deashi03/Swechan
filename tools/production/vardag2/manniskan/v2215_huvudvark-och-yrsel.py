import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.dunkande.1', explanation={'sv': 'Dunkande värk känns som slag, i samma takt som hjärtat slår. Man kan få en dunkande värk i huvudet när man har mycket ont eller efter en lång dag.',
 'ja': '「dunkande」な{痛|いた}みは、{心臓|しんぞう}の{鼓動|こどう}と{同|おな}じリズムで{打|う}つように{感|かん}じます。ひどく{痛|いた}いときや{長|なが}い{一日|いちにち}のあとに、{頭|あたま}がずきずきすることがあります。'})
fix('s.spänningshuvudvärk.1', defSv='Huvudvärk som kommer av att musklerna i nacke och axlar är hårda och trötta.', defJa='{首|くび}や{肩|かた}の{筋肉|きんにく}がこわばって{起|お}こる{頭痛|ずつう}。',
 explanation={'sv': 'Spänningshuvudvärk är den vanligaste sortens huvudvärk. Den känns som ett tryck eller ett band runt huvudet och kommer ofta när man har suttit länge, varit stressad eller sovit dåligt. Musklerna i nacken och axlarna blir hårda. Det hjälper ofta att röra på sig, sträcka på nacken och ta pauser från skärmen.',
 'ja': '「spänningshuvudvärk」は、いちばんよくある{種類|しゅるい}の{頭痛|ずつう}です。{頭|あたま}のまわりを{押|お}されたり、バンドで{締|し}めつけられたりするように{感|かん}じ、{長|なが}く{座|すわ}っていたとき・ストレスがあるとき・よく{眠|ねむ}れなかったときに{起|お}こりやすいです。{首|くび}や{肩|かた}の{筋肉|きんにく}がこわばります。{体|からだ}を{動|うご}かしたり、{首|くび}を{伸|の}ばしたり、{画面|がめん}から{離|はな}れて{休憩|きゅうけい}したりすると{楽|らく}になることが{多|おお}いです。'})

reading = ('Huvudvärk och yrsel', [
 'Elsa har ont i huvudet efter en lång dag vid datorn. Det är en tryckande värk runt pannan. – Det är nog spänningshuvudvärk, säger pappa. Ta en paus och rör lite på nacken.',
 'Hennes mamma har migrän ibland. Då får hon först flimmer för ögonen, och sedan kommer en dunkande huvudvärk. Hon mår illa och vill ligga i ett mörkt rum. I höst har hon haft migrän oftare, för alla på hennes jobb går på knäna.',
 'På lördagen åker familjen på utflykt. Elsas lillebror Albin sitter längst bak i bussen och läser. Snart mår han illa. Han blir yr och säger att det snurrar i huvudet.',
 'När de kommer fram reser sig Albin för snabbt. Allt blir svart för ögonen en kort stund. Elsa hjälper honom att sätta sig.',
 '– Drick lite vatten, säger hon. Yrsel kan komma av att man har druckit för lite.',
 'Efter en stund mår Albin bättre. På kvällen åker de karusell, och då snurrar det i huvudet på alla, men av glädje.'],
 [ch('q1', 'detail', 'Varför har Elsa ont i huvudet?', ['Hon har suttit länge vid datorn', 'Hon har feber', 'Hon har åkt buss', 'Hon har inte ätit'],
     'Elsa har ont i huvudet efter en lång dag vid datorn.', '{一日中|いちにちじゅう}パソコンの{前|まえ}にいたので、{頭|あたま}が{痛|いた}くなりました。'),
  ch('q2', 'detail', 'Vad händer före mammas migrän?', ['Hon får flimmer för ögonen', 'Hon blir hungrig', 'Hon får feber', 'Hon somnar'],
     'Då får hon först flimmer för ögonen, och sedan kommer en dunkande huvudvärk.', 'まず{目|め}の{前|まえ}がちらつき、そのあとずきずきする{頭痛|ずつう}が{来|き}ます。'),
  tf('q3', 'inference', 'Albin mår illa för att han läser i bussen.', True,
     'Elsas lillebror Albin sitter längst bak i bussen och läser.', 'バスのいちばん{後|うし}ろで{本|ほん}を{読|よ}んでいたので、{気分|きぶん}が{悪|わる}くなりました。'),
  ch('q4', 'usage', 'Vad betyder det att alla går på knäna på mammas jobb?', ['De är mycket trötta och har för mycket att göra', 'De har ont i knäna', 'De arbetar på golvet', 'De har semester'],
     'I höst har hon haft migrän oftare, för alla på hennes jobb går på knäna.', '「gå på knäna」は、{仕事|しごと}が{多|おお}すぎて{限界|げんかい}に{近|ちか}いという{意味|いみ}です。'),
  tf('q5', 'detail', 'Alla mår dåligt på kvällen.', False,
     'På kvällen åker de karusell, och då snurrar det i huvudet på alla, men av glädje.', '{夜|よる}はメリーゴーランドに{乗|の}って、みんなうれしくて{頭|あたま}がくらくらします。'),
 ])
conv = ('Ni pratar om huvudvärk och yrsel och om vad man kan göra.',
 ['Vad gör du när du har ont i huvudet?', 'Har du någon gång blivit yr? När?',
  'Mår du illa om du läser i en bil eller buss?', 'Vad är skillnaden mellan vanlig huvudvärk och migrän?'])
v2(215, 'ont-i-huvudet-och-yr', 'Huvudvärk och yrsel', '{頭痛|ずつう}とめまい',
   'Lär dig beskriva olika sorters huvudvärk och säga att du är yr, till exempel när du pratar med familjen eller en läkare.',
   'いろいろな{種類|しゅるい}の{頭痛|ずつう}を{説明|せつめい}し、めまいがすることを、{家族|かぞく}や{医者|いしゃ}に{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['hälsa', 'kroppen', 'symtom'])
