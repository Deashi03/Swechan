import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Vad ska vi ha på oss?', [
 'Aiko och Erik är bjudna på bröllop. Eriks kollega Ida ska gifta sig med sin Daniel i en liten kyrka på landet, en lördag i juli.',
 'Aiko vill ha en sommarklänning, för det blir varmt. Hon hittar en blå klänning med vita blommor. Den är lätt och skön.',
 'Erik har en mörk kostym, men han har inte haft den på flera år. När han provar den är kavajen för liten. Byxorna passar, men byxbenen är för långa. – Du kan ha din nya blazer i stället, säger Aiko. Och vi lägger upp byxorna.',
 'De ska sova en natt på ett hotell nära kyrkan. Aiko packar en liten väska med underkläder, tandborstar och skor att dansa i.',
 'På bröllopsdagen är kyrkan full. Brudgummen står längst fram och ser nervös ut. Sedan kommer bruden in. Brudklänningen är vit, lång och enkel, och alla blir tysta.',
 '– Ida är en så fin brud, viskar Aiko. Erik nickar. Han tycker att det var ett bra val att ta blazern.',
 ], [
  ch('q1', 'detail', 'Vad har Aiko på sig på bröllopet?', ['En sommarklänning', 'En kostym', 'En brudklänning', 'En blazer'],
     'Aiko vill ha en sommarklänning, för det blir varmt.', '{暑|あつ}くなるので、アイコはサマードレスを{着|き}たいと{思|おも}っています。'),
  tf('q2', 'detail', 'Eriks gamla kavaj passar fortfarande.', False,
     'När han provar den är kavajen för liten.', '{着|き}てみると、ジャケットが{小|ちい}さすぎました。'),
  ch('q3', 'usage', 'Vad är fel med Eriks byxor?', ['Byxbenen är för långa.', 'De är för små.', 'De har fel färg.', 'De är trasiga.'],
     'Byxorna passar, men byxbenen är för långa.', 'ズボンのサイズは{合|あ}っていますが、{丈|たけ}が{長|なが}すぎます。'),
  ch('q4', 'detail', 'Vem står längst fram i kyrkan och ser nervös ut?', ['Brudgummen', 'Bruden', 'Erik', 'Aiko'],
     'Brudgummen står längst fram och ser nervös ut.', '{花婿|はなむこ}がいちばん{前|まえ}に{立|た}っていて、{緊張|きんちょう}しているように{見|み}えます。'),
  tf('q5', 'inference', 'Erik är nöjd med det han har på sig.', True,
     'Han tycker att det var ett bra val att ta blazern.', 'エリックはブレザーを{選|えら}んでよかったと{思|おも}っています。'),
 ])
conv = ('Ni pratar om fina kläder och om bröllop i Sverige och Japan.',
 ['Vad har du på dig när du går på fest?', 'Har du varit på ett bröllop? Vad hade du på dig?', 'Vilka färger har en brud i Japan? Och i Sverige?', 'Har du kostym eller klänning ofta, eller bara ibland?'])
v2(100, 'klader-till-brollopet', 'Kläder till bröllopet', '{結婚式|けっこんしき}に{着|き}ていく{服|ふく}',
   'Lär dig prata om fina kläder och vad man har på sig på ett bröllop, och säga vad som är fel när något inte passar.',
   'よそ{行|ゆ}きの{服|ふく}や{結婚式|けっこんしき}で{着|き}るものについて{話|はな}し、{服|ふく}が{合|あ}わないときに{何|なに}が{問題|もんだい}かを{言|い}えるようになります。',
   'B1', reading, conv, tags=['kläder', 'fest', 'bröllop'])
