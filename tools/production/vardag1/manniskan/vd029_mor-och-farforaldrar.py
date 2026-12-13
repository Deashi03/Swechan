import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.skämma-bort.1', examples=[{'sv': 'Farmor skämmer bort barnbarnen med glass.', 'ja': '{祖母|そぼ}はアイスで{孫|まご}たちを{甘|あま}やかします。'}])
reading = ('Fyra generationer', [
 'Sara har bara en av sina farföräldrar kvar: farmor, som bor i Skåne. Hennes morföräldrar bor i Dalarna. Sara har många kusiner, så både farmor och morfar har massor av barnbarn.',
 'Morfar har haft pension i många år, och han har mycket tid. Han är ofta barnvakt åt Saras barn när de hälsar på. Han skämmer bort dem med glass och sagor. – Det är morfars uppgift, säger mormor och skrattar.',
 'När mormor fyllde åttio samlades fyra generationer: mormor, Saras mamma, Sara och Saras barn. För barnen är mormor en gammelmormor, och de är hennes barnbarnsbarn.',
 'Saras man Per har också berättat om sin släkt. Hans farfar, alltså barnens gammelfarfar, var fiskare. Han dog för länge sedan, men barnen tycker om att höra berättelser om honom och titta på gamla foton.',
 'På kvällen satt alla tillsammans vid ett långt bord. De yngsta ville titta på mobilen, och de äldsta ville spela kort. Till sist spelade alla kort.'],
 [ch('q1', 'detail', 'Var bor Saras morföräldrar?', ['I Dalarna', 'I Skåne', 'I Stockholm', 'I Norge'],
     'Hennes morföräldrar bor i Dalarna.', 'サラの{母方|ははかた}の{祖父母|そふぼ}はダーラナに{住|す}んでいます。'),
  ch('q2', 'detail', 'Vad ger morfar barnen när han skämmer bort dem?', ['Glass och sagor', 'Pengar', 'Nya kläder', 'Spel'],
     'Han skämmer bort dem med glass och sagor.', 'おじいさんはアイスやお{話|はなし}で{子|こ}どもたちを{甘|あま}やかします。'),
  tf('q3', 'usage', 'Saras barn är mormors barnbarnsbarn.', True,
     'För barnen är mormor en gammelmormor, och de är hennes barnbarnsbarn.', 'サラの{子|こ}どもたちにとっておばあさんは「gammelmormor（{曽祖母|そうそぼ}）」で、{子|こ}どもたちはおばあさんの「barnbarnsbarn（ひ{孫|まご}）」です。'),
  ch('q4', 'detail', 'Vad arbetade barnens gammelfarfar med?', ['Han var fiskare', 'Han var lärare', 'Han var barnvakt', 'Han var läkare'],
     'Hans farfar, alltså barnens gammelfarfar, var fiskare.', '{子|こ}どもたちの{曽祖父|そうそふ}は{漁師|りょうし}でした。'),
  tf('q5', 'inference', 'De yngsta och de äldsta ville göra olika saker på kvällen.', True,
     'De yngsta ville titta på mobilen, och de äldsta ville spela kort.', 'いちばん{若|わか}い{人|ひと}たちは{携帯電話|けいたいでんわ}を{見|み}たがり、いちばん{年上|としうえ}の{人|ひと}たちはトランプをしたがりました。')])
conv = ('Ni pratar om mor- och farföräldrar och om släkten.',
 ['Var bor dina mor- och farföräldrar?', 'Vad gjorde du med dem när du var barn?', 'Skämde de bort dig? Hur?', 'Vet du något om dina gammelfarföräldrar?'])
vd(29, 'mor-och-farforaldrar', 'Mor- och farföräldrar', '{祖父母|そふぼ}',
   'Lär dig prata om mor- och farföräldrar, flera generationer i släkten och vad äldre och yngre gör tillsammans.',
   '{祖父母|そふぼ}や{親戚|しんせき}の{何世代|なんせだい}もの{人|ひと}たちについて、またお{年寄|としよ}りと{若|わか}い{人|ひと}がいっしょにすることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'släkt'])
