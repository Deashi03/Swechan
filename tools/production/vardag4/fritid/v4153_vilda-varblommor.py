import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Våren kommer till skogen', [
 'Yuki kom till Sverige i januari. Vintern var lång och mörk, och hon längtade efter våren och vårblommorna. I slutet av mars såg hon de första tussilagorna vid diket nära busshållplatsen. – Det är ett vårtecken, sa hennes kollega Elin.',
 'I april tog Elin med Yuki på en promenad i skogen. Under träden blommade blåsippor, och snart såg de hur vitsipporna slog ut. Elin visade henne en vitsippsbacke där marken var helt vit. – Det här är min favoritplats på våren, sa hon.',
 'Vid en liten bäck växte gula kabblekor, och i gräset på en äng hittade de gullvivor. Under granarna såg Yuki små vita blommor och gröna blad som liknade hjärtan. – Det är harsyra. Smaka på ett blad, sa Elin. Det smakade surt.',
 'I maj ville Yuki plocka blommor till sin lägenhet. Elin förklarade att man får plocka de flesta vilda blommor, men inte de som är skyddade. – Backsippan är skyddad, den får man bara titta på. Yuki gjorde en liten blombukett av liljekonvaljer och en styvmorsviol. – Liljekonvaljen är giftig, så tvätta händerna efteråt, sa Elin.',
 'Hemma ställde Yuki blombuketten på bordet. Hela lägenheten doftade vår. Hon tänkte att den svenska våren kommer sent, men att den är värd att vänta på.',
 ],
 [
  ch('q1', 'detail', 'Vad såg Yuki vid diket i slutet av mars?', ['De första tussilagorna', 'Många vitsippor', 'En backsippa', 'Gula kabblekor'],
     'I slutet av mars såg hon de första tussilagorna vid diket nära busshållplatsen.', '3{月|がつ}の{終|お}わりに、{溝|みぞ}のそばで{最初|さいしょ}のフキタンポポを{見|み}ました。', correct=3),
  ch('q2', 'usage', 'Varför var marken helt vit i vitsippsbacken?', ['Där blommade väldigt många vitsippor', 'Det låg kvar snö där', 'Någon hade målat stenarna', 'Där växte bara harsyra'],
     'Elin visade henne en vitsippsbacke där marken var helt vit.', 'ヤブイチゲがたくさん{咲|さ}いていたからです。', correct=2),
  ch('q3', 'detail', 'Var växte kabblekorna?', ['Vid en liten bäck', 'Under granarna', 'På en torr backe', 'I Yukis lägenhet'],
     'Vid en liten bäck växte gula kabblekor.', '{小|ちい}さな{小川|おがわ}のそばに{生|は}えていました。', correct=3),
  tf('q4', 'detail', 'Yuki plockade en backsippa till sin bukett.', False,
     'Backsippan är skyddad, den får man bara titta på.', 'セイヨウオキナグサは{保護|ほご}されているので、{見|み}るだけです。'),
  tf('q5', 'inference', 'Elin tyckte att Yuki skulle vara försiktig med liljekonvaljerna.', True,
     'Liljekonvaljen är giftig, så tvätta händerna efteråt, sa Elin.', 'スズランには{毒|どく}があるので、{手|て}を{洗|あら}うように{言|い}いました。'),
 ])
conv = ('Ni pratar om vårblommor och om våren i Sverige och i Japan.',
 ['Vilket är ditt första vårtecken?', 'Vilka vårblommor finns där du kommer ifrån?', 'Brukar du plocka blommor? Vilka?', 'Varför tror du att man inte får plocka vissa blommor?'])
v4(153, 'vilda-varblommor', 'Vilda vårblommor', '{野|の}の{春|はる}の{花|はな}',
   'Lär dig känna igen de första vilda blommorna på våren, var de växer och vilka regler som gäller när man plockar blommor i naturen.',
   '{春|はる}に{最初|さいしょ}に{咲|さ}く{野|の}の{花|はな}の{見分|みわ}け{方|かた}と{生|は}えている{場所|ばしょ}、そして{自然|しぜん}の{中|なか}で{花|はな}を{摘|つ}むときのきまりを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'växter', 'blommor'], factSources=[('Backsippan är fridlyst i hela landet. Man får inte plocka den, gräva upp den eller skada den.', 'Artskyddsförordningen (2007:845) 8 §; Naturvårdsverket, ”Backsippa”', 'årligen'), ('Enligt allemansrätten får man plocka vilda blommor som inte är fridlysta.', 'Naturvårdsverket, ”Allemansrätten”', 'aldrig'), ('Liljekonvaljen är giftig i alla delar. I några län är den fridlyst, och där får man inte gräva upp den eller plocka den för att sälja.', 'Giftinformationscentralen, ”Liljekonvalj”; Naturvårdsverket, ”Liljekonvalj”', 'årligen'), ('Tussilagon blommar tidigt på våren, innan bladen kommer.', 'Nationalencyklopedin, ”tussilago”', 'aldrig'), ('Kabblekan växer på blöt mark, till exempel vid bäckar och i diken.', 'Nationalencyklopedin, ”kabbleka”', 'aldrig'), ('Harsyrans blad smakar surt.', 'Nationalencyklopedin, ”harsyra”', 'aldrig')])
