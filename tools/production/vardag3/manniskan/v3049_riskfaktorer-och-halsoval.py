import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Bättre levnadsvanor', [
 'Emils pappa har varit hos läkaren. Läkaren undersöker honom och tar ett blodprov. Han har högt blodtryck och för mycket fett i blodet. – Du har flera riskfaktorer, säger läkaren. Du röker, du har ett stillasittande jobb och du väger för mycket. Fetma ökar också risken.',
 '– Ärftlighet spelar också roll. Din pappa hade problem med hjärtat, så du hör till en riskgrupp. Men levnadsvanor betyder mycket. Vi kan förebygga många sjukdomar. En livsstilssjukdom som diabetes typ 2 kommer ofta av hur man lever.',
 '– Det bästa du kan göra är att sluta röka, säger läkaren. Snus är inte heller bra. Och tänk på barnbarnen. Passiv rökning är farligt för barn.',
 'Läkaren frågar också om alkohol. Pappa dricker vin varje kväll. – Det kan vara riskbruk. Försök att hålla det på en måttlig nivå.',
 'Efter besöket bestämmer Emil och hans pappa att de ska ändra sin livsstil tillsammans. De ska ta promenader på kvällarna och äta mer grönsaker. – Varje litet hälsoval är viktigt, säger Emil.'],
 [ch('q1', 'detail', 'Vilka problem har Emils pappa?', ['Högt blodtryck och för mycket fett i blodet', 'Ont i ryggen', 'Dålig syn', 'Tandvärk'],
     'Han har högt blodtryck och för mycket fett i blodet.', '{高血圧|こうけつあつ}で、{血液中|けつえきちゅう}の{脂肪|しぼう}が{多|おお}すぎます。'),
 ch('q2', 'usage', 'Vad menar läkaren när han säger att vinet kan vara riskbruk?', ['Pappa dricker så mycket att det kan bli farligt för hälsan', 'Vinet är för gammalt', 'Pappa dricker för lite vatten', 'Vin är bra för hjärtat'],
     '– Det kan vara riskbruk.', '「riskbruk」は、{健康|けんこう}に{危険|きけん}になるほどお{酒|さけ}を{飲|の}む{習慣|しゅうかん}のことです。{毎晩|まいばん}ワインを{飲|の}むのは{多|おお}すぎるかもしれません。'),
 ch('q3', 'detail', 'Vad säger läkaren är det bästa pappa kan göra?', ['Sluta röka', 'Dricka mer vatten', 'Sova mer', 'Äta mindre'],
     '– Det bästa du kan göra är att sluta röka, säger läkaren.', '{医者|いしゃ}は、たばこをやめるのが{一番|いちばん}だと{言|い}います。'),
 ch('q4', 'detail', 'Hur ofta dricker pappa vin?', ['Varje kväll', 'En gång i månaden', 'Aldrig', 'Bara på helgen'],
     'Pappa dricker vin varje kväll.', 'お{父|とう}さんは{毎晩|まいばん}ワインを{飲|の}みます。'),
 tf('q5', 'inference', 'Emil vill hjälpa sin pappa.', True,
     'Efter besöket bestämmer Emil och hans pappa att de ska ändra sin livsstil tillsammans.', 'エミルはお{父|とう}さんと{一緒|いっしょ}に{生活|せいかつ}を{変|か}えようとしています。')])
conv = ('Ni pratar om hälsa och levnadsvanor.',
 ['Vilka riskfaktorer finns i din familj?', 'Är det vanligt att röka i Japan?', 'Vad är ett enkelt hälsoval som du kan göra i dag?', 'Hur skulle du vilja ändra din livsstil?'])
v3(49, 'riskfaktorer-och-halsoval', 'Riskfaktorer och hälsoval', 'リスク{要因|よういん}と{健康|けんこう}のための{選択|せんたく}',
   'Lär dig prata om vad som ökar risken för sjukdom och om vanor du själv kan ändra, som rökning, alkohol, mat och rörelse.',
   '{病気|びょうき}のリスクを{高|たか}めるものや、たばこ・アルコール・{食事|しょくじ}・{運動|うんどう}など{自分|じぶん}で{変|か}えられる{習慣|しゅうかん}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hälsa', 'förebyggande', 'livsstil'])
