import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Tusen tranor', [
 'Aiko är på besök i Mias klass för att visa origami. Varje barn får ett ark papper i form av en kvadrat. – I origami använder vi varken sax eller lim, säger Aiko. Vi bara viker.',
 'Först viker alla papperet längs en diagonal, så att två hörn möts. – Dra med fingret längs kanten så att vecket blir tydligt, säger Aiko. Sedan får barnen öppna papperet igen, vända det och vika en gång till.',
 'Efter tjugo minuter har de flesta en papperstrana. Den är tredimensionell och kan stå på bänken. Aiko berättar att man i Japan viker tusen tranor till någon som är sjuk, som en önskan om att personen ska bli frisk.',
 'Mias lärare Lena visar sedan svenska pappersklipp. Hon viker ett papper tre gånger, ritar efter en mall och klipper ut små bitar. När hon öppnar papperet har det blivit en stjärna. Några pojkar viker hellre pappersflygplan.',
 'Nästa vecka blir det mer pyssel med papper: blommor av silkespapper och djur av papier-maché. Mia tar med sig sin trana hem.',
 'På vägen hem går Aiko och Mia förbi en antikaffär. I fönstret står en antik låda av papier-maché från Japan. – Den är över hundra år gammal, säger mannen i affären. Sådana antikviteter är ovanliga i Sverige. Mia tittar länge på lådan och sedan på sin egen trana.',
 ], [
 ch('q1', 'detail', 'Vad får varje barn av Aiko?', ['Ett ark papper', 'En sax', 'En mall', 'En färdig trana'],
    'Varje barn får ett ark papper i form av en kvadrat.', '{子|こ}どもたちは{正方形|せいほうけい}の{紙|かみ}を{一枚|いちまい}ずつもらいます。'),
 ch('q2', 'usage', 'Vad använder man inte i origami?', ['Sax och lim', 'Papper', 'Händerna', 'Veck'],
    'I origami använder vi varken sax eller lim, säger Aiko.', '{折|お}り{紙|がみ}では、はさみものりも{使|つか}いません。'),
 ch('q3', 'cause', 'Varför viker man tusen tranor i Japan?', ['Som en önskan om att en sjuk person ska bli frisk', 'För att sälja dem på en marknad', 'För att öva inför ett prov', 'För att dekorera klassrummet till jul'],
    'Aiko berättar att man i Japan viker tusen tranor till någon som är sjuk, som en önskan om att personen ska bli frisk.', '{病気|びょうき}の{人|ひと}が{元気|げんき}になるようにという{願|ねが}いをこめて{折|お}ります。'),
 tf('q4', 'detail', 'Lena klipper i papperet när hon gör pappersklipp.', True,
    'Hon viker ett papper tre gånger, ritar efter en mall och klipper ut små bitar.', '{紙|かみ}を{折|お}って、{型紙|かたがみ}のとおりにかいて{切|き}り{抜|ぬ}きます。'),
 tf('q5', 'inference', 'Lådan i antikaffären är ny.', False,
    '– Den är över hundra år gammal, säger mannen i affären.', 'その{箱|はこ}は{百年|ひゃくねん}{以上|いじょう}{前|まえ}のもので、{新|あたら}しくありません。'),
 ])
conv = ('Ni pratar om origami och om att göra saker av papper.',
 ['Vilka figurer kan du vika? Kan du förklara hur man gör?', 'Har du vikt tusen tranor någon gång, eller varit med när andra har gjort det?', 'Vad gjorde du av papper i skolan?', 'Hur skulle du förklara origami för en svensk som aldrig har provat?'])
v3(131, 'origami-och-papperskonst', 'Origami och papperskonst', '{折|お}り{紙|がみ}とペーパークラフト',
   'Du lär dig att förklara på svenska hur man viker en figur steg för steg, och att tala om vad man mer kan göra av papper: klippa, forma och dekorera.',
   '{紙|かみ}を{折|お}って{形|かたち}を{作|つく}る{手順|てじゅん}を、スウェーデン{語|ご}で{一|ひと}つずつ{説明|せつめい}できるようになります。{切|き}る・{形|かたち}を{作|つく}る・{飾|かざ}るなど、{紙|かみ}でできるほかのことについても{話|はな}せます。',
   'B1', reading, conv, tags=['hobby', 'hantverk', 'papper'])
