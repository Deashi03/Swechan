import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En stressig morgon', [
 'Jonas och Yuki ska åka till Göteborg med tåget klockan åtta. De går upp klockan sex, men morgonen blir ändå stressig.',
 'Yuki duschar först. Hon har bråttom och stänker vatten på hela golvet. Efter duschen är det så mycket imma på spegeln att hon inte ser sig själv. Dessutom rinner vattnet långsamt ut. – Vi måste göra rent i badrummet när vi kommer hem, ropar hon.',
 'Jonas vill in på toaletten, men den är upptagen. – Jag är snart klar! säger Yuki. Han går till köket och gör frukost i stället.',
 'Han skär bröd med brödkniven och steker korv. Han vänder korven med en tång, så att han inte bränner fingrarna. Sedan torkar han händerna på kökshandduken.',
 'Yuki packar sin toalettväska. Tandborste, hudkräm och nagelsax. – Behöver du något? frågar hon. – Bara min tandborste, svarar Jonas. Och kanske lite av din hudkräm. Mina händer är så torra.',
 'Klockan halv åtta springer de till stationen. De hinner precis. På tåget äter de resten av frukosten.',
 ], [
  ch('q1', 'detail', 'Varför ser Yuki inte sig själv i spegeln?', ['Det är imma på den.', 'Lampan är trasig.', 'Spegeln är smutsig.', 'Hon har inte glasögon.'],
     'Efter duschen är det så mycket imma på spegeln att hon inte ser sig själv.', 'シャワーのあと{鏡|かがみ}がとてもくもっていて、{自分|じぶん}が{見|み}えません。'),
  tf('q2', 'detail', 'Jonas kan gå in på toaletten direkt.', False,
     'Jonas vill in på toaletten, men den är upptagen.', 'トイレは{使用中|しようちゅう}なので、ヨナスはすぐには{入|はい}れません。'),
  ch('q3', 'usage', 'Varför använder Jonas en tång?', ['För att inte bränna fingrarna', 'För att skära bröd', 'För att torka händerna', 'För att öppna en burk'],
     'Han vänder korven med en tång, så att han inte bränner fingrarna.', '{指|ゆび}をやけどしないように、トングでソーセージを{裏返|うらがえ}します。'),
  ch('q4', 'detail', 'Vad vill Jonas låna av Yuki?', ['Lite hudkräm', 'Nagelsaxen', 'Hennes tandborste', 'Toalettväskan'],
     'Och kanske lite av din hudkräm.', 'ヨナスは{手|て}が{乾燥|かんそう}しているので、ユキの{保湿|ほしつ}クリームを{少|すこ}し{借|か}りたいです。'),
  tf('q5', 'inference', 'De kommer i tid till tåget.', True,
     'De hinner precis.', 'ぎりぎりで{電車|でんしゃ}に{間|ま}に{合|あ}いました。'),
 ])
conv = ('Ni pratar om morgnar hemma när ni har bråttom.',
 ['Vad gör du först på morgonen?', 'Vad har du i din toalettväska när du reser?', 'Vem i din familj är längst i badrummet?', 'Vad äter du till frukost när du har bråttom?'])
v2(201, 'hemma-i-kok-och-badrum', 'Hemma i kök och badrum', '{家|いえ}の{台所|だいどころ}と{浴室|よくしつ}で',
   'Lär dig berätta om en morgon hemma: vad som händer i badrummet, vad du använder i köket och vad du packar inför en resa.',
   '{家|いえ}での{朝|あさ}について{話|はな}せるようになります。{浴室|よくしつ}で{起|お}こること、{台所|だいどころ}で{使|つか}う{道具|どうぐ}、{旅行|りょこう}に{持|も}っていくものを{説明|せつめい}できます。',
   'B1', reading, conv, tags=['hem', 'badrum', 'kök', 'morgon'])
