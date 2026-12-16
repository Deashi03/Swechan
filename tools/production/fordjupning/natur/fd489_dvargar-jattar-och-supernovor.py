import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Stjärnornas olika liv', [
 'Astronomer delar in stjärnorna i spektralklasser efter deras spektrum och temperatur. De hetaste stjärnorna, i klass O och B, lyser blåvitt. Sedan kommer klasserna A, F, G och K, och de svalaste stjärnorna, i klass M, lyser rött.',
 'Solen är en gul dvärg i spektralklass G. Trots namnet är den inte liten, men den är mycket mindre än jättarna. De vanligaste stjärnorna i Vintergatan är röda dvärgar. De är små och svala och lyser så svagt att man inte kan se en enda av dem utan teleskop. Eftersom de använder sin energi långsamt, kan de lysa i tusentals miljarder år.',
 'Hur en stjärna slutar sitt liv beror på hur stor massa den har. Om ungefär fem miljarder år har solen använt det mesta av vätet i sin kärna. Då sväller den och blir en röd jätte, som kanske blir så stor att den når fram till jordens bana. Till slut slungar den ut sina yttre skikt i rymden. Gasen bildar ett lysande skal, en planetarisk nebulosa. Kvar i mitten blir en vit dvärg, en liten och mycket tät stjärna som långsamt svalnar.',
 'De största stjärnorna, superjättarna, har ett kortare liv och ett mycket häftigare slut. När bränslet tar slut, faller kärnan ihop på mindre än en sekund. Då blir det en supernova, en enorm explosion som kan lysa starkare än en hel galax i flera veckor.',
 'Från explosionen går en kraftig chockvåg ut i rymden. Den sprider de grundämnen som har bildats i stjärnan, till exempel järn, och den kan trycka ihop gasmoln så att nya stjärnor föds.'],
 [ch('q1', 'detail', 'Vilken spektralklass har solen?', ['G', 'M', 'O', 'B'],
     'Solen är en gul dvärg i spektralklass G.', '{太陽|たいよう}はスペクトル{型|がた}Gの{黄色矮星|おうしょくわいせい}です。'),
  tf('q2', 'detail', 'Röda dvärgar är de vanligaste stjärnorna i Vintergatan.', True,
     'De vanligaste stjärnorna i Vintergatan är röda dvärgar.', '{天|あま}の{川|がわ}{銀河|ぎんが}でもっとも{多|おお}い{星|ほし}は{赤色矮星|せきしょくわいせい}です。'),
  ch('q3', 'usage', 'Vad blir kvar i mitten när solen har slungat ut sina yttre skikt?', ['En vit dvärg', 'En röd jätte', 'En superjätte', 'En supernova'],
     'Kvar i mitten blir en vit dvärg, en liten och mycket tät stjärna som långsamt svalnar.', '{中心|ちゅうしん}には、ゆっくり{冷|ひ}えていく{小|ちい}さくてとても{密度|みつど}の{高|たか}い{白色矮星|はくしょくわいせい}が{残|のこ}ります。'),
  tf('q4', 'inference', 'Solen kommer att sluta sitt liv som en supernova.', False,
     'De största stjärnorna, superjättarna, har ett kortare liv och ett mycket häftigare slut.', 'スーパーノヴァになるのは{超巨星|ちょうきょせい}のような{最大|さいだい}の{星|ほし}です。{太陽|たいよう}は{白色矮星|はくしょくわいせい}になります。'),
  ch('q5', 'detail', 'Vad kan chockvågen från en supernova göra?', ['Trycka ihop gasmoln så att nya stjärnor föds', 'Göra solen till en röd jätte', 'Skapa en röd dvärg', 'Få kärnan att växa'],
     'Den sprider de grundämnen som har bildats i stjärnan, till exempel järn, och den kan trycka ihop gasmoln så att nya stjärnor föds.', '{衝撃波|しょうげきは}はガス{雲|うん}を{押|お}し{縮|ちぢ}めて、{新|あたら}しい{星|ほし}を{生|う}み{出|だ}すことがあります。')])
conv = ('Ni pratar om stjärnornas liv och död.',
 ['Vad tycker du om att solen en dag blir en röd jätte?', 'Har du sett en planetarisk nebulosa på en bild? Hur såg den ut?',
  'Varför tror du att människor i alla tider har varit intresserade av stjärnorna?', 'Vilka stjärnor har namn på japanska?'])
fd(489, 'dvargar-jattar-och-supernovor', 'Dvärgar, jättar och supernovor', '{矮星|わいせい}、{巨星|きょせい}、{超新星|ちょうしんせい}',
   'Lär dig förklara hur man delar in stjärnor efter färg och temperatur, och hur olika stora stjärnor slutar sina liv.',
   '{星|ほし}を{色|いろ}と{温度|おんど}でどう{分類|ぶんるい}するか、そして{大|おお}きさの{違|ちが}う{星|ほし}がどのように{一生|いっしょう}を{終|お}えるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'stjärnor'])
