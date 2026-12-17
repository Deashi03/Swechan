import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.dekal.1', defSv='En tunn bild eller text som man sätter på en yta, till exempel märken och siffror på en modell eller en bil.')

reading = ('Leos första modell', [
 'Erik byggde modeller när han var barn. Nu har Leo fått sin första byggsats: ett modellflygplan av plast i skala 1:72. – Modellbygge kräver tålamod, säger Erik. Vi läser bruksanvisningen först.',
 'De lägger en skärmatta på köksbordet. Erik skär ut delarna med en hobbykniv, och Leo gör kanterna släta med sandpapper. De minsta delarna håller de med en pincett.',
 'Sedan limmar de ihop planet. Limmet torkar snabbt, så varje del måste hamna rätt direkt. När planet är klart målar de det först med grå grundfärg och låter det torka till nästa dag.',
 'På söndagen målar Leo planet grönt, mycket försiktigt. Till sist sätter de dit dekalerna: små siffror och märken som först ska ligga i vatten. Det är sådana detaljer som gör att modellen ser riktig ut.',
 'Leo ställer planet på hyllan i sitt rum. Hans farfar har en modelljärnväg i källaren, med ett helt diorama med berg, hus och små människor. Leo drömmer redan om nästa modell: en radiostyrd båt.',
 ], [
  ch('q1', 'detail', 'Vad gör Erik och Leo först?', ['De läser bruksanvisningen', 'De målar planet grönt', 'De sätter dit dekalerna', 'De limmar ihop delarna'],
     'Vi läser bruksanvisningen först.', 'まず{説明書|せつめいしょ}を{読|よ}みます。'),
  ch('q2', 'detail', 'Vad använder Leo sandpapperet till?', ['Att göra kanterna släta', 'Att skära ut delarna', 'Att hålla små delar', 'Att torka bort lim'],
     'Erik skär ut delarna med en hobbykniv, och Leo gör kanterna släta med sandpapper.', '{紙|かみ}やすりで{端|はし}をなめらかにします。'),
  ch('q3', 'inference', 'Varför måste varje del hamna rätt direkt?', ['Limmet torkar snabbt', 'Delarna är mycket dyra', 'Färgen är redan torr', 'Leo har bråttom till skolan'],
     'Limmet torkar snabbt, så varje del måste hamna rätt direkt.', '{接着剤|せっちゃくざい}がすぐに{乾|かわ}くからです。'),
  tf('q4', 'detail', 'De målar planet grönt innan de målar med grundfärg.', False,
     'När planet är klart målar de det först med grå grundfärg och låter det torka till nästa dag.', '{先|さき}に{灰色|はいいろ}の{下塗|したぬ}りをして、{緑|みどり}は{次|つぎ}の{日|ひ}に{塗|ぬ}ります。'),
  tf('q5', 'inference', 'Leo vill fortsätta med modellbygge.', True,
     'Leo drömmer redan om nästa modell: en radiostyrd båt.', 'レオはもう{次|つぎ}の{模型|もけい}のことを{考|かんが}えています。'),
 ])
conv = ('Ni pratar om att bygga modeller och andra hobbyer som kräver tålamod.',
 ['Byggde du modeller när du var barn? Vad byggde du?', 'Har du tålamod med små detaljer?', 'Vad skulle du helst bygga: ett flygplan, en båt eller en modelljärnväg?', 'Är plastmodeller en vanlig hobby i Japan? Berätta.'])
v3(65, 'modellbygge', 'Modellbygge', '{模型|もけい}{作|づく}り',
   'Lär dig beskriva hur man bygger en modell steg för steg, från byggsatsen i lådan till den färdiga modellen på hyllan, och att tala om verktygen och om vad som gör en modell lik verkligheten.',
   'キットの{箱|はこ}を{開|あ}けてから、{完成|かんせい}した{模型|もけい}を{棚|たな}に{飾|かざ}るまでの{手順|てじゅん}を{説明|せつめい}できるようになります。{使|つか}う{道具|どうぐ}や、{模型|もけい}を{本物|ほんもの}らしく{見|み}せるものについても{話|はな}せます。',
   'B1', reading, conv, tags=['hobby', 'hantverk', 'modeller'])
