import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Vad ska jag ha på mig på måndag?', [
 'Sara ska börja på ett nytt jobb på ett kontor på måndag. På söndagen tar hon fram alla sina kläder och lägger dem på sängen. Vad ska hon ha på sig den första dagen?',
 'Först provar hon en dräkt. Den är snygg, men den känns lite för fin för ett vanligt kontor. Hon tar en vit blus i stället. Kragen är lite smutsig, så hon lägger blusen i tvätten.',
 'Sedan hittar hon en blå skjorta. Ärmarna är lite för långa, men hon kan vika upp dem. Till skjortan har hon en grå kofta, om det blir kallt på kontoret.',
 'Sin huvtröja och alla t-shirtar lägger hon i en annan hög. De är bra hemma och i helgen, men inte på den första dagen. En svart topp sparar hon till sommaren.',
 'I fickan på koftan hittar hon en gammal biljett och femtio kronor. – Det här blir en bra vecka! säger hon och skrattar.'],
 [ch('q1', 'detail', 'Varför tar Sara inte dräkten?', ['Den känns för fin.', 'Den är för liten.', 'Den är smutsig.', 'Den är för varm.'],
     'Den är snygg, men den känns lite för fin för ett vanligt kontor.', 'スーツはすてきですが、{普通|ふつう}のオフィスには{少|すこ}しきちんとしすぎていると{感|かん}じます。'),
  tf('q2', 'detail', 'Kragen på blusen är smutsig.', True,
     'Kragen är lite smutsig, så hon lägger blusen i tvätten.', 'ブラウスの{襟|えり}が{少|すこ}し{汚|よご}れているので、{洗濯|せんたく}に{出|だ}します。'),
  ch('q3', 'usage', 'Ärmarna på skjortan är för långa. Vad kan Sara göra?', ['Vika upp dem', 'Ta på sig en topp', 'Lägga dem i fickan', 'Stänga dem med knappar'],
     'Ärmarna är lite för långa, men hon kan vika upp dem.', '{袖|そで}が{長|なが}すぎるときは、まくり{上|あ}げる（{折|お}り{返|かえ}す）ことができます。'),
  tf('q4', 'inference', 'Sara tycker att en huvtröja passar bra den första dagen på jobbet.', False,
     'De är bra hemma och i helgen, men inte på den första dagen.', 'パーカーやTシャツは{家|いえ}や{週末|しゅうまつ}にはいいけれど、{初日|しょにち}には{向|む}かないと{考|かんが}えています。'),
  ch('q5', 'detail', 'Vad hittar Sara i fickan på koftan?', ['En gammal biljett och pengar', 'En nyckel', 'En telefon', 'Ett brev'],
     'I fickan på koftan hittar hon en gammal biljett och femtio kronor.', 'カーディガンのポケットに{古|ふる}い{切符|きっぷ}と50クローナが{入|はい}っていました。')])
conv = ('Ni pratar om vilka kläder ni har på er på jobbet, i skolan och hemma.',
 ['Vad har du helst på dig hemma: en t-shirt, en huvtröja eller en kofta?', 'Vilka kläder har man på sig på ett kontor i Japan?',
  'Har du någon gång haft en dräkt eller en skjorta med slips? När?', 'Vad brukar du ha i fickorna?'])
vd(78, 'trojor-skjortor-och-blusar', 'Tröjor, skjortor och blusar', 'セーター、シャツ、ブラウス',
   'Lär dig prata om tröjor och skjortor, säga vad som är fel med ett plagg och välja kläder till jobbet och till fritiden.',
   'セーターやシャツについて{話|はな}し、{服|ふく}のどこが{合|あ}わないかを{言|い}い、{仕事|しごと}や{休|やす}みの{日|ひ}に{着|き}る{服|ふく}を{選|えら}べるようになります。',
   'A2', reading, conv, tags=['kläder', 'vardag'])
