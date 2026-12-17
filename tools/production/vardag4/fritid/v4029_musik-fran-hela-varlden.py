import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En dag på musikfestivalen', [
 'En lördag i juni går Yuki och Jonas på en musikfestival i en park. Det finns fem små scener, och på varje scen spelas en annan sorts musik.',
 'På den första scenen spelar tre kvinnor svensk folkmusik. En av dem har en nyckelharpa. – Den finns nästan bara i Sverige, säger Jonas. Bredvid står en man med en svensk säckpipa. Han blåser luft i säcken, och ljudet hörs över hela parken.',
 'Vid nästa scen sitter en stråkkvartett: två fioler, en altfiol och en cello. Sedan kommer en grupp från Peru. En av dem spelar panflöjt, och Yuki tycker att det låter som vinden i bergen. På den sista scenen spelar ett jazzband, och en ung kvinna spelar saxofon.',
 'På eftermiddagen sätter de sig i gräset. Yuki har tagit med sin ukulele, och Jonas vill sjunga en visa. Hon slår an strängarna, men låten ligger för lågt för honom.',
 '– Kan du transponera den? frågar Jonas. – Det är svårt på ukulele, säger Yuki. På gitarr kan man sätta en kapodaster på halsen, så blir alla toner högre. Hon väljer andra grepp i stället, och den här gången passar låten hans röst.'],
 [ch('q1', 'detail', 'Vem har en nyckelharpa?', ['En av kvinnorna som spelar folkmusik', 'Jonas', 'Kvinnan i jazzbandet', 'En man från Peru'],
     'En av dem har en nyckelharpa.', 'スウェーデンの{民俗音楽|みんぞくおんがく}を{演奏|えんそう}する{女性|じょせい}の{一人|ひとり}がニッケルハルパを{持|も}っています。'),
  tf('q2', 'detail', 'I stråkkvartetten finns det fyra fioler.', False,
     'Vid nästa scen sitter en stråkkvartett: två fioler, en altfiol och en cello.', '{弦楽四重奏|げんがくしじゅうそう}はバイオリン2、ビオラ1、チェロ1です。'),
  ch('q3', 'usage', 'Vad gör Yuki när hon slår an strängarna?', ['Hon får strängarna att börja låta.', 'Hon byter strängar.', 'Hon stämmer ukulelen.', 'Hon slår sönder strängarna.'],
     'Hon slår an strängarna, men låten ligger för lågt för honom.', '「slå an」は{弦|げん}を{鳴|な}らして{音|おと}を{出|だ}すことです。'),
  ch('q4', 'inference', 'Varför vill Jonas att Yuki ska transponera låten?', ['Den passar inte hans röst.', 'Den är för lång.', 'Han kan inte texten.', 'Ukulelen låter fel.'],
     'Hon slår an strängarna, men låten ligger för lågt för honom.', '{曲|きょく}がヨナスの{声|こえ}には{低|ひく}すぎるので、{別|べつ}の{調|ちょう}にしてほしいのです。'),
  tf('q5', 'inference', 'Yuki har ingen kapodaster på ukulelen.', True,
     'Hon väljer andra grepp i stället, och den här gången passar låten hans röst.', 'カポは{使|つか}わず、{別|べつ}のコードで{弾|ひ}いて{曲|きょく}を{高|たか}くしています。')])
conv = ('Ni pratar om musik och instrument från olika länder.',
 ['Vilket instrument skulle du vilja lära dig spela?', 'Har du hört svensk folkmusik? Vad tyckte du?',
  'Vilka instrument är typiska för japansk musik?', 'Går du på musikfestivaler? Vilken musik lyssnar du helst på?'])
v4(29, 'musik-fran-hela-varlden', 'Musik från hela världen', '{世界|せかい}の{音楽|おんがく}',
   'Lär dig prata om olika instrument från Sverige och andra länder och om hur man gör en låt högre eller lägre så att den passar rösten.',
   'スウェーデンやほかの{国|くに}のいろいろな{楽器|がっき}について{話|はな}し、{声|こえ}に{合|あ}うように{曲|きょく}を{高|たか}くしたり{低|ひく}くしたりすることについても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'musik'])
