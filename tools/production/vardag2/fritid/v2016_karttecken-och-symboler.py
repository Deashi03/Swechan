import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Vad betyder alla tecken?', [
 'Kenji och Sara ska vandra till en sjö norr om Umeå. Hemma på köksbordet har de en vägkarta och en terrängkarta. – Vägkartan visar bara vägar och städer, säger Sara. När vi vandrar behöver vi terrängkartan.',
 'Kenji tittar på terrängkartan. Den är full av färger, linjer och små bilder. – Jag förstår inte alla karttecken, säger han. Sara pekar på en ruta i hörnet. – Där finns teckenförklaringen. Den förklarar vad varje symbol betyder.',
 'De börjar med linjerna. En heldragen svart linje är en väg, och en streckad linje är en stig. En svart linje med många små streck är en järnväg. Blått är vatten: sjöar och floder. Blå streck betyder myr.',
 'På den här kartan är öppen mark gul. Där finns ingen skog. Små svarta rutor är hus. Nära sjön finns ett tecken för en utsiktsplats, och vid kusten finns en fyr.',
 'På väggen hänger en stor fysisk karta över världen, med bruna berg och blå hav. – Varför är Grönland så stort? frågar Kenji. – Det beror på kartprojektionen, säger Sara. Jorden är rund, och när man ritar den på platt papper blir länderna långt i norr för stora.',
 'Sara tar en penna och markerar vägen de ska gå. – Kartläsning är som ett nytt språk, säger Kenji. – Ja, svarar Sara. Men när man har lärt sig alla karttecken kan man läsa hela landskapet.',
 ], [
  ch('q1', 'detail', 'Varför behöver Kenji och Sara terrängkartan?', ['Vägkartan visar bara vägar och städer', 'Terrängkartan är billigare', 'Vägkartan är för gammal', 'De ska köra bil till sjön'],
     '– Vägkartan visar bara vägar och städer, säger Sara.', '{道路地図|どうろちず}には{道路|どうろ}と{町|まち}しか{載|の}っていないので、{山歩|やまある}きには{地形図|ちけいず}が{必要|ひつよう}です。'),
  ch('q2', 'detail', 'Var på kartan förklaras vad karttecknen betyder?', ['I teckenförklaringen i hörnet', 'På baksidan av vägkartan', 'I en bok om fjällen', 'På en skylt vid sjön'],
     'Sara pekar på en ruta i hörnet.', '{隅|すみ}の{枠|わく}にある{凡例|はんれい}に、それぞれの{記号|きごう}の{意味|いみ}が{書|か}いてあります。'),
  ch('q3', 'usage', 'Vad betyder en streckad linje på den här kartan?', ['En stig', 'En väg', 'En järnväg', 'En flod'],
     'En heldragen svart linje är en väg, och en streckad linje är en stig.', '{実線|じっせん}は{道路|どうろ}で、{破線|はせん}は{小道|こみち}です。'),
  tf('q4', 'detail', 'Det finns skog på den gula delen av kartan.', False,
     'På den här kartan är öppen mark gul.', '{黄色|きいろ}は{開|ひら}けた{土地|とち}で、そこには{森|もり}がありません。'),
  tf('q5', 'inference', 'Grönland är i verkligheten mindre än det ser ut på kartan på väggen.', True,
     'Jorden är rund, och när man ritar den på platt papper blir länderna långt i norr för stora.', '{図法|ずほう}のせいで、{北|きた}のほうの{国|くに}は{実際|じっさい}より{大|おお}きく{描|か}かれます。'),
 ])
conv = ('Ni pratar om kartor och om att hitta vägen.',
 ['Använder du papperskartor eller bara kartor i mobilen?', 'Vilka karttecken känner du igen från Japan?', 'Har du gått vilse någon gång? Vad hände?', 'Vilken karta skulle du ta med på en vandring i fjällen?'])
v2(16, 'karttecken-och-symboler', 'Karttecken och symboler', '{地図記号|ちずきごう}と{記号|きごう}',
   'Lär dig förstå vad linjer, färger och symboler betyder på olika kartor, och förklara varför en världskarta inte visar allt helt rätt.',
   '{色々|いろいろ}な{地図|ちず}で{線|せん}や{色|いろ}、{記号|きごう}が{何|なに}を{意味|いみ}するかを{理解|りかい}し、{世界地図|せかいちず}がすべてを{正確|せいかく}に{表|あらわ}せない{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fritid', 'kartor', 'friluftsliv'])
