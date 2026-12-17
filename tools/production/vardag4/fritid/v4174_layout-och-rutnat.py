import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Bilder till broschyren', [
 'Yuki hjälper en liten konsthall i Lund med en broschyr till en ny utställning. Hon ska själv ta bilderna, och sedan ska broschyren bli en trycksak på åtta sidor.',
 'Först fotograferar hon konstnären, Karin, med mobilen i porträttläge. Karin blir skarp, och bakgrunden blir mjuk och suddig.',
 'Sedan fotograferar hon tavlorna med en riktig kamera. I salen är det ganska mörkt, så den första bilden blir underexponerad: man ser nästan ingenting. Yuki höjer ljuskänsligheten och väljer en längre slutartid. Hon exponerar nästa bild i en halv sekund, med kameran på ett stativ.',
 'Vid fönstret är det i stället för ljust. Där blir en bild överexponerad, och den vita tavlan ser helt tom ut. – Exponeringen är det svåraste, säger Yuki. Hon flyttar tavlan bort från fönstret och försöker igen.',
 'Till sist gör hon layouten. På det första uppslaget får en stor bild av Karin plats bredvid en kort text. Sidorna är luftiga, med mycket vitt runt bilderna. Johan, som leder konsthallen, tycker att broschyren har blivit fin.',
 ],
 [
  ch('q1', 'detail', 'Hur fotograferar Yuki konstnären?', ['Med mobilen i porträttläge', 'Med en kamera på ett stativ', 'Med en lång slutartid', 'Vid fönstret i salen'],
     'Först fotograferar hon konstnären, Karin, med mobilen i porträttläge.', 'スマートフォンのポートレートモードで{撮|と}ります。'),
  tf('q2', 'detail', 'Den första bilden i salen blir för mörk.', True,
     'I salen är det ganska mörkt, så den första bilden blir underexponerad: man ser nästan ingenting.', '{部屋|へや}が{暗|くら}いので、{最初|さいしょ}の{写真|しゃしん}は{露出|ろしゅつ}{不足|ぶそく}で、ほとんど{何|なに}も{見|み}えません。'),
  ch('q3', 'usage', 'Vad gör Yuki för att få in mer ljus i kameran?', ['Hon höjer ljuskänsligheten och väljer en längre slutartid', 'Hon tar bilden med mobilen', 'Hon väljer en kortare slutartid', 'Hon flyttar tavlan till fönstret'],
     'Yuki höjer ljuskänsligheten och väljer en längre slutartid.', '{感光度|かんこうど}を{上|あ}げて、シャッタースピードを{遅|おそ}くします。'),
  tf('q4', 'inference', 'Bilden vid fönstret fick för lite ljus.', False,
     'Där blir en bild överexponerad, och den vita tavlan ser helt tom ut.', '{窓|まど}のそばでは{光|ひかり}が{入|はい}りすぎて、{露出|ろしゅつ}オーバーになりました。'),
  ch('q5', 'detail', 'Hur ser sidorna i broschyren ut?', ['De har mycket vitt runt bilderna', 'De är fulla av små bilder', 'De är mörka och har mycket text', 'De har bara text'],
     'Sidorna är luftiga, med mycket vitt runt bilderna.', 'ページはゆったりしていて、{写真|しゃしん}のまわりに{白|しろ}い{部分|ぶぶん}がたくさんあります。'),
 ])
conv = ('Ni pratar om att fotografera och om bilder som blir för ljusa eller för mörka.',
 ['Tar du mest bilder med mobilen eller med en kamera?', 'Har du tagit en bild som blev för mörk eller för ljus? Vad hände?', 'Använder du porträttläge? När?', 'Vilka trycksaker får du hem i brevlådan?'])
v4(174, 'bilder-till-broschyren', 'Bilder till broschyren', 'パンフレットの{写真|しゃしん}',
   'Lär dig förklara varför ett foto blir för ljust eller för mörkt och vad man kan ändra på kameran, och prata om hur bilder och text får plats på en sida.',
   '{写真|しゃしん}が{明|あか}るすぎたり{暗|くら}すぎたりする{理由|りゆう}と、カメラで{何|なに}を{変|か}えればいいかを{説明|せつめい}し、{写真|しゃしん}と{文章|ぶんしょう}をページにどう{配置|はいち}するかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['foto', 'design', 'konst'])
