import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En ny mataffär', [
 'Hiroshi har flyttat till en ny stad. På lördagen går han till den stora mataffären nära hans lägenhet för första gången. Han har en lång lista i mobilen.',
 'Ingången ligger vid parkeringen. Precis innanför dörrarna kommer man till frukt och grönt. Hiroshi tar tomater, lök och några äpplen.',
 'Sedan letar han efter skinka. En kvinna som jobbar där visar honom vägen. – Charken ligger till höger, efter brödet, säger hon.',
 'Mjölk och yoghurt finns i kyldisken längst in i butiken. – Så att man går förbi alla andra varor först, tänker Hiroshi. Det är likadant i Japan.',
 'I frysdisken hittar han glass. På skylten står det två priser. Det lägre är ett medlemspris för dem som är med i butikens klubb. Hiroshi bestämmer sig för att bli medlem direkt i appen.',
 'Han betalar i kassan och går mot utgången. Nästa vecka vet han var alla avdelningar ligger, och då går det snabbare.',
 ], [
  ch('q1', 'detail', 'Vad kommer man till först i affären?', ['Frukt och grönt', 'Charken', 'Kyldisken', 'Frysdisken'],
     'Precis innanför dörrarna kommer man till frukt och grönt.', '{入|い}り{口|ぐち}を{入|はい}ってすぐのところに{青果|せいか}{売|う}り{場|ば}があります。'),
  ch('q2', 'detail', 'Var ligger charken?', ['Till höger, efter brödet', 'Längst in', 'Vid ingången', 'Bredvid frysdisken'],
     'Charken ligger till höger, efter brödet, säger hon.', 'ハム・ソーセージ{売|う}り{場|ば}は、パンのあと{右|みぎ}にあります。'),
  ch('q3', 'inference', 'Varför står mjölken längst in i butiken, tror Hiroshi?', ['Så att kunderna går förbi andra varor', 'För att det är kallt där', 'För att den är dyr', 'För att den är populär'],
     'Så att man går förbi alla andra varor först, tänker Hiroshi.', '{客|きゃく}がまずほかの{商品|しょうひん}の{前|まえ}を{通|とお}るように、{牛乳|ぎゅうにゅう}を{奥|おく}に{置|お}いているとヒロシは{思|おも}います。'),
  tf('q4', 'usage', 'Alla kunder kan få medlemspriset.', False,
     'Det lägre är ett medlemspris för dem som är med i butikens klubb.', '{会員|かいいん}{価格|かかく}は、{店|みせ}のクラブの{会員|かいいん}だけのものです。'),
  tf('q5', 'detail', 'Hiroshi blir medlem i butikens klubb.', True,
     'Hiroshi bestämmer sig för att bli medlem direkt i appen.', 'ヒロシはすぐにアプリで{会員|かいいん}になることにします。'),
 ])
conv = ('Du handlar i en mataffär som du inte känner.',
 ['Hur hittar du det du ska köpa i en ny affär?', 'Vad köper du oftast på frukt och grönt?', 'Är du medlem i någon butiks klubb?', 'Hur ser en mataffär ut i Japan?'])
v2(190, 'hitta-ratt-i-mataffaren', 'Hitta rätt i mataffären', 'スーパーで{売|う}り{場|ば}を{見|み}つける',
   'Lär dig fråga var varorna finns, förstå hur en svensk mataffär är ordnad och få ett lägre pris som medlem.',
   '{商品|しょうひん}がどこにあるかを{尋|たず}ね、スウェーデンのスーパーの{作|つく}りを{理解|りかい}し、{会員|かいいん}として{安|やす}く{買|か}えるようになります。',
   'A2', reading, conv, tags=['handla', 'mat', 'butik'])
