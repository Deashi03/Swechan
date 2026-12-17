import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
# Ren tiomodul: lästexten från den gamla modulen behålls, frågorna citerar hela meningar.
reading = ('Plattor som rör sig', [
 'Jordskorpan är inte hel. Den är delad i stora och små bitar som kallas tektoniska plattor. Plattorna är egentligen litosfären: jordskorpan och den hårda, yttre delen av manteln. De ligger på den varma och trögflytande stenen längre ner.',
 'Plattorna rör sig hela tiden, men mycket långsamt. Hastigheten är bara 2–10 centimeter om året, ungefär lika fort som våra naglar växer. Konvektionsströmmarna i manteln är en av orsakerna till att plattorna rör sig. Förklaringen till allt detta kallas plattektonik.',
 'Vid en plattgräns kan tre olika saker hända. På vissa ställen finns det plattor som glider isär. Då kommer het sten upp ur sprickan och blir ny havsbotten. Så har den mittoceaniska ryggen i Atlanten blivit till. Den är en enorm rad av berg under havet, omkring 16 000 kilometer lång.',
 'På andra ställen kolliderar två plattor. Om en tung oceanisk platta kolliderar med en lättare platta, sjunker den tunga plattan ner i manteln. Det kallas subduktion. Där plattan sjunker ner finns en djuphavsgrav. Utanför Japan finns Japangraven, som är över 8 000 meter djup.',
 'På en tredje sorts plattgräns finns det plattor som glider förbi varandra. Vid alla tre sorters plattgränser kan marken skaka. Japan ligger där fyra plattor möts: Eurasiska plattan, Nordamerikanska plattan, Filippinska plattan och Stillahavsplattan. Därför skakar marken ofta i Japan.'],
 [ch('q1', 'detail', 'Hur fort rör sig plattorna?', ['2–10 centimeter om året', '2–10 meter om året', '2–10 kilometer om året', 'De rör sig inte alls'],
     'Hastigheten är bara 2–10 centimeter om året, ungefär lika fort som våra naglar växer.', 'プレートは1{年|ねん}に2〜10センチメートル{動|うご}きます。'),
  ch('q2', 'detail', 'Vad händer där två plattor glider isär?', ['Het sten kommer upp och blir ny havsbotten', 'En platta sjunker ner i manteln', 'Det blir en djuphavsgrav', 'Plattorna glider förbi varandra'],
     'Då kommer het sten upp ur sprickan och blir ny havsbotten.', '{熱|あつ}い{岩|いわ}が{上|あ}がってきて、{新|あたら}しい{海底|かいてい}になります。'),
  tf('q3', 'usage', 'Vid subduktion sjunker en platta ner i manteln.', True,
     'Om en tung oceanisk platta kolliderar med en lättare platta, sjunker den tunga plattan ner i manteln.', '{沈|しず}み{込|こ}みでは、{重|おも}いプレートがマントルの{中|なか}へ{沈|しず}みます。'),
  ch('q4', 'detail', 'Hur många plattor möts vid Japan?', ['Fyra', 'Två', 'Tre', 'Sju'],
     'Japan ligger där fyra plattor möts: Eurasiska plattan, Nordamerikanska plattan, Filippinska plattan och Stillahavsplattan.', '{日本|にほん}は{四|よっ}つのプレートが{出会|であ}う{場所|ばしょ}にあります。'),
  tf('q5', 'inference', 'Atlanten blir långsamt bredare.', True,
     'På vissa ställen finns det plattor som glider isär.', '{大西洋|たいせいよう}の{海嶺|かいれい}でプレートが{離|はな}れているので、{大西洋|たいせいよう}は{少|すこ}しずつ{広|ひろ}がっています。')])
conv = ('Ni pratar om tektoniska plattor och om hur de påverkar länderna där ni har bott.',
 ['Ligger ditt hemland nära en plattgräns? Hur märks det?', 'Vad tycker du om att marken under oss hela tiden rör sig?',
  'Varför tror du att det tog lång tid innan forskarna förstod plattektonik?', 'Vilken sorts plattgräns tycker du är mest intressant? Varför?'])
F = [('Litosfären omfattar jordskorpan och den översta, stela delen av manteln (i regel upp till cirka 100 km tjock) och är uppdelad i ett antal stora och många mindre plattor som rör sig ovanpå den mjukare astenosfären.', 'Encyclopaedia Britannica, ”plate tectonics”; USGS, ”This Dynamic Earth”', 'aldrig'),
     ('Plattornas hastighet är i regel 2–10 cm per år; naglar växer ungefär 3–4 cm per år. Konvektion i manteln är en av drivkrafterna bakom plattornas rörelser.', 'USGS, ”This Dynamic Earth”; Encyclopaedia Britannica, ”plate tectonics”', 'aldrig'),
     ('Mittatlantiska ryggen är cirka 16 000 km lång och är en divergent plattgräns där ny oceanisk jordskorpa bildas.', 'Encyclopaedia Britannica, ”Mid-Atlantic Ridge”', 'aldrig'),
     ('Vid subduktionszoner sjunker oceanisk litosfär ned i manteln och djuphavsgravar bildas; Japangraven är över 8 000 m djup och Marianergraven nästan 11 000 m.', 'Encyclopaedia Britannica, ”Japan Trench”, ”Mariana Trench”', 'aldrig'),
     ('Japan ligger där Eurasiska plattan, Nordamerikanska plattan (ibland räknas den norra delen som Ochotskplattan), Filippinska plattan och Stillahavsplattan möts.', 'Japan Meteorological Agency; USGS', 'aldrig')]
fd(423, 'tektoniska-plattor', 'Tektoniska plattor', 'プレート',
   'Lär dig förklara att jordskorpan är delad i plattor som rör sig, vad som händer vid olika sorters plattgränser och varför marken skakar så ofta i Japan.',
   '{地殻|ちかく}が{動|うご}くプレートに{分|わ}かれていること、いろいろなプレート{境界|きょうかい}で{何|なに}が{起|お}こるか、そしてなぜ{日本|にほん}ではよく{地面|じめん}が{揺|ゆ}れるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'geologi', 'jordens inre'], factSources=F)
