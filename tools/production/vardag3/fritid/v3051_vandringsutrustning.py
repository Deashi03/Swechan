import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.vandringsutrustning.1', defSv='De saker som man behöver när man vandrar, till exempel bra skor, ryggsäck och kläder för regn.',
    defJa='ハイキングに{必要|ひつよう}な{物|もの}。{丈夫|じょうぶ}な{靴|くつ}、リュックサック、{雨具|あまぐ}など。')
fix('s.kåsa.1', explanation={'sv': 'En kåsa är en liten kopp av trä, ofta av björk, som man hänger i bältet eller har i ryggsäcken. Den är vanlig på fjället och i skogen och har en lång tradition hos samerna. En vanlig kopp är oftast av porslin och används hemma; en kåsa tar man med ut.',
    'ja': '「kåsa」は{木|き}、たいていは{白樺|しらかば}でできた{小|ちい}さなカップで、ベルトにかけたりリュックに{入|い}れたりします。{山|やま}や{森|もり}でよく{使|つか}われ、サーミの{人々|ひとびと}の{長|なが}い{伝統|でんとう}があります。ふつうのカップはたいてい{磁器|じき}で{家|いえ}で{使|つか}いますが、「kåsa」は{外|そと}に{持|も}っていきます。'})
fix('s.färdplan.1', defSv='En plan som piloten lämnar in innan planet lyfter, med vägen som planet ska flyga, hur högt det ska flyga och tider.')

reading = ('Packa för en helg i skogen', [
 'Kenji har bott i Sverige i ett år. Hans kollega Karin älskar att vara ute i naturen, och hon har bjudit med honom på en vandring i två dagar. De ska sova i tält vid en sjö.',
 'Kenji har ingen vandringsutrustning, så Karin hjälper honom. – Det viktigaste är bra skor och en ryggsäck som sitter bra, säger hon. Hon lånar ut en sovsäck och ett liggunderlag till honom.',
 'Karin berättar att vädret kan ändras snabbt. – Klä dig lager på lager. Närmast kroppen har du ett underställ av ull, sedan en tröja och över den en vindjacka. Kläder för regn ska alltid med, och de måste vara vattentäta.',
 'Kvällen före packar Kenji ryggsäcken. Han lägger ner en pannlampa, en vattenflaska och myggmedel. Karin har gett honom en kåsa av trä, så att han kan dricka kaffe vid elden.',
 'När Kenji väger ryggsäcken väger den tolv kilo. – Det är lagom, säger Karin. Innan de går skriver hon en färdplan med vägen och tiden när de ska vara hemma, och ger den till sin bror. – Om vi går vilse vet han var man ska leta, säger hon. Men vi har karta och kompass, så det går nog bra.',
 ], [
  ch('q1', 'detail', 'Vad har Karin bjudit med Kenji på?', ['En vandring i två dagar', 'En kurs om naturen', 'En resa till Japan', 'En middag hemma hos henne'],
     'Hon har bjudit med honom på en vandring i två dagar.', '2{日間|ふつかかん}のハイキングに{誘|さそ}いました。'),
  ch('q2', 'detail', 'Vad är det viktigaste, enligt Karin?', ['Bra skor och en ryggsäck som sitter bra', 'En dyr pannlampa', 'Mycket mat', 'En ny vindjacka'],
     '– Det viktigaste är bra skor och en ryggsäck som sitter bra, säger hon.', 'いい{登山靴|とざんぐつ}と、{体|からだ}に{合|あ}うリュックサックです。'),
  ch('q3', 'usage', 'Vad betyder det att klä sig lager på lager?', ['Att ha flera tunna plagg ovanpå varandra', 'Att ha en enda tjock jacka', 'Att byta kläder varje dag', 'Att ha samma kläder som alla andra'],
     'Närmast kroppen har du ett underställ av ull, sedan en tröja och över den en vindjacka.', '{薄|うす}い{服|ふく}を{何枚|なんまい}も{重|かさ}ねて{着|き}ることです。'),
  ch('q4', 'inference', 'Varför ger Karin färdplanen till sin bror?', ['Så att han vet var man ska leta om de går vilse', 'Så att han kan följa med', 'Så att han kan köpa mat', 'Så att han kan låna tältet'],
     '– Om vi går vilse vet han var man ska leta, säger hon.', '{道|みち}に{迷|まよ}ったときに、どこを{探|さが}せばいいかを{兄弟|きょうだい}がわかるようにするためです。'),
  tf('q5', 'inference', 'Karin tycker att ryggsäcken är för tung.', False,
     '– Det är lagom, säger Karin.', 'カリンは「ちょうどいい」と{言|い}っています。'),
 ])
conv = ('Ni pratar om vad man behöver ta med på en vandring.',
 ['Vad skulle du packa för en vandring på två dagar?', 'Vilken utrustning är viktigast, tycker du?', 'Hur klär man sig när vädret ändras snabbt?', 'Brukar du berätta för någon vart du går när du ska ut i naturen?'])
v3(51, 'vandringsutrustning', 'Vandringsutrustning', 'ハイキングの{装備|そうび}',
   'Lär dig tala om vad man packar och har på sig inför en vandring, hur man klär sig efter vädret och vad man gör för att det ska gå säkert.',
   'ハイキングの{前|まえ}に{何|なに}を{荷物|にもつ}に{入|い}れ、{何|なに}を{着|き}るか、{天気|てんき}に{合|あ}わせた{服|ふく}の{着方|きかた}、{安全|あんぜん}に{歩|ある}くために{何|なに}をするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['friluftsliv', 'natur', 'utrustning'])
