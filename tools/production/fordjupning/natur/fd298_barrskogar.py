import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vattenrening.1', examples=[
 {'sv': 'Våtmarken står för en naturlig vattenrening.', 'ja': '{湿地|しっち}は{自然|しぜん}の{水|みず}の{浄化|じょうか}をしています。'},
 {'sv': 'Kommunen bygger nya våtmarker för vattenrening.', 'ja': '{市|し}は、{水|みず}を{浄化|じょうか}するために{新|あたら}しい{湿地|しっち}をつくっています。'}])
fix('s.gran.1', defSv='Ett vanligt barrträd med korta barr. Det ser ut som en triangel och kan bli mycket högt.',
 defJa='{短|みじか}い{針葉|しんよう}をもつ、よくある{針葉樹|しんようじゅ}。{三角形|さんかくけい}のような{形|かたち}で、とても{高|たか}くなることがある。')
fix('s.tallmo.1', defSv='Torr sandmark där tallarna står långt från varandra och marken är ljus och täckt av ljung.',
 defJa='{松|まつ}がまばらに{生|は}え、{地面|じめん}が{明|あか}るくヒースに{覆|おお}われている、{乾|かわ}いた{砂地|すなじ}。',
 examples=[
 {'sv': 'På tallmon är det lätt att gå, för marken är torr och öppen.', 'ja': '{乾|かわ}いた{松林|まつばやし}は{地面|じめん}が{乾|かわ}いていて{開|ひら}けているので、{歩|ある}きやすいです。'},
 {'sv': 'På tallmoarna i Norrland är marken ofta ljus och torr.', 'ja': 'ノルランドの{乾|かわ}いた{松林|まつばやし}では、{地面|じめん}が{明|あか}るく{乾|かわ}いていることがよくあります。'}],
 explanation={'sv': 'En tallmo är en typ av barrskog på torr sandmark, ofta där isen lämnade mycket sand efter istiden. Tallarna står långt från varandra, så det är ljust mellan träden. Marken är ofta ljusgrå av låga växter och lila av ljung på sensommaren.',
 'ja': '「tallmo」は、{乾|かわ}いた{砂地|すなじ}にできる{針葉樹林|しんようじゅりん}の{一種|いっしゅ}で、{氷河期|ひょうがき}のあとに{氷|こおり}がたくさんの{砂|すな}を{残|のこ}した{場所|ばしょ}によく{見|み}られます。{松|まつ}がまばらに{立|た}っているので、{木|き}の{間|あいだ}は{明|あか}るいです。{地面|じめん}は{背|せ}の{低|ひく}い{植物|しょくぶつ}で{白|しろ}っぽく、{夏|なつ}の{終|お}わりにはヒースで{紫色|むらさきいろ}になります。'})
reading = ('Den svenska barrskogen', [
 'Nästan 70 procent av Sverige är täckt av skog, och det mesta är barrskog. De två vanligaste träden är gran och tall. Båda har barr i stället för löv och har kvar dem på vintern. Fröna sitter i kottar.',
 'Tallen klarar torr och mager mark. På en tallmo står tallarna långt från varandra, och det är ljust mellan träden. Marken är ofta täckt av ljung, som blommar lila i slutet av sommaren. Granen vill ha fuktigare mark och klarar skugga bättre. I en granskog är det därför mörkt, och unga granar kan växa under de gamla.',
 'Skogen ger oss virke att bygga hus av och papper. Men den gör också annat för oss. När regnvatten rinner genom skogsmarken och genom myrar, sker en naturlig vattenrening. Skogen är också en kolsänka: träden tar upp koldioxid ur luften när de växer, och kolet stannar i trä och mark.',
 'Hur mycket koldioxid skogen tar upp beror på hur vi använder den. Om man tar ner många träd på en gång, släpper marken ut koldioxid under flera år. Därför diskuterar forskare och politiker hur mycket skog man kan ta ner.',
 'Ett ekosystem kan också kollapsa om det får det för svårt, till exempel vid torka, storm eller när det kommer för många skadedjur. Efter varma och torra somrar har en liten skalbagge dödat många granar i södra Sverige. Därför planterar man i dag ofta flera sorters träd tillsammans, så att skogen klarar förändringar bättre.'],
 [ch('q1', 'detail', 'Vilka är de två vanligaste träden i den svenska barrskogen?', ['Gran och tall', 'Björk och ek', 'Gran och björk', 'Tall och ek'],
     'De två vanligaste träden är gran och tall.', 'もっとも{多|おお}い{二|ふた}つの{木|き}は、トウヒとマツです。'),
  ch('q2', 'detail', 'Hur ser det ut på en tallmo?', ['Tallarna står långt från varandra, och det är ljust', 'Det är mörkt och tätt mellan träden', 'Det växer mest unga granar', 'Marken är våt som en myr'],
     'På en tallmo står tallarna långt från varandra, och det är ljust mellan träden.', '{乾|かわ}いた{松林|まつばやし}では{松|まつ}がまばらに{立|た}っていて、{木|き}の{間|あいだ}は{明|あか}るいです。'),
  ch('q3', 'usage', 'Vad betyder det att skogen är en kolsänka?', ['Den tar upp koldioxid ur luften', 'Den släpper ut mycket kol', 'Den ger virke till hus', 'Den gör vattnet renare'],
     'Skogen är också en kolsänka: träden tar upp koldioxid ur luften när de växer, och kolet stannar i trä och mark.', '{森|もり}は{炭素吸収源|たんそきゅうしゅうげん}です。{木|き}は{育|そだ}つときに{空気|くうき}から{二酸化炭素|にさんかたんそ}を{取|と}り{込|こ}み、{炭素|たんそ}は{木|き}や{土|つち}の{中|なか}にとどまります。'),
  tf('q4', 'inference', 'Unga granar kan växa i skuggan under gamla granar.', True,
     'I en granskog är det därför mörkt, och unga granar kan växa under de gamla.', 'トウヒの{森|もり}は{暗|くら}いですが、{若|わか}いトウヒは{古|ふる}い{木|き}の{下|した}でも{育|そだ}ちます。'),
  tf('q5', 'inference', 'En skog med flera sorters träd klarar förändringar bättre.', True,
     'Därför planterar man i dag ofta flera sorters träd tillsammans, så att skogen klarar förändringar bättre.', 'そのため{今|いま}では、{森|もり}が{変化|へんか}に{強|つよ}くなるよう、いろいろな{種類|しゅるい}の{木|き}を{一緒|いっしょ}に{植|う}えることがよくあります。')])
conv = ('Ni pratar om skogen och hur den används.',
 ['Hur ser skogen ut där du kommer ifrån? Vilka träd är vanligast?', 'Vad gör du helst i skogen?',
  'Är det rätt att ta ner skog för att bygga hus av trä? Varför?', 'Vilka saker hemma hos dig är gjorda av virke eller papper?'])
fd(298, 'barrskogar', 'Barrskogar', '{針葉樹林|しんようじゅりん}',
   'Lär dig beskriva den svenska barrskogen och förklara vad skogen gör för oss, till exempel för klimatet och vattnet, och vad som kan hota den.',
   'スウェーデンの{針葉樹林|しんようじゅりん}について{説明|せつめい}し、{森|もり}が{気候|きこう}や{水|みず}のために{何|なに}をしているか、そして{何|なに}が{森|もり}をおびやかすかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'skog'])
