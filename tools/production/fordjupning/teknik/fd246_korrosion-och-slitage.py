import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.utmattning.2', explanation={'sv': 'Om man böjer ett gem fram och tillbaka många gånger går det till slut av, även om man bara böjer lite varje gång. Det kallas utmattning. Samma sak kan hända med delar i bilar, broar och flygplan som skakar eller får stora krafter på sig varje dag. Att något slits är något annat: då nöts ytan bort lite i taget, medan utmattning ger sprickor inne i materialet.',
 'ja': 'クリップを{何度|なんど}も{前後|ぜんご}に{曲|ま}げると、{一回|いっかい}の{曲|ま}げ{方|かた}は{小|ちい}さくても、ついには{折|お}れてしまいます。これを「utmattning（{金属疲労|きんぞくひろう}）」と{言|い}います。{毎日|まいにち}{揺|ゆ}れたり{大|おお}きな{力|ちから}がかかったりする{車|くるま}、{橋|はし}、{飛行機|ひこうき}の{部品|ぶひん}にも{同|おな}じことが{起|お}こります。「slitas（すり{減|へ}る）」のは{別|べつ}のことで、{表面|ひょうめん}が{少|すこ}しずつ{削|けず}られることですが、{疲労|ひろう}は{材料|ざいりょう}の{内側|うちがわ}にひびを{作|つく}ります。'})
reading = ('Varför går saker sönder?', [
 'Inget material håller för alltid. Ingenjörer måste veta hur och varför material blir svagare, så att broar, bilar och hus håller så länge som det är tänkt.',
 'Det vanligaste problemet för metaller är korrosion, alltså att metallen långsamt förstörs av vatten, luft och salt. På järn och stål kallas det rost. I Sverige gör vägsaltet på vintern att bilar rostar snabbare. Därför sprutar man rostskydd under bilen. Ett annat sätt är att förzinka stålet, alltså täcka det med ett tunt lager zink. Förzinkade staket och lyktstolpar kan stå ute i många år.',
 'Även betong kan skadas av rost. Betong görs av cement, sand, grus och vatten och tål mycket tryck. För att den också ska tåla att man drar i den lägger man in armering av stål. Om vatten och salt tränger in genom sprickor börjar armeringen rosta. Rosten tar mer plats än stålet, och betongen spricker ännu mer.',
 'Delar som rör sig slits också. Sand och grus sliter på en cykelkedja, och däck blir tunnare för varje kilometer. Ett svårare problem är utmattning. Om en del böjs lite om och om igen, som en vinge på ett flygplan, kan det bildas små sprickor inne i materialet, och till slut kan delen gå av utan varning.',
 'För att veta hur mycket ett material tål gör man materialprovning. I ett laboratorium drar, trycker och böjer man en provbit tills den går sönder. Varje provbit har samma form, så att resultaten kan jämföras. Så vet man hur starkt stålet är innan det sätts i en bro.'],
 [ch('q1', 'detail', 'Varför rostar bilar snabbare i Sverige på vintern?', ['På grund av vägsaltet', 'På grund av armeringen', 'På grund av zinken', 'På grund av materialprovningen'],
     'I Sverige gör vägsaltet på vintern att bilar rostar snabbare.', 'スウェーデンでは、{冬|ふゆ}に{道路|どうろ}にまく{塩|しお}のせいで{車|くるま}が{早|はや}くさびます。'),
  tf('q2', 'detail', 'Betong utan armering tål mycket tryck.', True,
     'Betong görs av cement, sand, grus och vatten och tål mycket tryck.', 'コンクリートはセメント、{砂|すな}、{砂利|じゃり}、{水|みず}から{作|つく}られ、{押|お}す{力|ちから}にはとても{強|つよ}いです。'),
  ch('q3', 'usage', 'Vad gör man när man förzinkar stål?', ['Täcker det med ett tunt lager zink', 'Lägger in det i betong', 'Böjer det tills det går av', 'Sprutar salt på det'],
     'Ett annat sätt är att förzinka stålet, alltså täcka det med ett tunt lager zink.', 'もう{一|ひと}つの{方法|ほうほう}は{鋼|はがね}を{亜鉛|あえん}めっきすること、つまり{亜鉛|あえん}の{薄|うす}い{層|そう}でおおうことです。'),
  ch('q4', 'inference', 'Varför är utmattning farlig?', ['Delen kan gå av utan varning', 'Den syns tydligt på ytan', 'Den gör att däcken blir tunnare', 'Den kommer bara av salt'],
     'Om en del böjs lite om och om igen, som en vinge på ett flygplan, kan det bildas små sprickor inne i materialet, och till slut kan delen gå av utan varning.', '{飛行機|ひこうき}の{翼|つばさ}のように、{部品|ぶひん}が{何度|なんど}も{少|すこ}しずつ{曲|ま}げられると、{材料|ざいりょう}の{内側|うちがわ}に{小|ちい}さなひびができ、ついには{前|まえ}ぶれなく{折|お}れることがあります。'),
  tf('q5', 'inference', 'Man testar en provbit så att man inte behöver förstöra hela produkten.', True,
     'I ett laboratorium drar, trycker och böjer man en provbit tills den går sönder.', '{研究所|けんきゅうじょ}では、{試験片|しけんへん}が{壊|こわ}れるまで{引|ひ}っぱったり、{押|お}したり、{曲|ま}げたりします。')])
conv = ('Ni pratar om hur saker går sönder och hur man kan få dem att hålla längre.',
 ['Har du haft en cykel eller bil som rostade? Vad gjorde du?', 'Vilka saker hemma slits mest?',
  'Varför tror du att man använder så mycket salt på vägarna i Sverige?', 'Vad gör man i Japan för att skydda hus och broar mot havets salt?'])
fd(246, 'korrosion-och-slitage', 'Korrosion och slitage', '{腐食|ふしょく}と{摩耗|まもう}',
   'Lär dig förklara varför metaller och betong blir svagare med tiden och hur man skyddar och testar material.',
   '{金属|きんぞく}やコンクリートが{時間|じかん}とともに{弱|よわ}くなる{理由|りゆう}と、{材料|ざいりょう}を{守|まも}ったり{試験|しけん}したりする{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'material'])
