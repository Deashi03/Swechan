import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Fysikens två stora teorier', [
 'Den moderna fysiken bygger på två stora teorier. Relativitetsteorin beskriver det mycket stora och det mycket snabba. Kvantmekaniken beskriver det mycket lilla. Båda teorierna ger resultat som verkar konstiga, men de stämmer mycket bra med experiment.',
 'Ett känt exempel från relativitetsteorin är tvillingparadoxen. En tvilling reser ut i rymden nästan lika fort som ljuset, medan den andra stannar hemma. När resenären kommer tillbaka, har det gått mindre tid för henne, och hon är yngre än sin syster. Det låter som fantasi, men med atomur, som är världens mest noggranna klockor, har man mätt att tiden verkligen går olika fort. Tiden går också långsammare nära något mycket tungt. Nära ett svart hål, där inte ens ljus kan komma ut, går den nästan inte alls.',
 'Kvantmekaniken är fysiken för atomer, elektroner och fotoner. Där gäller andra regler än i vardagen. Ljus och elektroner har en våg-partikeldualitet: ibland beter de sig som vågor och ibland som små partiklar. Det syns tydligt i experimentet med en dubbelspalt, en skiva med två smala öppningar. När man skickar elektroner genom den, en i taget, bildas ett mönster av ljusa och mörka streck, som om varje elektron gick genom båda öppningarna på en gång.',
 'En annan grundidé är osäkerhetsprincipen. Den säger att man inte samtidigt kan veta exakt var en partikel är och exakt hur den rör sig. Det beror inte på dåliga apparater, utan på naturen själv. En partikel kan också vara i superposition, alltså i flera lägen på en gång, tills man mäter den. För att visa hur konstigt det blir om man använder de reglerna på stora saker, hittade en forskare 1935 på Schrödingers katt, en katt som både lever och är död tills någon öppnar lådan.',
 'Kvantmekaniken är inte bara teori. Tunneleffekten, där en elektron kan ta sig igenom en vägg som den egentligen inte kommer över, används i minnet i våra mobiler och datorer.'],
 [ch('q1', 'detail', 'Vad beskriver kvantmekaniken?', ['Det mycket lilla', 'Det mycket stora', 'Det mycket snabba', 'Svarta hål'],
     'Kvantmekaniken beskriver det mycket lilla.', '{量子力学|りょうしりきがく}は、とても{小|ちい}さなものを{説明|せつめい}します。'),
  ch('q2', 'usage', 'Vad har man använt atomur till, enligt texten?', ['Att mäta att tiden går olika fort', 'Att skicka elektroner genom en dubbelspalt', 'Att se ett svart hål', 'Att resa ut i rymden'],
     'Det låter som fantasi, men med atomur, som är världens mest noggranna klockor, har man mätt att tiden verkligen går olika fort.', '{原子時計|げんしどけい}を{使|つか}って、{時間|じかん}が{本当|ほんとう}に{違|ちが}う{速|はや}さで{進|すす}むことが{測|はか}られました。'),
  tf('q3', 'inference', 'Elektroner beter sig alltid som små partiklar.', False,
     'Ljus och elektroner har en våg-partikeldualitet: ibland beter de sig som vågor och ibland som små partiklar.', '{電子|でんし}は、ときには{波|なみ}のように、ときには{粒|つぶ}のようにふるまいます。'),
  tf('q4', 'detail', 'Osäkerhetsprincipen beror på att apparaterna är dåliga.', False,
     'Det beror inte på dåliga apparater, utan på naturen själv.', '{不確定性原理|ふかくていせいげんり}は、{装置|そうち}が{悪|わる}いからではなく、{自然|しぜん}そのものの{性質|せいしつ}によるものです。'),
  ch('q5', 'detail', 'Var används tunneleffekten i vardagen?', ['I minnet i mobiler och datorer', 'I atomur', 'I kärnkraftverk', 'I rymdskepp'],
     'Tunneleffekten, där en elektron kan ta sig igenom en vägg som den egentligen inte kommer över, används i minnet i våra mobiler och datorer.', 'トンネル{効果|こうか}は、{携帯電話|けいたいでんわ}やコンピューターのメモリに{使|つか}われています。')])
conv = ('Ni pratar om modern fysik och om idéer som verkar konstiga.',
 ['Vilken av idéerna i texten tycker du är konstigast?', 'Om du hade en tvilling, skulle du vilja vara den som reser eller den som stannar hemma?',
  'Har du hört talas om Schrödingers katt förut? I vilket sammanhang?', 'Tror du att man någon gång kommer att förstå kvantmekaniken helt?'])
fd(385, 'kvantmekanikens-grundideer', 'Kvantmekanikens grundidéer', '{量子力学|りょうしりきがく}の{基本的|きほんてき}な{考|かんが}え{方|かた}',
   'Lär dig förklara några grundidéer i kvantmekaniken och relativitetsteorin och beskriva experiment som visar hur konstig naturen kan vara.',
   '{量子力学|りょうしりきがく}と{相対性理論|そうたいせいりろん}の{基本的|きほんてき}な{考|かんが}え{方|かた}を{説明|せつめい}し、{自然|しぜん}がどれほど{不思議|ふしぎ}かを{示|しめ}す{実験|じっけん}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'kvantmekanik'])
