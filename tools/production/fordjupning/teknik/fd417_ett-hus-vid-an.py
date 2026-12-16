import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett hus vid ån', [
 'Simon och Elin har köpt ett gammalt trähus nära ån i en mindre stad. Huset behöver arbete. Färgen flagnar på fasaden, och en dag tar Simon fram en stege för att titta på taket. Innan de köpte huset kollade de kommunens skyfallskarta. Den visar var vatten samlas och hur djupt det blir vid ett mycket kraftigt regn. Deras gata var ljusblå på kartan, alltså inte så djup, men ändå ett riskområde.',
 'En kväll i augusti kommer ett skyfall. På en timme regnar det nästan lika mycket som det brukar göra på en hel månad. Det är ett hundraårsregn, ett regn som i genomsnitt bara kommer en gång på hundra år på samma plats. Men det betyder inte att det går hundra år till nästa gång. Med ett varmare klimat blir sådana regn vanligare.',
 'Vattnet stiger på gatan. Räddningstjänsten ställer upp en översvämningsbarriär längs ån, en lång tub fylld med vatten som stoppar vattnet en tid. Simon och Elin bär upp saker från golvet och ställer dem på fönsterbrädorna och i trappan. Vattnet når inte in i huset, men källaren hos grannen fylls.',
 'Några veckor senare kommer ett brev från kommunen genom brevinkastet. Kommunen planerar ett fast skydd mot vattnet: en mur och en vall längs ån. I brevet står det att man har jämfört flera möjliga sträckningar för muren. Den sträckning som kommunen har valt går nära Simon och Elins tomt.',
 'Brevet berättar också om kostnaderna. Enligt kommunens beräkning är skyddet samhällsekonomiskt lönsamt: skadorna som man slipper är värda mer än vad muren kostar. Men stora byggprojekt drabbas ofta av kostnadsökningar, och många i staden undrar vem som ska betala om priset blir högre än planerat.'],
 [ch('q1', 'detail', 'Vad visar en skyfallskarta?', ['Var vatten samlas vid kraftigt regn', 'Var det finns fina hus', 'Hur vädret blir i morgon', 'Var man kan köpa en stege'],
     'Den visar var vatten samlas och hur djupt det blir vid ett mycket kraftigt regn.', 'ハザードマップは、{大雨|おおあめ}のときに{水|みず}がどこにたまり、どれくらい{深|ふか}くなるかを{示|しめ}します。'),
  tf('q2', 'inference', 'Efter ett hundraårsregn dröjer det alltid hundra år till nästa.', False,
     'Men det betyder inte att det går hundra år till nästa gång.', '100{年|ねん}に{一度|いちど}の{大雨|おおあめ}のあとでも、{次|つぎ}が100{年後|ねんご}とは{限|かぎ}りません。'),
  ch('q3', 'usage', 'Vad är en översvämningsbarriär?', ['Ett tillfälligt skydd mot vatten', 'En fast mur av betong', 'En karta över riskområden', 'En kraftig storm'],
     'Räddningstjänsten ställer upp en översvämningsbarriär längs ån, en lång tub fylld med vatten som stoppar vattnet en tid.', '{仮設|かせつ}の{止水壁|しすいへき}は、しばらくの{間|あいだ}{水|みず}を{止|と}めるためのものです。'),
  ch('q4', 'detail', 'Var lägger Simon och Elin sina saker när vattnet stiger?', ['På fönsterbrädorna och i trappan', 'I källaren', 'Ute på gatan', 'Hos grannen'],
     'Simon och Elin bär upp saker från golvet och ställer dem på fönsterbrädorna och i trappan.', '{二人|ふたり}は{床|ゆか}の{物|もの}を{窓台|まどだい}や{階段|かいだん}に{移|うつ}します。'),
  tf('q5', 'inference', 'Kommunen tror att skyddet ger samhället mer än det kostar.', True,
     'Enligt kommunens beräkning är skyddet samhällsekonomiskt lönsamt: skadorna som man slipper är värda mer än vad muren kostar.', '{市|し}の{試算|しさん}では、{防|ふせ}げる{被害|ひがい}のほうが{壁|かべ}の{費用|ひよう}より{大|おお}きいとされています。')])
conv = ('Ni pratar om skyfall, översvämningar och hur man skyddar sitt hem.',
 ['Har du varit med om ett skyfall eller en översvämning? Vad hände?', 'Skulle du köpa ett hus i ett riskområde? Varför eller varför inte?',
  'Vem tycker du ska betala för skydd mot översvämningar: kommunen, staten eller de som bor där?', 'Hur skyddar man sig mot kraftigt regn och tyfoner i Japan?'])
fd(417, 'ett-hus-vid-an', 'Ett hus vid ån', '{川|かわ}のそばの{家|いえ}',
   'Lär dig förklara hur en stad förbereder sig för kraftiga regn, vad man gör när vattnet stiger och hur man diskuterar vad skyddet får kosta.',
   '{町|まち}が{大雨|おおあめ}にどう{備|そな}えるか、{水|みず}が{上|あ}がってきたときに{何|なに}をするか、そして{対策|たいさく}にかかる{費用|ひよう}についてどう{議論|ぎろん}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['klimat', 'översvämning', 'samhällsplanering'])
