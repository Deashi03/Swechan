import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Middag hos Karin', [
 'Yuki är bjuden på middag hos sin kollega Karin. Karin har lagat en gryta med mycket chili. Yuki får tårar i ögonen efter första biten. – Förlåt, den blev visst för stark, säger Karin. – Det gör inget, svarar Yuki. Man vänjer sig.',
 'Till efterrätt finns det två saker: en citronsorbet och en pudding med vanilj. Karin har gjort båda själv. Till puddingen tog hon fyra matskedar socker, men i sorbeten har hon bara frukt och lite honung.',
 'Karins son Nils vill hellre ha godis. Han äter en chokladbit, och snart är hans händer och kinder kladdiga. – Tvätta händerna innan du tar i något! säger Karin.',
 'Karins man äter inte socker, så han tar en sockerfri glass. Den har sötningsmedel i stället. – Den smakar nästan som vanlig glass, säger han.',
 'När Yuki ska gå hem får hon en burk marmelad som Karin har gjort av apelsiner. – Inga fler sötsaker för mig i dag, skrattar Yuki. Men marmeladen ska jag äta till frukost i morgon.',
 ], [
  ch('q1', 'detail', 'Varför får Yuki tårar i ögonen?', ['Grytan är mycket stark', 'Hon är ledsen', 'Hon skär lök', 'Hon är trött'],
     'Karin har lagat en gryta med mycket chili.', 'カリンが{唐辛子|とうがらし}をたくさん{入|い}れたシチューを{作|つく}ったからです。'),
  ch('q2', 'usage', 'Vad menar Yuki med ”Man vänjer sig”?', ['Efter ett tag känns maten inte lika stark', 'Hon vill inte äta mer', 'Hon lagar själv stark mat varje dag', 'Hon tycker att maten är för söt'],
     'Man vänjer sig.', 'しばらく{食|た}べていると、{辛|から}さに{慣|な}れるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Det finns socker i puddingen.', True,
     'Till puddingen tog hon fyra matskedar socker, men i sorbeten har hon bara frukt och lite honung.', 'プリンには{砂糖|さとう}が{大|おお}さじ4{杯|はい}{入|はい}っています。'),
  ch('q4', 'inference', 'Varför säger Karin att Nils ska tvätta händerna?', ['Händerna är kladdiga av choklad', 'De ska börja äta middag', 'Han har varit ute', 'Han har målat'],
     'Han äter en chokladbit, och snart är hans händer och kinder kladdiga.', 'チョコレートを{食|た}べて、{手|て}がべたべたになったからです。'),
  tf('q5', 'detail', 'Glassen som Karins man äter har inget sötningsmedel.', False,
     'Den har sötningsmedel i stället.', 'そのアイスには、{砂糖|さとう}の{代|か}わりに{甘味料|かんみりょう}が{入|はい}っています。'),
 ])
conv = ('Ni pratar om söta och starka smaker, om efterrätter och om att äta mindre socker.',
 ['Tycker du om stark mat? Har du vant dig vid den?', 'Vilken efterrätt tycker du bäst om?', 'Äter du sockerfria saker? Smakar de som vanligt?', 'Vilka söta saker är typiska för Japan?'])
v2(263, 'sotsaker-och-efterratter', 'Sötsaker och efterrätter', '{甘|あま}いものとデザート',
   'Lär dig prata om efterrätter och sötsaker, om stark mat och om att äta mindre socker.',
   'デザートや{甘|あま}いもの、{辛|から}い{食|た}べ{物|もの}、{砂糖|さとう}を{減|へ}らすことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat'])
