import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att bevara det som fungerar', [
 'Konservatism är en ideologi som vill bevara det som fungerar i samhället. Den växte fram i slutet av 1700-talet. Många konservativa var då oroliga, eftersom det gamla samhället i Frankrike förändrades mycket snabbt och med våld.',
 'En konservativ menar att man inte kan bygga ett nytt samhälle från grunden på en gång. Det som är beprövat har ofta visat sig vara bra. Därför vill konservativa slå vakt om traditioner, familjen och gemenskapen mellan människor. Kulturarvet är också viktigt: det är ett arv från dem som levde före oss, och vi ska ta hand om det och lämna det vidare till våra barn.',
 'Konservativa vill inte stoppa all förändring. Men förändringar ska ske gradvis, så att det finns kontinuitet och stabilitet. Institutioner som domstolarna, kyrkan och monarkin ger samhället en fast ordning. Sverige är en monarki, men kungen har ingen politisk makt.',
 'Konservatismen talar också om samhällsordning: man ska respektera lagar och regler. Många konservativa tycker att man inte bara har rättigheter, utan också ansvar för andra.',
 'Det är intressant att jämföra med liberalismen. Liberala partier sätter individens frihet först, till exempel tankefrihet och rätten att välja själv, och de vill ofta privatisera sådant som staten äger. Många konservativa håller med om en del av detta, men de menar att friheten behöver en fast grund i familjen, traditionerna och samhällsordningen.'],
 [ch('q1', 'detail', 'När växte konservatismen fram?', ['I slutet av 1700-talet', 'På 1950-talet', 'Efter år 2000', 'På 1500-talet'],
     'Den växte fram i slutet av 1700-talet.', '1700{年代|ねんだい}の{終|お}わりです。'),
  ch('q2', 'inference', 'Varför vill konservativa slå vakt om traditioner?', ['Det som är beprövat har ofta visat sig vara bra', 'Traditioner är alltid nya', 'Staten bestämmer det', 'Det kostar lite pengar'],
     'Det som är beprövat har ofta visat sig vara bra.', '{実績|じっせき}のあるものは、よいとわかっていることが{多|おお}いからです。'),
  ch('q3', 'usage', 'Vilket ord passar? Liberala partier vill ofta … sådant som staten äger.', ['privatisera', 'bevara', 'slå vakt om', 'respektera'],
     'Liberala partier sätter individens frihet först, till exempel tankefrihet och rätten att välja själv, och de vill ofta privatisera sådant som staten äger.', '{国|くに}が{持|も}っているものを{民間|みんかん}に{移|うつ}すことを「privatisera（{民営化|みんえいか}する）」と{言|い}います。'),
  tf('q4', 'detail', 'Kungen i Sverige har mycket politisk makt.', False,
     'Sverige är en monarki, men kungen har ingen politisk makt.', 'スウェーデンの{国王|こくおう}には{政治的|せいじてき}な{権力|けんりょく}がありません。'),
  tf('q5', 'inference', 'Konservativa vill stoppa all förändring.', False,
     'Konservativa vill inte stoppa all förändring.', '{保守主義者|ほしゅしゅぎしゃ}は、すべての{変化|へんか}を{止|と}めたいわけではありません。{変化|へんか}は{少|すこ}しずつ{進|すす}めるべきだと{考|かんが}えます。')])
conv = ('Ni pratar om traditioner och om vad som är värt att bevara.',
 ['Vilken tradition vill du bevara?', 'Vad är en viktig del av kulturarvet i Japan?',
  'Är det bäst att förändra samhället gradvis eller snabbt?', 'Vad tycker du att staten ska äga, och vad kan privata företag sköta?'])
fd(60, 'konservatism', 'Konservatism', '{保守主義|ほしゅしゅぎ}',
   'Lär dig förklara hur konservatismen ser på samhället, varför traditioner och stabilitet är viktiga och hur den skiljer sig från liberalismen.',
   '{保守主義|ほしゅしゅぎ}が{社会|しゃかい}をどう{見|み}るか、なぜ{伝統|でんとう}と{安定|あんてい}が{大切|たいせつ}なのか、そして{自由主義|じゆうしゅぎ}とどう{違|ちが}うのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'ideologi'])
