import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.elektrolys.1', explanation={
 'sv': 'Elektrolys är motsatsen till det som händer i en bränslecell: där blir vätgas och syre till el och vatten, här blir el och vatten till vätgas och syre. I en fabrik för elektrolys bubblar gasen upp ur vattnet. Ordet används både i kemi och i nyheter om energi.',
 'ja': '{電気分解|でんきぶんかい}は、{燃料電池|ねんりょうでんち}の{中|なか}で{起|お}きることの{逆|ぎゃく}です。{燃料電池|ねんりょうでんち}では{水素|すいそ}と{酸素|さんそ}が{電気|でんき}と{水|みず}になりますが、{電気分解|でんきぶんかい}では{電気|でんき}と{水|みず}から{水素|すいそ}と{酸素|さんそ}ができます。{電気分解|でんきぶんかい}の{工場|こうじょう}では、ガスが{水|みず}の{中|なか}から{泡|あわ}になって{上|あ}がってきます。{化学|かがく}でも、エネルギーのニュースでも{使|つか}われる{言葉|ことば}です。'})
fix('s.drönare.1', explanation={
 'sv': 'En drönare är en liten flygande maskin utan pilot. Någon styr den från marken, ofta med en kamera så att man kan se vad den ser. Drönare används både i krig, för att se var fienden är, och i fredstid, till exempel för att filma eller för att leverera paket.',
 'ja': '「drönare」は、{機内|きない}にパイロットがいない{小|ちい}さな{飛行物体|ひこうぶったい}です。{地上|ちじょう}の{人|ひと}がカメラを{使|つか}って{操縦|そうじゅう}し、{見|み}えるものを{確認|かくにん}します。{戦争|せんそう}で{敵|てき}の{居場所|いばしょ}を{探|さぐ}るためにも、{平時|へいじ}の{撮影|さつえい}や{荷物|にもつ}の{配達|はいたつ}にも{使|つか}われます。'})
fix('s.flygförbudszon.1', examples=[
 {'sv': 'Hela området runt flygplatsen är en flygförbudszon för drönare.', 'ja': '{空港|くうこう}のまわりの{地域|ちいき}は、すべてドローンの{飛行禁止区域|ひこうきんしくいき}です。'},
 {'sv': 'Under besöket var hela staden en tillfällig flygförbudszon.', 'ja': 'その{訪問|ほうもん}の{間|あいだ}、{町|まち}{全体|ぜんたい}が{一時的|いちじてき}な{飛行禁止区域|ひこうきんしくいき}になりました。'}])
reading = ('Vätgas och drönare', [
 'Vätgas kan driva bilar, bussar och lastbilar utan att det kommer ut några avgaser. I fordonet finns en vätgastank, där gasen finns under mycket högt tryck. Tanken är därför mycket stark. Man tankar vid en vätgasstation, som ser ut ungefär som en vanlig mack. I Sverige finns det ännu bara några få sådana stationer.',
 'Vätgas finns inte fritt i naturen, utan man måste framställa den. Det mesta av världens vätgas framställer man i dag av naturgas, och då blir det utsläpp av koldioxid. Men man kan också göra vätgas med elektrolys, alltså genom att skicka el genom vatten så att det delas upp i vätgas och syre. Om elen kommer från sol, vind eller vatten kallas gasen grön vätgas.',
 'Därför säger man att vätgas är en energibärare och inte en energikälla. Energin kommer från början från till exempel vinden. Vätgasen lagrar den och tar den vidare, och i fordonet blir den el igen. På samma sätt är ett batteri en energibärare.',
 'Även i luften provar man nya sätt att transportera saker. Drönare, små flygande maskiner utan människa i, används redan för att filma, mäta och leverera paket. En drönare styrs av en drönarpilot från marken. I de flesta fall gäller att drönaren ska vara inom synhåll för piloten, så att hen kan se den med egna ögon.',
 'Det finns också områden där man inte får flyga alls. Runt flygplatser, fängelser och militära områden finns flygförbudszoner. Innan man flyger ska man därför titta på en karta över zonerna, till exempel i en app. En drönare nära en flygplats kan stoppa all flygtrafik.'],
 [ch('q1', 'detail', 'Varför måste en vätgastank vara mycket stark?', ['Gasen finns under mycket högt tryck', 'Gasen är mycket tung', 'Tanken sitter på taket', 'Tanken ska hålla i hundra år'],
     'I fordonet finns en vätgastank, där gasen finns under mycket högt tryck.', 'タンクの{中|なか}の{水素|すいそ}は、とても{高|たか}い{圧力|あつりょく}がかかっているからです。'),
  ch('q2', 'usage', 'När kallas vätgas grön?', ['När den görs med el från sol, vind eller vatten', 'När den görs av naturgas', 'När tanken är grön', 'När den tankas vid en mack'],
     'Om elen kommer från sol, vind eller vatten kallas gasen grön vätgas.', '{太陽|たいよう}、{風|かぜ}、{水|みず}の{電気|でんき}で{作|つく}った{水素|すいそ}を「グリーン{水素|すいそ}」と{呼|よ}びます。'),
  tf('q3', 'inference', 'Vätgas ger energi utan att man först behöver tillföra energi.', False,
     'Därför säger man att vätgas är en energibärare och inte en energikälla.', '{水素|すいそ}はエネルギー{源|げん}ではなく、ほかから{得|え}たエネルギーを{運|はこ}ぶものです。'),
  tf('q4', 'detail', 'En drönare ska oftast vara inom synhåll för piloten.', True,
     'I de flesta fall gäller att drönaren ska vara inom synhåll för piloten, så att hen kan se den med egna ögon.', 'ほとんどの{場合|ばあい}、ドローンは{操縦士|そうじゅうし}の{目|め}の{届|とど}く{範囲|はんい}になければなりません。'),
  ch('q5', 'inference', 'Varför finns det flygförbudszoner runt flygplatser?', ['En drönare kan stoppa flygtrafiken', 'Där finns inga vätgasstationer', 'Där är det för mörkt', 'Där får man inte filma'],
     'En drönare nära en flygplats kan stoppa all flygtrafik.', '{空港|くうこう}の{近|ちか}くのドローンは、すべての{航空交通|こうくうこうつう}を{止|と}めてしまうことがあるからです。')])
conv = ('Ni pratar om ny teknik för transporter.',
 ['Tror du att vätgasbilar eller batteribilar kommer att vinna? Varför?', 'Har du flugit en drönare? Var och hur?',
  'Skulle du vilja få paket levererade med drönare? Varför eller varför inte?', 'Vilka regler för drönare tycker du är viktigast?'])
fd(420, 'vatgasfordon', 'Vätgasfordon', '{水素|すいそ}{自動車|じどうしゃ}',
   'Lär dig förklara hur vätgas framställs och används i fordon, och vilka regler som gäller när man flyger drönare.',
   '{水素|すいそ}がどのように{作|つく}られ{車両|しゃりょう}に{使|つか}われるか、そしてドローンを{飛|と}ばすときにどんな{規則|きそく}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'fordon', 'drönare'])
