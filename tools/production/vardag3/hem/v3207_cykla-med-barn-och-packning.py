import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En cykeltur till sjön', [
 'Det är söndag, och Anna och Omar ska göra en cykeltur till sjön med sina två barn. De har ingen bil, så de tar cykeln nästan överallt.',
 'Anna har en lådcykel. Den lilla, Elsa, sitter i lådan med en matsäck. Omar har en vanlig cykel med en barnsits bak, där deras son Nils sitter. Båda barnen har hjälm, eftersom det är lagkrav för barn.',
 'Före turen pumpar Omar däcken med cykelpumpen. Han ser att den ena stänkskärmen sitter löst och skruvar fast den. – Annars blir vi blöta om det regnar, säger han.',
 'Vägen till sjön går uppför en lång backe. Anna har elcykel, så hon kommer lätt upp, men Omar får trampa hårt. På cykelvägen kan de cykla sida vid sida och prata en stund.',
 'Vid sjön äter de och badar. En granne bjuder Omar på en öl, men han säger nej tack. – Jag ska cykla hem med Nils, och man ska inte cykla påverkad. Han tar en kaffe i stället.',
 ], [
  ch('q1', 'detail', 'Var sitter Elsa?', ['I lådan på lådcykeln', 'I en barnsits bak', 'På egen cykel', 'I en barnvagn'],
     'Den lilla, Elsa, sitter i lådan med en matsäck.', '{小|ちい}さいエルサはカーゴバイクの{箱|はこ}に{座|すわ}っています。'),
  tf('q2', 'detail', 'Barnen har hjälm för att det är lagkrav.', True,
     'Båda barnen har hjälm, eftersom det är lagkrav för barn.', '{子|こ}どもはヘルメットをかぶることが{法律|ほうりつ}で{決|き}まっているので、ふたりともかぶっています。'),
  ch('q3', 'usage', 'Varför skruvar Omar fast stänkskärmen?', ['Så att de inte blir blöta.', 'Så att cykeln går fortare.', 'Så att Nils kan sitta bättre.', 'Så att däcken får luft.'],
     '– Annars blir vi blöta om det regnar, säger han.', '{泥除|どろよ}けがないと、{雨|あめ}のときに{濡|ぬ}れてしまうからです。'),
  ch('q4', 'inference', 'Varför kommer Anna lättare uppför backen än Omar?', ['Hon har elcykel.', 'Hon har inget barn med sig.', 'Hon cyklar oftare.', 'Hennes cykel är ny.'],
     'Anna har elcykel, så hon kommer lätt upp, men Omar får trampa hårt.', 'アンナは{電動|でんどう}アシスト{自転車|じてんしゃ}なので、{楽|らく}に{坂|さか}を{上|のぼ}れます。'),
  tf('q5', 'inference', 'Omar dricker en öl vid sjön.', False,
     'Han tar en kaffe i stället.', 'オマルは{帰|かえ}りに{自転車|じてんしゃ}に{乗|の}るので、ビールを{断|ことわ}ってコーヒーを{飲|の}みます。'),
 ])
conv = ('Ni pratar om att cykla i vardagen och på fritiden.',
 ['Tar du ofta cykeln? Vart?', 'Vad tycker du om elcyklar och lådcyklar?', 'Hur skjutsar man barn på cykel i Japan och i Sverige?', 'Vart skulle du vilja göra en cykeltur?'])
v3(207, 'cykla-med-barn-och-packning', 'Cykla med barn och packning', '{子|こ}どもや{荷物|にもつ}を{乗|の}せて{自転車|じてんしゃ}に{乗|の}る',
   'Lär dig berätta om olika sorters cyklar, hur du gör cykeln klar för en tur och vad som gäller när du cyklar med barn.',
   'いろいろな{種類|しゅるい}の{自転車|じてんしゃ}や、{出|で}かける{前|まえ}の{準備|じゅんび}、{子|こ}どもを{乗|の}せて{走|はし}るときの{決|き}まりについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'cykel', 'trafik'],
   factSources=[('Barn under 15 år måste använda cykelhjälm i Sverige.', 'Transportstyrelsen: Cykelhjälm (transportstyrelsen.se)', 'årligen')])
