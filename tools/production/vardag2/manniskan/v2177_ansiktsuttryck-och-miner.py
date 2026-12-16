import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Teater utan ord', [
 'På teaterlektionen övar Mia och hennes klass på ansiktsuttryck. Läraren säger att man kan visa mycket med en min, utan att säga ett enda ord.',
 'Först ska alla visa ett stort leende. Sedan ska de flina, som om de har gjort något dumt. Två flickor börjar fnissa och kan inte sluta.',
 'Nu ska de se ut som om de tänker hårt. Oskar rynkar pannan. Sedan får alla lukta på en gammal ost. Alla rynkar på näsan, och Oskar gör en stor grimas.',
 'Läraren berättar att han har en orm hemma. Mia höjer på ögonbrynen. En pojke himlar med ögonen, för han tror inte på det.',
 'Sedan ska de spela att de är nervösa. Mia biter sig i läppen och tittar mot dörren hela tiden.',
 'Till sist ska Oskar spela en sur pojke. Han tittar argt på Mia, och hon tittar tillbaka utan att blinka. Efter tio sekunder börjar båda skratta.'],
 [ch('q1', 'detail', 'Vad övar klassen på?', ['Ansiktsuttryck', 'Att sjunga', 'Att dansa', 'Att läsa högt'],
     'På teaterlektionen övar Mia och hennes klass på ansiktsuttryck.', '{演劇|えんげき}の{授業|じゅぎょう}で、ミアたちのクラスは{表情|ひょうじょう}の{練習|れんしゅう}をしています。'),
  ch('q2', 'usage', 'Vad får alla att rynka på näsan?', ['En gammal ost som luktar illa', 'Ett svårt problem', 'En orm', 'En dörr som öppnas'],
     'Sedan får alla lukta på en gammal ost.', '{古|ふる}いチーズのにおいがいやなので、{鼻|はな}にしわを{寄|よ}せます。'),
  tf('q3', 'inference', 'Pojken som himlar med ögonen tror att läraren har en orm hemma.', False,
     'En pojke himlar med ögonen, för han tror inte på det.', 'その{男|おとこ}の{子|こ}は{先生|せんせい}の{話|はなし}を{信|しん}じていないので、あきれて{目|め}を{上|うえ}に{向|む}けます。'),
  ch('q4', 'detail', 'Vad gör Mia när hon ska spela nervös?', ['Hon biter sig i läppen', 'Hon fnissar', 'Hon gör en grimas', 'Hon himlar med ögonen'],
     'Mia biter sig i läppen och tittar mot dörren hela tiden.', 'ミアは{唇|くちびる}をかんで、ずっとドアのほうを{見|み}ています。'),
  tf('q5', 'detail', 'Till sist skrattar Mia och Oskar.', True,
     'Efter tio sekunder börjar båda skratta.', '10{秒|びょう}{後|ご}、{二人|ふたり}とも{笑|わら}い{出|だ}します。'),
 ])
conv = ('Ni pratar om ansiktsuttryck och vad de betyder.',
 ['Vilket ansiktsuttryck gör du när du är förvånad?', 'Är det oartigt att himla med ögonen i Japan?',
  'När brukar du fnissa?', 'Visar man känslor i ansiktet på samma sätt i Sverige och i Japan?'])
v2(177, 'miner-och-leenden', 'Ansiktsuttryck och miner', '{表情|ひょうじょう}と{顔|かお}つき',
   'Lär dig beskriva vad människor gör med ansiktet och förstå vad ett leende, en grimas eller en min betyder.',
   '{人|ひと}が{顔|かお}でどんな{表情|ひょうじょう}をするかを{説明|せつめい}し、ほほえみやしかめっ{面|つら}、{顔|かお}つきが{何|なに}を{表|あらわ}すかがわかるようになります。',
   'B1', reading, conv, tags=['kroppen', 'känslor', 'kommunikation'])
