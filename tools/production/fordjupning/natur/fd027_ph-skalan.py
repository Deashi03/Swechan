import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kaustiksoda.1', examples=[
 {'sv': 'Kaustiksoda kan skada huden, så använd handskar.', 'ja': '{苛性|かせい}ソーダは{皮膚|ひふ}を{傷|いた}めるので、{手袋|てぶくろ}をしてください。'},
 {'sv': 'Häll kaustiksodan i avloppet och häll sedan mycket vatten efter.', 'ja': '{苛性|かせい}ソーダを{排水口|はいすいこう}に{入|い}れてから、たくさんの{水|みず}を{流|なが}してください。'}],
 explanation={'sv': 'Kaustiksoda är en av de starkaste baserna man kan köpa i affären. Den löser upp fett och hår i avloppet, men den kan också skada hud och ögon svårt.',
  'ja': '{苛性|かせい}ソーダは、お{店|みせ}で{買|か}える{塩基|えんき}の{中|なか}でもっとも{強|つよ}いものの{一|ひと}つです。{排水管|はいすいかん}の{中|なか}の{脂|あぶら}や{髪|かみ}の{毛|け}を{溶|と}かしますが、{皮膚|ひふ}や{目|め}にひどいけがをさせることもあります。'})
reading = ('Från surt till basiskt', [
 'Hur surt eller basiskt något är kan man visa med ett tal, pH-värdet. Skalan går oftast från 0 till 14. En lösning med pH-värdet 7 är neutral, som rent vatten. Under 7 är lösningen sur, och över 7 är den basisk.',
 'Varje steg på skalan betyder att det finns tio gånger fler eller färre vätejoner. Citronsaft med pH-värdet 2 är alltså inte bara lite surare än kaffe med pH-värdet 5, utan tusen gånger surare.',
 'Man kan mäta pH-värdet med en indikator, ett ämne som byter färg efter hur sur lösningen är. En enkel indikator kan man göra själv av saft från rödkål. I en sur lösning blir saften röd eller rosa, och i en basisk lösning blir den blå eller grön.',
 'Många rengöringsmedel är basiska. Såpa har ett pH-värde på ungefär 10, och tvättsoda ännu lite högre. De löser upp fett och smuts bra. Kaustiksoda är mycket starkare och har ett pH-värde nära 14. Den används för att lösa upp stopp i avloppet.',
 'Både mycket sura och mycket basiska ämnen är frätande. De kan skada huden och ögonen. På förpackningen finns en bild som varnar, och man ska använda handskar och glasögon. Om man ändå får en frätskada, ska man skölja med mycket vatten länge, minst en kvart. Har det kommit något i ögonen ska man också ringa 112.'],
 [ch('q1', 'detail', 'Vilket pH-värde har en neutral lösning?', ['7', '0', '14', '2'],
     'En lösning med pH-värdet 7 är neutral, som rent vatten.', 'pH7の{溶液|ようえき}は、きれいな{水|みず}のように{中性|ちゅうせい}です。'),
  tf('q2', 'inference', 'Citronsaft är bara tio gånger surare än kaffe.', False,
     'Citronsaft med pH-värdet 2 är alltså inte bara lite surare än kaffe med pH-värdet 5, utan tusen gånger surare.', 'pHが3つ{違|ちが}うので、レモン{汁|じる}はコーヒーの{千倍|せんばい}{酸性|さんせい}が{強|つよ}いです。'),
  ch('q3', 'detail', 'Vilken färg får saft från rödkål i en basisk lösning?', ['Blå eller grön', 'Röd', 'Rosa', 'Vit'],
     'I en sur lösning blir saften röd eller rosa, och i en basisk lösning blir den blå eller grön.', '{赤|あか}キャベツの{汁|しる}は、{酸性|さんせい}では{赤|あか}かピンク、{塩基性|えんきせい}では{青|あお}か{緑|みどり}になります。'),
  ch('q4', 'usage', 'Vilket ord beskriver ett ämne som kan skada huden?', ['Frätande', 'Neutral', 'Ren', 'Sval'],
     'Både mycket sura och mycket basiska ämnen är frätande.', '{皮膚|ひふ}を{傷|いた}める{物質|ぶっしつ}は「frätande（{腐食性|ふしょくせい}の）」と{言|い}います。'),
  tf('q5', 'detail', 'Vid en frätskada ska man skölja med vatten i minst en kvart.', True,
     'Om man ändå får en frätskada, ska man skölja med mycket vatten länge, minst en kvart.', '{化学熱傷|かがくねっしょう}のときは、たくさんの{水|みず}で{少|すく}なくとも15{分|ふん}{洗|あら}い{流|なが}します。')])
conv = ('Ni pratar om sura och basiska saker hemma.',
 ['Vilka sura saker äter eller dricker du?', 'Vilka rengöringsmedel har du hemma, och vet du om de är sura eller basiska?',
  'Hur förvarar du frätande medel hemma?', 'Vad skulle du göra om någon fick ett starkt rengöringsmedel i ögonen?'])
fd(27, 'ph-skalan', 'pH-skalan', 'pHの{尺度|しゃくど}',
   'Lär dig läsa pH-skalan, förklara hur man mäter pH-värdet med en indikator och använda starka rengöringsmedel säkert.',
   'pHの{尺度|しゃくど}を{読|よ}み、{指示薬|しじやく}でpH{値|ち}を{測|はか}る{方法|ほうほう}を{説明|せつめい}し、{強|つよ}い{洗剤|せんざい}を{安全|あんぜん}に{使|つか}えるようになります。',
   'B2', reading, conv, tags=['kemi', 'syror och baser'])
