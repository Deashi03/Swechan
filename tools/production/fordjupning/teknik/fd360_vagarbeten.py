import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sänktunnel.1', explanation={
 'sv': 'En sänktunnel består av jättelika lådor av betong som flyter ut på vattnet och sedan sänks ner i ett långt hål som man har grävt på botten. När alla delar sitter ihop pumpar man ut vattnet. Tunneln under Öresund är en sänktunnel. En bergtunnel spränger man i stället genom berget.',
 'ja': '{沈埋|ちんまい}トンネルは、{巨大|きょだい}なコンクリートの{箱|はこ}でできています。{箱|はこ}を{水|みず}に{浮|う}かべて{運|はこ}び、{海底|かいてい}に{掘|ほ}った{溝|みぞ}に{沈|しず}めます。つなぎ{合|あ}わせたあとで、{中|なか}の{水|みず}をポンプで{出|だ}します。エーレスンド{海峡|かいきょう}の{下|した}のトンネルは{沈埋|ちんまい}トンネルです。「bergtunnel（{岩盤|がんばん}トンネル）」は、{反対|はんたい}に{岩|いわ}を{爆破|ばくは}してつくります。'})
reading = ('När vägen byggs om', [
 'Alla tunnlar byggs inte med sprängning. I städer används ofta en tunnelborrmaskin, en mycket stor och rund maskin som borrar sig fram genom berg eller jord och samtidigt sätter upp tunnelns väggar. Den skakar inte husen ovanför lika mycket som sprängningar gör. Under vatten, där botten är för mjuk för att borra i, kan man bygga en sänktunnel. Den görs i stora delar av betong på land, och sedan flyter delarna ut och sänks ner på botten, där de sätts ihop.',
 'Långa tunnlar byggs ofta från båda hållen samtidigt. Den stora dagen kommer när de två delarna möts och tunneln går hela vägen igenom. Det kallas genomslag, och det brukar firas med en ceremoni.',
 'Det är inte bara nya vägar som byggs. Gamla vägar måste också lagas, och då blir det vägarbete. För dem som kör bil betyder det ofta köbildning, särskilt på sommaren, när många vägarbeten pågår samtidigt. Längs vägen står trafikkoner, orange koner av plast som visar var bilarna inte får köra.',
 'När bara ett körfält är öppet styrs trafiken av en flaggvakt, som står vid vägen med en skylt som är röd på ena sidan och grön på den andra. Vid större vägarbeten kör en lotsbil först i kön och visar vägen förbi maskinerna. De andra bilarna ska köra efter den och får inte köra om.',
 'Ibland måste man stänga av vägen helt. Då sätter man upp en vägbom och skyltar som visar en annan väg. Allt detta görs för att skydda vägarbetarna. De arbetar bara några meter från trafiken, och varje år skadas vägarbetare av bilar som kör för fort. Därför är det viktigt att sänka farten och följa skyltarna.'],
 [ch('q1', 'detail', 'Varför används tunnelborrmaskiner ofta i städer?', ['De skakar inte husen lika mycket', 'De är billigare än allt annat', 'De bygger sänktunnlar', 'Det behövs inga arbetare'],
     'Den skakar inte husen ovanför lika mycket som sprängningar gör.', 'トンネルボーリングマシンは、{爆破|ばくは}ほど{上|うえ}の{建物|たてもの}を{揺|ゆ}らさないからです。'),
  ch('q2', 'usage', 'Vad betyder det att det blir genomslag i en tunnel?', ['Tunneln går hela vägen igenom', 'Tunneln stängs av', 'Tunneln fylls med vatten', 'Det blir kö i tunneln'],
     'Det kallas genomslag, och det brukar firas med en ceremoni.', '「genomslag」とは、{両側|りょうがわ}から{掘|ほ}ったトンネルがつながって{貫通|かんつう}することです。'),
  tf('q3', 'detail', 'En sänktunnel görs i stora delar av betong på land.', True,
     'Den görs i stora delar av betong på land, och sedan flyter delarna ut och sänks ner på botten, där de sätts ihop.', '{沈埋|ちんまい}トンネルは、{陸|りく}の{上|うえ}で{大|おお}きなコンクリートの{部分|ぶぶん}として{作|つく}られます。'),
  tf('q4', 'inference', 'Man får köra om lotsbilen om man har bråttom.', False,
     'De andra bilarna ska köra efter den och får inte köra om.', '{先導車|せんどうしゃ}の{後|うし}ろについて{走|はし}り、{追|お}い{越|こ}してはいけません。'),
  ch('q5', 'inference', 'Varför ska man sänka farten vid ett vägarbete, enligt texten?', ['Vägarbetarna arbetar nära trafiken', 'Vägen är alltid avstängd', 'Lotsbilen kör fort', 'Trafikkonerna är dyra'],
     'De arbetar bara några meter från trafiken, och varje år skadas vägarbetare av bilar som kör för fort.', '{作業員|さぎょういん}は{車|くるま}からわずか{数|すう}メートルのところで{働|はたら}いているからです。')])
conv = ('Ni pratar om vägarbeten och om att stå i kö.',
 ['Har du stått i kö vid ett vägarbete? Hur länge?', 'Varför tror du att det är så många vägarbeten på sommaren?',
  'Skulle du vilja jobba som flaggvakt en sommar? Varför eller varför inte?', 'Hur meddelar man vägarbeten och avstängda vägar i Japan?'])
fd(360, 'vagarbeten', 'Vägarbeten', '{道路工事|どうろこうじ}',
   'Lär dig förklara hur tunnlar byggs med maskiner och hur trafiken styrs förbi ett vägarbete.',
   'トンネルが{機械|きかい}でどう{作|つく}られるか、そして{道路工事|どうろこうじ}のそばで{交通|こうつう}がどう{誘導|ゆうどう}されるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['väg', 'trafik', 'tunnel'])
