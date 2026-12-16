import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bergart.1', examples=[{'sv': 'Berget utanför staden består av en hård, röd bergart.', 'ja': '{町|まち}の{外|そと}の{山|やま}は、{固|かた}くて{赤|あか}い{岩石|がんせき}でできています。'}])
fix('s.urberg.1', explanation={
 'sv': 'Urberg är berggrund som är mycket gammal, oftast mellan en och tre miljarder år. Nästan hela Sverige vilar på urberg. Förleden ur- betyder att något är mycket gammalt.',
 'ja': '「urberg」は、たいてい{十億|じゅうおく}～{三十億年前|さんじゅうおくねんまえ}にできた、とても{古|ふる}い{岩盤|がんばん}です。スウェーデンのほぼ{全土|ぜんど}が、こうした{古|ふる}い{基盤岩|きばんがん}の{上|うえ}にあります。「ur-」は「とても{古|ふる}い」という{意味|いみ}です。'})
fix('s.magmatisk.1', examples=[
 {'sv': 'Den här bergarten är magmatisk, eftersom den har bildats av smält sten.', 'ja': 'この{岩石|がんせき}は{溶|と}けた{石|いし}からできたので、{火成岩|かせいがん}です。'},
 {'sv': 'Många av Sveriges berg består av magmatiska bergarter.', 'ja': 'スウェーデンの{山|やま}の{多|おお}くは{火成岩|かせいがん}でできています。'}])
fix('s.djupbergart.1', examples=[
 {'sv': 'Djupbergarter syns bara där berget ovanför har försvunnit.', 'ja': '{深成岩|しんせいがん}は、その{上|うえ}の{岩|いわ}がなくなった{場所|ばしょ}でしか{見|み}られません。'},
 {'sv': 'Djupbergarter har ofta stora korn, eftersom de har svalnat långsamt.', 'ja': '{深成岩|しんせいがん}はゆっくり{固|かた}まったので、{粒|つぶ}が{大|おお}きいことがよくあります。'}],
 explanation={'sv': 'En djupbergart har stelnat flera kilometer ner i jorden. Där svalnar stenen mycket långsamt, ibland under miljoner år, och därför hinner kornen bli stora. Vi kan se djupbergarter i dag, eftersom vatten, is och väder under mycket lång tid har tagit bort berget ovanför.',
  'ja': '「djupbergart（{深成岩|しんせいがん}）」は、{地下|ちか}{数|すう}キロメートルのところで{固|かた}まった{岩石|がんせき}です。そこでは{何百万年|なんびゃくまんねん}もかけてとてもゆっくり{冷|さ}えるので、{粒|つぶ}が{大|おお}きく{育|そだ}ちます。{水|みず}や{氷|こおり}、{天気|てんき}がとても{長|なが}い{時間|じかん}をかけて{上|うえ}の{岩|いわ}を{取|と}り{去|さ}ったので、{今|いま}{地表|ちひょう}で{見|み}ることができます。'})
fix('s.fältspat.1', explanation={
 'sv': 'Fältspat är den vanligaste gruppen av mineral i jordens berg. I svensk granit är fältspaten ofta röd eller rosa, och det är den som ger graniten dess färg. Fältspat används bland annat när man gör porslin.',
 'ja': '「fältspat（{長石|ちょうせき}）」は、{地球|ちきゅう}の{岩石|がんせき}にもっとも{多|おお}い{鉱物|こうぶつ}のグループです。スウェーデンの{花崗岩|かこうがん}では{長石|ちょうせき}が{赤|あか}やピンクのことが{多|おお}く、それが{花崗岩|かこうがん}の{色|いろ}になります。{磁器|じき}の{原料|げんりょう}などにも{使|つか}われます。'})
