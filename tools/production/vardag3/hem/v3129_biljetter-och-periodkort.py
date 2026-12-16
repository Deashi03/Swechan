import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Kenji och Gunnar åker till ön', [
 'Kenji bor och jobbar i stan och åker buss varje dag. Han har ett periodkort i reseappen som gäller i 30 dagar. Då kan han resa hur mycket han vill utan att tänka på biljetter.',
 'I helgen ska han åka med sin vän Annas morfar Gunnar till en ö i skärgården, där Gunnar har ett litet hus. Gunnar är pensionär och har inget periodkort. Han reser inte så ofta, så han har ett resekort med reskassa i stället.',
 '– Varje gång jag blippar kortet dras pengar för en enkelbiljett, förklarar Gunnar. Och eftersom jag är pensionär betalar jag reducerat pris.',
 'På lördagsmorgonen åker de buss till hamnen. Hamnen ligger utanför stan, i en annan zon, så Gunnars resa kostar lite mer. Kenji tittar i reseappen. – Mitt periodkort gäller inte där, säger han, och köper en enkelbiljett. – Titta på giltighetstiden, säger Gunnar. Du kan byta buss utan att betala igen.',
 'Sedan tar de färjan. Överfarten till ön tar en dryg timme. Det blåser lite, men Gunnar sover gott i stolen. Kenji sitter vid fönstret och tittar ut över havet.'],
 [ch('q1', 'detail', 'Vad för slags biljett har Kenji i reseappen?', ['Ett periodkort för 30 dagar', 'En enkelbiljett', 'Reskassa', 'En biljett till färjan'],
     'Han har ett periodkort i reseappen som gäller i 30 dagar.', 'ケンジはアプリに30{日間|にちかん}{有効|ゆうこう}の{定期券|ていきけん}を{持|も}っています。'),
  ch('q2', 'inference', 'Varför har Gunnar reskassa i stället för periodkort?', ['Han reser inte så ofta.', 'Han reser varje dag.', 'Han har ingen mobil.', 'Periodkort är för dyra för pensionärer.'],
     'Han reser inte så ofta, så han har ett resekort med reskassa i stället.', 'グンナルはあまり{乗|の}らないので、{定期券|ていきけん}ではなくチャージ{式|しき}のカードを{使|つか}っています。'),
  ch('q3', 'usage', 'Vad betyder ”reducerat pris” i texten?', ['Ett lägre pris för vissa grupper', 'Ett pris för en hel månad', 'Ett pris som bara gäller i en zon', 'Ett högre pris på helgen'],
     'Och eftersom jag är pensionär betalar jag reducerat pris.', '「reducerat pris」は、{年金生活者|ねんきんせいかつしゃ}などのための{安|やす}い{料金|りょうきん}です。'),
  tf('q4', 'detail', 'Kenjis periodkort gäller ända till hamnen.', False,
     '– Mitt periodkort gäller inte där, säger han, och köper en enkelbiljett.', 'ケンジの{定期券|ていきけん}は{港|みなと}のゾーンでは{使|つか}えません。'),
  tf('q5', 'inference', 'Gunnar tycker att överfarten är jobbig.', False,
     'Det blåser lite, men Gunnar sover gott i stolen.', '{少|すこ}し{風|かぜ}がありますが、グンナルはいすでぐっすり{眠|ねむ}っているので、つらくはありません。')])
conv = ('Ni pratar om biljetter och om att resa med buss, tåg och båt.',
 ['Hur betalar du för resor i din stad?', 'Lönar det sig för dig att ha periodkort? Varför?', 'Vilka grupper reser till reducerat pris i Japan?', 'Har du åkt färja någon gång? Hur var överfarten?'])
v3(129, 'biljetter-och-periodkort', 'Biljetter och periodkort', '{切符|きっぷ}と{定期券|ていきけん}',
   'Lär dig välja rätt biljett i kollektivtrafiken, förstå hur länge den gäller och vad den kostar, och berätta om en resa med buss och färja.',
   '{公共交通|こうきょうこうつう}で{合|あ}う{切符|きっぷ}を{選|えら}び、{有効期間|ゆうこうきかん}や{料金|りょうきん}を{理解|りかい}して、バスやフェリーでの{旅|たび}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'resor', 'kollektivtrafik'])
