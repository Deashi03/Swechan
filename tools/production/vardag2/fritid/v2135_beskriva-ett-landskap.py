import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.kuperad.1', defSv='Om mark eller en väg: med många kullar och backar, så att det går upp och ner hela tiden.',
    defJa='{土地|とち}や{道|みち}について：{丘|おか}や{坂|さか}が{多|おお}く、ずっと{上|のぼ}ったり{下|くだ}ったりする。',
    examples=[{'sv': 'Det är jobbigt att cykla där marken är kuperad.', 'ja': '{起伏|きふく}の{多|おお}い{土地|とち}を{自転車|じてんしゃ}で{走|はし}るのは{大変|たいへん}です。'},
              {'sv': 'Banan är kuperad, så loppet blir tungt.', 'ja': 'コースは{起伏|きふく}が{多|おお}いので、レースはきつくなります。'}],
    explanation={'sv': 'Kuperad används om mark och vägar som har många backar, kullar och höjder. Det är motsatsen till flack. En kuperad väg går upp och ner, och det kan vara jobbigt att gå eller cykla där. Ordet är lite formellt och används ofta i beskrivningar av landskap och i sport.',
                 'ja': '「kuperad」は、{坂|さか}や{丘|おか}、{高|たか}まりが{多|おお}い{土地|とち}や{道|みち}に{使|つか}います。「flack（{平|たい}らな）」の{反対|はんたい}です。「kuperad」な{道|みち}は{上|のぼ}ったり{下|くだ}ったりするので、{歩|ある}いたり{自転車|じてんしゃ}に{乗|の}ったりするのが{大変|たいへん}です。{少|すこ}しかたい{言葉|ことば}で、{風景|ふうけい}の{描写|びょうしゃ}やスポーツでよく{使|つか}われます。'})
fix('s.frodig.1', explanation={'sv': 'Frodig beskriver en plats där växterna är många, stora och friska, till exempel en frodig dal, en frodig trädgård eller frodig skog. Det är motsatsen till karg. Ordet är vanligare i texter än när man pratar.',
    'ja': '「frodig」は、{植物|しょくぶつ}が{多|おお}く、{大|おお}きく、{生|い}き{生|い}きと{育|そだ}っている{場所|ばしょ}を{表|あらわ}します。「en frodig dal（{緑|みどり}{豊|ゆた}かな{谷|たに}）」「en frodig trädgård（{草木|くさき}の{茂|しげ}った{庭|にわ}）」のように{使|つか}います。「karg（やせた）」の{反対|はんたい}で、{話|はな}し{言葉|ことば}より{文章|ぶんしょう}でよく{使|つか}われます。'})
fix('s.vildmark.1', examples=[{'sv': 'De gick i två veckor i vildmarken.', 'ja': '{彼|かれ}らは{原野|げんや}を{二週間|にしゅうかん}{歩|ある}きました。'}])

reading = ('Beskriv bilden!', [
 'Mei går i skolan i Sverige. Läraren har gett klassen en uppgift: Ta med ett foto och beskriv landskapet på bilden. Mei har valt ett foto från Sarek i Lappland, som hennes morbror tog när han var där i somras.',
 '– I förgrunden ser man en frodig dal med gröna växter och en liten å, börjar Mei. – Marken är kuperad, så stigen går upp och ner hela tiden. I bakgrunden höjer sig höga fjäll med snö på topparna.',
 '– Sarek är en vildmark, fortsätter hon. – Där finns inga vägar och nästan inga hus, så naturen ser ut som den alltid har gjort. Längst upp är fjällen kala och nästan tomma. Morbror sa att man kan gå i flera dagar utan att träffa en enda människa.',
 '– Det är en kontrast mellan den gröna dalen och de grå bergen. På avstånd ser man siluetten av en ren mot himlen. Utsikten är storslagen.',
 'Läraren frågar vad som präglar landskapet. – Fjällen och vattnet, svarar Mei. – Landskapet är omväxlande och naturskönt, men jag tror att det kan vara farligt att vandra där ensam.',
 ], [
  ch('q1', 'detail', 'Vad ser man i förgrunden på Meis foto?', ['En frodig dal med en liten å', 'Höga fjäll med snö', 'En ren mot himlen', 'En väg och några hus'],
     '– I förgrunden ser man en frodig dal med gröna växter och en liten å, börjar Mei.', '{手前|てまえ}には、{緑|みどり}の{植物|しょくぶつ}と{小|ちい}さな{川|かわ}のある{谷|たに}が{見|み}えます。'),
  ch('q2', 'inference', 'Varför kallar Mei Sarek för en vildmark?', ['Där finns inga vägar och nästan inga hus', 'Där regnar det aldrig', 'Där bor många människor', 'Där är marken flack'],
     '– Där finns inga vägar och nästan inga hus, så naturen ser ut som den alltid har gjort.', '{道|みち}も{家|いえ}もほとんどなく、{自然|しぜん}が{昔|むかし}のまま{残|のこ}っているからです。'),
  ch('q3', 'usage', 'Vad är en siluett?', ['En mörk form mot en ljus bakgrund', 'En stor och tom slätt', 'En liten å i en dal', 'En väg som går upp och ner'],
     'På avstånd ser man siluetten av en ren mot himlen.', '{明|あか}るい{背景|はいけい}に{浮|う}かぶ{暗|くら}い{形|かたち}です。'),
  tf('q4', 'detail', 'Marken på bilden är kuperad.', True,
     '– Marken är kuperad, så stigen går upp och ner hela tiden.', '{起伏|きふく}が{多|おお}く、{道|みち}は{上|のぼ}ったり{下|くだ}ったりしています。'),
  tf('q5', 'inference', 'Mei tycker att det är helt säkert att vandra ensam i Sarek.', False,
     '– Landskapet är omväxlande och naturskönt, men jag tror att det kan vara farligt att vandra där ensam.', '{一人|ひとり}で{歩|ある}くのは{危|あぶ}ないかもしれないと{思|おも}っています。'),
 ])
conv = ('Ni beskriver landskap för varandra, på foton eller från minnet.',
 ['Beskriv ett landskap som du tycker om. Vad ser man i förgrunden och i bakgrunden?', 'Vad präglar landskapet där du växte upp?', 'Tycker du mest om frodiga eller karga landskap?', 'Skulle du vilja vandra i en orörd vildmark?'])
v2(135, 'beskriva-ett-landskap', 'Beskriva ett landskap', '{風景|ふうけい}を{描写|びょうしゃ}する',
   'Lär dig beskriva ett landskap på ett foto: vad som finns i förgrunden och bakgrunden, hur marken ser ut och vad som gör platsen speciell.',
   '{写真|しゃしん}の{風景|ふうけい}を{描写|びょうしゃ}し、{手前|てまえ}と{奥|おく}に{何|なに}があるか、{土地|とち}がどうなっているか、その{場所|ばしょ}の{特別|とくべつ}なところは{何|なに}かを{言|い}えるようになります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'landskap'])
