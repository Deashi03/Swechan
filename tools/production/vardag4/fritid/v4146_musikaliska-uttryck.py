import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Yukis första solo', [
 'Yukis kör ska framföra en svensk visa på vårkonserten, och Karin har bestämt att Yuki ska sjunga ett solo i andra versen. Yuki är glad, men också nervös. Hon kan alla toner, men Karin säger att det inte räcker.',
 '– Du sjunger rätt, men utan uttryck, säger Karin. Visan handlar om någon som längtar hem. Tänk på det när du sjunger. Yuki har själv längtat till Japan många gånger. Nästa gång sjunger hon med mer inlevelse.',
 'Karin ger fler tips. Den första frasen ska sjungas legato, mjukt och sammanhängande. Mitt i versen kommer några toner som ska vara korta och lätta, staccato. Den sista tonen är visans grundton, och den ska kännas lugn, som att komma hem. På den långa tonen får Yuki använda lite vibrato.',
 'Konserten börjar med en pampig marsch med trummor. Sedan kommer visan. Den är melankolisk, och det blir alldeles tyst i kyrkan när Yuki sjunger sitt solo. Efteråt säger hennes vän Sara att hon fick gåshud. – Det var så gripande, säger hon.',
 'I slutet spelar en man vid pianot en medryckande låt. Han spelar bara tre enkla ackord, men melodin är ett riktigt örhänge. Publiken klappar, och flera börjar vissla med. Efteråt frågar Yuki honom hur man spelar ackorden. Han visar henne greppen på pianot, och det är lättare än hon trodde. På väg hem visslar hon fortfarande på låten.',
 ],
 [
  ch('q1', 'detail', 'Vad är problemet med Yukis sång i början?', ['Hon sjunger utan uttryck', 'Hon sjunger falskt', 'Hon kan inte texten', 'Hon sjunger för starkt'],
     '– Du sjunger rätt, men utan uttryck, säger Karin.', '{正|ただ}しく{歌|うた}っていますが、{表現|ひょうげん}が{足|た}りません。', correct=0),
  ch('q2', 'usage', 'Hur ska den första frasen sjungas?', ['Legato, mjukt och sammanhängande', 'Staccato, kort och lätt', 'Mycket starkt', 'Utan ord'],
     'Den första frasen ska sjungas legato, mjukt och sammanhängande.', '{最初|さいしょ}のフレーズはなめらかにつなげて{歌|うた}います。', correct=0),
  ch('q3', 'detail', 'Hur börjar konserten?', ['Med en pampig marsch med trummor', 'Med Yukis solo', 'Med en medryckande låt', 'Med en melankolisk visa'],
     'Konserten börjar med en pampig marsch med trummor.', '{太鼓|たいこ}の{入|はい}った{堂々|どうどう}としたマーチで{始|はじ}まります。', correct=2),
  tf('q4', 'detail', 'Sara fick gåshud när Yuki sjöng.', True,
     'Efteråt säger hennes vän Sara att hon fick gåshud.', 'サラは{鳥肌|とりはだ}が{立|た}ったと{言|い}っています。'),
  tf('q5', 'inference', 'Låten som mannen spelar är svår att komma ihåg.', False,
     'Han spelar bara tre enkla ackord, men melodin är ett riktigt örhänge.', 'メロディーは{耳|みみ}に{残|のこ}る{曲|きょく}で、ユキは{帰|かえ}り{道|みち}でもまだ{口笛|くちぶえ}を{吹|ふ}いています。'),
 ])
conv = ('Ni pratar om känslor och uttryck i musik.',
 ['Vilken låt ger dig gåshud?', 'Vilken låt var ett örhänge för dig senast?', 'Är det viktigare att sjunga rätt eller att sjunga med inlevelse?', 'Finns det musik från ditt land som är särskilt gripande för dig?'])
v4(146, 'musikaliska-uttryck', 'Musikaliska uttryck', '{音楽|おんがく}の{表現|ひょうげん}',
   'Lär dig prata om hur man sjunger och spelar ett stycke – mjukt eller kort, med inlevelse och vibrato – och om enkla låtar som fastnar i huvudet.',
   'なめらかに、または{短|みじか}く{切|き}って、{思|おも}いをこめてビブラートをかけてなど、{曲|きょく}の{歌|うた}い{方|かた}や{弾|ひ}き{方|かた}について、そして{頭|あたま}から{離|はな}れない{簡単|かんたん}な{曲|きょく}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['musik', 'kultur', 'fritid'])
