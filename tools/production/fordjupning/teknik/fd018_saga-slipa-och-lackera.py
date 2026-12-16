import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ojämn.1', examples=[{'sv': 'Golvet var ojämnt, så bordet stod inte stadigt.', 'ja': '{床|ゆか}がでこぼこだったので、テーブルが{安定|あんてい}しませんでした。'}])
fix('s.sandpapper.1', defSv='Papper med en grov yta av små hårda korn, som man slipar trä och andra material med.')
fix('s.vinkelslip.1', defSv='En elektrisk maskin med en skiva som snurrar snabbt och slipar eller kapar metall och sten.')
reading = ('Från sågat trä till blank yta', [
 'När man bygger något av trä börjar man ofta med att såga. En såg har ett tunt sågblad med vassa tänder. Tänderna tar bort små bitar av träet när man drar sågen fram och tillbaka. Ett sågblad för trä har större tänder än ett sågblad för metall, eftersom trä är mjukare.',
 'När man har sågat är kanten ofta ojämn. Den kan ha små gropar och vassa kanter som man kan skada händerna på. Därför slipar man den. Att slipa betyder att man tar bort ett tunt lager av ytan, så att den blir slät. På samma sätt kan man slipa bort en repa i ett gammalt bord.',
 'För hand slipar man med sandpapper. Det har små hårda korn på ena sidan och ett nummer som visar hur grovt det är: ju högre nummer, desto finare. Man börjar med grovt sandpapper och tar sedan finare och finare. Om man lindar papperet runt en slipkloss blir ytan jämnare än om man bara håller det i handen.',
 'Stora ytor, som ett golv eller en dörr, slipar man hellre med en slipmaskin. Den har sandpapper som rör sig mycket snabbt. För metall och sten använder man i stället en vinkelslip. Den har en rund skiva som snurrar snabbt och kan både slipa och kapa. Det sprutar gnistor, så man måste skydda ögonen.',
 'När ytan är slät kan man lackera den. Då får träet ett tunt och blankt lager som skyddar det mot vatten och smuts. Ofta lackerar man två gånger och slipar lätt mellan gångerna, eftersom det första lagret kan göra ytan lite ojämn igen.'],
 [ch('q1', 'detail', 'Varför har ett sågblad för trä större tänder än ett sågblad för metall?', ['Trä är mjukare', 'Trä är hårdare', 'Trä är billigare', 'Trä är blötare'],
     'Ett sågblad för trä har större tänder än ett sågblad för metall, eftersom trä är mjukare.', '{木|き}は{金属|きんぞく}より{柔|やわ}らかいので、{木|き}{用|よう}ののこぎりの{刃|は}は{歯|は}が{大|おお}きくなっています。'),
  tf('q2', 'detail', 'Ju högre nummer sandpappret har, desto grövre är det.', False,
     'Det har små hårda korn på ena sidan och ett nummer som visar hur grovt det är: ju högre nummer, desto finare.', '{紙|かみ}やすりは{番号|ばんごう}が{大|おお}きいほど{細|こま}かくなります。'),
  ch('q3', 'usage', 'Vilket verktyg passar? Han slipade bort rost från en bit metall med en …', ['vinkelslip', 'slipkloss', 'såg', 'hammare'],
     'För metall och sten använder man i stället en vinkelslip.', '{金属|きんぞく}や{石|いし}には、ディスクグラインダー（vinkelslip）を{使|つか}います。'),
  tf('q4', 'inference', 'Man slipar en kant som man har sågat bland annat för att inte skada händerna.', True,
     'Den kan ha små gropar och vassa kanter som man kan skada händerna på.', '{切|き}ったばかりの{端|はし}には{手|て}を{傷|きず}つける{鋭|するど}い{角|かど}があるので、{磨|みが}いて{平|たい}らにします。'),
  ch('q5', 'inference', 'Varför slipar man ofta lätt innan man lackerar en andra gång?', ['Det första lagret kan göra ytan lite ojämn igen', 'Det andra lagret torkar snabbare då', 'Annars blir ytan mörkare', 'Annars går sågbladet sönder'],
     'Ofta lackerar man två gånger och slipar lätt mellan gångerna, eftersom det första lagret kan göra ytan lite ojämn igen.', '{最初|さいしょ}のニスの{層|そう}で{表面|ひょうめん}が{少|すこ}しでこぼこになることがあるので、{二|に}{回目|かいめ}を{塗|ぬ}る{前|まえ}に{軽|かる}く{磨|みが}きます。')])
conv = ('Ni pratar om att bygga och laga saker av trä.',
 ['Har du byggt något av trä? Vad?', 'Vilka verktyg har du hemma?',
  'Skulle du hellre slipa för hand eller med en maskin? Varför?', 'Vad kan man göra för att skydda sig när man använder en vinkelslip?'])
fd(18, 'saga-slipa-och-lackera', 'Såga, slipa och lackera', 'のこぎりで{切|き}る・{磨|みが}く・ニスを{塗|ぬ}る',
   'Lär dig förklara hur man gör en sågad yta slät och blank, vilka verktyg man använder för trä och för metall och varför man slipar i flera steg.',
   'のこぎりで{切|き}った{面|めん}をなめらかでつやのある{表面|ひょうめん}にする{方法|ほうほう}、{木|き}と{金属|きんぞく}に{使|つか}う{道具|どうぐ}、そして{何段階|なんだんかい}かに{分|わ}けて{磨|みが}く{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['verktyg', 'trä'])
