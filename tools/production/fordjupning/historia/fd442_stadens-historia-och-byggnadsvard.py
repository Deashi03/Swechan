import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur städerna växte och hur vi skyddar dem', [
 'Förr kunde en ort inte bara bestämma sig för att bli stad. Den behövde ett stadsprivilegium, ett beslut från kungen som gav rätt att ha handel och marknader. Göteborg fick sina stadsprivilegier 1621. Staden fick också en stark befästning med bastioner, delar av muren som stack ut som spetsar, så att soldaterna kunde skjuta åt flera håll.',
 'Innan muren revs på 1800-talet fick inte alla plats inne i staden. Därför växte det upp förstäder utanför muren, där fattigare människor ofta bodde. En del av dagens innerstad i Göteborg var från början en sådan förstad.',
 'Den största faran för städerna var elden. De flesta hus var av trä, och en stadsbrand kunde förstöra en stor del av staden på en natt. När man byggde upp staden igen gjorde man därför ofta breda esplanader med träd, som skulle stoppa elden så att den inte spred sig. Efter en stor brand i Umeå 1888 planterade man björkar längs de nya, breda gatorna.',
 'I dag vill vi spara de hus som finns kvar. Arbetet med att ta hand om och laga gamla hus, så att deras historia inte försvinner, kallas byggnadsvård. De viktigaste husen kan bli byggnadsminnen, och då skyddas de enligt lag. Kommunen kan också göra ett hus k-märkt i sin plan, så att ägaren inte får riva det eller ändra det mycket.',
 'Den som vill renovera ett kulturhistoriskt hus kan få hjälp av en byggnadsantikvarie. Hon eller han undersöker huset och ger råd om material och metoder. Ofta är rådet att laga i stället för att byta, eftersom det gamla är en del av husets värde.'],
 [ch('q1', 'detail', 'Vad gav ett stadsprivilegium en ort rätt till?', ['Att ha handel och marknader', 'Att bygga en mur', 'Att välja en egen kung', 'Att slippa betala skatt'],
     'Den behövde ett stadsprivilegium, ett beslut från kungen som gav rätt att ha handel och marknader.', '{都市特権|としとっけん}とは、{商売|しょうばい}や{市場|いちば}を{開|ひら}く{権利|けんり}を{与|あた}える{王|おう}の{決定|けってい}でした。'),
  tf('q2', 'detail', 'Alla delar av dagens innerstad i Göteborg låg från början innanför muren.', False,
     'En del av dagens innerstad i Göteborg var från början en sådan förstad.', '{今|いま}のヨーテボリの{中心部|ちゅうしんぶ}の{一部|いちぶ}は、もともと{城壁|じょうへき}の{外|そと}にできた{町|まち}でした。'),
  ch('q3', 'inference', 'Varför gjorde man breda esplanader efter en stadsbrand?', ['För att elden inte skulle sprida sig', 'För att få plats med fler hus', 'För att soldaterna skulle kunna marschera', 'För att kungen ville det'],
     'När man byggde upp staden igen gjorde man därför ofta breda esplanader med träd, som skulle stoppa elden så att den inte spred sig.', '{町|まち}を{建|た}て{直|なお}すとき、{火|ひ}が{広|ひろ}がらないように、{木|き}の{並|なら}んだ{広|ひろ}い{大通|おおどお}りを{作|つく}りました。'),
  ch('q4', 'usage', 'Vad betyder det att ett hus är k-märkt?', ['Ägaren får inte riva det eller ändra det mycket', 'Huset är till salu', 'Huset är byggt av tegel', 'Huset ägs av kungen'],
     'Kommunen kan också göra ett hus k-märkt i sin plan, så att ägaren inte får riva det eller ändra det mycket.', '{市|し}が{家|いえ}を{保護指定|ほごしてい}すると、{持|も}ち{主|ぬし}はそれを{取|と}り{壊|こわ}したり、{大|おお}きく{変|か}えたりできません。'),
  tf('q5', 'inference', 'En byggnadsantikvarie tycker ofta att man ska byta gamla delar mot nya.', False,
     'Ofta är rådet att laga i stället för att byta, eftersom det gamla är en del av husets värde.', '{古|ふる}いものも{家|いえ}の{価値|かち}の{一部|いちぶ}なので、{取|と}り{替|か}えるより{修理|しゅうり}するように{勧|すす}めることが{多|おお}いです。')])
conv = ('Ni pratar om gamla städer och om att spara gamla hus.',
 ['Finns det en gammal stadsdel som du tycker om? Varför?', 'Ska man få riva ett gammalt hus om ägaren vill det? Varför eller varför inte?',
  'Har stora bränder förändrat städer i Japan också?', 'Vad tycker du är viktigast när man renoverar ett gammalt hus?'])
fd(442, 'stadens-historia-och-byggnadsvard', 'Stadens historia och byggnadsvård', '{都市|とし}の{歴史|れきし}と{建築保存|けんちくほぞん}',
   'Lär dig förklara hur svenska städer fick sina rättigheter, sina murar och sina breda gator. Du kan också beskriva hur man i dag skyddar gamla hus och vem som hjälper till när de ska renoveras.',
   'スウェーデンの{都市|とし}がどのように{権利|けんり}や{城壁|じょうへき}、{広|ひろ}い{通|とお}りを{持|も}つようになったかを{説明|せつめい}できるようになります。また、{今|いま}{古|ふる}い{建物|たてもの}をどのように{守|まも}り、{修理|しゅうり}するときに{誰|だれ}が{手伝|てつだ}うかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'städer', 'byggnadsvård'])
