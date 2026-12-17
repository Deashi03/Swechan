import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.grekisk-eld.1', explanation={'sv': 'Grekisk eld var ett hemligt vapen i Bysans från 600-talet. Man sprutade ut en brinnande vätska genom ett rör, och den fortsatte att brinna även på vattnet. Med grekisk eld försvarade man Konstantinopel mot arabiska skepp. Ingen vet i dag exakt hur den gjordes.',
  'ja': 'ギリシアの{火|ひ}は、7{世紀|せいき}からビザンツ{帝国|ていこく}で{使|つか}われた{秘密|ひみつ}の{兵器|へいき}です。{燃|も}える{液体|えきたい}を{管|くだ}から{噴|ふ}き{出|だ}し、それは{水|みず}の{上|うえ}でも{燃|も}え{続|つづ}けました。ビザンツ{帝国|ていこく}はこれでアラブの{船|ふね}からコンスタンティノープルを{守|まも}りました。どのようにつくられたのか、{今|いま}でも{正確|せいかく}にはわかっていません。'})
reading = ('Stora riken mellan öst och väst', [
 'Långt innan islam fanns var Persien ett av världens största riken. Det var delat i provinser, och i varje provins styrde en satrap åt storkonungen. Den viktigaste religionen var zoroastrismen. Enligt den pågår en kamp mellan gott och ont, och i templen brann en helig eld.',
 'Efter profeten Muhammeds död år 632 följde snabba erövringar. På drygt hundra år tog arabiska arméer Syrien, Egypten, Persien, Nordafrika och nästan hela Spanien. Denna expansion gjorde kalifatet till ett av de största riken som har funnits. Med tiden föll det ändå sönder. I olika delar av riket tog en emir eller en sultan makten, och år 1258 plundrade mongolerna Bagdad.',
 'I öster fortsatte det romerska riket att leva kvar som Bysans, med Konstantinopel som huvudstad. Staden försvarade sig mot arabiska skepp med grekisk eld, en brinnande vätska som inte gick att släcka med vatten. Inne i riket var man inte heller alltid överens. Under bildstriden på 700- och 800-talet förstörde soldater många bilder av Jesus och helgon, eftersom en del kejsare menade att det var fel att be inför dem.',
 'Från 1096 kom korsfarare från Europa. De ville ta Jerusalem från muslimska härskare, och år 1099 lyckades de. Men korstågen gjorde också Bysans svagare. År 1204 plundrade korsfarare själva Konstantinopel.',
 'År 1453 erövrades Konstantinopel av det osmanska riket, som blev ett av de starkaste i världen. Sultanen bestämde, men varje dag styrdes riket av storvesiren, som var sultanens närmaste man.',
 ], [
  ch('q1', 'usage', 'Vad gjorde en satrap?', ['Han styrde en provins åt storkonungen', 'Han tände den heliga elden', 'Han ledde en armé till Spanien', 'Han var sultanens närmaste man'],
     'Det var delat i provinser, och i varje provins styrde en satrap åt storkonungen.', 'ペルシアは{州|しゅう}に{分|わ}かれていて、それぞれの{州|しゅう}では{大王|だいおう}の{代|か}わりにサトラップが{治|おさ}めていました。'),
  tf('q2', 'detail', 'Kalifatets expansion tog flera tusen år.', False,
     'På drygt hundra år tog arabiska arméer Syrien, Egypten, Persien, Nordafrika och nästan hela Spanien.', 'わずか100{年|ねん}あまりで、アラブの{軍|ぐん}はシリア、エジプト、ペルシア、{北|きた}アフリカ、そしてスペインのほぼ{全体|ぜんたい}を{征服|せいふく}しました。'),
  ch('q3', 'detail', 'Vad var speciellt med grekisk eld?', ['Den gick inte att släcka med vatten', 'Den var gjord av sten', 'Den brann bara på land', 'Den användes av mongolerna'],
     'Staden försvarade sig mot arabiska skepp med grekisk eld, en brinnande vätska som inte gick att släcka med vatten.', 'コンスタンティノープルは、{水|みず}では{消|け}せない{燃|も}える{液体|えきたい}「ギリシアの{火|ひ}」でアラブの{船|ふね}から{身|み}を{守|まも}りました。'),
  ch('q4', 'inference', 'Vad handlade bildstriden om?', ['Om det var rätt att be inför bilder', 'Om vem som skulle bli kalif', 'Om var huvudstaden skulle ligga', 'Om hur man gjorde grekisk eld'],
     'Under bildstriden på 700- och 800-talet förstörde soldater många bilder av Jesus och helgon, eftersom en del kejsare menade att det var fel att be inför dem.', '{聖像破壊運動|せいぞうはかいうんどう}では、{像|ぞう}の{前|まえ}で{祈|いの}るのは{間違|まちが}いだと{考|かんが}えた{皇帝|こうてい}がいたため、{兵士|へいし}が{多|おお}くの{聖像|せいぞう}を{壊|こわ}しました。'),
  tf('q5', 'inference', 'Korsfararna hjälpte alltid Bysans.', False,
     'År 1204 plundrade korsfarare själva Konstantinopel.', '1204{年|ねん}には、{十字軍|じゅうじぐん}の{兵士|へいし}たち{自身|じしん}がコンスタンティノープルを{略奪|りゃくだつ}しました。'),
 ])
conv = ('Ni pratar om de stora rikena mellan Europa och Asien.',
 ['Vilket av rikena i texten skulle du helst vilja veta mer om? Varför?', 'Varför tror du att kalifatets expansion gick så snabbt?', 'Vad tycker du om att förstöra bilder av religiösa skäl?', 'Vilka stora riken har påverkat Japans historia?'])
fd(398, 'persien-bysans-och-kalifaten', 'Persien, Bysans och kalifaten', 'ペルシア、ビザンツ、カリフ{国|こく}',
   'Lär dig hur Persien, de arabiska kalifaten, Bysans och det osmanska riket styrdes och hur de påverkade varandra. Du kan också berätta om några av de stora konflikterna mellan dem.',
   'ペルシア、アラブのカリフ{国|こく}、ビザンツ{帝国|ていこく}、オスマン{帝国|ていこく}がどのように{治|おさ}められ、{互|たが}いにどう{影響|えいきょう}し{合|あ}ったかを{学|まな}びます。また、それらの{間|あいだ}の{大|おお}きな{争|あらそ}いのいくつかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'Mellanöstern'])
