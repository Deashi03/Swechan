import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.puttra.1', defSv='Koka långsamt och lugnt, så att det låter lite.')

reading = ('Pannkakor på torsdag', [
 'Det är torsdag. I Sverige äter många ärtsoppa och pannkakor på torsdagar. Hos Aiko och Erik blir det pannkakor i kväll, men i stället för soppa puttrar en gryta med grönsaker på spisen.',
 'Mia gör smeten. Hon rör ihop mjöl av vete, ägg och mjölk i en stor skål. – Smeten ska vila en stund innan vi steker, säger Erik.',
 'Erik steker pannkakorna i en het panna med smör. Fettet skvätter lite, så Leo får stå en bit bort. Leo vill hellre ha en omelett, och Erik gör en liten omelett med ost till honom.',
 'När allt är klart ställer Aiko grytan på bordet. Den är rykande het. Pannkakorna har hunnit bli ljumma, men det gör inget, tycker Mia. Hon äter dem med sylt.',
 '– Smaklig måltid! säger Aiko. Den sista pannkakan delar Mia och Leo på. Erik skrattar: – Nästa torsdag gör vi dubbelt så mycket smet.',
 ], [
  ch('q1', 'detail', 'Vad gör Mia smeten av?', ['Mjöl av vete, ägg och mjölk', 'Ris, ägg och vatten', 'Potatis och mjölk', 'Ost och smör'],
     'Hon rör ihop mjöl av vete, ägg och mjölk i en stor skål.', 'ミアは{小麦粉|こむぎこ}と{卵|たまご}と{牛乳|ぎゅうにゅう}を{混|ま}ぜて{生地|きじ}を{作|つく}ります。'),
  ch('q2', 'inference', 'Varför får Leo stå en bit bort när Erik steker?', ['Fettet skvätter från pannan.', 'Smeten är kall.', 'Grytan är för stor.', 'Han ska duka bordet.'],
     'Fettet skvätter lite, så Leo får stå en bit bort.', '{油|あぶら}がはねるので、レオは{少|すこ}し{離|はな}れて{立|た}ちます。'),
  ch('q3', 'usage', 'Vad betyder det att grytan är ”rykande het”?', ['Den är mycket varm.', 'Den är lite kall.', 'Den är bränd.', 'Den är mycket stor.'],
     'Den är rykande het.', '「rykande het」は{湯気|ゆげ}が{立|た}つほどあつあつだという{意味|いみ}です。'),
  tf('q4', 'detail', 'Leo äter pannkakor med sylt.', False,
     'Leo vill hellre ha en omelett, och Erik gör en liten omelett med ost till honom.', 'レオはオムレツのほうがいいので、エリックはチーズ{入|い}りの{小|ちい}さなオムレツを{作|つく}ります。'),
  tf('q5', 'inference', 'Mia tycker inte om pannkakor som har blivit ljumma.', False,
     'Pannkakorna har hunnit bli ljumma, men det gör inget, tycker Mia.', 'パンケーキはぬるくなりましたが、ミアは{気|き}にしません。'),
 ])
conv = ('Ni pratar om mat hemma: vad ni lagar på vardagar och hur ni äter tillsammans.',
 ['Har du ätit svenska pannkakor? Hur skiljer de sig från japanska?', 'Finns det en mat som man äter en bestämd dag i veckan i Japan?', 'Vad säger man i Japan innan man äter? Jämför med ”smaklig måltid”.', 'Vilken mat lagar du helst när du har gäster?'])
v2(5, 'pannkakor-och-gryta-till-middag', 'Pannkakor och gryta till middag', 'パンケーキと{煮込|にこ}み{料理|りょうり}の{夕食|ゆうしょく}',
   'Lär dig berätta hur du gör en enkel middag hemma, säga hur varm maten är och vad man säger när man börjar äta.',
   '{家|いえ}で{簡単|かんたん}な{夕食|ゆうしょく}を{作|つく}る{手順|てじゅん}を{話|はな}し、{料理|りょうり}の{温|あたた}かさや、{食|た}べ{始|はじ}めるときの{言葉|ことば}を{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'matlagning'],
   factSources=[('Många i Sverige äter ärtsoppa och pannkakor på torsdagar.', 'Nordiska museet: Ärtsoppa och pannkakor på torsdagar', 'aldrig')])
