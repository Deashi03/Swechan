import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ryggfena.1', examples=[{'sv': 'Fiskens ryggfena stack upp ur vattnet.', 'ja': '{魚|さかな}の{背|せ}びれが{水面|すいめん}から{出|で}ていました。'}])
fix('s.simblåsa.1', examples=[{'sv': 'Med simblåsan kan fisken stå stilla i vattnet.', 'ja': '{浮|う}き{袋|ぶくろ}があるので、{魚|さかな}は{水|みず}の{中|なか}でじっとしていられます。'}])
fix('s.bäver.1', defSv='Ett stort djur med tjockt brunt hår och en bred, platt svans. Det lever vid vatten och bygger dammar av grenar.',
    defJa='{厚|あつ}くて{茶色|ちゃいろ}い{毛|け}と、{幅|はば}の{広|ひろ}い{平|たい}らなしっぽを{持|も}つ{大|おお}きな{動物|どうぶつ}。{水辺|みずべ}にすみ、{枝|えだ}でダムを{作|つく}る。',
    examples=[{'sv': 'Bävern har byggt en damm i floden.', 'ja': 'ビーバーが{川|かわ}にダムを{作|つく}りました。'}])

reading = ('Hur en fisk fungerar', [
 'Fiskar har ett skelett inne i kroppen, precis som fåglar och människor. Många fiskar har en smal och slät kropp, så att de lätt kan simma genom vattnet.',
 'En fisk har flera fenor. Med stjärtfenan simmar den framåt. Ryggfenan hjälper fisken att hålla sig rak, och med bröstfenorna kan den styra och bromsa. Huden är täckt av fjäll, som skyddar fisken. Hos många fiskar kan man räkna hur gammal fisken är genom att titta på ringarna på ett fjäll, ungefär som på ett träd.',
 'Fiskar andas med gälar. Vattnet kommer in genom munnen, går förbi gälarna och kommer ut under gällocket. Gälarna tar syre ur vattnet. Därför kan de flesta fiskar inte leva på land.',
 'Inne i de flesta fiskar finns en simblåsa med luft. Med den kan fisken flyta på rätt djup utan att simma hela tiden. Men inte alla fiskar har en simblåsa. Längs sidan har fiskar en sidolinje. Med den känner de rörelser i vattnet, till exempel när ett annat djur kommer nära.',
 'En fisk har ungefär samma temperatur som vattnet runt den. När vattnet är kallt blir fisken långsam. När man rensar en fisk tar man bort magen och allt annat som finns inne i fisken. Sedan är det bra att se upp med fiskbenen när man äter.',
 'Vid sjön kan man också se andra djur som simmar bra, till exempel bävern. Den har inga fenor, men den styr med sin breda, platta svans.',
 ], [
  ch('q1', 'detail', 'Vilken fena använder fisken för att simma framåt?', ['Stjärtfenan', 'Ryggfenan', 'Bröstfenan', 'Ingen fena'],
     'Med stjärtfenan simmar den framåt.', '{魚|さかな}は{尾|お}びれを{使|つか}って{前|まえ}に{泳|およ}ぎます。'),
  ch('q2', 'detail', 'Hur kan man se hur gammal en fisk är?', ['Man räknar ringarna på ett fjäll', 'Man räknar fenorna', 'Man mäter gälarna', 'Man väger fisken'],
     'Hos många fiskar kan man räkna hur gammal fisken är genom att titta på ringarna på ett fjäll, ungefär som på ett träd.', '{木|き}の{年輪|ねんりん}のように、うろこの{輪|わ}を{数|かぞ}えると{魚|さかな}の{年齢|ねんれい}がわかります。'),
  ch('q3', 'usage', 'Var kommer vattnet ut när fisken andas?', ['Under gällocket', 'Genom munnen', 'Genom sidolinjen', 'Genom stjärtfenan'],
     'Vattnet kommer in genom munnen, går förbi gälarna och kommer ut under gällocket.', '{水|みず}は{口|くち}から{入|はい}り、エラを{通|とお}って、エラぶたの{下|した}から{出|で}ていきます。'),
  tf('q4', 'detail', 'Alla fiskar har en simblåsa.', False,
     'Men inte alla fiskar har en simblåsa.', 'すべての{魚|さかな}に{浮|う}き{袋|ぶくろ}があるわけではありません。'),
  tf('q5', 'inference', 'En fisk rör sig långsammare i kallt vatten än i varmt vatten.', True,
     'När vattnet är kallt blir fisken långsam.', '{水|みず}が{冷|つめ}たいと、{魚|さかな}の{動|うご}きは{遅|おそ}くなります。'),
 ])
conv = ('Ni pratar om fiskar och om att fiska och äta fisk.',
 ['Har du fiskat någon gång? Vad fick du?', 'Vilken fisk tycker du bäst om att äta?', 'Äter man fisk med fiskben på olika sätt i Japan och i Sverige?', 'Vilket djur i vatten tycker du är mest intressant?'])
v2(73, 'hur-en-fisk-fungerar', 'Hur en fisk fungerar', '{魚|さかな}の{体|からだ}のしくみ',
   'Lär dig beskriva delarna på en fisk och förklara hur fisken simmar, andas och känner av vattnet runt sig.',
   '{魚|さかな}の{体|からだ}の{部分|ぶぶん}を{説明|せつめい}し、{魚|さかな}がどのように{泳|およ}ぎ、{呼吸|こきゅう}し、{周|まわ}りの{水|みず}を{感|かん}じるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'fiskar'])
