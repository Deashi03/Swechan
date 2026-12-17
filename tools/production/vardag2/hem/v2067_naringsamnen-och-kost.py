import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Vad finns i maten?', [
 'Mia har fått en uppgift i skolan om kost och hälsa. På kvällen sitter hon vid köksbordet med Erik och läser på förpackningarna.',
 '– Här står det hur mycket kolhydrater som finns i pastan, säger Mia. Det är mycket! – Ja, kolhydrater ger kroppen energi, säger Erik. Därför orkar man springa efter en tallrik pasta.',
 'Sedan tittar de på brödet. Det är bakat av fullkorn och har mycket fiber. – Fiber är bra för magen, och man blir mätt länge, säger Erik.',
 'Mia skriver också om vitaminer och mineraler. Apelsiner har mycket vitamin C, och i kött och bönor finns järn, ett mineral som blodet behöver.',
 'Aiko kommer in i köket. – Japansk mat brukar vara hälsosam, säger hon. Mycket fisk, ris och grönsaker. Men den kan ha ganska mycket salt.',
 'Mia läser att Livsmedelsverket, myndigheten för livsmedel, ger råd om vad man ska äta. Hon skriver: ”Det är inte farligt att äta något onyttigt ibland. Det viktiga är att maten ger kroppen den näring den behöver.” – Bra skrivet, säger Erik.',
 ], [
  ch('q1', 'detail', 'Vad ger kroppen energi, enligt Erik?', ['Kolhydrater', 'Fiber', 'Salt', 'Vitamin C'],
     '– Ja, kolhydrater ger kroppen energi, säger Erik.', 'エリックによると、{体|からだ}にエネルギーを{与|あた}えるのは{炭水化物|たんすいかぶつ}です。'),
  tf('q2', 'detail', 'Brödet har lite fiber.', False,
     'Det är bakat av fullkorn och har mycket fiber.', 'パンは{全粒粉|ぜんりゅうふん}でできていて、{食物繊維|しょくもつせんい}がたくさんあります。'),
  ch('q3', 'usage', 'Vad är järn?', ['Ett mineral', 'Ett vitamin', 'En kolhydrat', 'En sorts fiber'],
     'Apelsiner har mycket vitamin C, och i kött och bönor finns järn, ett mineral som blodet behöver.', '{鉄|てつ}は{血液|けつえき}に{必要|ひつよう}なミネラルです。'),
  ch('q4', 'inference', 'Vad tycker Aiko om japansk mat?', ['Den är oftast hälsosam men kan ha mycket salt.', 'Den är alltid onyttig.', 'Den har inga grönsaker.', 'Den har för mycket socker.'],
     'Men den kan ha ganska mycket salt.', 'アイコは、{日本|にほん}の{料理|りょうり}はたいてい{健康的|けんこうてき}だが、{塩|しお}がかなり{多|おお}いこともあると{言|い}っています。'),
  tf('q5', 'inference', 'Mia skriver att man aldrig får äta något onyttigt.', False,
     '”Det är inte farligt att äta något onyttigt ibland.', 'ミアは、ときどき{体|からだ}に{悪|わる}いものを{食|た}べても{問題|もんだい}はないと{書|か}いています。'),
 ])
conv = ('Ni pratar om vad ni äter och om vad som är hälsosamt.',
 ['Vad äter du till frukost? Är det hälsosamt?', 'Läser du på förpackningarna när du handlar?', 'Vilken onyttig mat tycker du mest om?', 'Vad är skillnaden mellan japansk och svensk kost, tycker du?'])
v2(67, 'naringsamnen-och-kost', 'Näringsämnen i maten', '{食|た}べ{物|もの}の{栄養素|えいようそ}',
   'Lär dig prata om vad maten innehåller och vad kroppen behöver, och förstå vad som står på förpackningar i affären.',
   '{食|た}べ{物|もの}に{何|なに}が{含|ふく}まれ、{体|からだ}が{何|なに}を{必要|ひつよう}としているかを{話|はな}し、お{店|みせ}のパッケージに{書|か}かれていることを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'hälsa'])
