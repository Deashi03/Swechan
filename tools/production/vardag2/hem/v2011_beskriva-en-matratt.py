import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Aiko skriver om en restaurang', [
 'Aiko har börjat skriva om mat på internet. I dag ska hon beskriva en ny restaurang. Hon och Erik beställer tre rätter.',
 'Den första rätten är en sallad med ett kokt ägg. – Den ser aptitlig ut, säger Erik. Äggen kommer från restaurangens egna höns. – I våras kläckte hönorna tolv kycklingar, berättar kocken stolt.',
 'Den andra rätten är kött som har legat i en marinad av olja, vitlök och citron. Sedan har det fått koka länge, så det är mört och lätt att skära. Såsen är gjord på spadet. Rätten är mättande, och Aiko tycker att den är utsökt.',
 'Den tredje rätten är fisk med en grön sås. Såsen passar inte riktigt till fisken. – Den är för stark, säger Erik tyst.',
 'Till efterrätt får de en kaka med matcha. ”En enkel men välsmakande efterrätt”, skriver Aiko. På kvällen ger hon restaurangen betyget fyra av fem.',
 ], [
  ch('q1', 'detail', 'Var kommer äggen i salladen ifrån?', ['Från restaurangens egna höns', 'Från en affär', 'Från Japan', 'Från Eriks mamma'],
     'Äggen kommer från restaurangens egna höns.', '{卵|たまご}はレストランが{飼|か}っているにわとりのものです。'),
  ch('q2', 'usage', 'Varför är köttet ”mört”?', ['Det har fått koka länge.', 'Det är kallt.', 'Det har ingen sås.', 'Det har stekts mycket snabbt.'],
     'Sedan har det fått koka länge, så det är mört och lätt att skära.', '{長|なが}く{煮|に}たので、{肉|にく}はやわらかく{切|き}りやすくなっています。'),
  ch('q3', 'detail', 'Vad har kocken gjort såsen på?', ['Spadet', 'Mjölk', 'Vatten och mjöl', 'Citron'],
     'Såsen är gjord på spadet.', 'ソースは{煮汁|にじる}で{作|つく}られています。'),
  tf('q4', 'detail', 'Den gröna såsen passar bra till fisken.', False,
     'Såsen passar inte riktigt till fisken.', 'ソースは{魚|さかな}にあまり{合|あ}っていません。'),
  tf('q5', 'inference', 'Aiko tycker att restaurangen är bra men inte perfekt.', True,
     'På kvällen ger hon restaurangen betyget fyra av fem.', '5{点中|てんちゅう}4{点|てん}なので、よいけれど{完璧|かんぺき}ではないと{思|おも}っています。'),
 ])
conv = ('Ni pratar om hur man beskriver mat: ord för gott, vad som passar ihop och om du läser eller skriver om restauranger.',
 ['Beskriv din favoriträtt så att jag blir hungrig.', 'Vilka smaker tycker du passar bra ihop?', 'Läser du vad andra skriver om en restaurang innan du går dit?', 'Vilken mat påminner dig om din barndom?'])
v2(11, 'beskriva-en-matratt', 'Beskriva en maträtt', '{料理|りょうり}を{言葉|ことば}で{表|あらわ}す',
   'Lär dig säga hur en maträtt ser ut och smakar, hur den är lagad och vad som passar till den.',
   '{料理|りょうり}の{見|み}た{目|め}や{味|あじ}、{作|つく}り{方|かた}、{何|なに}が{合|あ}うかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat'])
