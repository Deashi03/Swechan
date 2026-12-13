import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Vi städar på lördag', [
 'Det är lördag morgon. Lägenheten är stökig, och Aiko och Erik bestämmer att de ska städa tillsammans. Mia och Leo får hjälpa till.',
 'Först går Aiko in i sovrummet. Där ligger kläder och böcker på golvet. Hon lägger böckerna på bordet och kläderna i garderoben. Sedan gör hon sängen.',
 'Erik är i köket. Där står många smutsiga tallrikar och glas från frukosten. Han tar hand om dem, och efter en stund är allt rent.',
 'Mia gör rent i badrummet, och Leo öppnar alla fönster. Ny, kall luft kommer in i rummen.',
 'På kvällen lagar de middag i det rena köket. – Nu är allt fint igen, säger Aiko glad. – Men hur länge? skrattar Erik.'],
 [ch('q1', 'detail', 'Vad ligger på golvet i sovrummet?', ['Kläder och böcker', 'Tallrikar och glas', 'Leksaker och skor', 'Mat och påsar'],
     'Där ligger kläder och böcker på golvet.', '{寝室|しんしつ}の{床|ゆか}には{服|ふく}と{本|ほん}が{落|お}ちています。'),
  tf('q2', 'detail', 'Erik städar i badrummet.', False,
     'Erik är i köket.', 'エリックは{台所|だいどころ}にいます。バスルームを{掃除|そうじ}するのはミアです。'),
  ch('q3', 'usage', 'Varför säger man att lägenheten är stökig?', ['Saker ligger inte på sin plats.', 'Den är mycket stor.', 'Den är ny och fin.', 'Det är kallt i den.'],
     'Där ligger kläder och böcker på golvet.', '{物|もの}が{決|き}まった{場所|ばしょ}になく、{床|ゆか}に{落|お}ちているので「stökig（{散|ち}らかった）」と{言|い}います。'),
  tf('q4', 'inference', 'Efter frukosten är köket smutsigt.', True,
     'Där står många smutsiga tallrikar och glas från frukosten.', '{朝|あさ}ごはんのあと、{台所|だいどころ}には{汚|よご}れたお{皿|さら}とグラスがたくさんあります。'),
  ch('q5', 'detail', 'Vad gör Leo?', ['Han öppnar alla fönster.', 'Han gör sängen.', 'Han lagar middag.', 'Han gör rent i badrummet.'],
     'Mia gör rent i badrummet, och Leo öppnar alla fönster.', 'レオは{窓|まど}を{全部|ぜんぶ}{開|あ}けます。')])
conv = ('Ni pratar om ert hem och om att städa.',
 ['Vilket rum hemma tycker du bäst om? Varför?', 'Hur ofta städar du? Vilken dag passar bäst?',
  'Vad gör du först när det är stökigt hemma?', 'Hur ser ett vanligt badrum ut i Japan och i Sverige?'])
vd(1, 'rummen-hemma-och-stadning', 'Rummen hemma och städning', '{家|いえ}の{部屋|へや}と{掃除|そうじ}',
   'Lär dig säga vad rummen hemma heter och berätta om ett rum är rent eller stökigt och vad man behöver göra där.',
   '{家|いえ}の{部屋|へや}の{名前|なまえ}を{言|い}い、{部屋|へや}がきれいか{散|ち}らかっているか、そこで{何|なに}をする{必要|ひつよう}があるかを{話|はな}せるようになります。',
   'A1', reading, conv, tags=['vardag', 'hemmet', 'städning'])
