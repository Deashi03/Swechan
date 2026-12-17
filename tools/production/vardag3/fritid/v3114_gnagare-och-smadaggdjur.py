import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.råtta.1', defSv='Ett djur som liknar en mus men är mycket större. Det har en lång svans utan hår.')
fix('s.näbbmus.1', defSv='Ett mycket litet djur som liknar en mus, men har en lång, smal nos. Det är ingen gnagare, utan det äter insekter.',
    defJa='ハツカネズミに{似|に}ているが、{鼻先|はなさき}が{細長|ほそなが}いとても{小|ちい}さな{動物|どうぶつ}。げっ{歯類|しるい}ではなく、{昆虫|こんちゅう}を{食|た}べる。')

reading = ('Små djur, stora tänder', [
 'När Olle och hans pappa öppnar sommarstugan i maj ser de små hål i en påse med ris. – Här har det varit möss, säger pappa. Möss och råttor är gnagare. Deras framtänder växer hela livet, och därför måste de gnaga hela tiden.',
 'Olle vill veta mer och läser om smådäggdjur. Ekorren och bävern är också gnagare, och i trädgården finns sorkar som gnager på rötter och blommor. Många vill inte ha möss, råttor och sorkar nära huset. Marsvinet är däremot en gnagare som många har som sällskapsdjur.',
 'Olle blir förvånad när han läser att kaninen och haren inte är gnagare. De hör till en annan grupp, även om de också har stora framtänder. Näbbmusen är inte heller en gnagare, fast den liknar en mus. Den äter insekter, precis som igelkotten.',
 'På kvällen flyger fladdermöss runt stugan. I Sverige finns ett tjugotal arter av fladdermöss, och alla är skyddade. De äter massor av insekter varje natt.',
 'Till sist frågar Olle om han får ha ett marsvin hemma i stan. – Kanske, säger pappa. Men marsvin vill inte vara ensamma. Då får vi köpa två.',
 ], [
 ch('q1', 'detail', 'Varför måste möss och råttor gnaga hela tiden?', ['Deras framtänder växer hela livet', 'De är alltid hungriga', 'De bygger bon av trä', 'De har inga tänder'],
    'Deras framtänder växer hela livet, och därför måste de gnaga hela tiden.', '{前歯|まえば}が{一生|いっしょう}のびつづけるからです。'),
 ch('q2', 'detail', 'Vilket djur är en gnagare?', ['Bävern', 'Kaninen', 'Näbbmusen', 'Igelkotten'],
    'Ekorren och bävern är också gnagare …', 'ビーバーはげっ{歯類|しるい}です。'),
 ch('q3', 'usage', 'Vad gör sorkarna när de gnager på rötter?', ['De biter många gånger på dem', 'De gräver ner dem', 'De bär bort dem', 'De vattnar dem'],
    'Ekorren och bävern är också gnagare, och i trädgården finns sorkar som gnager på rötter och blommor.', '「gnaga」は、{硬|かた}いものを{何度|なんど}もかじるという{意味|いみ}です。ハタネズミは{根|ね}や{花|はな}をかじります。'),
 tf('q4', 'detail', 'Näbbmusen är en gnagare eftersom den liknar en mus.', False,
    'Näbbmusen är inte heller en gnagare, fast den liknar en mus.', 'トガリネズミはネズミに{似|に}ていますが、げっ{歯類|しるい}ではありません。'),
 tf('q5', 'inference', 'Om Olle får marsvin blir det mer än ett.', True,
    'Men marsvin vill inte vara ensamma.', 'モルモットは{一匹|いっぴき}でいるのを{好|この}まないので、{父親|ちちおや}は{二匹|にひき}{買|か}うと{言|い}っています。'),
 ])
conv = ('Ni pratar om små däggdjur i naturen och som sällskapsdjur.',
 ['Har du eller har du haft en gnagare som sällskapsdjur?', 'Vad gör man om man har möss i huset?', 'Har du sett en fladdermus eller en igelkott?', 'Vilka smådäggdjur finns där du kommer ifrån?'])
v3(114, 'gnagare-och-smadaggdjur', 'Gnagare och smådäggdjur', 'げっ{歯類|しるい}と{小型哺乳類|こがたほにゅうるい}',
   'Lär dig vad som gör ett djur till en gnagare, vilka små däggdjur som inte är gnagare fast de liknar dem, och hur smådäggdjuren lever i naturen och nära människor.',
   'どんな{動物|どうぶつ}がげっ{歯類|しるい}なのか、{似|に}ていてもげっ{歯類|しるい}ではない{小|ちい}さな{哺乳類|ほにゅうるい}はどれか、そして{小型哺乳類|こがたほにゅうるい}が{自然|しぜん}の{中|なか}や{人|ひと}の{近|ちか}くでどう{暮|く}らしているかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'däggdjur'])
