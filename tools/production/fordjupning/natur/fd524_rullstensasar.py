import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Floder under isen', [
 'I många delar av Sverige går långa, smala höjder genom landskapet. En sådan höjd kallas ås. Förr kunde ingen förklara hur åsarna hade kommit dit. Det berättades sägner om dem, och i en sägen kunde det vara jättar som hade byggt dem. I dag vet vi att det var vatten som gjorde jobbet.',
 'När inlandsisen smälte i slutet av istiden bildades enorma mängder smältvatten. Vattnet rann i tunnlar och rännor under isen och i sprickor i den. Sådana floder av smältvatten kallas isälvar. De rann mycket fort och förde med sig sten, grus och sand.',
 'Där vattnet rann ut ur isen minskade farten, och materialet blev liggande. Eftersom isens kant hela tiden flyttade sig bakåt, bildades en lång ås av grus och sand, en rullstensås. Uppsalaåsen är ett känt exempel, och slottet i Uppsala ligger på den. Vissa rullstensåsar går hundratals kilometer genom landskapet.',
 'Materialet i en rullstensås ser helt annorlunda ut än morän. Stenarna är rundade, eftersom de har rullat mot varandra i vattnet. Därför kallas de rullsten. Materialet är också sorterat. Vattnet släppte först de tunga stenarna och sedan gruset och sanden, så att lika stora korn ligger i samma lager.',
 'Åsarna är viktiga för samhället. Gruset passar bra att bygga vägar och hus med, och på många platser finns det grustag i åsarna. Men åsarna innehåller också mycket rent grundvatten, och många städer tar sitt dricksvatten därifrån. Därför vill man skydda åsarna och inte gräva bort dem.'],
 [ch('q1', 'detail', 'Vad kallas floderna av smältvatten under isen?', ['Isälvar', 'Rullstensåsar', 'Grustag', 'Moräner'],
     'Sådana floder av smältvatten kallas isälvar.', 'そのような{融氷水|ゆうひょうすい}の{川|かわ}を{氷河河川|ひょうがかせん}と{呼|よ}びます。'),
  tf('q2', 'detail', 'Slottet i Uppsala ligger på en rullstensås.', True,
     'Uppsalaåsen är ett känt exempel, och slottet i Uppsala ligger på den.', 'ウプサラの{城|しろ}はウプサラのエスカーの{上|うえ}に{建|た}っています。'),
  ch('q3', 'usage', 'Varför är stenarna i en rullstensås rundade?', ['De har rullat mot varandra i vattnet', 'Isen har slipat dem', 'Människor har gjort dem runda', 'De har legat i solen länge'],
     'Stenarna är rundade, eftersom de har rullat mot varandra i vattnet.', '{石|いし}は{水|みず}の{中|なか}でぶつかり{合|あ}いながら{転|ころ}がったので、{丸|まる}くなっています。'),
  tf('q4', 'inference', 'I en rullstensås ligger stora och små korn blandade.', False,
     'Vattnet släppte först de tunga stenarna och sedan gruset och sanden, så att lika stora korn ligger i samma lager.', '{水|みず}は{重|おも}い{石|いし}を{先|さき}に、{砂利|じゃり}と{砂|すな}を{後|あと}に{落|お}としたので、{同|おな}じ{大|おお}きさの{粒|つぶ}が{同|おな}じ{層|そう}にあります。'),
  ch('q5', 'inference', 'Varför vill man skydda åsarna?', ['De innehåller mycket rent grundvatten', 'Det finns jättar där', 'Gruset är för dyrt', 'Det växer inga träd där'],
     'Men åsarna innehåller också mycket rent grundvatten, och många städer tar sitt dricksvatten därifrån.', 'エスカーにはきれいな{地下水|ちかすい}がたくさんあり、{多|おお}くの{町|まち}がそこから{飲|の}み{水|みず}をとっています。')])
conv = ('Ni pratar om landskapet som inlandsisen lämnade efter sig.',
 ['Har du gått på en ås eller sett ett grustag?', 'Vilka sägner om naturen känner du till från Japan?',
  'Vad är viktigast: grus till vägar eller rent dricksvatten? Varför?', 'Var kommer dricksvattnet ifrån där du bor?'])
fd(524, 'rullstensasar', 'Rullstensåsar', 'エスカー（{氷河|ひょうが}が{残|のこ}した{丘|おか}）',
   'Lär dig förklara hur smältvatten under inlandsisen bildade rullstensåsar och varför åsarna är viktiga för samhället i dag.',
   '{大陸氷河|たいりくひょうが}の{下|した}の{融氷水|ゆうひょうすい}がどのようにエスカーをつくったか、そしてエスカーが{今|いま}の{社会|しゃかい}にとってなぜ{大切|たいせつ}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'istid'])
