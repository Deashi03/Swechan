import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Nya skor på nätet', [
 'Yuki behöver nya vinterskor. Hon har inte tid att gå på stan, så en kväll sitter hon i soffan med datorn och letar i en nätbutik.',
 'Hon hittar ett par varma skor och lägger dem i varukorgen. Hon tar också ett par tjocka strumpor. Det står att det är fraktfritt om man handlar för en viss summa, och med strumporna kommer hon över den. Då slipper hon betala frakt.',
 'Hon klickar för att gå till kassan. Butiken vill att hon ska skapa ett konto, men hon tänker inte handla där igen. Hon väljer att handla som gäst och skriver bara in sin adress och sin mejl.',
 'Sedan kommer en ruta där man kan skriva in en rabattkod. Yuki har fått en kod från en vän och skriver in den. Totalsumman blir lite lägre.',
 'Till sist ska hon välja betalsätt. Hon väljer kort. Hon kryssar i rutan om att hon har läst villkoren och klickar på ”Köp”. Efter en minut får hon ett mejl om att skorna är på väg.',
 ], [
  ch('q1', 'detail', 'Varför handlar Yuki på nätet?', ['Hon har inte tid att gå på stan.', 'Skorna är billigare där.', 'Butiken i stan är stängd.', 'Hennes vän säger det.'],
     'Hon har inte tid att gå på stan, så en kväll sitter hon i soffan med datorn och letar i en nätbutik.', '{街|まち}に{行|い}く{時間|じかん}がないので、ネットで{買|か}います。'),
  ch('q2', 'inference', 'Varför köper hon också strumpor?', ['Då behöver hon inte betala frakt.', 'Hon har inga strumpor.', 'De är gratis.', 'Hennes vän vill ha dem.'],
     'Det står att det är fraktfritt om man handlar för en viss summa, och med strumporna kommer hon över den.', '{靴下|くつした}も{買|か}うと{一定|いってい}の{金額|きんがく}を{超|こ}えて、{送料|そうりょう}が{無料|むりょう}になるからです。'),
  tf('q3', 'detail', 'Yuki skapar ett konto i butiken.', False,
     'Hon väljer att handla som gäst och skriver bara in sin adress och sin mejl.', 'ユキはアカウントを{作|つく}らず、ゲストとして{購入|こうにゅう}します。'),
  tf('q4', 'detail', 'Totalsumman blir lägre med rabattkoden.', True,
     'Totalsumman blir lite lägre.', '{割引|わりびき}コードを{入力|にゅうりょく}すると、{合計|ごうけい}{金額|きんがく}が{少|すこ}し{安|やす}くなります。'),
  ch('q5', 'usage', 'Vad gör Yuki precis innan hon klickar på ”Köp”?', ['Hon kryssar i en ruta.', 'Hon skapar ett konto.', 'Hon skriver in en rabattkod.', 'Hon ringer butiken.'],
     'Hon kryssar i rutan om att hon har läst villkoren och klickar på ”Köp”.', '「{購入|こうにゅう}」をクリックする{前|まえ}に、{規約|きやく}を{読|よ}んだという{枠|わく}にチェックを{入|い}れます。'),
 ])
conv = ('Ni pratar om att handla på nätet.',
 ['Vad köper du oftast på nätet?', 'Skapar du ett konto, eller handlar du hellre som gäst? Varför?', 'Vilket betalsätt använder du helst?', 'Är det vanligt med fraktfri leverans i Japan?'])
v3(214, 'varukorg-och-kassa', 'Varukorg och kassa', 'カートと{会計|かいけい}',
   'Lär dig förstå de vanligaste stegen när du handlar i en svensk nätbutik, från varukorgen till betalningen.',
   'スウェーデンのネットショップで、カートから{支払|しはら}いまでのよくある{手順|てじゅん}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'nätet'])
