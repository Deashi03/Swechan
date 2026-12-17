import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En lördag med kvitton', [
 'Yuki har just kommit tillbaka från Japan och har några yen kvar. På lördagen går hon till ett ställe i centrum där man kan växla pengar, och växlar in dem till kronor.',
 'Sedan går hon till torget, där det är marknad. Hon köper äpplen för fyrtiotvå kronor. – Det är bra om du har jämnt, säger mannen. Men Yuki har bara en hundralapp. – Kan du växla den? frågar hon. Han ger henne växel, och hon räknar pengarna.',
 'Efter torget går hon till en klädbutik. Förra veckan köpte hon en tröja där, men den var för liten. Hon har med sig originalkvittot. – Kan jag byta till en större storlek? frågar hon.',
 'Den större storleken finns inte kvar. – Vi har öppet köp i trettio dagar, så du kan få pengarna tillbaka, säger Ida i kassan. Det är bättre än bytesrätt, tänker Yuki, för då hade hon bara kunnat ta en annan vara.',
 'Ida tittar på kvittot. – Oj, vi slog fel förra veckan. Du har betalat för två tröjor. Hon gör en återbetalning för båda till Yukis kort. – Det kan ta några dagar innan pengarna syns, säger hon.',
 ], [
  ch('q1', 'detail', 'Vad gör Yuki med sina yen?', ['Hon växlar in dem till kronor.', 'Hon sparar dem.', 'Hon betalar äpplena med dem.', 'Hon ger bort dem.'],
     'På lördagen går hon till ett ställe i centrum där man kan växla pengar, och växlar in dem till kronor.', 'ユキは{両替|りょうがえ}できる{店|みせ}で{円|えん}をクローナに{換|か}えます。'),
  ch('q2', 'usage', 'Vad vill mannen när han säger att det är bra om Yuki har jämnt?', ['Att hon betalar precis så mycket som det kostar', 'Att hon betalar med kort', 'Att hon köper fler äpplen', 'Att hon visar kvittot'],
     '– Det är bra om du har jämnt, säger mannen.', '「ha jämnt」は、ちょうどの{金額|きんがく}を{持|も}っているという{意味|いみ}です。{男|おとこ}の{人|ひと}は、おつりのいらない{払|はら}い{方|かた}をしてほしいのです。'),
  tf('q3', 'detail', 'Yuki har inget kvitto med sig till klädbutiken.', False,
     'Hon har med sig originalkvittot.', 'ユキはレシートの{原本|げんぽん}を{持|も}ってきています。'),
  ch('q4', 'inference', 'Varför tycker Yuki att öppet köp är bättre än bytesrätt?', ['Hon får pengarna tillbaka.', 'Hon får en större tröja.', 'Det går snabbare.', 'Hon behöver inget kvitto.'],
     'Det är bättre än bytesrätt, tänker Yuki, för då hade hon bara kunnat ta en annan vara.', '{交換|こうかん}{保証|ほしょう}だと{別|べつ}の{商品|しょうひん}しかもらえませんが、{返品|へんぴん}{保証|ほしょう}ならお{金|かね}が{戻|もど}ってきます。'),
  tf('q5', 'detail', 'Yuki får tillbaka pengarna för två tröjor.', True,
     'Hon gör en återbetalning för båda till Yukis kort.', 'イーダは2{枚|まい}{分|ぶん}の{代金|だいきん}をユキのカードに{返金|へんきん}します。'),
 ])
conv = ('Ni pratar om att betala, byta och lämna tillbaka saker.',
 ['Betalar du oftast med kort eller kontanter?', 'Har du lämnat tillbaka något i en butik? Hur gick det?', 'Sparar du kvitton? Hur länge?', 'Hur fungerar det att lämna tillbaka varor i Japan?'])
v3(251, 'vaxel-och-aterbetalning', 'Växel och återbetalning', 'おつりと{返金|へんきん}',
   'Lär dig betala med kontanter, få växel och lämna tillbaka eller byta en vara i en svensk butik.',
   '{現金|げんきん}で{払|はら}っておつりをもらったり、スウェーデンの{店|みせ}で{商品|しょうひん}を{返品|へんぴん}・{交換|こうかん}したりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'pengar'])
