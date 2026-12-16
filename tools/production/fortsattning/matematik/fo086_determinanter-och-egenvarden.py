import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.egenvärde.1', explanation={
 'sv': 'Varje egenvektor har ett egenvärde. Om egenvärdet är 2 blir vektorn dubbelt så lång, om det är 0,5 blir den hälften så lång. Ett negativt egenvärde betyder att vektorn byter till motsatt riktning. Egenvärden visar till exempel om något växer eller blir mindre efter lång tid.',
 'ja': 'それぞれの{固有|こゆう}ベクトルには{固有値|こゆうち}があります。{固有値|こゆうち}が2ならベクトルの{長|なが}さは2{倍|ばい}に、0.5なら{半分|はんぶん}になります。{固有値|こゆうち}が{負|ふ}なら、ベクトルは{反対|はんたい}{向|む}きになります。{固有値|こゆうち}からは、たとえば{何|なに}かが{長|なが}い{時間|じかん}のあとに{大|おお}きくなるか{小|ちい}さくなるかがわかります。'})
fix('s.transformation.1',
 examples=[{'sv': 'En transformation som vrider planet kan skrivas som en matris.', 'ja': '{平面|へいめん}を{回|まわ}す{変換|へんかん}は、{行列|ぎょうれつ}で{表|あらわ}すことができます。'},
  {'sv': 'Att vrida en figur är ett exempel på en transformation.', 'ja': '{図形|ずけい}を{回|まわ}すことは、{変換|へんかん}の{一例|いちれい}です。'}],
 explanation={
 'sv': 'En transformation är en regel som flyttar varje punkt till en ny plats. Om origo stannar kvar, raka linjer förblir raka och rutnätet förblir jämnt, kan transformationen skrivas som en 2 × 2-matris. Vrida, sträcka och spegla är vanliga exempel. I vardagen betyder transformation en stor förändring.',
 'ja': '「transformation（{変換|へんかん}）」は、すべての{点|てん}を{新|あたら}しい{場所|ばしょ}に{動|うご}かす{規則|きそく}です。{原点|げんてん}が{動|うご}かず、まっすぐな{線|せん}がまっすぐなままで、{方眼|ほうがん}が{均等|きんとう}なままなら、その{変換|へんかん}は2×2{行列|ぎょうれつ}で{表|あらわ}せます。{回|まわ}す、{伸|の}ばす、{反転|はんてん}させるなどがよくある{例|れい}です。{日常|にちじょう}では「{大|おお}きな{変化|へんか}」という{意味|いみ}になります。'})
reading = ('Tal som säger mycket om en matris', [
 'En matris kan beskriva en transformation av planet, alltså en regel som flyttar varje punkt till en ny plats. En rotation vrider alla punkter runt origo, och andra matriser sträcker eller trycker ihop planet. Många datorprogram som ändrar bilder räknar på det här sättet.',
 'Determinanten är ett tal som säger mycket om en sådan matris. För en 2 × 2-matris räknar man elementen korsvis: för matrisen med raderna 3, 1 och 2, 4 blir determinanten 3 · 4 − 1 · 2 = 10. Determinanten är skalfaktorn för ytor. En liten kvadrat i planet får en area som är tio gånger större.',
 'Om determinanten är noll trycks hela planet ihop till en linje. Då kan man inte komma tillbaka, och matrisen är inte inverterbar. En rotation har däremot alltid determinanten 1, eftersom ytorna inte ändras.',
 'De flesta vektorer byter riktning när matrisen verkar på dem. Men vissa behåller sin riktning och blir bara längre eller kortare. De kallas egenvektorer. Talet som visar hur mycket längre de blir kallas egenvärde. Om egenvärdet är 2 blir egenvektorn dubbelt så lång.',
 'För att hitta egenvärdena löser man den karakteristiska ekvationen. För matrisen ovan blir egenvärdena 2 och 5. Sedan kan man ofta diagonalisera matrisen, alltså skriva om den så att egenvärdena står på huvuddiagonalen och det står nollor på alla andra platser. Då blir det mycket lättare att räkna ut vad som händer efter många steg.'],
 [ch('q1', 'detail', 'Vad är determinanten för matrisen med raderna 3, 1 och 2, 4?', ['10', '14', '7', '2'],
     'För en 2 × 2-matris räknar man elementen korsvis: för matrisen med raderna 3, 1 och 2, 4 blir determinanten 3 · 4 − 1 · 2 = 10.', '3 · 4 − 1 · 2 ＝ 10 です。'),
  tf('q2', 'inference', 'En matris med determinanten noll är inverterbar.', False,
     'Då kan man inte komma tillbaka, och matrisen är inte inverterbar.', '{行列式|ぎょうれつしき}が0の{行列|ぎょうれつ}は{平面|へいめん}を{線|せん}につぶしてしまうので、{逆行列|ぎゃくぎょうれつ}をもちません。'),
  ch('q3', 'usage', 'Varför har en rotation determinanten 1?', ['Ytorna ändras inte', 'Den trycker ihop planet', 'Den gör ytor dubbelt så stora', 'Den har inga egenvektorer'],
     'En rotation har däremot alltid determinanten 1, eftersom ytorna inte ändras.', '{回転|かいてん}では{面積|めんせき}が{変|か}わらないので、{行列式|ぎょうれつしき}は1です。'),
  ch('q4', 'detail', 'Vad händer med en egenvektor när matrisen verkar på den?', ['Den behåller sin riktning men blir längre eller kortare', 'Den vrids åt ett nytt håll', 'Den blir alltid nollvektorn', 'Den byter plats med en annan vektor'],
     'Men vissa behåller sin riktning och blir bara längre eller kortare.', '{固有|こゆう}ベクトルは{向|む}きが{変|か}わらず、{長|なが}さだけが{変|か}わります。'),
  tf('q5', 'detail', 'Man löser den karakteristiska ekvationen för att hitta egenvärdena.', True,
     'För att hitta egenvärdena löser man den karakteristiska ekvationen.', '{固有値|こゆうち}は{固有方程式|こゆうほうていしき}を{解|と}いて{求|もと}めます。')])
conv = ('Ni pratar om hur matriser kan ändra bilder och former.',
 ['Vilka program eller appar känner du till som vrider eller sträcker bilder?', 'Hur skulle du förklara vad en determinant visar för någon som inte läser matematik?',
  'Varför tror du att det är bra att kunna räkna ut vad som händer efter många steg?', 'Vilket av dagens ord tycker du är svårast att komma ihåg?'])
fo(86, 'determinanter-och-egenvarden', 'Determinanter och egenvärden', '{行列式|ぎょうれつしき}と{固有値|こゆうち}',
   'Lär dig räkna ut och tolka determinanten för en matris och förklara vad egenvektorer och egenvärden säger om hur en matris ändrar planet.',
   '{行列|ぎょうれつ}の{行列式|ぎょうれつしき}を{計算|けいさん}して{解釈|かいしゃく}し、{固有|こゆう}ベクトルと{固有値|こゆうち}が、{行列|ぎょうれつ}による{平面|へいめん}の{変化|へんか}について{何|なに}を{示|しめ}すかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'algebra'])
