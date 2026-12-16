import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.transmission.1', explanation={
    'sv': 'Transmissionen är vägen som kraften tar från motorn till hjulen. Den börjar vid kopplingen, går genom växellådan och drivaxlarna och slutar vid hjulen. Ordet används mest av dem som lagar bilar och i biltester, men i vardagen pratar man oftare om växellådan. Växellådan är alltså bara en del av transmissionen.',
    'ja': '{動力伝達装置|どうりょくでんたつそうち}は、{力|ちから}がエンジンから{車輪|しゃりん}まで{伝|つた}わる{道|みち}です。クラッチから{始|はじ}まり、ギアボックスとドライブシャフトを{通|とお}って{車輪|しゃりん}で{終|お}わります。おもに{車|くるま}を{修理|しゅうり}する{人|ひと}たちや{車|くるま}の{試乗記事|しじょうきじ}で{使|つか}われる{言葉|ことば}で、ふだんは「växellåda（ギアボックス）」のほうがよく{話題|わだい}になります。ギアボックスは{動力伝達装置|どうりょくでんたつそうち}の{一部|いちぶ}にすぎません。'})

reading = ('Från motor till hjul', [
 'Hur stark en bilmotor är mäts ofta i hästkrafter, ett gammalt mått från den tid då maskiner jämfördes med hästar. En vanlig bil kan ha en motor på 100 till 200 hästkrafter. Men motorns kraft måste också komma fram till hjulen. Alla delar som för kraften vidare, till exempel kopplingen, växellådan och axlarna, kallas tillsammans transmissionen.',
 'En motor kan gå även när bilen står still. Det kallas tomgång. Då har bilen ingen växel i, utan står i friläge, och motorn driver inte hjulen. Om man trampar på gasen i friläge, rusar motorn: den låter högt och går fort, men bilen rör sig inte.',
 'I en bil med manuell växellåda måste föraren själv byta växel. Först trampar man ner kopplingspedalen, som sitter längst till vänster. Sedan flyttar man växelspaken och lägger i den växel man vill ha. Till sist släpper man upp pedalen lugnt, samtidigt som man ger lite gas.',
 'Ska man köra bakåt använder man backväxeln. Den ska man bara lägga i när bilen står helt stilla. Om man släpper upp kopplingen för snabbt och ger mycket gas, kan man rivstarta, så att hjulen slirar och låter. Det gör att både hjul och transmission blir slitna.',
 'I Sverige får den som har tagit körkort i en automatväxlad bil bara köra automatväxlade bilar. Den som vill köra bil med koppling måste alltså lära sig att växla själv.'],
 [ch('q1', 'detail', 'Vad kallas alla delar som för kraften från motorn till hjulen?', ['Transmissionen', 'Växelspaken', 'Tomgången', 'Friläget'],
     'Alla delar som för kraften vidare, till exempel kopplingen, växellådan och axlarna, kallas tillsammans transmissionen.', 'エンジンの{力|ちから}を{車輪|しゃりん}まで{伝|つた}える{部品|ぶひん}{全体|ぜんたい}を「transmission（{動力伝達装置|どうりょくでんたつそうち}）」と{言|い}います。'),
  tf('q2', 'detail', 'När motorn rusar i friläge kör bilen fortare.', False,
     'Om man trampar på gasen i friläge, rusar motorn: den låter högt och går fort, men bilen rör sig inte.', 'ニュートラルでアクセルを{踏|ふ}むとエンジンは{空吹|からぶ}かしするだけで、{車|くるま}は{動|うご}きません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Han gav så mycket gas att bilen ___ vid trafikljuset.”', ['rivstartade', 'stannade', 'backade', 'stod still'],
     'Om man släpper upp kopplingen för snabbt och ger mycket gas, kan man rivstarta, så att hjulen slirar och låter.', 'タイヤが{鳴|な}るほど{急|きゅう}に{発進|はっしん}することを「rivstarta」と{言|い}います。'),
  tf('q4', 'inference', 'Man ska inte lägga i backväxeln medan bilen rullar framåt.', True,
     'Den ska man bara lägga i när bilen står helt stilla.', 'バックギアは{車|くるま}が{完全|かんぜん}に{止|と}まっているときだけ{入|い}れます。'),
  ch('q5', 'detail', 'Vad gör man först när man byter växel i en bil med manuell växellåda?', ['Trampar ner kopplingspedalen', 'Flyttar växelspaken', 'Ger mycket gas', 'Lägger i backväxeln'],
     'Först trampar man ner kopplingspedalen, som sitter längst till vänster.', 'まず、いちばん{左|ひだり}にあるクラッチペダルを{踏|ふ}み{込|こ}みます。')])
conv = ('Ni pratar om att köra bil och om körkort.',
 ['Har du körkort? Lärde du dig köra med koppling eller i en automatväxlad bil?', 'Vad är svårast när man lär sig köra bil, tycker du?',
  'Hur många hästkrafter behöver en bil, tycker du?', 'Är det vanligt med manuell växellåda i Japan?'])
fo(112, 'att-kora-bil-med-manuell-vaxellada', 'Att köra bil med manuell växellåda', 'マニュアル{車|しゃ}の{運転|うんてん}',
   'Lär dig förklara hur kraften går från motorn till hjulen och beskriva steg för steg hur man växlar och kör iväg med en manuell växellåda.',
   'エンジンの{力|ちから}が{車輪|しゃりん}にどう{伝|つた}わるかを{説明|せつめい}し、マニュアル{車|しゃ}でギアを{変|か}えて{発進|はっしん}する{手順|てじゅん}を{一|ひと}つずつ{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'fordon', 'körkort'],
   factSources=[('Den som tar körkort i en automatväxlad bil får bara köra automatväxlade bilar.', 'Transportstyrelsen (transportstyrelsen.se)', 'årligen')])
