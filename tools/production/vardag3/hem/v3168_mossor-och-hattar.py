import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Lådan med mössor och hattar', [
 'Det är april, och Ingrid städar i hallen. Längst upp i garderoben står en stor låda med mössor och hattar. Hon tar ner den och lägger allt på golvet.',
 'Först hittar hon vintersakerna. Där ligger sonen Oskars gamla röda toppluva med en stor tofs. Där ligger också en tjock luva med öronlappar som hon själv har haft när det var minus tjugo grader. – Den här var bra i januari, tänker hon.',
 'Längre ner i lådan ligger sommarsakerna. Hon hittar Oskars lilla blå solhatt och sin mans gamla stråhatt. Han har den alltid när han jobbar i trädgården. – Utan hatten får jag solsting, brukar han säga.',
 'Ingrid sorterar allt. Vinterns mössor lägger hon tillbaka i lådan. Hattarna för sommaren hänger hon på krokar i hallen, så att de är lätta att ta.',
 'På kvällen går familjen ut. Det är fortfarande lite kallt, så Oskar sätter på sig toppluvan igen. På dörren till restaurangen står en liten skylt: ”Ta gärna av dig din huvudbonad.” Oskar tar av sig mössan och skrattar. – Nu får den vila till nästa vinter.'],
 [ch('q1', 'detail', 'Vad har Oskars toppluva överst?', ['En stor tofs', 'Öronlappar', 'En liten skylt', 'Ett blått band'],
     'Där ligger sonen Oskars gamla röda toppluva med en stor tofs.', 'オスカルの{赤|あか}いニット{帽|ぼう}には{大|おお}きなぽんぽんがついています。'),
  tf('q2', 'detail', 'Ingrids man har stråhatt när han jobbar i trädgården.', True,
     'Han har den alltid när han jobbar i trädgården.', '{夫|おっと}は{庭仕事|にわしごと}のとき、いつも{麦|むぎ}わら{帽子|ぼうし}をかぶっています。'),
  ch('q3', 'inference', 'Varför vill Ingrids man ha hatt i solen?', ['Han vill inte få solsting.', 'Han tycker att det är kallt.', 'Han har öronlappar.', 'Han ska gå på restaurang.'],
     '– Utan hatten får jag solsting, brukar han säga.', '{帽子|ぼうし}がないと{日射病|にっしゃびょう}になるので、かぶっています。'),
  ch('q4', 'usage', 'Vad betyder ”huvudbonad” på skylten?', ['Allt som man har på huvudet', 'Bara hattar för sommaren', 'Ett slags jacka', 'Ett hår som man har samlat'],
     '”Ta gärna av dig din huvudbonad.”', '「huvudbonad」は、{帽子|ぼうし}など{頭|あたま}にかぶるもの{全部|ぜんぶ}を{表|あらわ}す{少|すこ}し{改|あらた}まった{言葉|ことば}です。'),
  tf('q5', 'inference', 'Det är varmt ute på kvällen.', False,
     'Det är fortfarande lite kallt, så Oskar sätter på sig toppluvan igen.', 'まだ{少|すこ}し{寒|さむ}いので、オスカルはまたニット{帽|ぼう}をかぶります。')])
conv = ('Ni pratar om mössor, hattar och väder.',
 ['Vad har du på huvudet på vintern och på sommaren?', 'Är det vanligt att ha hatt i Japan? När?', 'Hur skyddar man sig mot solen i Japan och i Sverige?', 'Har du en mössa eller hatt som du tycker extra mycket om?'])
v3(168, 'mossor-och-hattar', 'Mössor och hattar', 'ニット{帽|ぼう}とハット',
   'Lär dig prata om olika slags mössor och hattar, säga vad du har på huvudet i kallt och varmt väder och förstå när man ska ta av sig hatten.',
   'いろいろな{帽子|ぼうし}について{話|はな}し、{寒|さむ}いときや{暑|あつ}いときに{何|なに}をかぶるかを{言|い}い、いつ{帽子|ぼうし}を{取|と}るべきかが{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'väder'])
