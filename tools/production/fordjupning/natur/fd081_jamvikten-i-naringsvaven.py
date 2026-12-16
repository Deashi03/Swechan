import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hök.2', examples=[{'sv': 'Hökarna i regeringen ville skicka soldater.', 'ja': '{政府|せいふ}のタカ{派|は}は、{兵士|へいし}を{送|おく}りたがっていました。'}])
fix('s.topprovdjur.1', explanation={
 'sv': 'Ett topprovdjur står högst upp i näringskedjan. Det äter andra djur, men nästan inget djur äter det. I Sverige är till exempel vargen, björnen och kungsörnen topprovdjur. Topprovdjur är ofta få, eftersom de behöver mycket mat och stora områden.',
 'ja': '「topprovdjur（{頂点捕食者|ちょうてんほしょくしゃ}）」は{食物連鎖|しょくもつれんさ}のいちばん{上|うえ}にいる{動物|どうぶつ}です。ほかの{動物|どうぶつ}を{食|た}べますが、それを{食|た}べる{動物|どうぶつ}はほとんどいません。スウェーデンでは、オオカミ、クマ、イヌワシなどがそうです。たくさんの{食|た}べ{物|もの}と{広|ひろ}い{場所|ばしょ}が{必要|ひつよう}なので、{数|かず}は{少|すく}ないことが{多|おお}いです。'})
fix('s.överföra.2', examples=[{'sv': 'Myggor kan överföra sjukdomar till människor.', 'ja': '{蚊|か}は{人|ひと}に{病気|びょうき}をうつすことがあります。'}])
reading = ('När en art försvinner', [
 'I en näringskedja överförs energi från en art till nästa. Gräs växer med hjälp av solen. En gräshoppa äter gräset, en groda fångar gräshoppan, och en orm äter grodan. Varje djur i mitten av kedjan är alltså både jägare och byte.',
 'Sist i kedjan kommer ett topprovdjur, ett rovdjur som nästan inga andra djur jagar. I skogen är höken ett exempel. Den jagar andra fåglar, men få djur jagar den.',
 'Varje steg överför bara en liten del av energin till nästa, ungefär en tiondel. Resten använder djuret självt för att röra sig och hålla värmen. Därför finns det många gräshoppor, färre grodor och bara några få topprovdjur.',
 'I verkligheten äter de flesta djur mer än en sorts mat. Näringskedjorna hänger därför ihop i en näringsväv. I havet börjar många kedjor med plankton, mycket små djur och växter som flyter i vattnet. Plankton blir mat för små fiskar, som i sin tur blir mat för större fiskar och fåglar.',
 'Om en art försvinner kan det rubba jämvikten i hela näringsväven. Om grodorna dör, får gräshopporna färre fiender och kan bli fler. Då blir det mindre gräs, och djur som också behöver gräset får det svårare. En liten förändring kan alltså starta en kedjereaktion.'],
 [ch('q1', 'detail', 'Vad fångar grodan i näringskedjan i texten?', ['Gräshoppan', 'Gräset', 'Ormen', 'Höken'],
     'En gräshoppa äter gräset, en groda fångar gräshoppan, och en orm äter grodan.', 'カエルはバッタを{捕|つか}まえます。'),
  ch('q2', 'usage', 'Vad kallas ett djur som ett annat djur fångar för att äta?', ['Ett byte', 'Ett topprovdjur', 'En näringsväv', 'En kedjereaktion'],
     'Varje djur i mitten av kedjan är alltså både jägare och byte.', 'ほかの{動物|どうぶつ}が{食|た}べるために{捕|つか}まえる{動物|どうぶつ}を「byte（{獲物|えもの}）」と{言|い}います。'),
  tf('q3', 'detail', 'Nästan all energi överförs till nästa steg i kedjan.', False,
     'Varje steg överför bara en liten del av energin till nästa, ungefär en tiondel.', '{次|つぎ}の{段階|だんかい}に{移|うつ}るエネルギーは{一部|いちぶ}だけで、{約|やく}10{分|ぶん}の1です。'),
  ch('q4', 'inference', 'Varför finns det bara några få topprovdjur?', ['Det finns lite energi kvar högst upp i kedjan', 'De äter bara plankton', 'Andra djur jagar dem', 'De lever bara i havet'],
     'Därför finns det många gräshoppor, färre grodor och bara några få topprovdjur.', '{上|うえ}の{段階|だんかい}ほどエネルギーが{少|すく}なくなるので、{頂点捕食者|ちょうてんほしょくしゃ}はわずかしかいません。'),
  tf('q5', 'inference', 'Om grodorna försvinner kan det bli mindre gräs.', True,
     'Då blir det mindre gräs, och djur som också behöver gräset får det svårare.', 'カエルがいなくなるとバッタが{増|ふ}え、{草|くさ}が{減|へ}ってしまいます。')])
conv = ('Ni pratar om näringsvävar och om vad som händer när naturen förändras.',
 ['Kan du rita en näringsväv från en plats du känner till?', 'Vilka topprovdjur finns i Japan?',
  'Känner du till ett exempel där människor har rubbat jämvikten i naturen?', 'Vad tycker du att man ska göra när en art håller på att försvinna?'])
fd(81, 'jamvikten-i-naringsvaven', 'Jämvikten i näringsväven', '{食物網|しょくもつもう}のつり{合|あ}い',
   'Lär dig förklara hur energi går från art till art i en näringsväv och vad som kan hända när en art försvinner.',
   '{食物網|しょくもつもう}の{中|なか}でエネルギーがどのように{種|しゅ}から{種|しゅ}へ{移|うつ}るか、そしてある{種|しゅ}がいなくなると{何|なに}が{起|お}こりうるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
