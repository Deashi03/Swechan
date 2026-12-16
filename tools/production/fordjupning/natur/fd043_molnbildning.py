import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.corioliseffekt.1', explanation={
 'sv': 'Corioliseffekten är en följd av jordens rotation. När luft rör sig över långa avstånd, snurrar jorden under den. Därför ser det ut som om vinden böjer av åt höger på norra halvklotet och åt vänster på södra. Det gör att vinden snurrar runt högtryck och lågtryck, i stället för att blåsa rakt. Effekten har fått sitt namn efter en fransk forskare.',
 'ja': '「corioliseffekt」は{地球|ちきゅう}の{自転|じてん}によって{生|う}まれます。{空気|くうき}が{長|なが}い{距離|きょり}を{動|うご}く{間|あいだ}に、{下|した}の{地球|ちきゅう}が{回|まわ}ります。そのため、{風|かぜ}は{北半球|きたはんきゅう}では{右|みぎ}へ、{南半球|みなみはんきゅう}では{左|ひだり}へそれるように{見|み}えます。その{結果|けっか}、{風|かぜ}は{高気圧|こうきあつ}や{低気圧|ていきあつ}のまわりを、まっすぐではなく{回|まわ}るように{吹|ふ}きます。フランスの{科学者|かがくしゃ}の{名前|なまえ}にちなんでいます。'})
fix('s.virvel.1', explanation={
 'sv': 'En virvel är vatten eller luft som snurrar runt på samma ställe. Där vattnet rinner snabbt i en älv bildas ofta virvlar, och de kan dra ner saker under ytan. Därför är det farligt att bada där.',
 'ja': '「virvel」は、{同|おな}じ{場所|ばしょ}でぐるぐる{回|まわ}る{水|みず}や{空気|くうき}、つまり「{渦|うず}」です。{川|かわ}の{流|なが}れが{速|はや}いところではよく{渦|うず}ができ、ものを{水|みず}の{中|なか}に{引|ひ}き{込|こ}むことがあります。だから、そこで{泳|およ}ぐのは{危険|きけん}です。'})
fix('s.virvel.2', examples=[
 {'sv': 'Det blev en lång virvel på trumman innan vinnaren presenterades.', 'ja': '{勝者|しょうしゃ}が{発表|はっぴょう}される{前|まえ}に、{長|なが}いドラムロールが{鳴|な}りました。'},
 {'sv': 'När kungen kom slog musikerna en virvel på trummorna.', 'ja': '{王|おう}さまが{来|く}ると、{演奏者|えんそうしゃ}たちは{太鼓|たいこ}でロールを{打|う}ちました。'}])
reading = ('Hur luften rör sig och moln bildas', [
 'Solen värmer jorden olika mycket. Vid ekvatorn är det varmt, och där stiger luften. Längre norrut och söderut sjunker den igen. På så sätt cirkulerar luften i stora hjul på båda halvkloten.',
 'Nära marken strömmar luft in mot ekvatorn i stället för den luft som har stigit. Det är passadvindarna. De blåser nästan hela året åt samma håll, och förr seglade skeppen med dem över Atlanten.',
 'Men vinden blåser inte rakt. Eftersom jorden snurrar, böjer vinden av åt höger på norra halvklotet och åt vänster på södra. Det kallas corioliseffekten. Därför kommer passadvinden från nordost på norra halvklotet. Corioliseffekten gör också att luften rör sig i en stor virvel runt ett lågtryck.',
 'När luft stiger blir den kallare. Kall luft kan inte hålla lika mycket vattenånga som varm luft, så en del av ångan blir till vatten. Men vattenånga har svårt att bli droppar i helt ren luft. Den behöver en kondensationskärna, till exempel ett litet korn av damm, sot eller salt från havet. Så börjar molnbildningen.',
 'Ett moln består av miljarder molndroppar. En molndroppe är så liten och lätt att den kan sväva i luften. Högt uppe, där det är mycket kallt, består molnen i stället av iskristaller. Först när många droppar eller kristaller slår sig ihop blir de så tunga att de faller som regn eller snö.'],
 [ch('q1', 'detail', 'Var stiger den varma luften?', ['Vid ekvatorn', 'Längst norrut', 'Över Atlanten', 'Över bergen'],
     'Vid ekvatorn är det varmt, och där stiger luften.', '{赤道|せきどう}は{暖|あたた}かいので、そこで{空気|くうき}が{上|のぼ}ります。'),
  ch('q2', 'detail', 'Varifrån kommer passadvinden på norra halvklotet?', ['Från nordost', 'Från sydost', 'Från väster', 'Från söder'],
     'Därför kommer passadvinden från nordost på norra halvklotet.', '{北半球|きたはんきゅう}では、{貿易風|ぼうえきふう}は{北東|ほくとう}から{吹|ふ}きます。'),
  tf('q3', 'inference', 'Om jorden inte snurrade skulle vinden blåsa mer rakt.', True,
     'Eftersom jorden snurrar, böjer vinden av åt höger på norra halvklotet och åt vänster på södra.', '{風|かぜ}がそれるのは{地球|ちきゅう}が{回|まわ}っているからです。{回|まわ}っていなければ、{風|かぜ}はもっとまっすぐ{吹|ふ}くはずです。'),
  ch('q4', 'usage', 'Vad kallas den lilla partikel som en molndroppe börjar växa på?', ['Kondensationskärna', 'Iskristall', 'Virvel', 'Halvklot'],
     'Den behöver en kondensationskärna, till exempel ett litet korn av damm, sot eller salt från havet.', '{雲粒|くもつぶ}ができ{始|はじ}める{小|ちい}さな{粒子|りゅうし}を「kondensationskärna（{凝結核|ぎょうけつかく}）」と{言|い}います。'),
  tf('q5', 'detail', 'En molndroppe är så tung att den faller direkt som regn.', False,
     'En molndroppe är så liten och lätt att den kan sväva i luften.', '{雲粒|くもつぶ}はとても{小|ちい}さくて{軽|かる}いので、{空中|くうちゅう}に{浮|う}かんでいられます。')])
conv = ('Ni pratar om vind, moln och väder.',
 ['Vilka sorters moln brukar du se där du bor?', 'Hur märker man att det blir molnbildning en varm sommardag?',
  'Har du varit på södra halvklotet? Vad var annorlunda?', 'Varför tror du att passadvindarna var viktiga förr?'])
fd(43, 'molnbildning', 'Molnbildning', '{雲|くも}の{発生|はっせい}',
   'Lär dig förklara hur luften cirkulerar runt jorden, varför vinden böjer av och hur moln bildas av droppar och iskristaller.',
   '{地球|ちきゅう}のまわりで{空気|くうき}がどのように{循環|じゅんかん}するか、なぜ{風|かぜ}がそれるのか、そして{雲|くも}が{水滴|すいてき}や{氷晶|ひょうしょう}からどのようにできるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['meteorologi', 'moln', 'vind'])
