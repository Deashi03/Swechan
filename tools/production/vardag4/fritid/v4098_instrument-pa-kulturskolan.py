import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Öppet hus på kulturskolan', [
 'Kulturskolan i Lund har öppet hus en lördag i maj. Yuki tar med sin son, som är åtta år. I det första rummet får barnen prova slagverk. Sonen spelar på en xylofon, och en flicka slår på en triangel.',
 'I nästa rum står ett piano och en cembalo. – Cembalon är äldre än pianot, berättar läraren Per. Strängarna slås inte, de knäpps. Sedan spelar två elever ett stycke fyrhändigt på pianot. En pianostämmare har stämt det samma morgon, så det låter fint.',
 'Ute på gården spelar stadens musikkår. Den har trumpeter, trummor och en stor tuba, och många i publiken går fram för att lyssna.',
 'I ett litet rum visar en kvinna gamla svenska instrument. Hon blåser i en näverlur, ett långt rör av trä med näver runt. – Förr använde man den för att kalla på korna i skogen, säger hon. Sedan spelar en ung man banjo, ett instrument från USA, och hon ackompanjerar honom på dragspel.',
 'På vägen hem säger sonen att han vill lära sig spela xylofon. – Eller kanske banjo, säger han och skrattar. Yuki lovar att de ska prata om saken i helgen.'],
 [ch('q1', 'detail', 'Vad spelar Yukis son på i det första rummet?', ['En xylofon', 'En triangel', 'En cembalo', 'Ett dragspel'],
     'Sonen spelar på en xylofon, och en flicka slår på en triangel.', '{息子|むすこ}はシロフォンを{演奏|えんそう}し、{女|おんな}の{子|こ}がトライアングルをたたきます。'),
  ch('q2', 'usage', 'Vad betyder det att två elever spelar fyrhändigt?', ['De spelar tillsammans på samma piano', 'De spelar på var sitt piano', 'De spelar med fyra fingrar', 'De spelar fyra stycken'],
     'Sedan spelar två elever ett stycke fyrhändigt på pianot.', '{二人|ふたり}の{生徒|せいと}が{一台|いちだい}のピアノで{一緒|いっしょ}に{弾|ひ}く、つまり{連弾|れんだん}するという{意味|いみ}です。'),
  tf('q3', 'inference', 'Pianot låter bra eftersom det har blivit stämt.', True,
     'En pianostämmare har stämt det samma morgon, så det låter fint.', 'その{朝|あさ}に{調律師|ちょうりつし}が{調律|ちょうりつ}したので、ピアノはきれいな{音|おと}がします。'),
  ch('q4', 'detail', 'Vad använde man näverluren till förr?', ['Att kalla på korna i skogen', 'Att spela i kyrkan', 'Att väcka barnen', 'Att spela i en musikkår'],
     '– Förr använde man den för att kalla på korna i skogen, säger hon.', '{昔|むかし}は{森|もり}にいる{牛|うし}を{呼|よ}ぶのに{使|つか}いました。'),
  tf('q5', 'detail', 'Kvinnan spelar banjo och mannen dragspel.', False,
     'Sedan spelar en ung man banjo, ett instrument från USA, och hon ackompanjerar honom på dragspel.', 'バンジョーを{弾|ひ}くのは{若|わか}い{男性|だんせい}で、{女性|じょせい}はアコーディオンで{伴奏|ばんそう}します。')])
conv = ('Ni pratar om instrument som ni har spelat eller vill lära er.',
 ['Har du spelat något instrument som barn?', 'Vilket instrument skulle du vilja lära dig nu?',
  'Finns det gamla instrument från ditt land som få människor spelar i dag?', 'Har du lyssnat på en musikkår eller en orkester utomhus?'])
v4(98, 'instrument-pa-kulturskolan', 'Instrument på kulturskolan', 'カルチャースクールの{楽器|がっき}',
   'Lär dig berätta om olika instrument, från piano och slagverk till gamla svenska instrument, och om hur man spelar tillsammans.',
   'ピアノや{打楽器|だがっき}から、スウェーデンの{古|ふる}い{楽器|がっき}まで、いろいろな{楽器|がっき}について、また{一緒|いっしょ}に{演奏|えんそう}することについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'instrument', 'kultur'],
   factSources=[('Cembalon är ett äldre klaverinstrument än pianot; strängarna knäpps.', 'Nationalencyklopedin, cembalo', 'aldrig'),
                ('Näverluren är ett blåsinstrument av trä lindat med näver, som förr användes av vallare för att kalla på boskap.', 'Nationalencyklopedin, näverlur', 'aldrig')])
