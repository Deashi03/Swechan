import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från savannen till regnskogen', [
 'Om man reser från norr till söder genom Afrika, från Sahara mot ekvatorn, ändras landskapet steg för steg. Ju närmare ekvatorn man kommer, desto mer regn faller det, och desto fler och högre blir träden.',
 'Söder om öknen ligger Sahel och savannen. Där är det varmt och torrt en stor del av året. Gräset blir gult, och träden står långt från varandra. En vanlig sort är akacian, som har taggar och en platt trädkrona. Apbrödsträdet har en mycket tjock stam där det kan spara vatten till den torra tiden. På marken står höga termitstackar av jord, ibland högre än en människa.',
 'Många människor på savannen lever av djur och odling. En herde går med getter eller kor från bete till bete. Under den torra tiden samlas både herdarnas djur och vilda djur vid de få vattenhål som finns kvar. I byarna odlar man hirs, ett sädesslag med små korn som klarar värme och lite regn.',
 'Längre söderut börjar regnskogen. Mitt i Afrika ligger Kongobäckenet, ett stort, lågt område med högre land runt omkring. Det är ett av världens största bäcken. Floder från alla håll rinner ner mot mitten och samlas i Kongofloden. Det regnar nästan varje dag, och skogen är tät och grön året runt.',
 'I regnskogen tävlar växterna om ljuset. Träden blir mycket höga, och deras kronor bildar ett tak över skogen. Lianer klättrar upp längs stammarna mot ljuset och hänger sedan ner från grenarna som rep. Kongofloden är lugn på många ställen, men på väg mot havet rinner den genom stora forsar, där vattnet blir vitt mot stenarna. Därför kan stora båtar inte åka hela vägen från havet in i landet.'],
 [ch('q1', 'detail', 'Var kan apbrödsträdet spara vatten?', ['I den tjocka stammen', 'I bladen', 'I rötterna under termitstacken', 'I trädkronan'],
     'Apbrödsträdet har en mycket tjock stam där det kan spara vatten till den torra tiden.', 'バオバブは{太|ふと}い{幹|みき}に{水|みず}をためることができます。'),
  tf('q2', 'detail', 'Hirs behöver mycket regn för att växa.', False,
     'I byarna odlar man hirs, ett sädesslag med små korn som klarar värme och lite regn.', 'キビは{暑|あつ}さと{少|すく}ない{雨|あめ}に{耐|た}えられる{穀物|こくもつ}です。'),
  ch('q3', 'inference', 'Varför samlas många djur vid vattenhålen under den torra tiden?', ['Det finns lite vatten på andra ställen', 'Det är svalare där', 'Herdarna ger dem mat där', 'Där växer mycket hirs'],
     'Under den torra tiden samlas både herdarnas djur och vilda djur vid de få vattenhål som finns kvar.', '{乾季|かんき}には{水|みず}のある{場所|ばしょ}が{少|すく}ないので、{動物|どうぶつ}たちは{残|のこ}った{水場|みずば}に{集|あつ}まります。'),
  ch('q4', 'usage', 'Vad kallas ett stort, lågt område med högre land runt omkring?', ['Ett bäcken', 'En fors', 'En savann', 'En trädkrona'],
     'Mitt i Afrika ligger Kongobäckenet, ett stort, lågt område med högre land runt omkring.', 'まわりより{低|ひく}い{広|ひろ}い{土地|とち}は「bäcken（{盆地|ぼんち}）」と{呼|よ}ばれます。'),
  tf('q5', 'inference', 'Stora båtar kan inte åka hela vägen från havet in i landet på Kongofloden.', True,
     'Därför kan stora båtar inte åka hela vägen från havet in i landet.', '{海|うみ}に{向|む}かう{途中|とちゅう}に{大|おお}きな{急流|きゅうりゅう}があるので、{大|おお}きな{船|ふね}は{内陸|ないりく}まで{行|い}けません。')])
conv = ('Ni pratar om natur och liv i olika delar av Afrika.',
 ['Vilket landskap skulle du helst vilja besöka: savannen eller regnskogen? Varför?', 'Vilka djur tror du att man kan se vid ett vattenhål?',
  'Har du ätit hirs eller någon annan säd som är vanlig i Afrika?', 'Varför tror du att regnskogen är viktig för hela jorden?'])
fd(412, 'fran-savannen-till-kongobackenet', 'Från savannen till Kongobäckenet', 'サバンナからコンゴ{盆地|ぼんち}へ',
   'Lär dig beskriva hur landskap, växter och liv ändras från den torra savannen till regnskogen mitt i Afrika.',
   '{乾|かわ}いたサバンナから{中部|ちゅうぶ}アフリカの{熱帯雨林|ねったいうりん}まで、{風景|ふうけい}、{植物|しょくぶつ}、{人|ひと}びとの{暮|く}らしがどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'afrika'])
