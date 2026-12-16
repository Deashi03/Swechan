import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.långfärdsskridsko.1', usageNote={'sv': 'Bladet spänns ofta fast på en vanlig, kraftig sko. Man säger att man åker långfärdsskridskor.',
    'ja': '{刃|は}はたいてい、ふつうの{丈夫|じょうぶ}な{靴|くつ}に{留|と}めて{使|つか}います。「åka långfärdsskridskor（{長距離|ちょうきょり}スケートをする）」と{言|い}います。'})
fix('s.vak.1', defSv='Ett hål i isen där vattnet är öppet, till exempel där vattnet strömmar under isen.',
    defJa='{氷|こおり}に{開|あ}いた{穴|あな}で、{水|みず}が{見|み}えている{所|ところ}。たとえば{氷|こおり}の{下|した}を{水|みず}が{流|なが}れている{場所|ばしょ}にできる。')
fix('s.isdubb.1', defSv='Ett handtag med en vass spets. Man har ett par isdubbar med ett snöre mellan sig runt halsen och använder dem för att dra sig upp om man har gått igenom isen.')

reading = ('Långfärdsskridskor på sjön', [
 'Kenji har åkt skridskor på isbanan i parken hela vintern. Nu vill han prova långfärdsskridskor. – Skridskoåkning på en sjö är något helt annat, säger Lars. En lördag i januari följer han med Lars och några andra ut på en stor sjö utanför Västerås. Sjön frös för en vecka sedan, och det har inte snöat.',
 'På morgonen ligger svartisen blank och mörk. Men innan de går ut frågar Lars: – Är isen bärig? Svenska Livräddningssällskapet säger att isen bör vara minst tio centimeter tjock. Lars borrar små hål på flera ställen och mäter. Isen är tolv centimeter överallt.',
 'Alla har isdubbar runt halsen och en ryggsäck med extra kläder i en vattentät påse. Lars åker först och slår med ispiken hela tiden. På ett ställe där vattnet strömmar ser de en öppen vak. – Där är isen tunnare, säger Lars. De åker runt den med god marginal.',
 'Efter två timmar hör Kenji ett högt ljud, och en lång spricka går genom isen framför honom. Han blir rädd. Lars stannar och slår med ispiken i isen framför sig. De åker vidare försiktigt, och ingen går igenom isen den dagen.',
 'Vid lunch sitter de på en ö och dricker varm choklad. Lars visar kastlinan i ryggsäcken. – Man ska aldrig åka ensam, och alla ska ha ispik, isdubbar och kastlina, säger han. – Om någon går igenom isen ska man ringa 112 och kasta kastlinan. Gå inte själv ut till vaken. På kvällen har Kenji åkt nästan fyra mil. Han måste slipa skridskorna, men han är glad.',
 ], [
  ch('q1', 'detail', 'Vad gör Lars innan de går ut på isen?', ['Borrar ett hål och mäter isen', 'Slipar skridskorna', 'Kastar kastlinan', 'Ringer 112'],
     'Lars borrar små hål på flera ställen och mäter. Isen är tolv centimeter överallt.', '{穴|あな}を{開|あ}けて{氷|こおり}の{厚|あつ}さを{測|はか}ります。'),
  ch('q2', 'inference', 'Varför åker de runt vaken?', ['Där är isen tunnare', 'Där är det för mycket snö', 'Där fiskar någon', 'Där är isen för hård'],
     '– Där är isen tunnare, säger Lars.', '{水|みず}が{流|なが}れている{所|ところ}は{氷|こおり}が{薄|うす}いからです。'),
  ch('q3', 'detail', 'Vad har alla runt halsen?', ['Isdubbar', 'En kastlina', 'En ispik', 'Extra kläder'],
     'Alla har isdubbar runt halsen …', '{全員|ぜんいん}が{救命|きゅうめい}{用|よう}アイスピックを{首|くび}にかけています。'),
  tf('q4', 'detail', 'Kenji går igenom isen när han hör sprickan.', False,
     'Ingen går igenom isen den dagen.', 'その{日|ひ}は{誰|だれ}も{氷|こおり}を{踏|ふ}み{抜|ぬ}きませんでした。'),
  tf('q5', 'inference', 'Lars tycker att det är farligt att åka ensam.', True,
     '– Man ska aldrig åka ensam …', '{一人|ひとり}で{滑|すべ}ってはいけないと{言|い}っています。'),
 ])
conv = ('Ni pratar om skridskoåkning och om säkerhet på isen.',
 ['Har du åkt skridskor? Var: inomhus eller på en sjö?', 'Fryser sjöarna där du kommer ifrån?', 'Vad skulle du göra om någon gick igenom isen?', 'Skulle du vilja prova långfärdsskridskor? Varför eller varför inte?'])
v3(71, 'skridskoakning', 'Skridskoåkning', 'スケート',
   'Lär dig tala om skridskoåkning, från isbanan i parken till långfärd på sjöar: vilken is som är bra att åka på, hur man kontrollerar att isen håller, vilken säkerhetsutrustning man behöver och vad man gör om någon går igenom isen.',
   'スケートについて{話|はな}せるようになります。{公園|こうえん}のリンクから{湖|みずうみ}での{長距離|ちょうきょり}スケートまで、{滑|すべ}るのによい{氷|こおり}、{氷|こおり}がもつかの{確|たし}かめ{方|かた}、{必要|ひつよう}な{安全|あんぜん}{用具|ようぐ}、そして{誰|だれ}かが{氷|こおり}を{踏|ふ}み{抜|ぬ}いたときにすることを{学|まな}びます。',
   'B1', reading, conv, tags=['sport', 'vintersport', 'fritid'],
   factSources=[{'text': 'Svenska Livräddningssällskapet rekommenderar att isen är minst 10 cm tjock (kärnis) innan man går ut på den.', 'source': 'Svenska Livräddningssällskapet (SLS), råd om issäkerhet', 'checked': '2026-11-27', 'recheck': 'årligen'}, {'text': 'Den som går ut på naturis bör ha ispik, isdubbar och räddningslina med sig och aldrig gå ut ensam.', 'source': 'Svenska Livräddningssällskapet (SLS); Naturvårdsverket, råd om säkerhet på isen (november 2025)', 'checked': '2026-11-27', 'recheck': 'årligen'}, {'text': 'Om någon går igenom isen ska man larma 112, kasta en lina till personen och inte själv gå ut på den svaga isen.', 'source': 'Svenska Livräddningssällskapet (SLS), råd om issäkerhet', 'checked': '2026-11-27', 'recheck': 'årligen'}, {'text': 'Där vatten strömmar, till exempel vid sund och där en bäck rinner ut, kan isen vara mycket tunnare.', 'source': 'Svenska Livräddningssällskapet (SLS), råd om issäkerhet; Naturvårdsverket, råd om säkerhet på isen', 'checked': '2026-11-27', 'recheck': 'årligen'}])
