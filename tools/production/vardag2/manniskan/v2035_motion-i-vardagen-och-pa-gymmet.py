import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.träningsform.1', defSv='Ett sätt att träna, till exempel löpning, dans eller simning.',
    defJa='ランニング・ダンス・{水泳|すいえい}などの、トレーニングのやり{方|かた}。')

reading = ('Per börjar träna', [
 'Per är sextio år och arbetar på ett kontor. Han sitter stilla nästan hela dagen. Hos läkaren får han höra att han behöver mer fysisk aktivitet.',
 '– Du behöver inte springa maraton, säger läkaren. Vardagsmotion räknas också. Ta trappan i stället för hissen och gå till jobbet om du kan. Men försök också få lite pulshöjande motion, som en snabb promenad.',
 'Per vet inte vilken träningsform han ska välja. Hans dotter Lena tar med honom på gruppträning på gymmet. Där tränar många motionärer i hans ålder, och ledaren visar hur man gör.',
 'Lena tycker också att han ska börja med styrketräning. – Muskelstyrkan blir sämre när man blir äldre, säger hon. Men den kan bli bättre igen om man tränar.',
 'Efter tre månader har Per två träningspass i veckan på gymmet, och han går till jobbet varje dag. Han sover bättre och har mer energi. – Motion är det bästa jag har gjort på länge, säger han.',
 ], [
  ch('q1', 'detail', 'Vad säger läkaren att Per behöver?', ['Mer fysisk aktivitet', 'Mer mat', 'En ny medicin', 'Mer vila'],
     'Hos läkaren får han höra att han behöver mer fysisk aktivitet.', '{医者|いしゃ}は、ペールにはもっと{体|からだ}を{動|うご}かすことが{必要|ひつよう}だと{言|い}います。'),
  ch('q2', 'usage', 'Vilket exempel på vardagsmotion ger läkaren?', ['Att ta trappan i stället för hissen', 'Att springa maraton', 'Att lyfta tunga vikter', 'Att simma varje morgon'],
     'Ta trappan i stället för hissen och gå till jobbet om du kan.', '{医者|いしゃ}は、エレベーターの{代|か}わりに{階段|かいだん}を{使|つか}うように{言|い}っています。'),
  tf('q3', 'detail', 'På gruppträningen är Per den enda i sin ålder.', False,
     'Där tränar många motionärer i hans ålder, och ledaren visar hur man gör.', 'そこではペールと{同|おな}じ{年代|ねんだい}の{人|ひと}がたくさん{運動|うんどう}しています。'),
  ch('q4', 'inference', 'Varför vill Lena att pappa ska göra styrketräning?', ['Så att hans muskler blir starkare igen.', 'Så att han kan vinna ett lopp.', 'Så att han blir längre.', 'Så att han slipper gå till jobbet.'],
     'Men den kan bli bättre igen om man tränar.', '{筋力|きんりょく}はトレーニングをすればまた{強|つよ}くなるからです。'),
  tf('q5', 'detail', 'Efter tre månader tränar Per två gånger i veckan på gymmet.', True,
     'Efter tre månader har Per två träningspass i veckan på gymmet, och han går till jobbet varje dag.', '3か{月後|げつご}、ペールは{週|しゅう}に2{回|かい}ジムでトレーニングをしています。'),
 ])
conv = ('Ni pratar om motion och om hur ni rör på er i vardagen.',
 ['Hur mycket rör du på dig en vanlig dag?', 'Vilken träningsform tycker du bäst om?', 'Tränar du hellre ensam eller i grupp? Varför?', 'Hur får man in mer vardagsmotion när man arbetar på kontor?'])
v2(35, 'motion-i-vardagen-och-pa-gymmet', 'Motion i vardagen och på gymmet', '{日常|にちじょう}とジムでの{運動|うんどう}',
   'Lär dig prata om hur mycket du rör på dig, vilka sätt att träna du tycker om och vad träningen ger kroppen.',
   'どのくらい{体|からだ}を{動|うご}かしているか、どんなトレーニングが{好|す}きか、トレーニングが{体|からだ}にどんな{効果|こうか}があるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'träning'])