reading = ('Stenarna under våra fötter', [
 'Nästan hela Sverige vilar på fast berg. Under jorden och gruset finns berggrund nästan överallt, och det mesta är urberg. Det är mer än en miljard år gammalt. Berggrunden består av olika bergarter, alltså olika sorters sten.',
 'En magmatisk bergart har bildats av het, smält sten som har svalnat och blivit hård. Om stenen svalnar långsamt, långt nere i jorden, kallas den en djupbergart. Det tar ofta miljoner år, och kornen hinner bli stora. Därför är djupbergarter grovkorniga.',
 'Den vanligaste djupbergarten i Sverige är granit. Klipporna i Bohuslän är till stor del av röd och grå granit. Om man tittar noga ser man tre sorters korn. De grå, nästan genomskinliga kornen är kvarts. De rosa eller röda är fältspat, och de små svarta och blanka är glimmer.',
 'Om den smälta stenen i stället svalnar snabbt, till exempel vid ytan efter ett vulkanutbrott, hinner kornen inte växa. Då blir bergarten finkornig. Basalt är en sådan bergart. Den är mörk och tung, och man kan inte se några korn utan lupp.',
 'Granit är mycket hård och håller länge. Därför har man länge använt den till gatsten, trappor och byggnader. Gatstenen i många svenska städer är av granit och har legat där i hundratals år.'],
 [ch('q1', 'detail', 'Hur gammalt är det mesta av berggrunden i Sverige?', ['Mer än en miljard år', 'Ungefär tusen år', 'Ungefär en miljon år', 'Mindre än hundra år'],
     'Det är mer än en miljard år gammalt.', 'スウェーデンの{岩盤|がんばん}のほとんどは、{十億年|じゅうおくねん}{以上|いじょう}{前|まえ}にできたものです。'),
  tf('q2', 'inference', 'En djupbergart har svalnat snabbt.', False,
     'Om stenen svalnar långsamt, långt nere i jorden, kallas den en djupbergart.', '{深成岩|しんせいがん}は{地下|ちか}{深|ふか}くでゆっくり{冷|さ}えてできます。'),
  ch('q3', 'detail', 'Vilken färg har fältspaten i graniten i Bohuslän?', ['Rosa eller röd', 'Svart', 'Grå', 'Blå'],
     'De rosa eller röda är fältspat, och de små svarta och blanka är glimmer.', 'ピンクや{赤|あか}の{粒|つぶ}が{長石|ちょうせき}です。'),
  ch('q4', 'usage', 'Vilket ord beskriver en sten där man inte ser några korn utan lupp?', ['Finkornig', 'Grovkornig', 'Magmatisk', 'Blank'],
     'Då blir bergarten finkornig.', '{粒|つぶ}が{小|ちい}さくて{見|み}えない{石|いし}は「finkornig（{細粒|さいりゅう}の）」と{言|い}います。'),
  ch('q5', 'inference', 'Varför används granit till gatsten?', ['Den är hård och håller länge', 'Den är lätt att bära', 'Den smälter lätt', 'Den är genomskinlig'],
     'Granit är mycket hård och håller länge.', '{花崗岩|かこうがん}はとても{固|かた}く、{長|なが}もちするからです。')])
conv = ('Ni pratar om stenar och berg där ni bor.',
 ['Vilka sorters sten finns där du kommer ifrån?', 'Har du sett granit någonstans i staden? Var?',
  'Finns det vulkaner nära där du har bott? Hur märks de?', 'Vilken sten tycker du är vackrast, och varför?'])
fd(63, 'magmatiska-bergarter', 'Magmatiska bergarter', '{火成岩|かせいがん}',
   'Lär dig förklara hur magmatiska bergarter bildas, vilka korn de består av och hur man ser skillnad på grovkorniga och finkorniga stenar.',
   '{火成岩|かせいがん}がどのようにできるか、どんな{粒|つぶ}でできているか、そして{粒|つぶ}の{粗|あら}い{石|いし}と{細|こま}かい{石|いし}の{見分|みわ}け{方|かた}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'geologi', 'bergarter'])
