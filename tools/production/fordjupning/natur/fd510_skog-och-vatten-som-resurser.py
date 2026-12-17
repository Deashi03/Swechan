import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två viktiga resurser', [
 'Skog och vatten är två av Sveriges viktigaste naturresurser. Skogen täcker ungefär två tredjedelar av landet. Vatten har vi också mycket av, men det finns inte alltid där och när vi behöver det.',
 'Skogsbruk är arbetet med att plantera, ta hand om och hugga ner skog. Ungefär hälften av skogen ägs av privatpersoner. En skogsägare kan till exempel vara en familj som har haft samma skog i flera generationer. Förr tog man ner varje träd för hand med yxa och såg. Sedan kom motorsågen, och i dag är det oftast stora maskiner som avverkar skogen.',
 'Träet säljs sedan till industrin, som förädlar det. Av stammen blir det plankor och hus, av tunnare träd blir det papper. Grenar, bark och sågspån kan bli bioenergi, som värmer upp hus genom fjärrvärme.',
 'Vatten verkar finnas överallt i Sverige, men under torra somrar kan det bli knapphet. På flera platser, särskilt på Öland och Gotland, har grundvattennivån då blivit mycket låg. Brunnar har torkat ut, och kommunerna har bett invånarna att inte vattna sina trädgårdar.',
 'Det finns enkla sätt att spara vatten. Många sätter en regntunna under stupröret och vattnar med regnvatten. Bönder och den som odlar grönsaker kan använda droppbevattning. Då rinner vattnet ut droppe för droppe nära varje växt, och mindre vatten försvinner i luften eller rinner bort.'],
 [ch('q1', 'detail', 'Vem äger ungefär hälften av skogen i Sverige?', ['Privatpersoner', 'Staten', 'Kommunerna', 'Pappersbruken'],
     'Ungefär hälften av skogen ägs av privatpersoner.', 'スウェーデンの{森|もり}のおよそ{半分|はんぶん}は{個人|こじん}が{所有|しょゆう}しています。'),
  ch('q2', 'usage', 'Vad betyder det att industrin förädlar träet?', ['Den gör om träet till något som är mer värt', 'Den planterar nya träd', 'Den eldar upp allt trä', 'Den säljer träet till andra länder'],
     'Av stammen blir det plankor och hus, av tunnare träd blir det papper.', '{幹|みき}は{板|いた}や{家|いえ}に、{細|ほそ}い{木|き}は{紙|かみ}になります。{原料|げんりょう}をより{価値|かち}のあるものにすることです。'),
  tf('q3', 'detail', 'Grenar och bark från skogen kan användas för att värma upp hus.', True,
     'Grenar, bark och sågspån kan bli bioenergi, som värmer upp hus genom fjärrvärme.', '{枝|えだ}や{樹皮|じゅひ}、おがくずはバイオエネルギーになり、{地域暖房|ちいきだんぼう}で{家|いえ}を{暖|あたた}めます。'),
  tf('q4', 'inference', 'I Sverige finns det alltid tillräckligt med vatten överallt.', False,
     'Vatten verkar finnas överallt i Sverige, men under torra somrar kan det bli knapphet.', '{乾燥|かんそう}した{夏|なつ}には、スウェーデンでも{水|みず}が{不足|ふそく}することがあります。'),
  ch('q5', 'inference', 'Varför sparar man vatten med droppbevattning?', ['Vattnet kommer bara där växterna behöver det', 'Vattnet blir varmare', 'Man behöver ingen slang', 'Växterna får mer regnvatten'],
     'Då rinner vattnet ut droppe för droppe nära varje växt, och mindre vatten försvinner i luften eller rinner bort.', '{水|みず}が{植物|しょくぶつ}のすぐそばに{一滴|いってき}ずつ{出|で}るので、{空気|くうき}に{消|き}えたり{流|なが}れたりする{水|みず}が{少|すく}なくなります。')])
conv = ('Ni pratar om skog och vatten som resurser i Sverige och i Japan.',
 ['Finns det mycket skog där du kommer ifrån? Vem äger den?', 'Har du någon gång behövt spara vatten?',
  'Vad tycker du är viktigast: att skogen ger pengar eller att den får stå kvar?', 'Skulle du vilja ha en regntunna? Vad skulle du använda vattnet till?'])
fd(510, 'skog-och-vatten-som-resurser', 'Skog och vatten som resurser', '{資源|しげん}としての{森|もり}と{水|みず}',
   'Lär dig beskriva hur skogen brukas och blir till olika varor och energi, och förklara varför vatten kan bli en bristvara och hur man kan spara det.',
   '{森|もり}がどのように{利用|りよう}され、さまざまな{製品|せいひん}やエネルギーになるかを{説明|せつめい}し、{水|みず}が{不足|ふそく}する{理由|りゆう}と{節水|せっすい}の{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'skog', 'vatten'])
