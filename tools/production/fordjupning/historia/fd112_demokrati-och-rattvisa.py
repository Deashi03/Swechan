import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.medvetslös.1', explanation={'sv': 'Den som är medvetslös reagerar inte när man pratar högt eller tar försiktigt i axlarna. Det är alltid allvarligt, och man ska ringa 112. Om personen andas normalt lägger man den på sidan.',
 'ja': '{意識|いしき}のない{人|ひと}は、{大|おお}きな{声|こえ}で{話|はな}しかけても、{肩|かた}をそっとゆすっても{反応|はんのう}しません。いつも{深刻|しんこく}な{状態|じょうたい}なので、112に{電話|でんわ}します。ふつうに{呼吸|こきゅう}していれば、{横向|よこむ}きに{寝|ね}かせます。'})
reading = ('Är det som majoriteten vill alltid rättvist?', [
 'Demokrati betyder folkstyre. I en demokrati kommer all makt från folket; det kallas folksuveränitet. Folkviljan syns i val, men också i medborgarnas deltagande i föreningar, debatter och demonstrationer.',
 'Ett enkelt sätt att fatta beslut är majoritetsstyre: det som flest vill blir beslutet. Men Alexis de Tocqueville och John Stuart Mill varnade för majoritetens tyranni. Om femtio procent plus en person kan bestämma allt, kan en minoritet förlora sina rättigheter. Därför behöver en demokrati minoritetsskydd och likhet inför lagen.',
 'Men är ett demokratiskt beslut också rättvist? Rättvisa handlar inte bara om hur beslut fattas, utan också om fördelning: vem får vad? Det kallas fördelningsrättvisa. Vissa vill ha mer jämlikhet och omfördelning genom skatter. Andra menar att lika möjligheter räcker, och att det är rättvist att den som arbetar mer också får mer.',
 'John Rawls föreslog 1971 skillnadsprincipen: viss ojämlikhet kan vara rättvis, men bara om den också gör det bättre för dem som har det sämst. Om en läkare har högre lön och därför fler blir friska, kan skillnaden accepteras.',
 'En annan svår fråga är vem som ska räknas. Ett djur har inte rösträtt, men det har ett medvetande och kan ha förnimmelser av smärta och rädsla. En människa som ligger medvetslös efter en olycka kan inte delta i något beslut, men hon har ändå alla sina rättigheter. Och eftersom alla människor åldras, kommer de flesta av oss någon gång att behöva hjälp av andra.',
 'I Sverige har välfärden byggts upp med idéer om både demokrati och rättvisa. Men frågan om vad ett rättvist samhälle är kommer aldrig att få ett slutgiltigt svar. Det är just därför vi behöver demokrati: för att kunna diskutera och ändra oss.',
 ], [
  ch('q1', 'usage', 'Vad betyder folksuveränitet enligt texten?', ['Att all makt kommer från folket', 'Att kungen har all makt', 'Att majoriteten alltid har rätt', 'Att alla betalar samma skatt'],
     'I en demokrati kommer all makt från folket; det kallas folksuveränitet.', 'すべての{権力|けんりょく}が{国民|こくみん}から{生|う}まれるということです。', correct=1),
  ch('q2', 'inference', 'Varför behöver en demokrati minoritetsskydd?', ['För att en minoritet annars kan förlora sina rättigheter', 'För att minoriteten ska bestämma allt', 'För att det blir för många val', 'För att majoriteten är för liten'],
     'Därför behöver en demokrati minoritetsskydd och likhet inför lagen.', 'そうしないと、{少数派|しょうすうは}が{権利|けんり}を{失|うしな}うおそれがあるからです。', correct=2),
  ch('q3', 'detail', 'När kan ojämlikhet vara rättvis enligt skillnadsprincipen?', ['När den gör det bättre för dem som har det sämst', 'När majoriteten vill det', 'När de rika betalar mindre skatt', 'Aldrig'],
     'John Rawls föreslog 1971 skillnadsprincipen: viss ojämlikhet kan vara rättvis, men bara om den också gör det bättre för dem som har det sämst.', 'もっとも{恵|めぐ}まれない{人々|ひとびと}の{暮|く}らしもよくなるときです。', correct=3),
  tf('q4', 'inference', 'Enligt texten är ett demokratiskt beslut alltid rättvist.', False,
     'Men är ett demokratiskt beslut också rättvist?', '{民主的|みんしゅてき}な{決定|けってい}がいつも{公正|こうせい}だとは{限|かぎ}りません。'),
  tf('q5', 'detail', 'Texten säger att frågan om det rättvisa samhället aldrig får ett slutgiltigt svar.', True,
     'Men frågan om vad ett rättvist samhälle är kommer aldrig att få ett slutgiltigt svar.', '{最終的|さいしゅうてき}な{答|こた}えは{出|で}ない、と{書|か}かれています。'),
 ])
conv = ('Ni diskuterar sambandet mellan demokrati och rättvisa.',
 ['Är det rättvist att majoriteten bestämmer?', 'Hur kan man skydda minoriteter i en demokrati?', 'Är det rättvist att vissa tjänar mycket mer än andra?', 'Vad betyder rättvisa för dig: lika mycket till alla, eller lika möjligheter?'])
fd(112, 'demokrati-och-rattvisa', 'Demokrati och rättvisa', '{民主主義|みんしゅしゅぎ}と{正義|せいぎ}',
   'Lär dig hur demokrati och rättvisa hänger ihop, varför majoritetsstyre behöver minoritetsskydd och hur man kan tala om rättvis fördelning.',
   '{民主主義|みんしゅしゅぎ}と{正義|せいぎ}がどう{結|むす}びついているか、なぜ{多数決|たすうけつ}には{少数派|しょうすうは}の{保護|ほご}が{必要|ひつよう}なのか、そして{公正|こうせい}な{分配|ぶんぱい}についてどう{話|はな}せるかを{学|まな}びます。',
   'B2', reading, conv, tags=['filosofi', 'politisk filosofi', 'demokrati'])
