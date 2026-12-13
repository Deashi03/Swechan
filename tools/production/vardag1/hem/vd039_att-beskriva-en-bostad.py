import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Två lägenheter', [
 'Eriks syster vill byta lägenhet. Hon har hittat två lägenheter på internet och frågar Aiko och Erik vad de tycker.',
 'Den första lägenheten ligger centralt, nära affärer och bussar. Den är gammal och charmig, med högt i tak. Men den är sliten, och det kommer in kall luft vid fönstren. Gatan utanför har mycket trafik.',
 'Den andra är nybyggd och ligger en bit utanför stan. Den är modern, ljus och rymlig, och balkongen har sol hela dagen. Alla i huset har en stor gemensam gård med en grill.',
 '– Den gamla är mysig, säger Aiko. Men man måste renovera badrummet. – Den nya är tråkig, säger systern. Men den gamla är för trång för mig och min hund.',
 'Erik tycker att läget är viktigast. – Du jobbar i centrum. Det tar en timme att åka dit från den nya lägenheten.',
 'Systern tänker länge. Till slut väljer hon den nya. – Jag vill ha plats och sol. Mysigt kan jag göra det själv!'],
 [ch('q1', 'detail', 'Var ligger den första lägenheten?', ['Centralt, nära affärer och bussar', 'En bit utanför stan', 'Vid havet', 'På landet'],
     'Den första lägenheten ligger centralt, nära affärer och bussar.', '{一|ひと}つ{目|め}のアパートは{中心部|ちゅうしんぶ}にあって、{店|みせ}やバスが{近|ちか}いです。'),
  ch('q2', 'detail', 'Vad är problemet med den gamla lägenheten?', ['Den är sliten.', 'Den är för modern.', 'Den har ingen balkong.', 'Den ligger för långt bort.'],
     'Men den är sliten, och det kommer in kall luft vid fönstren.', '{古|ふる}びていて、{窓|まど}から{冷|つめ}たい{空気|くうき}が{入|はい}ってきます。'),
  tf('q3', 'usage', 'Systern har gården vid den nya lägenheten helt för sig själv.', False,
     'Alla i huset har en stor gemensam gård med en grill.', '{庭|にわ}は{共有|きょうゆう}なので、{建物|たてもの}に{住|す}む{人|ひと}みんなで{使|つか}います。'),
  ch('q4', 'inference', 'Varför tycker Erik att läget är viktigast?', ['Systern jobbar i centrum.', 'Han tycker inte om nya hus.', 'Den nya är för dyr.', 'Han vill bo nära systern.'],
     'Det tar en timme att åka dit från den nya lägenheten.', 'お{姉|ねえ}さんは{中心部|ちゅうしんぶ}で{働|はたら}いていて、{新|あたら}しいアパートからは1{時間|じかん}かかるからです。'),
  tf('q5', 'inference', 'Systern väljer den lägenhet som har mer plats.', True,
     'Jag vill ha plats och sol.', '{広|ひろ}くて{日当|ひあ}たりのいい{新|あたら}しいほうを{選|えら}びました。')])
conv = ('Ni pratar om hur man beskriver en bostad: stor eller liten, gammal eller ny, läget och vad som gör ett hem mysigt.',
 ['Beskriv din bostad med fem ord.', 'Vad är viktigast för dig: läge, storlek eller pris?',
  'Vad gör ett hem mysigt, tycker du?', 'Skulle du hellre bo i något gammalt och charmigt eller nytt och modernt?'])
vd(39, 'att-beskriva-en-bostad', 'Att beskriva en bostad', '{住|す}まいを{説明|せつめい}する',
   'Lär dig beskriva en bostad och jämföra två lägenheter: storlek, skick, stil och läge.',
   '{住|す}まいを{説明|せつめい}し、{広|ひろ}さ、{状態|じょうたい}、スタイル、{場所|ばしょ}について{二|ふた}つのアパートを{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['hemmet', 'boende'])
