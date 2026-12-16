import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Tabeller av tal', [
 'En avståndstabell visar hur långt det är mellan olika städer. Varje rad är en stad och varje kolumn är en stad. Där en rad och en kolumn möts står avståndet i kilometer, till exempel ungefär 470 kilometer mellan Stockholm och Göteborg. En tabell med tre städer har tre rader och tre kolumner, så den är kvadratisk. På huvuddiagonalen står bara nollor, eftersom det är noll kilometer från en stad till samma stad.',
 'I matematik kallas en sådan tabell av tal för en matris. Man skriver den inom två stora hakparenteser. Varje tal är ett element, och två små index visar på vilken rad och i vilken kolumn elementet står. Elementet a₂₃ står alltså på rad 2 och i kolumn 3.',
 'Några matriser har egna namn. I en nollmatris är alla element noll. Enhetsmatrisen har ettor på huvuddiagonalen och nollor på alla andra platser. Den fungerar som talet 1: om man räknar en matris gånger enhetsmatrisen ändras ingenting.',
 'Två matriser av samma storlek adderar man elementvis. Man lägger ihop de element som står på samma plats. Matrismultiplikation fungerar på ett annat sätt. Man tar en rad i den första matrisen och en kolumn i den andra, räknar talen gånger varandra parvis och lägger ihop. Därför måste den första matrisen ha lika många kolumner som den andra har rader.',
 'Matriser finns överallt i datorer. En bild på en skärm sparas som en matris, där varje element visar färgen på en liten punkt.'],
 [ch('q1', 'detail', 'Varför står det bara nollor på huvuddiagonalen i avståndstabellen?', ['Det är noll kilometer från en stad till samma stad', 'Tabellen är inte klar', 'Städerna ligger nära varandra', 'Matrisen är en nollmatris'],
     'På huvuddiagonalen står bara nollor, eftersom det är noll kilometer från en stad till samma stad.', '{同|おな}じ{町|まち}から{同|おな}じ{町|まち}までの{距離|きょり}は0キロメートルだからです。'),
  ch('q2', 'usage', 'Var står elementet a₂₃?', ['På rad 2 och i kolumn 3', 'På rad 3 och i kolumn 2', 'På huvuddiagonalen', 'I den sista raden'],
     'Elementet a₂₃ står alltså på rad 2 och i kolumn 3.', 'a₂₃ は2{行目|ぎょうめ}の3{列目|れつめ}にある{成分|せいぶん}です。'),
  tf('q3', 'detail', 'Om man räknar en matris gånger enhetsmatrisen ändras ingenting.', True,
     'Den fungerar som talet 1: om man räknar en matris gånger enhetsmatrisen ändras ingenting.', '{単位行列|たんいぎょうれつ}を{掛|か}けても{行列|ぎょうれつ}は{変|か}わりません。'),
  tf('q4', 'inference', 'Matrismultiplikation görs elementvis, precis som addition.', False,
     'Matrismultiplikation fungerar på ett annat sätt.', '{行列|ぎょうれつ}の{掛|か}け{算|ざん}は、{行|ぎょう}と{列|れつ}を{組|く}み{合|あ}わせて{計算|けいさん}します。'),
  ch('q5', 'detail', 'Hur sparas en bild på en skärm, enligt texten?', ['Som en matris', 'Som en avståndstabell', 'Som en enda siffra', 'Som en nollmatris'],
     'En bild på en skärm sparas som en matris, där varje element visar färgen på en liten punkt.', '{画面|がめん}の{画像|がぞう}は、{成分|せいぶん}が{色|いろ}を{表|あらわ}す{行列|ぎょうれつ}として{保存|ほぞん}されます。')])
conv = ('Ni pratar om tabeller och matriser i vardagen.',
 ['Var har du sett en avståndstabell eller en annan tabell med rader och kolumner?', 'Hur skulle du förklara skillnaden mellan rader och kolumner för en vän?',
  'Varför tror du att datorer använder matriser för bilder?', 'Vad tycker du är svårast med matrismultiplikation?'])
fo(74, 'matriser', 'Matriser', '{行列|ぎょうれつ}',
   'Lär dig läsa och beskriva en matris, känna igen några viktiga sorters matriser och förklara hur man adderar och multiplicerar dem.',
   '{行列|ぎょうれつ}を{読|よ}んで{説明|せつめい}し、{大切|たいせつ}な{種類|しゅるい}の{行列|ぎょうれつ}がわかり、{行列|ぎょうれつ}の{足|た}し{算|ざん}と{掛|か}け{算|ざん}の{仕方|しかた}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'algebra'])
