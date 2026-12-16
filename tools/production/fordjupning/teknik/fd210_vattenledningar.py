import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.servisledning.1', examples=[
 {'sv': 'Servisledningen till huset är gammal och läcker.', 'ja': 'その{家|いえ}への{引|ひ}き{込|こ}み{管|かん}は{古|ふる}くて、{水|みず}がもれています。'},
 {'sv': 'Grävmaskinen grävde upp tomten för den nya servisledningen.', 'ja': 'ショベルカーが{新|あたら}しい{引|ひ}き{込|こ}み{管|かん}のために{敷地|しきち}を{掘|ほ}り{返|かえ}しました。'}])
fix('s.förbindelsepunkt.1', defSv='Platsen där husets ledningar kopplas till kommunens ledningar, oftast nära tomtens gräns.',
 examples=[
 {'sv': 'Förbindelsepunkten ligger strax utanför tomten.', 'ja': '{接続点|せつぞくてん}は{敷地|しきち}のすぐ{外|そと}にあります。'},
 {'sv': 'Röret läckte före förbindelsepunkten, så kommunen betalade för att laga det.', 'ja': '{管|かん}は{接続点|せつぞくてん}より{手前|てまえ}でもれていたので、{市|し}が{修理代|しゅうりだい}を{払|はら}いました。'}],
 explanation={'sv': 'Förbindelsepunkten visar var ansvaret går mellan kommunen och husägaren. Kommunen ansvarar för ledningarna fram till förbindelsepunkten, och husägaren för ledningarna efter den. Det är viktigt att veta när en ledning läcker och någon ska betala för att laga den.',
 'ja': '「förbindelsepunkt」は、{市|し}と{家|いえ}の{持|も}ち{主|ぬし}の{責任|せきにん}の{境目|さかいめ}を{示|しめ}します。{接続点|せつぞくてん}までの{管|かん}は{市|し}が、それより{先|さき}の{管|かん}は{持|も}ち{主|ぬし}が{責任|せきにん}を{持|も}ちます。{管|かん}から{水|みず}がもれて、だれが{修理代|しゅうりだい}を{払|はら}うかを{決|き}めるときに{大切|たいせつ}です。'})
reading = ('Vattnets väg till kranen', [
 'När man öppnar kranen kommer vattnet nästan alltid direkt. Bakom det finns ett långt system av ledningar, som de flesta aldrig tänker på.',
 'Det börjar vid vattentäkten. Runt en sjö eller ett grundvatten som används till dricksvatten finns ofta ett vattenskyddsområde. Där finns särskilda regler, till exempel att man inte får tvätta bilen eller hälla ut kemikalier på marken. På så sätt skyddar man vattenkvaliteten redan innan vattnet når vattenverket.',
 'Från vattenverket pumpas vattnet till ett vattentorn, som ofta står på en hög plats. Eftersom vattnet står högt i tornet får det tryck i ledningarna, och därför kan det komma upp även till de översta våningarna i ett hus. På natten, när vattenförbrukningen är låg, fylls tornet på. På morgonen, när många duschar samtidigt, ger tornet extra vatten.',
 'Under gatan ligger en huvudledning som alla hus i området är kopplade till. Från den går en mindre servisledning in till varje hus. Nya ledningar görs i dag oftast av plaströr, som inte rostar. De läggs så djupt att de inte fryser på vintern.',
 'Nära gränsen till tomten finns en förbindelsepunkt. Den visar var kommunens ansvar slutar och husägarens börjar. Om en ledning läcker på tomten, är det alltså ägaren som får betala. Den som bygger ett nytt hus och vill ha kommunalt vatten och avlopp betalar en anslutningsavgift en gång. För en villa kan den vara ganska hög. Sedan betalar man varje år för det vatten man använder.'],
 [ch('q1', 'detail', 'Vad får man inte göra i ett vattenskyddsområde?', ['Hälla ut kemikalier på marken', 'Dricka vatten ur kranen', 'Bygga en servisledning', 'Betala en anslutningsavgift'],
     'Där finns särskilda regler, till exempel att man inte får tvätta bilen eller hälla ut kemikalier på marken.', 'そこには{特別|とくべつ}なきまりがあり、たとえば{車|くるま}を{洗|あら}ったり、{化学薬品|かがくやくひん}を{地面|じめん}に{流|なが}したりしてはいけません。'),
  ch('q2', 'detail', 'Varför kan vattnet komma upp till de översta våningarna?', ['Vattnet i tornet ger tryck i ledningarna', 'Varje hus har en egen pump', 'Plaströren är smala', 'Vattnet är varmt'],
     'Eftersom vattnet står högt i tornet får det tryck i ledningarna, och därför kan det komma upp även till de översta våningarna i ett hus.', '{塔|とう}の{高|たか}いところに{水|みず}があるので、{水道管|すいどうかん}の{水|みず}に{圧力|あつりょく}がかかり、{建物|たてもの}のいちばん{上|うえ}の{階|かい}まで{水|みず}が{届|とど}きます。'),
  tf('q3', 'usage', 'Servisledningen är den stora ledningen under gatan som alla hus är kopplade till.', False,
     'Från den går en mindre servisledning in till varje hus.', 'そこから、それぞれの{家|いえ}へ{細|ほそ}い{引|ひ}き{込|こ}み{管|かん}が{通|とお}っています。'),
  ch('q4', 'inference', 'När fylls vattentornet på?', ['När vattenförbrukningen är låg', 'När många duschar', 'När en ledning läcker', 'När man betalar avgiften'],
     'På natten, när vattenförbrukningen är låg, fylls tornet på.', '{水|みず}の{使用量|しようりょう}が{少|すく}ない{夜|よる}に、{塔|とう}に{水|みず}がためられます。'),
  tf('q5', 'inference', 'Om en ledning läcker mellan förbindelsepunkten och huset, får husägaren betala.', True,
     'Om en ledning läcker på tomten, är det alltså ägaren som får betala.', '{敷地|しきち}の{中|なか}で{管|かん}がもれた{場合|ばあい}は、{持|も}ち{主|ぬし}が{払|はら}うことになります。')])
conv = ('Ni pratar om dricksvatten och hur det kommer till husen.',
 ['Finns det ett vattentorn där du bor? Hur ser det ut?', 'Hur mycket vatten tror du att du använder varje dag?',
  'Skulle du hellre ha kommunalt vatten eller en egen brunn? Varför?', 'Hur kan en stad skydda sitt dricksvatten?'])
fd(210, 'vattenledningar', 'Vattenledningar', '{水道管|すいどうかん}',
   'Lär dig förklara hur dricksvattnet kommer från vattentäkten till kranen och vem som ansvarar för ledningarna.',
   '{飲|の}み{水|みず}が{水源|すいげん}から{蛇口|じゃぐち}までどう{届|とど}くか、そして{水道管|すいどうかん}にだれが{責任|せきにん}を{持|も}つかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten'])
