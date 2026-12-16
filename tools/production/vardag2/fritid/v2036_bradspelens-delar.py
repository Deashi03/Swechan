import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.pjäs.2', usageNote={'sv': 'I spelet med svarta och vita rutor heter pjäserna kung, dam, torn, löpare, springare (häst) och bonde.',
    'ja': '{白|しろ}と{黒|くろ}のマスのゲーム（チェス）では、{駒|こま}はキング、クイーン、ルーク、ビショップ、ナイト（{馬|うま}）、ポーンと{呼|よ}ばれます。'})
fix('s.pjäs.3', examples=[{'sv': 'Den gamla koppen är den finaste pjäsen i samlingen.', 'ja': 'その{古|ふる}いカップは、コレクションの{中|なか}でいちばん{美|うつく}しい{品|しな}です。'}])
fix('s.bricka.4', usageNote={'sv': 'En bricka är platt, till exempel i domino och mahjong. En pjäs står upp på brädet.',
    'ja': '「bricka」は、ドミノや{麻雀|マージャン}のように{平|ひら}たいものです。「pjäs」は{盤|ばん}の{上|うえ}に{立|た}っている{駒|こま}です。'})

reading = ('Spelkväll hos Erik och Aiko', [
 'På fredag kväll kommer Kenji och Sara hem till Erik och Aiko. De ska spela sällskapsspel. Erik plockar fram ett stort brädspel och lägger spelbrädet på bordet. Brädet har många rutor i olika färger.',
 'I spelet ingår spelpjäser, två tärningar, ett timglas och spelpengar. Varje spelare väljer en pjäs. Aiko tar den röda. Sara läser i regelhäftet, och Erik ger alla lika mycket spelpengar.',
 '– Spelet saknar en tärning, säger Kenji. Här finns bara en. – Då tar vi en från ett annat spel, säger Erik. I spelet finns också små runda brickor. En spelare som vinner en ruta får lägga en bricka på den.',
 'Kenji berättar att många i Japan spelar shogi. Där har brädet 81 rutor, och pjäserna är platta brickor med tecken på. – Det vill jag lära mig, säger Sara.',
 'Efter brädspelet tar Aiko fram en kortlek. – Har du något kort i klöver? frågar hon Sara. – Sällskapsspel är roligt, säger Aiko sedan. Man pratar och skrattar mycket. Erik håller med, och nästa fredag vill han spela igen.',
 ], [
  ch('q1', 'detail', 'Vad lägger Erik på bordet?', ['Ett spelbräde', 'En bok', 'En tärning', 'Ett timglas'],
     'Erik plockar fram ett stort brädspel och lägger spelbrädet på bordet.', 'エリックはボードゲームを{出|だ}して、ゲーム{盤|ばん}をテーブルに{置|お}きます。'),
  ch('q2', 'detail', 'Vad saknar spelet?', ['En tärning', 'En spelpjäs', 'Regelhäftet', 'Spelpengarna'],
     '– Spelet saknar en tärning, säger Kenji.', 'サイコロが{一|ひと}つ{足|た}りません。'),
  ch('q3', 'usage', 'Vad gör man med brickorna i Eriks spel?', ['Man lägger en på en ruta som man har vunnit', 'Man kastar dem som tärningar', 'Man betalar med dem', 'Man mäter tiden med dem'],
     'En spelare som vinner en ruta får lägga en bricka på den.', 'マスを{取|と}ったプレーヤーは、そこに{平|ひら}たい{駒|こま}を{置|お}くことができます。'),
  tf('q4', 'detail', 'I shogi är pjäserna platta brickor med tecken på.', True,
     'Där har brädet 81 rutor, och pjäserna är platta brickor med tecken på.', '{将棋|しょうぎ}の{駒|こま}は{文字|もじ}が{書|か}かれた{平|ひら}たい{駒|こま}です。'),
  tf('q5', 'inference', 'Erik tycker inte om att spela sällskapsspel.', False,
     'Erik håller med, and nästa fredag vill han spela igen.'.replace(' and ', ' och '), 'エリックも{同|おな}じ{意見|いけん}で、{次|つぎ}の{金曜日|きんようび}もまたゲームをしたいと{思|おも}っています。'),
 ])
conv = ('Ni pratar om brädspel, kortspel och spelkvällar.',
 ['Vilket brädspel eller kortspel tycker du bäst om?', 'Vilka spel spelar man ofta i Japan?', 'Läser du regelhäftet noga innan du spelar?', 'Spelar du hellre spel på bordet eller på mobilen?'])
v2(36, 'bradspelens-delar', 'Brädspelens delar', 'ボードゲームの{道具|どうぐ}',
   'Lär dig säga vad delarna i ett brädspel heter och prata med andra om regler och saker som fattas under en spelkväll.',
   'ボードゲームの{道具|どうぐ}の{名前|なまえ}を{言|い}い、ゲームの{夜|よる}にルールや{足|た}りない{物|もの}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel'])
