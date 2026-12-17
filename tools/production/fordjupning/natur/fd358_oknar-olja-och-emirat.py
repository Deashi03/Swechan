import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.emirat.1', defSv='Ett land eller ett område som styrs av en ledare som är ungefär som en kung, oftast i Mellanöstern.',
 defJa='{王|おう}のような{君主|くんしゅ}が{治|おさ}める{国|くに}や{地域|ちいき}。たいてい{中東|ちゅうとう}にある。',
 explanation={'sv': 'Ett emirat är ett land eller en del av ett land där en ledare som är ungefär som en kung har makten. Ordet kommer från arabiskan, och de flesta emirat finns i Mellanöstern, till exempel vid Persiska viken. Ett land kan också bestå av flera emirat som har gått ihop.',
  'ja': '「emirat（{首長国|しゅちょうこく}）」は、{王|おう}のような{君主|くんしゅ}が{権力|けんりょく}をもつ{国|くに}や、{国|くに}の{一部|いちぶ}です。アラビア{語|ご}から{来|き}た{言葉|ことば}で、ほとんどの{首長国|しゅちょうこく}はペルシャ{湾|わん}{沿|ぞ}いなど{中東|ちゅうとう}にあります。いくつかの{首長国|しゅちょうこく}が{集|あつ}まって{一|ひと}つの{国|くに}になっていることもあります。'})
reading = ('Livet i öknen förr och nu', [
 'När man tänker på en öken, ser man kanske sand framför sig. Men de flesta öknar i världen är stenöknar, där marken är täckt av sten och grus. Vinden har blåst bort den fina sanden. När det blåser mycket hårt, kan vinden ta med sig så mycket sand att det blir en sandstorm, och då kan man nästan inte se någonting.',
 'Det regnar sällan i öknen, men när det regnar, kan det regna mycket. Då kan en wadi, en torr flod, plötsligt fyllas med vatten som rinner mycket snabbt. Därför ska man aldrig tälta i en wadi. Där det finns grundvatten nära ytan, kan det finnas en oas. Där växer dadelpalmer, som ger söta dadlar.',
 'I Mellanöstern finns också en av världens mest speciella sjöar, Döda havet. Vattnet är så salt att man kan flyta utan att simma, och stranden ligger lägre än någon annan plats på land, mer än 400 meter under havets yta.',
 'Under 1900-talet hittade man stora oljefält runt Persiska viken. Flera små länder där, som Qatar och Kuwait, är emirat och styrs av en ledare som är ungefär som en kung. Oljan gjorde dem mycket rika. I dag får de mycket av sitt dricksvatten genom avsaltning, alltså genom att ta bort saltet ur havsvatten.',
 'Folkmängden i området har ökat snabbt. I städerna vid Persiska viken bor och arbetar människor från hela världen, till exempel från Indien och Filippinerna. En hel del av dem som bygger nya hus och vägar är också kineser.'],
 [ch('q1', 'detail', 'Hur ser marken ut i de flesta öknar?', ['Den är täckt av sten och grus', 'Den är täckt av sand', 'Den är täckt av salt', 'Den är täckt av gräs'],
     'Men de flesta öknar i världen är stenöknar, där marken är täckt av sten och grus.', '{世界|せかい}の{砂漠|さばく}の{多|おお}くは、{石|いし}や{砂利|じゃり}でおおわれた{岩石砂漠|がんせきさばく}です。'),
  ch('q2', 'inference', 'Varför ska man aldrig tälta i en wadi?', ['Den kan plötsligt fyllas med vatten', 'Där blåser det sandstormar', 'Där växer det dadelpalmer', 'Marken är för hård'],
     'Då kan en wadi, en torr flod, plötsligt fyllas med vatten som rinner mycket snabbt.', 'ワジは{激|はげ}しい{雨|あめ}の{後|あと}、{突然|とつぜん}{水|みず}でいっぱいになることがあるからです。'),
  tf('q3', 'detail', 'I Döda havet kan man flyta utan att simma.', True,
     'Vattnet är så salt att man kan flyta utan att simma, och stranden ligger lägre än någon annan plats på land, mer än 400 meter under havets yta.', '{死海|しかい}は{塩分|えんぶん}がとても{濃|こ}いので、{泳|およ}がなくても{浮|う}きます。'),
  ch('q4', 'usage', 'Vad är avsaltning?', ['Att ta bort saltet ur havsvatten', 'Att hitta olja i marken', 'Att odla dadlar i öknen', 'Att bygga städer vid havet'],
     'I dag får de mycket av sitt dricksvatten genom avsaltning, alltså genom att ta bort saltet ur havsvatten.', '{海水|かいすい}から{塩分|えんぶん}を{取|と}り{除|のぞ}くことです。'),
  tf('q5', 'detail', 'Folkmängden runt Persiska viken har minskat.', False,
     'Folkmängden i området har ökat snabbt.', 'この{地域|ちいき}の{人口|じんこう}は{急速|きゅうそく}に{増|ふ}えています。')])
conv = ('Ni pratar om öknar och om länderna i Mellanöstern.',
 ['Har du ätit dadlar? Vad tycker du om dem?', 'Skulle du vilja bada i Döda havet? Varför?',
  'Vad tror du händer med länderna vid Persiska viken när oljan tar slut?', 'Finns det platser i Japan där man får dricksvatten från havet?'])
fd(358, 'oknar-olja-och-emirat', 'Öknar, olja och emirat', '{砂漠|さばく}、{石油|せきゆ}、{首長国|しゅちょうこく}',
   'Lär dig beskriva hur naturen i öknen ser ut och hur människor lever där, och förklara hur oljan har förändrat länderna vid Persiska viken.',
   '{砂漠|さばく}の{自然|しぜん}と、そこでの{人々|ひとびと}の{暮|く}らしを{説明|せつめい}し、{石油|せきゆ}がペルシャ{湾|わん}{沿|ぞ}いの{国々|くにぐに}をどう{変|か}えたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'Mellanöstern'])
