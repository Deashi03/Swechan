import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Varför händer det som händer?', [
 'Inom metafysiken finns en del som kallas ontologi. Den frågar vilka sorters saker som finns. Finns det bara fysiska ting, som stenar och träd, eller finns också siffror, tankar och värden på riktigt? Redan de gamla grekerna ställde sådana frågor.',
 'Demokritos trodde att allt består av mycket små beståndsdelar som inte kan delas. Aristoteles frågade i stället efter tingens väsen: vad är det som gör ett bord till ett bord, fast det kan ha olika färg och storlek? Många frågade också om världen alltid har funnits, eller om den har kommit till ur intet.',
 'En annan stor fråga är kausalitet, alltså sambandet mellan orsak och verkan. När vi ser att en boll träffar en annan boll och att den andra börjar rulla, säger vi att den första orsakade rörelsen. Ofta kan man följa en lång orsakskedja, där varje händelse leder till nästa, till exempel när man förklarar hur ett krig började.',
 'Men filosofen David Hume menade på 1700-talet att vi aldrig ser själva orsaken. Vi ser bara att två saker brukar komma efter varandra. Att solen har gått upp varje morgon betyder inte nödvändigtvis att den gör det i morgon. Enligt Hume är det en vana hos oss, inte en nödvändighet i naturen.',
 'Därför måste man skilja på orsak och tillfällighet. Om två saker händer samtidigt är det inte säkert att den ena har orsakat den andra. Med tidens gång har vetenskapen fått bättre sätt att pröva detta, men Humes fråga är fortfarande inte helt besvarad.',
 ], [
  ch('q1', 'usage', 'Vad frågar man inom ontologin?', ['Vilka sorters saker som finns', 'Hur man bygger ett bord', 'När solen går upp', 'Hur ett krig började'],
     'Den frågar vilka sorters saker som finns.', '{存在論|そんざいろん}は、どんな{種類|しゅるい}のものが{存在|そんざい}するのかを{問|と}います。'),
  ch('q2', 'detail', 'Vad trodde Demokritos att allt består av?', ['Mycket små beståndsdelar', 'Vatten och eld', 'Tankar och siffror', 'Ingenting'],
     'Demokritos trodde att allt består av mycket små beståndsdelar som inte kan delas.', 'デモクリトスは、すべては{分|わ}けることのできない{非常|ひじょう}に{小|ちい}さな{構成要素|こうせいようそ}からできていると{考|かんが}えました。'),
  tf('q3', 'detail', 'Hume menade att vi kan se själva orsaken när en sak orsakar en annan.', False,
     'Men filosofen David Hume menade på 1700-talet att vi aldrig ser själva orsaken.', 'ヒュームは、{私|わたし}たちは{原因|げんいん}そのものを{見|み}ることは{決|けっ}してないと{考|かんが}えました。'),
  ch('q4', 'inference', 'Vad är en tillfällighet enligt texten?', ['Två saker som händer samtidigt utan att den ena orsakar den andra', 'En lång orsakskedja', 'En nödvändighet i naturen', 'En vana hos människan'],
     'Om två saker händer samtidigt är det inte säkert att den ena har orsakat den andra.', '{二|ふた}つのことが{同時|どうじ}に{起|お}きても、{一方|いっぽう}がもう{一方|いっぽう}の{原因|げんいん}だとは{限|かぎ}りません。'),
  tf('q5', 'inference', 'Enligt Hume kan vi inte vara helt säkra på att solen går upp i morgon.', True,
     'Att solen har gått upp varje morgon betyder inte nödvändigtvis att den gör det i morgon.', '{太陽|たいよう}が{毎朝|まいあさ}{昇|のぼ}ってきたからといって、{明日|あした}も{必|かなら}ず{昇|のぼ}るとは{限|かぎ}りません。'),
 ])
conv = ('Ni pratar om orsaker, slump och nödvändighet.',
 ['Har du varit med om en tillfällighet som kändes som om den inte var en slump?', 'Håller du med Hume om att vi aldrig ser själva orsaken? Varför?', 'Tror du att världen kan ha kommit till ur intet?', 'Finns det ord på japanska för orsak och verkan som kommer från buddhismen?'])
fd(258, 'orsak-och-nodvandighet', 'Orsak och nödvändighet', '{原因|げんいん}と{必然性|ひつぜんせい}',
   'Lär dig tala om hur filosofer har tänkt om vad som finns och om sambandet mellan orsak och verkan. Du kan också förklara på svenska skillnaden mellan en orsak och en tillfällighet.',
   '{何|なに}が{存在|そんざい}するのか、{原因|げんいん}と{結果|けっか}はどうつながっているのかについて、{哲学者|てつがくしゃ}たちがどう{考|かんが}えてきたかを{話|はな}せるようになります。また、{原因|げんいん}と{偶然|ぐうぜん}の{一致|いっち}の{違|ちが}いを、スウェーデン{語|ご}で{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi'])
