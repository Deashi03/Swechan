import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Cykeltur till sjön', [
 'En lördag i september cyklar Sara och hennes kollega Kenji till en sjö utanför stan. Kenji har nyss köpt en cykel och vill lära sig de svenska reglerna.',
 'I stan cyklar de på cykelvägen. En pojke på kanske sex år cyklar på trottoaren bredvid sin pappa. – Får man cykla på trottoaren? frågar Kenji. – Bara små barn, säger Sara. Vi vuxna ska cykla på gatan eller på cykelvägen.',
 'Vid ett trafikljus cyklar en man mot rött. – Man får inte cykla mot rött, säger Sara. Det är förbjudet och farligt. Lite senare kommer de till ett vägarbete, och de måste leda cyklarna en bit. En vägvisare visar att det är sex kilometer till sjön. Den snabbaste vägen är en motortrafikled, men där får man inte cykla, så de tar en mindre väg.',
 'Vägen går genom skogen, och det finns många backar. I en lång uppförsbacke blir Kenji trött. På toppen tar de rast och dricker kaffe. Sedan kommer en härlig nedförsbacke ner till sjön.',
 'När de cyklar hem har det blivit mörkt. Sara sätter på sin baklykta. – Din lampa är för svag, säger hon till Kenji. Ta min blinkande lampa i stället, den syns bättre.'],
 [ch('q1', 'detail', 'Vem cyklar på trottoaren?', ['En liten pojke', 'Sara', 'Kenji', 'En man som cyklar mot rött'],
     'En pojke på kanske sex år cyklar på trottoaren bredvid sin pappa.', '{歩道|ほどう}を{自転車|じてんしゃ}で{走|はし}っているのは6{歳|さい}ぐらいの{男|おとこ}の{子|こ}です。'),
  ch('q2', 'usage', 'Vad visar vägvisaren?', ['Hur långt det är till sjön', 'Att det är vägarbete', 'Att man inte får cykla där', 'När trafikljuset blir grönt'],
     'En vägvisare visar att det är sex kilometer till sjön.', '{案内|あんない}{標識|ひょうしき}は、{湖|みずうみ}まで6キロだと{示|しめ}しています。'),
  ch('q3', 'inference', 'Varför tar de inte den snabbaste vägen?', ['Man får inte cykla på en motortrafikled.', 'Det är vägarbete där.', 'Den har för många backar.', 'Kenji vill se skogen.'],
     'Den snabbaste vägen är en motortrafikled, men där får man inte cykla, så de tar en mindre väg.', '{自動車|じどうしゃ}{専用|せんよう}{道路|どうろ}は{自転車|じてんしゃ}で{走|はし}れないので、{小|ちい}さな{道|みち}を{通|とお}ります。'),
  tf('q4', 'detail', 'De tar rast nere vid sjön.', False,
     'På toppen tar de rast och dricker kaffe.', '{二人|ふたり}は{坂|さか}の{上|うえ}で{休憩|きゅうけい}します。'),
  tf('q5', 'inference', 'Sara tycker att det är viktigt att synas när det är mörkt.', True,
     'Ta min blinkande lampa i stället, den syns bättre.', 'サラはケンジに{目立|めだ}つライトを{貸|か}そうとしているので、{暗|くら}いときに{見|み}えることが{大切|たいせつ}だと{思|おも}っています。')])
conv = ('Ni pratar om att cykla och om trafikregler.',
 ['Cyklar du mycket? Vart cyklar du?', 'Vilka trafikregler för cyklister är olika i Sverige och i Japan?', 'Får vuxna cykla på trottoaren i Japan?', 'Vad gör du för att synas när du cyklar i mörkret?'])
v3(139, 'cykeltur-bland-backar-och-skyltar', 'Cykeltur bland backar och skyltar', '{坂|さか}と{標識|ひょうしき}のサイクリング',
   'Lär dig förstå vanliga trafikregler för cyklister i Sverige, läsa skyltar längs vägen och berätta om en cykeltur.',
   'スウェーデンの{自転車|じてんしゃ}のよくある{交通|こうつう}ルールを{理解|りかい}し、{道|みち}の{標識|ひょうしき}を{読|よ}んで、サイクリングについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'cykel', 'trafik'])
