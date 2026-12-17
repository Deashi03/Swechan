import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.rutat-papper.1', defSv='Papper med ett nät av tunna linjer som bildar små kvadrater, som man ritar och räknar på.',
    defJa='{細|ほそ}い{線|せん}で{小|ちい}さな{正方形|せいほうけい}のマス{目|め}が{印刷|いんさつ}されていて、{図|ず}をかいたり{計算|けいさん}したりする{紙|かみ}。')
# utan kartongen, maxmått, paket, frimärke
fix('s.omkrets.1', examples=[
    {'sv': 'Längd plus omkrets får vara högst 300 centimeter.', 'ja': '{長|なが}さと{周囲|しゅうい}の{合計|ごうけい}は300センチまでです。'},
    {'sv': 'Hon mäter omkretsen på lådan.', 'ja': '{彼女|かのじょ}は{箱|はこ}のまわりの{長|なが}さを{測|はか}ります。'}],
    explanation={'sv': 'Omkrets är hur långt det är runt något, om man mäter hela vägen runt. Posten använder omkrets för att bestämma hur stor en låda får vara, när man skickar den.',
                 'ja': '「omkrets」は、ぐるりと{一周|いっしゅう}{測|はか}ったときの{長|なが}さです。{郵便局|ゆうびんきょく}は、{送|おく}る{箱|はこ}がどのくらいの{大|おお}きさまでよいかを{決|き}めるのにこれを{使|つか}います。'},
    usageNote={'sv': 'Omkrets är ett mått på längd. Man anger den till exempel i centimeter eller meter.',
               'ja': 'omkretsは{長|なが}さの{一種|いっしゅ}です。たとえばセンチメートルやメートルで{表|あらわ}します。'})
fix('s.kvadratcentimeter.1', examples=[
    {'sv': 'Ett vanligt papper i storleken A4 är ungefär 620 kvadratcentimeter.', 'ja': 'A4サイズのふつうの{紙|かみ}は{約|やく}620{平方|へいほう}センチメートルです。'}],
    explanation={'sv': 'En kvadratcentimeter är en liten areaenhet. Det är ytan av en kvadrat där varje sida är en centimeter. Den passar för små ytor, till exempel en bild i en bok.',
                 'ja': '1{平方|へいほう}センチメートルは{小|ちい}さな{面積|めんせき}の{単位|たんい}です。{一辺|いっぺん}が1センチメートルの{正方形|せいほうけい}の{面積|めんせき}です。{本|ほん}の{中|なか}の{絵|え}のような、{小|ちい}さな{面|めん}に{向|む}いています。'})
reading = ('Runt och inuti en figur', [
 'Omkretsen är hur långt det är runt en figur. I en rektangel lägger man ihop alla fyra sidlängderna. En rektangel med sidorna 5 centimeter och 3 centimeter har omkretsen 5 + 3 + 5 + 3 = 16 centimeter. Omkrets mäter man i en längdenhet, till exempel centimeter eller meter.',
 'Omkretsen av en cirkel räknar man ut med talet pi, som är ungefär 3,14. Pi visar hur många gånger längre det är runt cirkeln än rakt igenom den. Om diametern är 10 centimeter, är omkretsen ungefär 3,14 · 10 = 31,4 centimeter.',
 'Arean visar hur stor ytan inuti en figur är. Den mäter man i en areaenhet. En kvadratcentimeter är ytan av en kvadrat med sidan 1 centimeter. Rektangeln med sidorna 5 och 3 centimeter har arean 5 · 3 = 15 kvadratcentimeter. Det ser man tydligt om man ritar den på rutat papper där varje liten kvadrat har sidan 1 centimeter: man kan räkna 15 kvadrater.',
 'En decimeter är 10 centimeter. En kvadratdecimeter är därför 10 · 10 = 100 kvadratcentimeter, och inte 10. För stora ytor av mark använder man hektar. En hektar är 10 000 kvadratmeter, till exempel en kvadrat med sidan 100 meter.'],
 [ch('q1', 'inference', 'En kvadrat har sidlängden 4 centimeter. Hur stor är omkretsen?', ['16 centimeter', '8 centimeter', '12 centimeter', '4 centimeter'],
     'I en rektangel lägger man ihop alla fyra sidlängderna.', '4つの{辺|へん}をたすので、4 + 4 + 4 + 4 = 16センチです。'),
  ch('q2', 'detail', 'Ungefär hur stort är talet pi?', ['3,14', '31,4', '10', '100'],
     'Omkretsen av en cirkel räknar man ut med talet pi, som är ungefär 3,14.', '{円周率|えんしゅうりつ}は{約|やく}3,14です。'),
  ch('q3', 'inference', 'Hur stor är arean av en rektangel med sidorna 6 och 2 centimeter?', ['12 kvadratcentimeter', '16 kvadratcentimeter', '8 kvadratcentimeter', '12 centimeter'],
     'Rektangeln med sidorna 5 och 3 centimeter har arean 5 · 3 = 15 kvadratcentimeter.', '{同|おな}じように、6 × 2 = 12{平方|へいほう}センチメートルです。{面積|めんせき}の{単位|たんい}を{使|つか}います。'),
  tf('q4', 'detail', 'En kvadratdecimeter är 10 kvadratcentimeter.', False,
     'En kvadratdecimeter är därför 10 · 10 = 100 kvadratcentimeter, och inte 10.', '1{平方|へいほう}デシメートルは10 × 10 = 100{平方|へいほう}センチメートルです。'),
  ch('q5', 'usage', 'Vilken enhet passar bäst när man anger hur stor en skog är?', ['Hektar', 'Kvadratcentimeter', 'Kvadratdecimeter', 'Centimeter'],
     'För stora ytor av mark använder man hektar.', '{広|ひろ}い{土地|とち}にはヘクタールを{使|つか}います。')])
conv = ('Ni pratar om hur man mäter längd och yta hemma och i naturen.',
 ['Hur stor är din bostad i kvadratmeter? Är det stort eller litet i Japan?', 'När behöver man veta omkretsen av något i vardagen?',
  'Använde ni decimeter i skolan i Japan? Vilka enheter använde ni?', 'Hur många hektar tror du att en stor park i din stad är?'])
gk(202, 'omkrets-och-area', 'Omkrets och area', '{周|まわ}りの{長|なが}さと{面積|めんせき}',
   'Lär dig räkna ut hur långt det är runt en figur och hur stor ytan inuti är, och välja rätt enhet för längd och yta.',
   '{図形|ずけい}のまわりの{長|なが}さと{中|なか}の{面|めん}の{広|ひろ}さを{計算|けいさん}し、{長|なが}さと{面積|めんせき}に{合|あ}った{単位|たんい}を{選|えら}べるようになります。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
