import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('En dag i skärgården', [
 'Sara och Omar har semester och vill göra en utflykt i skärgården. Tidigt på morgonen ska de gå ombord på en skärgårdsbåt i stan. De går över landgången och sätter sig på däck i solen.',
 'Först åker båten genom innerskärgården. Där är öarna stora och gröna, och många har hus och bryggor. Ju längre ut de kommer, desto mindre blir öarna. Till slut är de i ytterskärgården, där det bara finns berg, himmel och hav.',
 'Båten stannar vid en ångbåtsbrygga på en liten ö, och Sara och Omar går i land. Längs vattnet står gamla röda sjöbodar. I ett rökeri köper de rökt fisk till lunch.',
 'På ön har de en enkel karta. Omar orienterar kartan med kompassen i mobilen, och då ser de att stigen går åt öster. Den leder till en vindskyddad vik på andra sidan ön. Där sätter de sig på en häll som är solvarm efter förmiddagen. Ute i havet ser de små kobbar där fåglarna sitter. I en naturhamn ligger tre båtar som har ankrat där i natt.',
 'På eftermiddagen går de till gästhamnen. Där finns båtar från hela Östersjön och en hamnkrog som serverar räkor. – Vi måste hinna med sista båten hem, säger Omar och tittar på klockan. Båten går halv sex, och de springer de sista metrarna ner till bryggan.',
 ],
 [
  ch('q1', 'detail', 'Hur ser öarna ut i innerskärgården?', ['De är stora och gröna', 'De är små och kala', 'De har inga hus', 'Det finns bara berg'],
     'Där är öarna stora och gröna, och många har hus och bryggor.', '{大|おお}きくて{緑|みどり}が{多|おお}いです。', correct=2),
  ch('q2', 'detail', 'Var köper Sara och Omar fisk?', ['I ett rökeri', 'På hamnkrogen', 'På skärgårdsbåten', 'I gästhamnen'],
     'I ett rökeri köper de rökt fisk till lunch.', '{燻製所|くんせいじょ}で{買|か}います。', correct=3),
  ch('q3', 'usage', 'Vad betyder det att viken är vindskyddad?', ['Vinden når inte fram dit', 'Det blåser mycket där', 'Den är full av båtar', 'Den ligger långt ute i havet'],
     'Den leder till en vindskyddad vik på andra sidan ön.', '{風|かぜ}が{届|とど}かない{場所|ばしょ}にある、という{意味|いみ}です。', correct=0),
  tf('q4', 'detail', 'Båtarna i naturhamnen ligger vid en brygga.', False,
     'I en naturhamn ligger tre båtar som har ankrat där i natt.', '{桟橋|さんばし}ではなく、{錨|いかり}を{下|お}ろして{泊|と}まっています。'),
  tf('q5', 'inference', 'Sara och Omar har bråttom på slutet av dagen.', True,
     'Båten går halv sex, och de springer de sista metrarna ner till bryggan.', '{最終便|さいしゅうびん}に{間|ま}に{合|あ}うように{走|はし}ります。'),
 ])
conv = ('Ni pratar om en utflykt i skärgården eller till öar i Japan.',
 ['Har du åkt skärgårdsbåt? Vart åkte du?', 'Vill du hellre vara i innerskärgården eller i ytterskärgården? Varför?', 'Vad tar du med dig i matsäcken på en utflykt?', 'Finns det öar i Japan som är bra för en dagsutflykt?'])
v4(156, 'skargardsutflykter', 'Skärgårdsutflykter', '{群島|ぐんとう}への{小旅行|しょうりょこう}',
   'Hur man gör och berättar om en dagsutflykt i skärgården: att resa med skärgårdsbåten och gå i land på en ö, skillnaden mellan den inre och den yttre skärgården, var båtar kan lägga till och vad man kan äta och se på en ö.',
   'スウェーデンの{群島|ぐんとう}への{日帰|ひがえ}り{旅行|りょこう}について{話|はな}せるようになります。{連絡船|れんらくせん}で{移動|いどう}して{島|しま}に{上陸|じょうりく}すること、{本土|ほんど}に{近|ちか}い{島々|しまじま}と{沖|おき}の{島々|しまじま}の{違|ちが}い、{船|ふね}が{泊|と}まれる{場所|ばしょ}、そして{島|しま}で{何|なに}を{食|た}べ、{何|なに}を{見|み}られるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'friluftsliv', 'skärgård'])
