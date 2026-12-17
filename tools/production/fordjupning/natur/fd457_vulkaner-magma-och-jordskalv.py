import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett land med vulkaner och skalv', [
 'Japan är ett vulkaniskt land. Det finns över hundra aktiva vulkaner, och marken skakar ofta. Båda sakerna beror på att flera tektoniska plattor möts runt landet.',
 'Djupt nere i jorden smälter sten och blir magma. Magman är lättare än stenen runt omkring och stiger därför långsamt uppåt. Under en vulkan samlas den i en magmakammare, några kilometer under ytan. När det kommer mer magma blir trycket större, och till slut kan magman ta sig upp. När den kommer ut på ytan kallas den lava.',
 'Lava rinner oftast så långsamt att människor hinner gå därifrån. Mycket farligare är ett pyroklastiskt flöde, ett moln av het aska, gas och sten som åker nerför vulkanen i över 100 kilometer i timmen. År 1991 dog 43 människor av ett sådant flöde vid vulkanen Unzen i Kyushu, bland dem tre vulkanologer. Vulkanologer mäter hur marken rör sig och vilka gaser som kommer ut, så att de kan varna människor i tid.',
 'Jordbävningar mäter man med en seismograf, en maskin som visar hur marken skakar som en vågig linje. Hur stor en jordbävning är anges med ett tal som kallas magnitud. När magnituden ökar med ett, blir energin ungefär 30 gånger större. Efter ett stort skalv kommer ofta efterskalv i flera dagar eller veckor.',
 'Eftersom marken skakar så ofta, har Japan hårda regler för hur man ska bygga. Nya hus, skolor och broar ska vara jordbävningssäkra. En del höga hus står på något mjukt som tar upp rörelsen, så att huset inte skakar så mycket.'],
 [ch('q1', 'detail', 'Vad kallas magma när den kommer ut på ytan?', ['Lava', 'Magmakammare', 'Aska', 'Efterskalv'],
     'När den kommer ut på ytan kallas den lava.', 'マグマが{地表|ちひょう}に{出|で}ると「lava（{溶岩|ようがん}）」と{呼|よ}ばれます。'),
  tf('q2', 'inference', 'Ett pyroklastiskt flöde är oftast farligare än lava.', True,
     'Mycket farligare är ett pyroklastiskt flöde, ett moln av het aska, gas och sten som åker nerför vulkanen i över 100 kilometer i timmen.', '{火砕流|かさいりゅう}は{時速|じそく}100キロ{以上|いじょう}で{流|なが}れるので、{溶岩|ようがん}よりずっと{危険|きけん}です。'),
  ch('q3', 'usage', 'Vad visar en seismograf?', ['Hur marken skakar', 'Hur varm lavan är', 'Var magman finns', 'Hur många vulkaner det finns'],
     'Jordbävningar mäter man med en seismograf, en maskin som visar hur marken skakar som en vågig linje.', '{地震計|じしんけい}は、{地面|じめん}の{揺|ゆ}れを{波|なみ}のような{線|せん}で{示|しめ}す{機械|きかい}です。'),
  ch('q4', 'detail', 'Hur mycket större blir energin när magnituden ökar med ett?', ['Ungefär 30 gånger', 'Ungefär 2 gånger', 'Ungefär 10 gånger', 'Ungefär 100 gånger'],
     'När magnituden ökar med ett, blir energin ungefär 30 gånger större.', 'マグニチュードが1{上|あ}がると、エネルギーは{約|やく}30{倍|ばい}になります。'),
  tf('q5', 'detail', 'I Japan finns det inga regler för hur man bygger hus.', False,
     'Eftersom marken skakar så ofta, har Japan hårda regler för hur man ska bygga.', '{地震|じしん}が{多|おお}いので、{日本|にほん}には{建物|たてもの}の{建|た}て{方|かた}について{厳|きび}しい{基準|きじゅん}があります。')])
conv = ('Ni pratar om vulkaner och jordbävningar.',
 ['Har du sett en aktiv vulkan? Vilken?', 'Vad gör du när du känner ett skalv eller ett efterskalv?',
  'Skulle du vilja arbeta som vulkanolog? Varför eller varför inte?', 'Vad tycker du att man ska lära sig i skolan om jordbävningar?'])
F = [('Japan har 111 aktiva vulkaner enligt Japans meteorologiska myndighet.', 'Japan Meteorological Agency, ”Active volcanoes in Japan”', 'aldrig'),
     ('Ett pyroklastiskt flöde vid Unzen den 3 juni 1991 dödade 43 människor, bland dem vulkanologerna Katia och Maurice Krafft och Harry Glicken.', 'Encyclopaedia Britannica, ”Unzen”', 'aldrig'),
     ('När magnituden ökar med en enhet frigörs ungefär 32 gånger mer energi.', 'USGS, ”Earthquake Magnitude, Energy Release, and Shaking Intensity”', 'aldrig')]
fd(457, 'vulkaner-magma-och-jordskalv', 'Vulkaner, magma och jordskalv', '{火山|かざん}、マグマ、{地震|じしん}',
   'Lär dig förklara hur vulkanutbrott och jordbävningar går till, hur man mäter dem och hur människor skyddar sig.',
   '{火山|かざん}の{噴火|ふんか}や{地震|じしん}がどのように{起|お}こるか、それをどう{測|はか}るか、そして{人々|ひとびと}がどう{身|み}を{守|まも}っているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'vulkaner'], factSources=F)
