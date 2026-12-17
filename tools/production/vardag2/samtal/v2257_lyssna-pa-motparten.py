import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Att lyssna på varandra', [
 'Sara och Ida bor ihop och har bråkat om städningen i flera veckor. Aiko är vän med båda och vill hjälpa dem. Hon har läst en bok om konflikter. Där står det att det viktigaste är att lyssna på motparten.',
 'Aiko föreslår att de ska ta sig tid att prata en kväll. Först ska Sara berätta, och Ida ska bara vara uppmärksam. Sedan ska Ida säga med egna ord vad hon har hört.',
 'Det är svårt. Båda har starka känslor, och Ida vill avfärda allt som Sara säger. Men Aiko ber henne att sätta sig in i Saras situation och försöka se saken ur hennes synvinkel.',
 'Då händer något. Ida blir mer mottaglig och lyhörd. Hon förstår att det egentliga problemet inte är disken: Sara jobbar natt och är alltid trött. Sara känner sig hörd för första gången.',
 'Sedan byter de roller. Sara visar förståelse för att Ida vill ha ordning hemma. Båda pratar lugnare, och efter en stund skrattar de tillsammans igen.',
 ], [
  ch('q1', 'detail', 'Vad har Sara och Ida bråkat om?', ['Städningen', 'Hyran', 'Semestern', 'En vän'],
     'Sara och Ida bor ihop och har bråkat om städningen i flera veckor.', 'サラとイーダは、{何週間|なんしゅうかん}も{掃除|そうじ}のことでけんかしています。'),
  ch('q2', 'detail', 'Vad ska Ida göra när Sara har berättat?', ['Säga med egna ord vad hon har hört', 'Gå och lägga sig', 'Skriva ett brev', 'Ringa sin mamma'],
     'Sedan ska Ida säga med egna ord vad hon har hört.', 'そのあとイーダは、{聞|き}いたことを{自分|じぶん}の{言葉|ことば}で{言|い}います。'),
  tf('q3', 'detail', 'I början vill Ida lyssna på allt som Sara säger.', False,
     'Båda har starka känslor, och Ida vill avfärda allt som Sara säger.', '{最初|さいしょ}、イーダはサラの{言|い}うことを{全部|ぜんぶ}はねつけようとします。'),
  ch('q4', 'usage', 'Vad betyder det att Ida blir lyhörd här?', ['Hon märker vad Sara känner.', 'Hon hör allt från grannarna.', 'Hon hör sämre.', 'Hon pratar högre.'],
     'Ida blir mer mottaglig och lyhörd.', 'イーダは、サラの{気持|きも}ちに{気|き}づけるようになります。'),
  tf('q5', 'inference', 'Det egentliga problemet handlade om mer än disken.', True,
     'Hon förstår att det egentliga problemet inte är disken: Sara jobbar natt och är alltid trött.', '{本当|ほんとう}の{問題|もんだい}は{皿洗|さらあら}いではなく、サラが{夜勤|やきん}でいつも{疲|つか}れていることでした。'),
 ])
conv = ('Ni pratar om hur man lyssnar när man inte är överens.',
 ['Vad gör du för att visa att du lyssnar?', 'När kände du dig hörd senast?',
  'Är det lätt för dig att se en sak ur någon annans synvinkel?', 'Varför avfärdar man ibland andras känslor?'])
v2(257, 'lyssna-pa-motparten-i-en-konflikt', 'Lyssna på motparten', '{相手|あいて}の{話|はなし}を{聞|き}く',
   'Lär dig visa att du lyssnar och förstår, även när du inte håller med, så att ett bråk kan bli mindre.',
   '{賛成|さんせい}できないときでも、{話|はなし}を{聞|き}いて{理解|りかい}していることを{示|しめ}し、けんかを{小|ちい}さくできるようになります。',
   'B2', reading, conv, tags=['konflikt', 'kommunikation'])
