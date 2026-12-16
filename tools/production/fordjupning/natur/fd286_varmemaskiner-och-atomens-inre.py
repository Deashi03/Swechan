import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från värme till atomens inre', [
 'En värmemaskin gör om värme till arbete. Ångmaskinen var en av de första, och en bilmotor är en annan. Alla värmemaskiner behöver något varmt och något kallt. Värmen går från den varma sidan till den kalla, och en del av den blir rörelse på vägen. Resten går ut som värme som inte går att använda.',
 'En värmepump gör tvärtom. Den använder el för att flytta värme från något kallt till något varmt, ungefär som ett kylskåp som går baklänges. Många svenska villor har bergvärme: man borrar ett djupt hål vid huset, och värmepumpen tar värme från berget. Även en vinterdag är det varmare där nere än i luften.',
 'Men vad är värme egentligen? Varför smälter en isbit i ett glas saft? Svaret är att värme är rörelse hos mycket små partiklar. När de snabba partiklarna i saften stöter mot isen, börjar partiklarna i isen också röra sig snabbare, och isen smälter.',
 'För att förstå partiklarna behöver man en atommodell, en bild av hur atomen är byggd. I mitten finns en kärna av protoner och neutroner, och runt den finns elektroner. Alla dessa delar är subatomära partiklar, alltså mindre än en atom. Protoner och neutroner är i sin tur byggda av ännu mindre partiklar, som kallas kvarkar. Varje proton består av tre kvarkar.',
 'Elektronerna kan inte vara var som helst. Ett kvanttal säger vilket skal en elektron är i, och energin kommer i bestämda steg. När alla elektroner har så lite energi som möjligt är atomen i grundtillståndet. Om atomen får energi kan en elektron göra ett kvantsprång uppåt. Snart faller den tillbaka och sänder då ut ljus. Det är därför ett norrsken lyser.'],
 [ch('q1', 'detail', 'Vad behöver alla värmemaskiner?', ['Något varmt och något kallt', 'En värmepump', 'Ett djupt hål i berget', 'En isbit'],
     'Alla värmemaskiner behöver något varmt och något kallt.', 'すべての{熱機関|ねつきかん}には、{温|あたた}かいものと{冷|つめ}たいものが{必要|ひつよう}です。'),
  tf('q2', 'detail', 'En värmepump använder el för att flytta värme.', True,
     'Den använder el för att flytta värme från något kallt till något varmt, ungefär som ett kylskåp som går baklänges.', 'ヒートポンプは{電気|でんき}を{使|つか}って、{冷|つめ}たいものから{温|あたた}かいものへ{熱|ねつ}を{運|はこ}びます。'),
  ch('q3', 'inference', 'Varför kan bergvärme värma ett hus även på vintern?', ['Det är varmare nere i berget än i luften', 'Berget gör el till huset', 'Isen i berget smälter', 'Värmepumpen behöver ingen el'],
     'Även en vinterdag är det varmare där nere än i luften.', '{冬|ふゆ}の{日|ひ}でも、{地下|ちか}{深|ふか}くは{空気|くうき}より{暖|あたた}かいからです。'),
  ch('q4', 'usage', 'Vilka partiklar är byggda av kvarkar?', ['Protoner och neutroner', 'Bara elektroner', 'Hela atomkärnor av is', 'Bara ljus'],
     'Protoner och neutroner är i sin tur byggda av ännu mindre partiklar, som kallas kvarkar.', '{陽子|ようし}と{中性子|ちゅうせいし}は、さらに{小|ちい}さなクォークという{粒子|りゅうし}でできています。'),
  tf('q5', 'inference', 'En elektron sänder ut ljus när den faller tillbaka efter ett kvantsprång.', True,
     'Snart faller den tillbaka och sänder då ut ljus.', '{電子|でんし}はすぐに{元|もと}の{準位|じゅんい}に{戻|もど}り、そのときに{光|ひかり}を{出|だ}します。')])
conv = ('Ni pratar om hur man värmer hus och om hur små saker i naturen kan vara.',
 ['Hur värms huset eller lägenheten där du bor?', 'Är värmepumpar vanliga i Japan? Hur används de där?',
  'Varför tror du att forskarna har ändrat atommodellen många gånger?', 'Har du sett norrsken? Vill du se det?'])
fd(286, 'varmemaskiner-och-atomens-inre', 'Värmemaskiner och atomens inre', '{熱機関|ねつきかん}と{原子|げんし}の{中|なか}',
   'Lär dig förklara hur värmemaskiner och värmepumpar använder värme, och hur atomen är byggd av ännu mindre partiklar med energi i bestämda steg.',
   '{熱機関|ねつきかん}やヒートポンプが{熱|ねつ}をどう{使|つか}うか、そして{原子|げんし}がさらに{小|ちい}さな{粒子|りゅうし}からどうできていて、エネルギーが{決|き}まった{段階|だんかい}になっていることを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'energi', 'atomer'])
