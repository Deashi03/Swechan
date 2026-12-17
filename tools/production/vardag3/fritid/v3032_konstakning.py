import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.koreografi.1', explanation={'sv': 'Koreografi är planen för en dans: vilka steg som kommer, i vilken ordning och var dansarna står. Den som gör koreografin har tänkt ut varje rörelse.',
    'ja': '「koreografi」は{踊|おど}りの{設計図|せっけいず}で、どのステップがどの{順番|じゅんばん}で{来|く}るか、ダンサーがどこに{立|た}つかを{決|き}めたものです。{振付|ふりつけ}を{作|つく}る{人|ひと}は、{一|ひと}つ{一|ひと}つの{動|うご}きを{考|かんが}えています。'})
fix('s.dödsspiral.1', examples=[{'sv': 'Publiken var helt tyst under dödsspiralen.', 'ja': 'デススパイラルの{間|あいだ}、{観客|かんきゃく}はしんと{静|しず}まり{返|かえ}っていました。'},
    {'sv': 'Paret gjorde en vacker dödsspiral i friåkningen.', 'ja': 'そのペアはフリーで{美|うつく}しいデススパイラルを{見|み}せました。'}])

reading = ('Mia och konståkningen', [
 'Mia har börjat i en konståkningsklubb. Två gånger i veckan tränar hon i ishallen efter skolan. Hon har fått vita skridskor och lär sig att åka baklänges, att snurra på ett ben och att göra små hopp. Hennes lillebror Leo har valt boxning i stället. Han visar gärna sin snabbaste jabb för alla hemma.',
 'Aiko följer med och tittar. När hon var liten i Japan såg hela familjen konståkning på tv. – Alla i Japan känner till Yuzuru Hanyu, säger Aiko. Han vann guld i OS två gånger i rad, 2014 och 2018.',
 'En helg åker Mia och Aiko till en tävling i Stockholm. Först åker flickorna kortprogrammet. Där måste man visa vissa hopp och piruetter. En flicka faller när hon ska landa ett hopp, men hon reser sig och åker vidare. Publiken klappar händerna.',
 'Sedan kommer paråkning. Mannen gör ett lyft och håller kvinnan högt över huvudet, och sedan gör de en dödsspiral. Kvinnans huvud är bara några centimeter från isen. Mia håller handen för ögonen. I isdans finns det inga stora hopp, men paret dansar så nära varandra att de ser ut som en person.',
 'På söndagen kommer friåkningen. Domarna ger poäng både för tekniken och för hur väl åkarna följer musiken och koreografin. På vägen hem säger Mia: – Nästa år vill jag också vara med i en tävling.',
 ], [
  ch('q1', 'detail', 'Vad lär sig Mia på träningen?', ['Att åka baklänges och snurra på ett ben', 'Att spela ishockey', 'Att göra en dödsspiral', 'Att åka fristil'],
     'Hon … lär sig att åka baklänges, att snurra på ett ben och att göra små hopp. Hennes lillebror Leo har valt boxning i stället. Han visar gärna sin snabbaste jabb för alla hemma.', '{後|うし}ろ{向|む}きに{滑|すべ}ることと{片足|かたあし}で{回|まわ}ることを{習|なら}います。'),
  ch('q2', 'detail', 'När vann Yuzuru Hanyu guld i OS?', ['2014 och 2018', '1998 och 2002', '2018 och 2022', 'Bara 2014'],
     'Han vann guld i OS två gånger i rad, 2014 och 2018.', '2014{年|ねん}と2018{年|ねん}です。'),
  ch('q3', 'usage', 'Vad gör paret i paråkningen?', ['Mannen lyfter kvinnan och de gör en dödsspiral', 'De åker var för sig', 'De dansar utan att röra varandra', 'De gör bara hopp'],
     'Mannen gör ett lyft och håller kvinnan högt över huvudet, och sedan gör de en dödsspiral.', '{男性|だんせい}が{女性|じょせい}をリフトし、デススパイラルを{行|おこな}います。'),
  tf('q4', 'detail', 'I isdans gör paren stora hopp.', False,
     'I isdans finns det inga stora hopp …', 'アイスダンスには{大|おお}きなジャンプはありません。'),
  tf('q5', 'inference', 'Mia vill fortsätta med konståkning.', True,
     '– Nästa år vill jag också vara med i en tävling.', 'ミアは{来年|らいねん}{大会|たいかい}に{出|で}たいと{言|い}っています。'),
 ])
conv = ('Ni pratar om konståkning och om att titta på tävlingar.',
 ['Har du sett konståkning på tv? Vem tycker du är bäst?', 'Varför tror du att konståkning är så populärt i Japan?', 'Vad är svårast: paråkning, isdans eller att åka själv?', 'Tycker du att det är rättvist att domare ger poäng? Varför eller varför inte?'])
v3(32, 'konstakning', 'Konståkning', 'フィギュアスケート',
   'Lär dig tala om konståkning: vad åkarna gör på isen, skillnaden mellan att åka själv, paråkning och isdans, hur en tävling är uppdelad i kortprogram och friåkning och hur domarna ger poäng.',
   'フィギュアスケートについて{話|はな}せるようになります。{選手|せんしゅ}が{氷|こおり}の{上|うえ}で{何|なに}をするか、シングル、ペア、アイスダンスの{違|ちが}い、{大会|たいかい}がショートプログラムとフリーに{分|わ}かれていること、そして{審判|しんぱん}の{採点|さいてん}のしかたを{学|まな}びます。',
   'B1', reading, conv, tags=['sport', 'vintersport', 'fritid'],
   factSources=[{'text': 'Yuzuru Hanyu vann OS-guld i konståkning för herrar 2014 (Sotji) och 2018 (Pyeongchang).', 'source': 'Olympics.com, Yuzuru Hanyu (athlete profile)', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'En tävling i konståkning består av kortprogram och friåkning; kortprogrammet är 2 min 40 s och friåkningen omkring 4 min för seniorer.', 'source': 'ISU (Internationella skridskoförbundet), tävlingsprotokoll VM 2025; Encyclopædia Britannica, figure skating: programs and scoring', 'checked': '2026-11-27', 'recheck': 'årligen'}, {'text': 'I paråkning ska programmet innehålla en dödsspiral, och i isdans finns inga stora hopp.', 'source': 'ISU, Special Regulations & Technical Rules (par och isdans); Wikipedia, Pair skating', 'checked': '2026-11-27', 'recheck': 'årligen'}, {'text': 'Domarna ger poäng både för tekniska moment och för hur åkaren tolkar musiken och koreografin.', 'source': 'ISU, ISU Judging System (tekniska poäng och programkomponenter)', 'checked': '2026-11-27', 'recheck': 'årligen'}])
