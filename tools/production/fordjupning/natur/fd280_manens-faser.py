import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Varför månen ändrar form', [
 'Månen lyser inte själv. Det ljus som vi ser är solljus som månen speglar tillbaka. Solen lyser alltid på halva månen, så halva månen är alltid belyst. Men eftersom månen går runt jorden, ser vi olika mycket av den belysta halvan. Det är därför månen ser ut att ändra form.',
 'Hur månen ser ut en viss dag kallas månfas. En hel cykel av månfaser tar ungefär 29,5 dagar. Vid nymåne ligger månen mellan jorden och solen. Den belysta sidan är då vänd bort från oss, och vi ser ingenting. Några dagar senare syns en smal månskära på kvällshimlen.',
 'Under de två veckorna efter nymåne är månen tilltagande. Den lysande delen växer för varje dag. Efter ungefär en vecka ser vi en halvmåne, och efter två veckor är det fullmåne. Då ligger jorden mellan solen och månen, och hela den sida som är vänd mot oss lyser. Vid fullmåne sker månuppgången ungefär samtidigt som solen går ner, och månen syns hela natten.',
 'Sedan blir månen avtagande. Den lysande delen krymper, tills det åter är nymåne. Ett enkelt sätt att komma ihåg skillnaden i Sverige är att se vilken sida som lyser. Om den högra sidan lyser, är månen tilltagande. Om den vänstra sidan lyser, är den avtagande.',
 'Hur högt månen står på himlen beror också på årstiden. Under vinterhalvåret står fullmånen högt och lyser upp de långa nätterna. Under sommarhalvåret står fullmånen i stället lågt, och i norra Sverige syns den knappt alls i juni.'],
 [ch('q1', 'detail', 'Varför lyser månen?', ['Den speglar solljus', 'Den gör sitt eget ljus', 'Den speglar ljus från jorden', 'Den brinner'],
     'Det ljus som vi ser är solljus som månen speglar tillbaka.', 'わたしたちが{見|み}ている{月|つき}の{光|ひかり}は、{月|つき}がはね{返|かえ}した{太陽|たいよう}の{光|ひかり}です。'),
  tf('q2', 'detail', 'Vid nymåne kan vi inte se månen.', True,
     'Den belysta sidan är då vänd bort från oss, och vi ser ingenting.', '{新月|しんげつ}のときは{光|ひかり}が{当|あ}たっている{面|めん}が{反対|はんたい}を{向|む}いているので、{何|なに}も{見|み}えません。'),
  ch('q3', 'usage', 'Vad betyder det att månen är tilltagande?', ['Den lysande delen växer för varje dag', 'Den lysande delen krymper', 'Månen står högt på himlen', 'Det är fullmåne'],
     'Under de två veckorna efter nymåne är månen tilltagande. Den lysande delen växer för varje dag.', '「tilltagande」は、{光|ひか}る{部分|ぶぶん}が{日|ひ}ごとに{大|おお}きくなることです。'),
  ch('q4', 'inference', 'Du ser i Sverige en måne där den vänstra sidan lyser. Vad är det för måne?', ['En avtagande måne', 'En tilltagande måne', 'En fullmåne', 'En nymåne'],
     'Om den vänstra sidan lyser, är den avtagande.', '{左側|ひだりがわ}が{光|ひか}っていれば、{欠|か}けていく{月|つき}です。'),
  tf('q5', 'detail', 'Fullmånen står högt på himlen under sommarhalvåret.', False,
     'Under sommarhalvåret står fullmånen i stället lågt, och i norra Sverige syns den knappt alls i juni.', '{夏|なつ}の{半年|はんとし}は、{満月|まんげつ}は{空|そら}の{低|ひく}いところにあります。')])
conv = ('Ni pratar om månen och om hur man ser på den i olika kulturer.',
 ['Hur firar man fullmånen i Japan, till exempel vid otsukimi?', 'Brukar du lägga märke till vilken månfas det är?',
  'Vad ser du på månen: en kanin, ett ansikte eller något annat?', 'Tycker du bäst om sommarhalvåret eller vinterhalvåret i Sverige? Varför?'])
fd(280, 'manens-faser', 'Månens faser', '{月|つき}の{満|み}ち{欠|か}け',
   'Lär dig förklara varför månen ser olika ut under en månad, känna igen månens faser och beskriva hur månen syns under olika delar av året.',
   '{月|つき}が1か{月|げつ}の{間|あいだ}にどうして{違|ちが}って{見|み}えるかを{説明|せつめい}し、{月|つき}の{満|み}ち{欠|か}けを{見分|みわ}け、{一年|いちねん}のいろいろな{時期|じき}に{月|つき}がどう{見|み}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'månen'])
