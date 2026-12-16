import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.led-kropp.2', defSv='En väg i naturen med märken som visar var den går, så att man kan vandra eller cykla där.',
    defJa='{歩|ある}いたり{自転車|じてんしゃ}に{乗|の}ったりできるように、どこを{通|とお}るかを{示|しめ}す{印|しるし}がついている、{自然|しぜん}の{中|なか}の{道|みち}。')
fix('s.röse.2', examples=[{'sv': 'Uppe på berget visar rösen var leden går.', 'ja': '{山|やま}の{上|うえ}では、ケルンがコースの{場所|ばしょ}を{示|しめ}しています。'},
    {'sv': 'De gick från röse till röse hela dagen.', 'ja': '{彼|かれ}らは{一日中|いちにちじゅう}、ケルンからケルンへと{歩|ある}きました。'}])
fix('s.kryssled.1', defSv='En led på fjället för vintern, med stolpar som har ett rött kryss i toppen.',
    defJa='{冬|ふゆ}の{山|やま}のコースで、{上|うえ}に{赤|あか}いバツ{印|じるし}がついた{柱|はしら}が{立|た}っている。')
fix('s.tillgänglighetsanpassad.1', explanation={'sv': 'En tillgänglighetsanpassad led är bred och jämn, utan trappor och stora stenar, ofta med hårt grus. Ordet är lite formellt och syns ofta på skyltar och i broschyrer. I vardagen kan man också säga att leden är tillgänglig för alla.',
    'ja': 'バリアフリーのコースは{幅|はば}が{広|ひろ}くて{平|たい}らで、{階段|かいだん}や{大|おお}きな{石|いし}がなく、よく{固|かた}い{砂利|じゃり}が{使|つか}われています。{少|すこ}しかたい{言葉|ことば}で、{看板|かんばん}やパンフレットでよく{見|み}かけます。ふだんは「leden är tillgänglig för alla（コースは{誰|だれ}でも{利用|りよう}できる）」とも{言|い}います。'})

reading = ('Längs leden', [
 'På lördag morgon står Kenji och Karin vid en informationstavla vid parkeringen. Där finns en karta över alla leder i området och hur svåra de är. Det finns också en kort tillgänglighetsanpassad led för den som sitter i rullstol eller har barnvagn. De väljer en led på fjorton kilometer runt en stor sjö.',
 'Leden har orange ringar på träden. – Följ ledmarkeringarna, säger Karin. Om du inte ser någon ledmarkering på länge, har vi kanske gått fel. Stigen går genom skogen och över en blöt myr.',
 'Där två stigar möts står en vägvisare. Den visar att det är fem kilometer kvar till sjön. Här ska de vika av från den breda stigen och följa en smalare stig mot vattnet.',
 'Vid lunch rastar de på en rastplats med bord och bänkar. Karin berättar om fjällen i norr. – Där visar rösen och orange färg på stenar var sommarlederna går. På vintern följer man kryssleder, som har stolpar med ett rött kryss i toppen.',
 'På eftermiddagen pratar de så mycket att de missar en ledmarkering. Efter en stund märker Kenji att stigen blir smalare och att det inte finns några orange ringar längre. De går tillbaka till den senaste ledmarkeringen och hittar rätt igen.',
 ], [
  ch('q1', 'detail', 'Var ser Kenji och Karin vilka leder som finns?', ['På en informationstavla vid parkeringen', 'I en app i mobilen', 'I en bok hemma', 'På en skylt vid sjön'],
     'På lördag morgon står Kenji och Karin vid en informationstavla vid parkeringen.', '{駐車場|ちゅうしゃじょう}のそばの{案内板|あんないばん}で{見|み}ます。'),
  ch('q2', 'detail', 'Hur ser man var leden runt sjön går?', ['På orange ringar på träden', 'På röda kryss på stolpar', 'På blå skyltar', 'Det går inte att se'],
     'Leden har orange ringar på träden.', '{木|き}にオレンジ{色|いろ}の{輪|わ}がついています。'),
  ch('q3', 'usage', 'Vad betyder det att de ska vika av från den breda stigen?', ['De lämnar den och tar en annan stig', 'De går tillbaka hem', 'De stannar och vilar', 'De går fortare'],
     'Här ska de vika av från den breda stigen och följa en smalare stig mot vattnet.', '{広|ひろ}い{道|みち}を{離|はな}れて、{別|べつ}の{道|みち}に{入|はい}るという{意味|いみ}です。'),
  tf('q4', 'detail', 'På vintern har lederna på fjället stolpar med röda kryss.', True,
     'På vintern följer man kryssleder, som har stolpar med ett rött kryss i toppen.', '{冬|ふゆ}は、{上|うえ}に{赤|あか}いバツ{印|じるし}がついた{柱|はしら}がコースを{示|しめ}します。'),
  tf('q5', 'inference', 'Kenji och Karin hittar inte tillbaka till leden.', False,
     'De går tillbaka till den senaste ledmarkeringen och hittar rätt igen.', '{最後|さいご}の{目印|めじるし}まで{戻|もど}って、{正|ただ}しい{道|みち}を{見|み}つけました。'),
 ])
conv = ('Ni pratar om att hitta rätt på en vandringsled.',
 ['Hur brukar man se var en led går där du bor?', 'Vad gör du om du inte ser någon ledmarkering på länge?', 'Vill du hellre gå en lätt eller en svår led?', 'Var tycker du att man ska rasta på en lång tur?'])
v2(249, 'leder-och-markeringar', 'Leder och markeringar', 'コースと{道|みち}しるべ',
   'Lär dig välja en led och hitta rätt längs den: hur man ser var leden går i skogen och på fjället, vad skyltar och tavlor berättar och vad man gör när man har gått fel. Du lär dig också att prata om pauser och platser att vila på.',
   'コースの{選|えら}び{方|かた}と、{道|みち}に{迷|まよ}わない{方法|ほうほう}を{学|まな}びます。{森|もり}や{山|やま}でコースがどこを{通|とお}るかの{見分|みわ}け{方|かた}、{標識|ひょうしき}や{案内板|あんないばん}が{伝|つた}えること、{道|みち}を{間違|まちが}えたときにどうするかを{話|はな}せるようになります。また、{途中|とちゅう}の{休憩|きゅうけい}や{休|やす}む{場所|ばしょ}についても{話|はな}せるようになります。',
   'B1', reading, conv, tags=['friluftsliv', 'natur', 'vandring'],
   factSources=[('Sommarleder i fjällen är markerade med orange-röd färg på stenar, stenrösen, träd eller stolpar. Vinterleder (kryssleder) är markerade med stolpar med ett rött kryss i toppen.', 'Naturvårdsverket: Leder i fjällen (naturvardsverket.se)', 'årligen')])
