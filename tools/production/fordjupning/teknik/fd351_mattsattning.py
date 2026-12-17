import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Mått som ska passa', [
 'En ritning visar inte bara hur en sak ser ut, utan också hur stor den ska vara. Därför måste den som ritar måttsätta ritningen, alltså skriva in alla mått som behövs för att tillverka saken. Varje mått får en måttlinje, en tunn linje med pilar i ändarna, och en siffra. Pilarna visar var måttet börjar och slutar. Ett viktigt mål är att inget mått ska stå två gånger, eftersom det då kan bli fel om någon ändrar det ena.',
 'Det finns olika sorters mått. Längden visar hur lång en sak är från ena änden till den andra. Yttermått mäter man på utsidan av en sak, och de visar om saken får plats, till exempel ett skåp i ett kök. Innermått mäter man på insidan, och de visar hur mycket som får plats inne i något, till exempel i en låda eller ett rör. Innermåttet är alltid mindre än yttermåttet, eftersom väggarna också tar plats.',
 'Ingen maskin kan tillverka helt exakt. Därför står det på ritningen hur mycket ett mått får skilja sig från det mått som man vill ha. Det kallas tolerans. Ett hål kan till exempel vara 10 millimeter, plus minus en tiondels millimeter. Då är det godkänt om hålet blir mellan 9,9 och 10,1 millimeter.',
 'En liten tolerans gör delen dyrare, eftersom det tar längre tid och kräver bättre maskiner att tillverka den. Därför väljer man inte mindre tolerans än man behöver. En del som hamnar utanför toleransen passar kanske inte och måste kasseras.',
 'Det är också toleransen som gör delar utbytbara. Om alla skruvar av en viss sort tillverkas inom samma tolerans, kan man ta vilken skruv som helst och den passar. Det är därför man kan köpa en ny del till sin cykel i en annan stad, eller till och med i ett annat land.'],
 [ch('q1', 'detail', 'Vad visar pilarna på en måttlinje?', ['Var måttet börjar och slutar', 'Vilken tolerans delen har', 'Vem som har ritat', 'Hur tung delen är'],
     'Pilarna visar var måttet börjar och slutar.', '{矢印|やじるし}は{寸法|すんぽう}がどこから{始|はじ}まりどこで{終|お}わるかを{示|しめ}します。'),
  ch('q2', 'usage', 'Vilket mått behöver du för att veta om ett skåp får plats i köket?', ['Yttermåttet', 'Innermåttet', 'Toleransen', 'Mittlinjen'],
     'Yttermått mäter man på utsidan av en sak, och de visar om saken får plats, till exempel ett skåp i ett kök.', '{戸棚|とだな}が{台所|だいどころ}に{入|はい}るかどうかは、{外寸|がいすん}でわかります。'),
  tf('q3', 'detail', 'Ett hål som är 10,05 millimeter är godkänt med toleransen plus minus en tiondels millimeter.', True,
     'Då är det godkänt om hålet blir mellan 9,9 och 10,1 millimeter.', '10.05ミリは9.9ミリと10.1ミリの{間|あいだ}なので、{合格|ごうかく}です。'),
  ch('q4', 'inference', 'Varför väljer man inte alltid en mycket liten tolerans?', ['Delen blir dyrare att tillverka', 'Delen blir för stor', 'Delen kan inte måttsättas', 'Delen blir för lätt'],
     'En liten tolerans gör delen dyrare, eftersom det tar längre tid och kräver bättre maskiner att tillverka den.', '{公差|こうさ}を{小|ちい}さくすると、{時間|じかん}もよい{機械|きかい}も{必要|ひつよう}になり、{部品|ぶひん}が{高|たか}くなるからです。'),
  tf('q5', 'inference', 'Delar kan vara utbytbara även om de inte tillverkas inom samma tolerans.', False,
     'Om alla skruvar av en viss sort tillverkas inom samma tolerans, kan man ta vilken skruv som helst och den passar.', '{部品|ぶひん}が{交換|こうかん}できるのは、{同|おな}じ{公差|こうさ}の{中|なか}で{作|つく}られているからです。')])
conv = ('Ni pratar om mått och om saker som ska passa ihop.',
 ['Har du köpt något som sedan inte fick plats hemma? Vad hände?', 'I vilka situationer är det viktigt att vara exakt?',
  'Vilka saker hemma har utbytbara delar?', 'Tycker du att det är bättre att laga saker eller att köpa nya?'])
fd(351, 'mattsattning', 'Måttsättning', '{寸法|すんぽう}の{記入|きにゅう}',
   'Lär dig förklara hur mått skrivs på en ritning, skilja mellan olika sorters mått och förstå varför toleranser gör att delar passar ihop.',
   '{図面|ずめん}に{寸法|すんぽう}をどう{書|か}くかを{説明|せつめい}し、いろいろな{寸法|すんぽう}を{区別|くべつ}し、なぜ{公差|こうさ}によって{部品|ぶひん}がぴったり{合|あ}うのかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['ritning', 'teknik', 'mått'])
