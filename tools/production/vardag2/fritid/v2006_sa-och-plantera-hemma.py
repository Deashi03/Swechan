import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.stickling.1', defSv='En bit av en växt, till exempel en liten gren, som man sätter i vatten eller jord så att den får rötter och blir en ny planta.',
    defJa='{新|あたら}しい{苗|なえ}にするために、{水|みず}や{土|つち}に{挿|さ}して{根|ね}を{出|だ}させる、{植物|しょくぶつ}の{一部|いちぶ}（{小|ちい}さな{枝|えだ}など）。')

reading = ('Våren kommer till trädgården', [
 'Lena bor i ett gammalt hus med en liten trädgård. I mars köper hon några fröpåsar med tomater och blommor. Hon fyller små krukor med planteringsjord och sår fröna. Krukorna står i köket, där det är varmt och ljust. Att förodla inomhus är bra i Sverige, eftersom sommaren är kort.',
 'Efter några veckor har det kommit upp små gröna plantor. När de blir för stora för krukorna måste Lena omplantera dem i större krukor. Hennes granne Per ger henne också en stickling från en av sina blommor. Hon sätter den i ett glas vatten, och snart får den egna rötter.',
 'I maj åker Lena till en plantskola och köper sättpotatis. Hon och Per har byggt en pallkrage i trädgården. Med en spade gräver hon små hål och lägger potatisen i jorden.',
 'Lena vill gärna plantera tomaterna ute, men Per säger att hon ska vänta. – Här kan det komma frost ända till början av juni. En enda kall natt kan döda plantorna, säger han.',
 'På hösten planterar Lena lökar under det stora trädet. Det är svårt att tro att det ska komma blommor ur de små bruna lökarna. Men nästa vår blir det fullt av gula och röda blommor där.',
 ], [
  ch('q1', 'detail', 'Var står krukorna med fröna?', ['I köket', 'I trädgården', 'Hos Per', 'På plantskolan'],
     'Krukorna står i köket, där det är varmt och ljust.', '{植木鉢|うえきばち}は、{暖|あたた}かくて{明|あか}るい{台所|だいどころ}に{置|お}いてあります。'),
  ch('q2', 'usage', 'Varför måste Lena omplantera plantorna?', ['De har blivit för stora för krukorna', 'De har fått för mycket vatten', 'Per vill ha dem', 'Det har kommit frost'],
     'När de blir för stora för krukorna måste Lena omplantera dem i större krukor.', '{苗|なえ}が{鉢|はち}に{対|たい}して{大|おお}きくなりすぎたので、もっと{大|おお}きな{鉢|はち}に{植|う}え{替|か}えます。'),
  ch('q3', 'detail', 'Vad gör Lena med sticklingen från Per?', ['Hon sätter den i ett glas vatten', 'Hon sår den i en kruka', 'Hon äter den', 'Hon ger den till en plantskola'],
     'Hon sätter den i ett glas vatten, och snart får den egna rötter.', '{挿|さ}し{穂|ほ}をコップの{水|みず}に{挿|さ}すと、すぐに{根|ね}が{出|で}ます。'),
  tf('q4', 'inference', 'Per tycker att Lena ska plantera tomaterna ute i maj.', False,
     'Lena vill gärna plantera tomaterna ute, men Per säger att hon ska vänta.', 'ペールは、6{月|がつ}の{初|はじ}めまで{霜|しも}が{降|お}りることがあるので、{待|ま}つように{言|い}います。'),
  tf('q5', 'detail', 'Lena planterar lökar på hösten.', True,
     'På hösten planterar Lena lökar under det stora trädet.', '{秋|あき}に、レーナは{大|おお}きな{木|き}の{下|した}に{球根|きゅうこん}を{植|う}えます。'),
 ])
conv = ('Ni pratar om att odla växter hemma eller i en trädgård.',
 ['Har du odlat något själv? Vad var det?', 'Vad odlar man ofta på balkongen i Japan och i Sverige?', 'Varför tror du att många förodlar tomater i Sverige?', 'Har du fått eller gett bort en stickling någon gång?'])
v2(6, 'sa-och-plantera-hemma', 'Så och plantera', '{種|たね}まきと{植|う}えつけ',
   'Lär dig berätta hur du sår, förodlar och planterar växter, och förstå råd om när det är dags att sätta ut dem.',
   '{種|たね}をまき、{苗|なえ}を{育|そだ}てて{植|う}える{方法|ほうほう}を{話|はな}し、{外|そと}に{植|う}えるのに{時期|じき}についてのアドバイスがわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'trädgård', 'odling'])
