import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
reading = ('Vad finns inne i en atom?', [
 'Allt omkring oss består av atomer. En atom är en mycket liten partikel. Den är så liten att man inte kan se den med ögonen. I en enda droppe vatten finns det fler atomer än det finns människor på jorden.',
 'I mitten av atomen finns atomkärnan. Den är mycket mindre än hela atomen, men nästan all massa finns där. I kärnan finns två sorters partiklar: protoner och neutroner. De väger ungefär lika mycket.',
 'Runt kärnan rör sig elektroner. En elektron är mycket lättare än en proton. Protoner och elektroner har laddning. En proton har positiv laddning, och en elektron har negativ laddning. En neutron har ingen laddning alls. Partiklar med olika laddning dras till varandra. Därför stannar elektronerna nära kärnan.',
 'En atom har oftast lika många elektroner som protoner. Då är den positiva och den negativa laddningen lika stora, och atomen är neutral. Om atomen får en elektron till, blir den negativ.',
 'Antalet protoner bestämmer vilken sorts atom det är. Alla atomer med åtta protoner är syre, och alla atomer med 26 protoner är järn. Ett ämne som bara har en sorts atomer kallas ett grundämne. Guld, järn och syre är grundämnen. Vatten är inget grundämne, eftersom det har två sorters atomer.'],
 [ch('q1', 'detail', 'Var finns nästan all massa i en atom?', ['I atomkärnan', 'I elektronerna', 'Runt kärnan', 'Mellan atomerna'],
     'Den är mycket mindre än hela atomen, men nästan all massa finns där.', '{原子核|げんしかく}は{原子|げんし}{全体|ぜんたい}よりずっと{小|ちい}さいですが、{質量|しつりょう}のほとんどがそこにあります。'),
  tf('q2', 'detail', 'En neutron har negativ laddning.', False,
     'En neutron har ingen laddning alls.', '{中性子|ちゅうせいし}には{電荷|でんか}がまったくありません。'),
  tf('q3', 'inference', 'En atom med åtta protoner och åtta elektroner är neutral.', True,
     'Då är den positiva och den negativa laddningen lika stora, och atomen är neutral.', '{陽子|ようし}と{電子|でんし}の{数|かず}が{同|おな}じなら、プラスとマイナスの{電荷|でんか}が{同|おな}じ{大|おお}きさなので、{原子|げんし}は{中性|ちゅうせい}です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Guld är ett …, eftersom det bara har en sorts atomer.”', ['grundämne', 'elektron', 'laddning', 'neutron'],
     'Ett ämne som bara har en sorts atomer kallas ett grundämne.', '1{種類|しゅるい}の{原子|げんし}だけでできている{物質|ぶっしつ}を「grundämne（{元素|げんそ}）」と{呼|よ}びます。'),
  ch('q5', 'inference', 'Varför stannar elektronerna nära kärnan?', ['Elektroner och protoner har olika laddning', 'Elektroner har ingen laddning', 'Elektroner är tyngre än protoner', 'Kärnan har inga protoner'],
     'Partiklar med olika laddning dras till varandra.', '{違|ちが}う{電荷|でんか}を{持|も}つ{粒子|りゅうし}は{引|ひ}き{合|あ}います。{電子|でんし}はマイナス、{原子核|げんしかく}の{陽子|ようし}はプラスなので、{電子|でんし}は{原子核|げんしかく}の{近|ちか}くにとどまります。')])
conv = ('Ni pratar om atomer: hur små de är, vad de består av och vilka grundämnen ni känner till.',
 ['Hur skulle du förklara för ett barn vad en atom är?', 'Vilka grundämnen känner du till från vardagen?',
  'Varför tror du att man inte kan se en atom?', 'Vad heter proton, neutron och elektron på japanska, och hur lärde du dig orden?'])
gk(15, 'atomen-och-grundamnen', 'Atomen och grundämnen', '{原子|げんし}と{元素|げんそ}',
   'Lär dig beskriva hur en atom är byggd, vilken laddning dess delar har och vad som gör en atom till ett visst grundämne.',
   '{原子|げんし}がどのようにできているか、その{部分|ぶぶん}がどんな{電荷|でんか}を{持|も}つか、そして{何|なに}が{原子|げんし}の{元素|げんそ}を{決|き}めるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'fysik', 'naturvetenskap'])
