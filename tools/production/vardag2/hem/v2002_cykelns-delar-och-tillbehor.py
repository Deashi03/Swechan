import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Yuki köper en gammal cykel', [
 'Yuki vill ha en cykel till jobbet. Hon hittar en gammal cykel på nätet och åker hem till säljaren för att titta på den.',
 'Cykeln har en röd ram och en stor cykelkorg framtill. Bakom sadeln finns en pakethållare, där hon kan sätta fast sin väska.',
 'Yuki tittar noga på framhjulet och bakhjulet. En eker är lite böjd. – Det kan man laga, säger säljaren.',
 '– Fungerar cykellampan? frågar Yuki. – Ja, den lyser vitt fram och rött bak, säger säljaren.',
 'Yuki sätter sig på sadeln och håller i styret. Hon cyklar en bit på gatan. Sadeln är lite för låg, men det går att ändra.',
 'Till sist ställer hon cykeln på cykelstödet. Ett cykellås ingår, och Yuki bestämmer sig för att köpa cykeln.',
 ], [
  ch('q1', 'detail', 'Vilken färg har ramen?', ['Röd', 'Blå', 'Svart', 'Vit'],
     'Cykeln har en röd ram och en stor cykelkorg framtill.', 'フレームは{赤|あか}です。'),
  ch('q2', 'usage', 'Vad kan Yuki göra med pakethållaren?', ['Sätta fast sin väska', 'Sitta på den', 'Låsa cykeln', 'Lysa när det är mörkt'],
     'Bakom sadeln finns en pakethållare, där hon kan sätta fast sin väska.', '{荷台|にだい}にはかばんを{取|と}りつけることができます。'),
  tf('q3', 'detail', 'Alla ekrar är raka.', False,
     'En eker är lite böjd.', 'スポークが{一本|いっぽん}、{少|すこ}し{曲|ま}がっています。'),
  ch('q4', 'usage', 'Vad håller Yuki i när hon cyklar?', ['Styret', 'Sadeln', 'Cykelstödet', 'Cykelkorgen'],
     'Yuki sätter sig på sadeln och håller i styret.', '{自転車|じてんしゃ}に{乗|の}るとき、{手|て}でハンドルを{握|にぎ}ります。'),
  tf('q5', 'inference', 'Yuki behöver inte köpa ett eget lås till cykeln.', True,
     'Ett cykellås ingår, och Yuki bestämmer sig för att köpa cykeln.', '{自転車|じてんしゃ}の{鍵|かぎ}が{付|つ}いてくるので、{自分|じぶん}で{買|か}う{必要|ひつよう}はありません。'),
 ])
conv = ('Ni pratar om cyklar: vilka delar de har och vad ni använder dem till.',
 ['Har du en cykel? Hur ser den ut?', 'Är cykelkorg vanligt i Japan? Och i Sverige?', 'Vad är viktigt när man köper en gammal cykel?', 'Hur låser du din cykel, och var ställer du den?'])
v2(2, 'cykelns-delar-och-tillbehor', 'Cykelns delar och tillbehör', '{自転車|じてんしゃ}の{部品|ぶひん}と{付属品|ふぞくひん}',
   'Lär dig säga vad delarna på en cykel heter och fråga om de fungerar när du köper en gammal cykel.',
   '{自転車|じてんしゃ}の{各部|かくぶ}の{名前|なまえ}を{言|い}い、{中古|ちゅうこ}の{自転車|じてんしゃ}を{買|か}うときに、ちゃんと{動|うご}くかどうかを{聞|き}けるようになります。',
   'A2', reading, conv, tags=['vardag', 'cykel'])
