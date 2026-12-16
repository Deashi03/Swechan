import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.med-blotta-ögat.1', defSv='Utan något som gör saker större, bara med sina egna ögon.',
 defJa='{物|もの}を{大|おお}きく{見|み}せる{道具|どうぐ}を{使|つか}わずに、{自分|じぶん}の{目|め}だけで。',
 explanation={'sv': 'Med blotta ögat betyder utan något som gör saker större, till exempel en lupp eller ett mikroskop. Man säger att något syns eller inte syns med blotta ögat. Ordet i mitten är en gammal form som bara finns kvar i några få uttryck.',
  'ja': '「med blotta ögat」は、ルーペや{顕微鏡|けんびきょう}など、ものを{大|おお}きく{見|み}せる{道具|どうぐ}を{使|つか}わずに、という{意味|いみ}です。「〜が{肉眼|にくがん}で{見|み}える／{見|み}えない」のように{使|つか}います。「blotta」は{古|ふる}い{形|かたち}で、いくつかの{決|き}まった{表現|ひょうげん}にだけ{残|のこ}っています。'})
fix('s.tidvatten.1', examples=[
 {'sv': 'Vid lågt tidvatten kunde vi gå långt ut på sanden.', 'ja': '{潮|しお}が{引|ひ}いているときは、{砂|すな}の{上|うえ}をずっと{遠|とお}くまで{歩|ある}けました。'},
 {'sv': 'Vid högt tidvatten låg stranden under vatten.', 'ja': '{満潮|まんちょう}のときには、{浜辺|はまべ}は{水|みず}の{下|した}にありました。'}])
reading = ('Planeterna närmast solen', [
 'Merkurius och Venus är de två planeter som ligger närmast solen. Merkurius har en omloppstid på bara 88 dygn, alltså går den ett varv runt solen på mindre än tre månader. Venus behöver 225 dygn, och jorden ett år. Ju längre från solen en planet ligger, desto längre är omloppstiden.',
 'Venus är nästan lika stor som vårt jordklot, men den är inte beboelig. Den tjocka atmosfären håller kvar värmen, och yttemperaturen är ungefär 460 grader. Venus har ingen måne, och det har inte Merkurius heller.',
 'Venus är så ljus att man lätt kan se den med blotta ögat. Eftersom den ligger närmare solen än jorden, syns den aldrig mitt i natten. Under vissa månader lyser den i öster före soluppgången, och då kallas den morgonstjärna. Under andra månader syns den i väster efter solnedgången som aftonstjärna. Det är alltså samma planet.',
 'Jorden är den enda planeten som vi vet har liv. Den har en lagom temperatur, vatten och en atmosfär som skyddar mot farlig strålning. Jordaxeln lutar ungefär 23 grader. Därför får norra och södra halvklotet olika mycket sol under året, och vi får årstider.',
 'Jorden har en stor måne. Månen drar i havet, och det ger tidvatten: havet stiger och sjunker två gånger om dygnet. I Östersjön märks tidvattnet nästan inte, men vid Atlantens kuster kan skillnaden vara flera meter.'],
 [ch('q1', 'detail', 'Hur lång är Merkurius omloppstid?', ['88 dygn', '225 dygn', 'Ett år', 'Ett dygn'],
     'Merkurius har en omloppstid på bara 88 dygn, alltså går den ett varv runt solen på mindre än tre månader.', '{水星|すいせい}の{公転周期|こうてんしゅうき}はたった88{日|にち}です。'),
  tf('q2', 'detail', 'Venus är beboelig.', False,
     'Venus är nästan lika stor som vårt jordklot, men den är inte beboelig.', '{金星|きんせい}は{地球|ちきゅう}とほぼ{同|おな}じ{大|おお}きさですが、{生物|せいぶつ}は{住|す}めません。'),
  ch('q3', 'usage', 'Vad kallas Venus när den syns i väster efter solnedgången?', ['Aftonstjärna', 'Morgonstjärna', 'Måne', 'Jordklot'],
     'Under andra månader syns den i väster efter solnedgången som aftonstjärna.', '{日没後|にちぼつご}に{西|にし}の{空|そら}に{見|み}える{金星|きんせい}は「aftonstjärna（{宵|よい}の{明星|みょうじょう}）」です。'),
  ch('q4', 'inference', 'Varför har vi årstider på jorden?', ['Jordaxeln lutar', 'Månen drar i havet', 'Jorden har en atmosfär', 'Venus ligger nära solen'],
     'Därför får norra och södra halvklotet olika mycket sol under året, och vi får årstider.', '{地軸|ちじく}が{傾|かたむ}いているので、{北半球|きたはんきゅう}と{南半球|みなみはんきゅう}が{受|う}ける{日光|にっこう}の{量|りょう}が{一年|いちねん}の{間|あいだ}に{変|か}わり、{季節|きせつ}ができます。'),
  tf('q5', 'inference', 'Vid Östersjön är det svårt att märka tidvattnet.', True,
     'I Östersjön märks tidvattnet nästan inte, men vid Atlantens kuster kan skillnaden vara flera meter.', 'バルト{海|かい}では{潮|しお}の{干満|かんまん}はほとんど{感|かん}じられません。')])
conv = ('Ni pratar om planeterna och om att titta på himlen.',
 ['Har du sett morgonstjärnan eller aftonstjärnan? När?', 'Vad kan man se på himlen med blotta ögat där du bor?',
  'Har du varit vid en kust med stort tidvatten?', 'Tror du att det finns andra beboeliga planeter? Varför?'])
fd(85, 'jorden-och-dess-grannar', 'Jorden och dess grannar', '{地球|ちきゅう}と{近|ちか}くの{惑星|わくせい}',
   'Lär dig jämföra Merkurius, Venus och jorden och förklara varför Venus syns morgon och kväll, varför vi har årstider och vad som ger tidvatten.',
   '{水星|すいせい}、{金星|きんせい}、{地球|ちきゅう}を{比|くら}べ、{金星|きんせい}がなぜ{朝|あさ}と{夕方|ゆうがた}に{見|み}えるのか、なぜ{季節|きせつ}があるのか、{潮|しお}の{干満|かんまん}は{何|なに}によって{起|お}こるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'planeter'])
