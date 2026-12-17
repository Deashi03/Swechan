import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Laga i stället för att slänga', [
 'Mia har en hög med kläder som inte passar eller är trasiga. ”Ska jag slänga dem?” frågar hon. ”Nej, vi gör ändringar och lagningar”, säger farmor.',
 'Mias nya jeans är för långa. Farmor tar fram nål och tråd. Hon sätter knappnålar där byxorna ska sluta, sprättar upp den gamla fållen och tråcklar en ny. Sedan förkortar hon byxorna och fållar dem på symaskinen.',
 'Leos byxor har ett hål i knät. ”Det kan vi lappa”, säger farmor och syr en tygbit över hålet.',
 'Eriks kostymbyxor har blivit för små. ”Jag kan släppa ut dem lite, det finns sömsmån”, säger farmor. Aikos kjol är för stor, så den ska farmor ta in.',
 'Erik har en lång reva i sin regnjacka. Den är svår att laga, så han lämnar den till en sömmerska.',
 'Till sist hittar Leo en jacka där en knapp saknas. Han stänger den med en säkerhetsnål. ”Det får duga”, säger han.'],
 [ch('q1', 'detail', 'Vad tycker farmor att Mia ska göra med kläderna?', ['Ändra och laga dem', 'Slänga dem', 'Sälja dem', 'Ge bort dem'],
     '”Nej, vi gör ändringar och lagningar”, säger farmor.', 'おばあちゃんは、{捨|す}てずに{直|なお}したりつくろったりしようと{言|い}っています。'),
  ch('q2', 'detail', 'Vad gör farmor med Mias jeans?', ['Hon förkortar dem.', 'Hon tar in dem.', 'Hon lappar dem.', 'Hon släpper ut dem.'],
     'Sedan förkortar hon byxorna och fållar dem på symaskinen.', 'おばあちゃんはミシンでジーンズを{短|みじか}くして、すそを{縫|ぬ}います。'),
  ch('q3', 'detail', 'Hur lagar farmor hålet i Leos byxor?', ['Hon lappar det.', 'Hon tråcklar det.', 'Hon sätter en säkerhetsnål.', 'Hon lämnar dem till en sömmerska.'],
     '”Det kan vi lappa”, säger farmor och syr en tygbit över hålet.', '{穴|あな}の{上|うえ}に{布切|ぬのき}れを{縫|ぬ}いつけて、つぎを{当|あ}てます。'),
  tf('q4', 'detail', 'Aikos kjol är för liten.', False,
     'Aikos kjol är för stor, så den ska farmor ta in.', 'アイコのスカートは{小|ちい}さすぎるのではなく、{大|おお}きすぎるので{詰|つ}めます。'),
  tf('q5', 'inference', 'Leo lagar jackan ordentligt.', False,
     'Han stänger den med en säkerhetsnål.', 'レオはボタンをつけ{直|なお}さず、{安全|あんぜん}ピンで{間|ま}に{合|あ}わせただけです。')])
conv = ('Ni pratar om att ändra och laga kläder: att förkorta, ta in och lappa, och om att laga i stället för att slänga.',
 ['Brukar du laga kläder eller köpa nya?', 'Har du lämnat kläder till en sömmerska?', 'Kan du använda en symaskin?', 'Lagar man kläder mycket i Japan?'])
v4(110, 'andra-och-laga-plagg', 'Ändra och laga plagg', '{服|ふく}の{直|なお}しと{修繕|しゅうぜん}',
   'Lär dig prata om hur man gör kläder kortare, större eller mindre och hur man lagar hål, hemma eller hos en sömmerska.',
   '{服|ふく}を{短|みじか}くしたり、{大|おお}きく・{小|ちい}さくしたりする{方法|ほうほう}や、{穴|あな}の{直|なお}し{方|かた}について、{家|いえ}でもお{直|なお}し{屋|や}さんでも{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kläder'])
