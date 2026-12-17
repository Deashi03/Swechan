import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Elin handlar åt Lars', [
 'Lars är åttio år och bor ensam i lägenheten under Elin. Han har brutit armen och kan inte bära tunga kassar. – Jag vill inte vara till besvär, säger han. Men Elin ska ändå till affären, så hon handlar åt honom.',
 'Lars har skrivit en lista. Han dricker kaffe litervis och vill ha mycket mjölk i. Elin jämför literpriset och tar den stora förpackningen, för den är billigast per liter.',
 'Han vill också ha tomater på burk. På burken står nettovikten, alltså hur mycket tomaterna väger utan burken.',
 'Till badrummet behöver Lars nytt raklödder och rakvatten. – Jag rakar mig varje morgon, även med en arm, säger han. Han vill klara sig själv så länge det går.',
 'Hemma hos Lars hjälper Elin till att baka bullar. Hon hittar en gammal måttsats i lådan och mäter upp tre deciliter mjöl. – Min mamma köpte mjöl kilovis förr, berättar Lars. Hon bakade varje vecka.',
 'Sedan tar Elin hissen upp till sin egen lägenhet. På en skylt i hissen står maxvikten: 300 kilo. Hon är trött men glad.'],
 [ch('q1', 'detail', 'Varför handlar Elin åt Lars?', ['Han har brutit armen.', 'Han har inte råd.', 'Han tycker inte om affären.', 'Han har ingen lista.'],
     'Han har brutit armen och kan inte bära tunga kassar.', 'ラーシュは{腕|うで}を{骨折|こっせつ}していて、{重|おも}い{袋|ふくろ}を{運|はこ}べないからです。'),
  ch('q2', 'usage', 'Varför jämför Elin literpriset?', ['För att se vilken förpackning som är billigast per liter', 'För att se hur tung mjölken är', 'För att se när mjölken blir gammal', 'För att se vilken mjölk Lars tycker om'],
     'Elin jämför literpriset och tar den stora förpackningen, för den är billigast per liter.', '「literpris」は1リットルあたりの{値段|ねだん}です。これを{比|くら}べると、{大|おお}きさの{違|ちが}うパックのどれがお{得|とく}かがわかります。'),
  tf('q3', 'inference', 'Lars vill helst inte be andra om hjälp.', True,
     '– Jag vill inte vara till besvär, säger han.', 'ラーシュは「{迷惑|めいわく}をかけたくない」と{言|い}っていて、できるだけ{自分|じぶん}でやりたいと{思|おも}っています。'),
  tf('q4', 'detail', 'Lars slutar raka sig när han har brutit armen.', False,
     '– Jag rakar mig varje morgon, även med en arm, säger han.', 'ラーシュは{片腕|かたうで}でも{毎朝|まいあさ}ひげを{剃|そ}っています。'),
  ch('q5', 'detail', 'Vad mäter Elin med måttsatsen?', ['Mjöl', 'Mjölk', 'Kaffe', 'Tomater'],
     'Hon hittar en gammal måttsats i lådan och mäter upp tre deciliter mjöl.', 'エリンは{引|ひ}き{出|だ}しにあった{古|ふる}い{計量|けいりょう}セットで、{小麦粉|こむぎこ}を3デシリットル{量|はか}ります。')])
conv = ('Ni pratar om att handla och om att hjälpa en granne eller en äldre person.',
 ['Jämför du kilopris och literpris när du handlar?', 'Har du hjälpt en granne någon gång? Med vad?',
  'Är det svårt för dig att be om hjälp? Varför?', 'Mäter man med deciliter i japanska recept?'])
v4(179, 'handla-at-en-granne', 'Handla åt en granne', '{近所|きんじょ}の{人|ひと}の{買|か}い{物|もの}をする',
   'Lär dig förstå vikt och pris per liter på förpackningar, och prata om att hjälpa någon som vill klara sig själv.',
   'パッケージに{書|か}かれた{重|おも}さやリットルあたりの{値段|ねだん}を{理解|りかい}し、{自分|じぶん}でやりたい{人|ひと}を{手伝|てつだ}うことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['handel', 'hemmet'])
