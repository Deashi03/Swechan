import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.kryss.1', examples=[{'sv': 'Ett kryss över en bild betyder ”inte”.', 'ja': '{絵|え}の{上|うえ}のバツ{印|じるし}は「{不可|ふか}」という{意味|いみ}です。'}])
# s.graf.2 hör till en modul utanför Grundkursen men visas på ordkortet för s.graf.1.
fix('s.graf.2', examples=[{'sv': 'En karta över tunnelbanan kan ses som en graf.', 'ja': '{地下鉄|ちかてつ}の{路線図|ろせんず}はグラフと{見|み}ることができます。'}])
# utan återge; "ax" lästes som ett ord: skrivs a · x
fix('s.spegla.3', defSv='Visa hur något är, till exempel en känsla eller en tid.',
    defJa='{感情|かんじょう}や{時代|じだい}などが、どうであるかを{示|しめ}す。')
fix('s.räta-linjens-ekvation.1', explanation={
    'sv': 'Räta linjens ekvation är y = k · x + m. Med den kan man räkna ut y för varje x, och alla punkter som man får ligger på samma raka linje. Talet k visar hur mycket linjen lutar, och talet m visar var linjen går genom y-axeln. I Japan skriver man ofta samma sak som y = a · x + b.',
    'ja': '{直線|ちょくせん}の{式|しき}は y = k · x + m です。これを{使|つか}うと、どの x についても y を{計算|けいさん}でき、{得|え}られた{点|てん}はすべて{同|おな}じ{直線|ちょくせん}の{上|うえ}にあります。k は{直線|ちょくせん}の{傾|かたむ}きを、m は{直線|ちょくせん}が y{軸|じく}と{交|まじ}わる{位置|いち}を{表|あらわ}します。{日本|にほん}では{同|おな}じ{式|しき}を y = a · x + b（y = ax + b）と{書|か}くことが{多|おお}いです。'})
fix('s.k-värde.1', explanation={
    'sv': 'I räta linjens ekvation y = k · x + m kallas talet framför x för k-värdet. Om k-värdet är stort lutar linjen mycket. Om det är positivt går linjen uppåt åt höger, och om det är negativt går den nedåt. I Japan motsvarar det talet a i y = a · x + b.',
    'ja': '{直線|ちょくせん}の{式|しき} y = k · x + m で、x の{前|まえ}の{数|かず}を「k-värde」と{言|い}います。k が{大|おお}きいと{直線|ちょくせん}は{急|きゅう}に{傾|かたむ}きます。{正|せい}なら{右上|みぎあ}がり、{負|ふ}なら{右下|みぎさ}がりです。{日本|にほん}の y = a · x + b（y = ax + b）の a にあたります。'})
fix('s.m-värde.1', explanation={
    'sv': 'I räta linjens ekvation y = k · x + m är m-värdet det tal som står ensamt. Det visar var linjen går genom y-axeln, alltså vad y är när x är noll. Om m-värdet är noll går linjen genom origo. I Japan motsvarar det talet b i y = a · x + b.',
    'ja': '{直線|ちょくせん}の{式|しき} y = k · x + m で、{単独|たんどく}で{書|か}かれている{数|かず}が「m-värde」です。{直線|ちょくせん}が y{軸|じく}を{通|とお}る{位置|いち}、つまり x がゼロのときの y を{表|あらわ}します。m がゼロなら{直線|ちょくせん}は{原点|げんてん}を{通|とお}ります。{日本|にほん}の y = a · x + b（y = ax + b）の b にあたります。'})
reading = ('En linje för sparade pengar', [
 'Lena har sparat 200 kronor. Sedan sparar hon 50 kronor till varje vecka. Hon vill veta hur mycket hon har efter några veckor. Då kan hon göra en värdetabell. Där skriver hon antalet veckor som x och pengarna som y. Efter 0 veckor har hon 200 kronor, efter 1 vecka 250 kronor och efter 2 veckor 300 kronor.',
 'Varje talpar i tabellen kan hon pricka in i ett koordinatsystem. Hon markerar varje punkt med ett litet kryss. Punkterna ligger på en rak linje, så hon kan dra en linje genom dem. Linjen är en graf som visar hur pengarna ökar vecka för vecka.',
 'En rak linje kan man beskriva med räta linjens ekvation, y = k · x + m. Talet k kallas k-värdet. Det visar hur mycket y ändras när x ökar med 1. För Lena är k-värdet 50, eftersom hon sparar 50 kronor varje vecka. Talet m kallas m-värdet. Det visar var linjen går genom y-axeln, alltså vad y är när x är noll. För Lena är m-värdet 200. Hennes ekvation blir y = 50x + 200.',
 'Med ekvationen kan hon räkna ut hur mycket hon har efter 10 veckor: y = 50 · 10 + 200 = 700 kronor. Man kan också spegla en linje i y-axeln. Då byter x-koordinaten för varje punkt tecken. Linjen y = 50x + 200 blir då y = −50x + 200, som går nedåt åt höger.'],
 [ch('q1', 'detail', 'Hur mycket sparar Lena varje vecka?', ['50 kronor', '200 kronor', '250 kronor', '700 kronor'],
     'Sedan sparar hon 50 kronor till varje vecka.', '{毎週|まいしゅう}50クローナずつ{貯金|ちょきん}します。'),
  ch('q2', 'inference', 'Hur mycket har Lena efter 4 veckor?', ['400 kronor', '250 kronor', '200 kronor', '450 kronor'],
     'Hennes ekvation blir y = 50x + 200.', 'x = 4を{入|い}れると、50 × 4 + 200 = 400クローナです。'),
  tf('q3', 'detail', 'm-värdet visar var linjen går genom y-axeln.', True,
     'Det visar var linjen går genom y-axeln, alltså vad y är när x är noll.', 'mの{値|あたい}は、{直線|ちょくせん}がy{軸|じく}を{通|とお}る{位置|いち}を{示|しめ}します。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Innan du ritar grafen, kan du göra en … med några x och y.”', ['värdetabell', 'graf', 'kryss', 'k-värde'],
     'Då kan hon göra en värdetabell.', 'xとyの{対応|たいおう}を{書|か}いた{表|ひょう}は「värdetabell（{対応表|たいおうひょう}）」です。'),
  ch('q5', 'inference', 'Vilket k-värde har linjen y = 3x + 5?', ['3', '5', '8', '15'],
     'En rak linje kan man beskriva med räta linjens ekvation, y = k · x + m.', 'xの{前|まえ}の{数|かず}がkなので、kの{値|あたい}は3です。')])
conv = ('Ni pratar om att spara pengar och om hur man kan visa det med en graf.',
 ['Hur brukar du spara pengar? Sparar du lika mycket varje vecka eller månad?', 'Vad kan en graf visa som är svårt att se i en tabell?',
  'Lärde du dig räta linjens ekvation som y = ax + b i Japan? Vad är lättast att komma ihåg?', 'Vilka saker i vardagen ökar lika mycket varje dag eller vecka?'])
gk(227, 'rata-linjens-ekvation', 'Räta linjens ekvation', '{直線|ちょくせん}の{式|しき}',
   'Lär dig göra en värdetabell, rita grafen till en rak linje och beskriva linjen med räta linjens ekvation.',
   '{対応表|たいおうひょう}を{作|つく}り、{直線|ちょくせん}のグラフをかき、その{直線|ちょくせん}を{直線|ちょくせん}の{式|しき}で{表|あらわ}せるようになります。',
   'B2', reading, conv, tags=['matematik', 'funktioner'])
