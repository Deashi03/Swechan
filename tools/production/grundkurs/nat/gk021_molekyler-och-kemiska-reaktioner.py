import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.reagera.3: en buss reagerar inte – den som kör gör det.
fix('s.reagera.3', examples=[{'sv': 'Hon reagerade snabbt och stannade bilen.', 'ja': '{彼女|かのじょ}はすぐに{反応|はんのう}して、{車|くるま}を{止|と}めました。'}])
reading = ('När atomer sitter ihop och byter plats', [
 'En molekyl är två eller flera atomer som sitter ihop. Det som håller ihop atomerna kallas en bindning. Man säger att atomerna binder till varandra. Syre i luften består till exempel av molekyler med två atomer syre.',
 'Ett ämne där atomer från minst två olika grundämnen är bundna till varandra kallas en kemisk förening. Vatten är en förening. I varje molekyl vatten sitter två atomer väte ihop med en atom syre. Väte är det lättaste grundämnet, och man skriver det H. Syre skriver man O, och därför skriver man vatten H₂O.',
 'Kol är ett grundämne som finns i allt som lever. Atomer av kol kan binda till många andra atomer, och till varandra. Därför finns kol i väldigt många olika föreningar, till exempel i socker, i trä och i plast.',
 'När ämnen reagerar med varandra, går några bindningar sönder och nya bindningar bildas. Då blir det nya ämnen. Det kallas en kemisk reaktion. Atomerna försvinner inte, men de byter plats.',
 'Man kan ofta se att en reaktion händer. Färgen kan ändras, eller det blir varmt. När trä brinner, reagerar kolet i träet med syre i luften. Då blir det värme, ljus och nya ämnen. När järn reagerar med syre och vatten, blir det rost.'],
 [ch('q1', 'detail', 'Vad kallas det som håller ihop atomerna i en molekyl?', ['En bindning', 'En laddning', 'En reaktion', 'En förening'],
     'Det som håller ihop atomerna kallas en bindning.', '{原子|げんし}どうしをつなぎとめているものを「bindning（{結合|けつごう}）」と{呼|よ}びます。'),
  tf('q2', 'detail', 'I en molekyl vatten finns två atomer syre.', False,
     'I varje molekyl vatten sitter två atomer väte ihop med en atom syre.', '{水|みず}の{分子|ぶんし}では、{水素|すいそ}の{原子|げんし}2つと{酸素|さんそ}の{原子|げんし}1つが{結|むす}びついています。{酸素|さんそ}は1つだけです。'),
  tf('q3', 'inference', 'Efter en kemisk reaktion finns samma atomer kvar.', True,
     'Atomerna försvinner inte, men de byter plats.', '{原子|げんし}はなくならず、{場所|ばしょ}が{入|い}れ{替|か}わるだけです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Järn … med syre och vatten och blir rost.”', ['reagerar', 'binder', 'består', 'smälter'],
     'När järn reagerar med syre och vatten, blir det rost.', '{鉄|てつ}が{酸素|さんそ}と{水|みず}と{反応|はんのう}すると、さびができます。'),
  ch('q5', 'inference', 'Varför finns kol i så många olika föreningar?', ['Atomer av kol kan binda till många andra atomer', 'Kol är det lättaste grundämnet', 'Kol är en gas i luften', 'Kol finns bara i plast'],
     'Atomer av kol kan binda till många andra atomer, och till varandra.', '{炭素|たんそ}の{原子|げんし}は、ほかの{多|おお}くの{原子|げんし}とも、{炭素|たんそ}どうしでも{結合|けつごう}できるからです。')])
conv = ('Ni pratar om kemiska reaktioner som man kan se i vardagen, till exempel i köket och utomhus.',
 ['Vilka kemiska reaktioner ser du hemma, till exempel när du lagar mat?', 'Hur kan man se att en reaktion händer?',
  'Varför tror du att en cykel av järn får rost om den står ute?', 'Vilka kemiska formler, som H₂O, känner du till?'])
gk(21, 'molekyler-och-kemiska-reaktioner', 'Molekyler och kemiska reaktioner', '{分子|ぶんし}と{化学反応|かがくはんのう}',
   'Lär dig förklara hur atomer sitter ihop i molekyler och föreningar, och vad som händer med atomerna när ämnen reagerar med varandra.',
   '{原子|げんし}がどのように{結|むす}びついて{分子|ぶんし}や{化合物|かごうぶつ}になるか、そして{物質|ぶっしつ}が{反応|はんのう}するとき{原子|げんし}に{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'naturvetenskap'])
