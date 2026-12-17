import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Sara flyttar till ett kollektiv', [
 'Sara har bott i en liten hyresrätt i fem år. Nu ska hon flytta till ett kollektiv med tre vänner. – Jag vill inte bo ensam längre, säger hon till sin kollega Johan.',
 'Johan bor själv i en bostadsrätt. – Vi som bor i huset äger det tillsammans, berättar han. Varje månad betalar jag pengar till föreningen för huset. Hans föräldrar bor i en villa med äganderätt. De äger både huset och marken.',
 '– Det finns många olika boendeformer i Sverige, säger Sara. Men i ett kollektiv delar man kök, och då måste man vara bra på att städa!',
 'På kvällen packar Sara köket. Kläder och böcker lägger hon i stora plastlådor med lock. Mjöl, socker och kaffe får vara kvar i sina förvaringsburkar.',
 'Sist tar hon fram alla plastburkar med mat från frysen. En burk har inget skruvlock, så hon lägger den överst i en låda. – Den äter vi i morgon, när vi har flyttat in, tänker hon.'],
 [ch('q1', 'detail', 'Var har Sara bott i fem år?', ['I en liten hyresrätt', 'I en bostadsrätt', 'I en villa', 'I ett kollektiv'],
     'Sara har bott i en liten hyresrätt i fem år.', 'サラは{小|ちい}さな{賃貸|ちんたい}アパートに5{年|ねん}{住|す}んでいます。'),
  tf('q2', 'detail', 'Johans föräldrar äger både huset och marken.', True,
     'De äger både huset och marken.', 'ヨハンの{両親|りょうしん}は{家|いえ}と{土地|とち}の{両方|りょうほう}を{所有|しょゆう}しています。'),
  ch('q3', 'usage', 'Vad betyder det att man bor i ett kollektiv?', ['Flera personer som inte är familj bor tillsammans.', 'Man äger huset helt själv.', 'Man bor ensam i en liten lägenhet.', 'Man bor hos sina föräldrar.'],
     'Men i ett kollektiv delar man kök, och då måste man vara bra på att städa!', '「kollektiv」は{家族|かぞく}ではない{人|ひと}たちが{一緒|いっしょ}に{住|す}み、{台所|だいどころ}を{共有|きょうゆう}する{住|す}まいです。'),
  tf('q4', 'inference', 'Sara tycker att det är tråkigt att bo ensam.', True,
     '– Jag vill inte bo ensam längre, säger hon till sin kollega Johan.', 'サラはもう{一人|ひとり}で{住|す}みたくないと{言|い}っているので、{一人暮|ひとりぐ}らしが{好|す}きではないと{分|わ}かります。'),
  ch('q5', 'inference', 'Varför lägger Sara en burk överst i en låda?', ['Den har inget lock och kan inte ligga under annat.', 'Den är tom.', 'Den är av glas.', 'Den ska till Johan.'],
     'En burk har inget skruvlock, så hon lägger den överst i en låda.', 'ねじぶたがない{容器|ようき}なので、こぼれないように{箱|はこ}のいちばん{上|うえ}に{置|お}きます。')])
conv = ('Ni pratar om olika sätt att bo och om att flytta.',
 ['Vilken boendeform har du nu? Vill du byta?', 'Skulle du vilja bo i ett kollektiv? Varför eller varför inte?', 'Är det vanligt att äga sin bostad i Japan?', 'Hur packar du när du flyttar?'])
v3(94, 'boendeformer-och-forvaring', 'Boendeformer och förvaring', '{住居形態|じゅうきょけいたい}と{収納|しゅうのう}',
   'Lär dig berätta om du hyr eller äger din bostad, förklara de svenska boendeformerna och prata om hur du förvarar saker när du flyttar.',
   '{住|す}まいを{借|か}りているか{所有|しょゆう}しているかを{話|はな}し、スウェーデンの{住居形態|じゅうきょけいたい}を{説明|せつめい}して、{引|ひ}っ{越|こ}しのときの{物|もの}のしまい{方|かた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hemmet', 'boende'])
