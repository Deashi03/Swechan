import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.teater.3', defSv='Något som någon gör eller visar som inte är på riktigt, bara för att andra ska se det.',
    defJa='{本当|ほんとう}ではなく、{他|ほか}の{人|ひと}に{見|み}せるためだけにすること。')
reading = ('Bakom kulisserna', [
 'Yuki och Kenji går ofta på teater i Göteborg. En lördag går de på en guidad visning på stadsteatern. Guiden Lena börjar i salongen, där publiken sitter. – Teater är en av de äldsta formerna av scenkonst, säger hon.',
 'Framför scenen hänger en stor röd ridå. Lena tar med dem upp på scenen. Där står scenografin till en ny pjäs: ett gammalt hus, ett träd och en himmel med moln. På sidorna står kulisser av trä som är målade som skog. På ett bord ligger rekvisita: en lampa, ett par glasögon och en kniv av plast.',
 'Två scenarbetare i svarta kläder flyttar en stor vägg. Lena visar en strålkastare som hänger i taket. – Den följer skådespelarna när de rör sig, säger hon. Sedan trycker en tekniker på en knapp, och golvet börjar snurra. Det är en vridscen. Kenji berättar att teatern i Japan har haft vridscen i flera hundra år.',
 'Lena förklarar också fjärde väggen. – Skådespelarna låtsas att det finns en vägg mellan dem och publiken, en vägg som ingen kan se. Men ibland bryter de fjärde väggen och pratar direkt med publiken. Strax efter kommer en känd skådespelare förbi och vinkar. Hon har stått i rampljuset i fyrtio år.',
 'Efter visningen fikar de i parken. Där spelar en grupp dockteater för barn. – Till sommaren vill jag se teater utomhus, säger Yuki. Kenji håller med. Teater är roligt både inne och ute.'],
 [ch('q1', 'detail', 'Var börjar visningen?', ['I salongen', 'På scenen', 'I parken', 'Bakom kulisserna'],
     'Guiden Lena börjar i salongen, där publiken sitter.', 'ガイドのレーナは{客席|きゃくせき}から{案内|あんない}を{始|はじ}めます。'),
  ch('q2', 'detail', 'Hur är kulisserna målade?', ['Som skog', 'Som moln', 'Som ett gammalt hus', 'Som ett hav'],
     'På sidorna står kulisser av trä som är målade som skog.', '{書|か}き{割|わ}りは{森|もり}のように{描|か}かれています。'),
  ch('q3', 'usage', 'Vad händer när golvet börjar snurra?', ['Det är en vridscen som rör sig', 'Ridån går upp', 'Strålkastaren tänds', 'Scenarbetarna bär ut en vägg'],
     'Det är en vridscen.', '{床|ゆか}が{回|まわ}るのは{回|まわ}り{舞台|ぶたい}です。'),
  tf('q4', 'detail', 'Kniven på bordet är en riktig och farlig kniv.', False,
     'På ett bord ligger rekvisita: en lampa, ett par glasögon och en kniv av plast.', 'ナイフはプラスチックの{小道具|こどうぐ}です。'),
  tf('q5', 'inference', 'Den kända skådespelaren har fått mycket uppmärksamhet under lång tid.', True,
     'Hon har stått i rampljuset i fyrtio år.', '40{年間|ねんかん}{脚光|きゃっこう}を{浴|あ}びてきたので、{長|なが}い{間|あいだ}{注目|ちゅうもく}されてきた{人|ひと}です。')])
conv = ('Ni pratar om teater och om vad man ser på en scen.',
 ['Går du ofta på teater? Vad såg du senast?', 'Vilken scenografi minns du bäst?',
  'Har du sett kabuki eller nō? Hur skiljer de sig från svensk teater?', 'Vill du hellre se teater utomhus eller inomhus?'])
v3(243, 'scen-och-scenografi', 'Scen och scenografi', '{舞台|ぶたい}と{舞台美術|ぶたいびじゅつ}',
   'Lär dig berätta vad du ser när du är på teater, både i salongen och bakom scenen, och förklara hur en scen byggs om under en föreställning.',
   '{劇場|げきじょう}で、{客席|きゃくせき}や{舞台|ぶたい}の{裏|うら}で{見|み}えるものについて{話|はな}し、{公演|こうえん}の{途中|とちゅう}で{舞台|ぶたい}がどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teater', 'kultur', 'fritid'])
