import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ett mejl till hotellet', [
 'Hej! Jag heter Hiroshi och har bokat ett dubbelrum hos er i Malmö. Min ankomstdag är den 12 maj och min avresedag är den 14 maj. Jag har några frågor innan jag kommer.',
 'Vårt tåg kommer fram redan klockan tio på förmiddagen. Går det att få tidig incheckning? Vi har barn med oss och vill gärna lämna väskorna och vila en stund.',
 'Jag undrar också om frukosten. På er sida står det vad rummet kostar per natt. Ingår frukostbuffén i priset, eller ska vi betala för den på plats?',
 'Svar från hotellet: Hej Hiroshi! Tack för ditt mejl. Frukosten ingår i priset för alla hotellgäster, och buffén är öppen från sju till tio. Vi kan inte lova tidig incheckning, men ni kan alltid lämna väskorna i receptionen.',
 'Utcheckningen är klockan elva. Om ni vill checka ut senare kan ni boka sen utcheckning till klockan två. Det kostar lite extra. Välkomna till oss! Hälsningar Maria, receptionen.'],
 [ch('q1', 'detail', 'När ska Hiroshi åka från hotellet?', ['Den 14 maj', 'Den 12 maj', 'Den 13 maj', 'Den 15 maj'],
     'Min ankomstdag är den 12 maj och min avresedag är den 14 maj.', '{出発日|しゅっぱつび}は5{月|がつ}14{日|か}です。'),
  ch('q2', 'inference', 'Varför vill Hiroshi ha tidig incheckning?', ['Tåget kommer tidigt och barnen vill vila.', 'Han vill äta frukost på hotellet.', 'Han ska resa vidare samma dag.', 'Rummet är billigare på förmiddagen.'],
     'Vi har barn med oss och vill gärna lämna väskorna och vila en stund.', '{電車|でんしゃ}が{早|はや}く{着|つ}き、{子|こ}どもと{休|やす}みたいからです。'),
  tf('q3', 'usage', 'Hotellgästerna behöver inte betala extra för frukosten.', True,
     'Frukosten ingår i priset för alla hotellgäster, och buffén är öppen från sju till tio.', '「ingår i priset」は{料金|りょうきん}に{含|ふく}まれているという{意味|いみ}なので、{追加|ついか}で{払|はら}う{必要|ひつよう}はありません。'),
  tf('q4', 'detail', 'Hotellet lovar att Hiroshi får checka in klockan tio.', False,
     'Vi kan inte lova tidig incheckning, men ni kan alltid lämna väskorna i receptionen.', 'アーリーチェックインは{約束|やくそく}できませんが、{荷物|にもつ}を{預|あず}けることはできます。'),
  ch('q5', 'usage', 'Vad är sen utcheckning?', ['Att man får lämna rummet senare än vanligt', 'Att man kommer sent till hotellet', 'Att man äter frukost sent', 'Att man betalar efter resan'],
     'Om ni vill checka ut senare kan ni boka sen utcheckning till klockan två.', '「sen utcheckning」は、いつもより{遅|おそ}くチェックアウトできることです。')])
conv = ('Ni pratar om att bo på hotell.',
 ['Vad är viktigt för dig när du väljer ett hotell?', 'Brukar frukosten ingå i priset när du bor på hotell?',
  'Har du någon gång bett om tidig incheckning eller sen utcheckning?', 'Hur skiljer sig hotell i Japan och i Sverige?'])
v4(44, 'in-och-utcheckning', 'In- och utcheckning', 'チェックインとチェックアウト',
   'Lär dig fråga ett hotell om tider, pris och frukost och förstå svaret.',
   'ホテルに{時間|じかん}や{料金|りょうきん}、{朝食|ちょうしょく}について{質問|しつもん}し、その{返事|へんじ}が{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'hotell'])
