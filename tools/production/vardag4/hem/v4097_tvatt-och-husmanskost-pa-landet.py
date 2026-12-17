import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En vecka i Småland', [
 'Naoko och Lars är på semester hos Lars föräldrar i ett gammalt hus i Småland. Lars mamma Ingrid lagar svensk husmanskost varje dag. På måndagen blir det stekt fläsk med löksås och potatis.',
 'På onsdagen ska Naoko tvätta. Maskinen är gammal, och hon tar för mycket tvättmedel. Snart börjar det skumma i maskinen, och vitt lödder kommer ut genom luckan. Ingrid skrattar. – Det har hänt mig också, säger hon.',
 'Ingrid har en flaska klorin i badrummet. – Använd den bara till vita handdukar, och var försiktig, säger hon. Klorin kan förstöra färgerna och är farligt för huden.',
 'Det är varmt och soligt, så de hänger tvätten ute. Lakanen hänger på ett långt klädstreck mellan två träd, och de små plaggen på en torkvinda i trädgården. Efter några timmar är allt torrt.',
 'Naoko viker ihop tvätten på köksbordet. Hon slätar ut skjortorna med händerna. – Lars skjortor är strykfria, så de behöver jag inte stryka, säger hon nöjd. På kvällen äter de kroppkakor med smält smör och lingon.'],
 [ch('q1', 'detail', 'Vad äter de på måndagen?', ['Stekt fläsk med löksås och potatis', 'Kroppkakor med lingon', 'Fisk med potatis', 'Köttbullar med sås'],
     'På måndagen blir det stekt fläsk med löksås och potatis.', '{月曜日|げつようび}はベーコンのような{焼|や}いた{豚肉|ぶたにく}に、オニオンソースとじゃがいもです。'),
  ch('q2', 'inference', 'Varför kommer det lödder ut ur maskinen?', ['Naoko tog för mycket tvättmedel.', 'Maskinen är ny.', 'Vattnet är för kallt.', 'Hon glömde stänga luckan.'],
     'Maskinen är gammal, och hon tar för mycket tvättmedel.', '{洗剤|せんざい}を{入|い}れすぎたので、{泡|あわ}がたくさん{出|で}ました。'),
  tf('q3', 'usage', 'Man ska använda klorin till kläder med färger.', False,
     'Klorin kan förstöra färgerna och är farligt för huden.', '{塩素系漂白剤|えんそけいひょうはくざい}は{色|いろ}をだめにするので、{白|しろ}いタオルにだけ{使|つか}います。'),
  ch('q4', 'detail', 'Var hänger de små plaggen?', ['På en torkvinda i trädgården', 'På ett klädstreck mellan två träd', 'I badrummet', 'I köket'],
     'Lakanen hänger på ett långt klädstreck mellan två träd, och de små plaggen på en torkvinda i trädgården.', '{小|ちい}さな{服|ふく}は{庭|にわ}の{回転式|かいてんしき}{物干|ものほ}しスタンドにかけます。'),
  tf('q5', 'usage', 'Strykfria skjortor behöver man inte stryka.', True,
     '– Lars skjortor är strykfria, så de behöver jag inte stryka, säger hon nöjd.', '「strykfri」はアイロンがけが{要|い}らないという{意味|いみ}です。')])
conv = ('Ni pratar om tvätt och om mat på semestern.',
 ['Hänger du tvätten ute eller inne?', 'Vilken svensk husmanskost har du smakat?',
  'Hur ofta stryker du dina kläder?', 'Hur torkar man tvätt i Japan?'])
v4(97, 'tvatt-och-husmanskost-pa-landet', 'Tvätt och husmanskost på landet', '{田舎|いなか}での{洗濯|せんたく}と{家庭料理|かていりょうり}',
   'Lär dig berätta om att tvätta och torka tvätt ute och om några klassiska svenska rätter.',
   '{外|そと}で{洗濯物|せんたくもの}を{洗|あら}って{干|ほ}すことや、スウェーデンの{伝統的|でんとうてき}な{料理|りょうり}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'tvätt', 'mat'])
