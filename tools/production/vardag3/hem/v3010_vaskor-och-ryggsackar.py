import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.necessär.1', defSv='En liten väska för tandborste, tvål och andra saker som man behöver i badrummet.',
    defJa='{歯|は}ブラシや{石|せっ}けんなど、{洗面所|せんめんじょ}で{使|つか}う{物|もの}を{入|い}れる{小|ちい}さなかばん。')
reading = ('En väska för allt', [
 'Varje morgon packar familjen sina väskor. Leo och Mia har ryggsäck till skolan, och på tisdagar tar Leo också med sin gympapåse.',
 'Aiko har en svart handväska och en datorväska. Datorväskan är tung. – Jag vill ha en ryggsäck i stället, säger hon. Den är bättre för ryggen.',
 'Erik har en brun axelväska. Remmen är gammal och sliten. Han har nycklarna i ett fack och mobilen i en innerficka.',
 'När de handlar mat har de alltid tygkassar med sig. – En kasse av plast kostar pengar i affären, säger Mia. Och den är dålig för naturen.',
 'I sommar ska familjen till Japan. Erik tar fram resväskorna från förrådet. Den stora resväskan rymmer kläder för alla fyra.',
 'Aiko packar sin necessär med tandborstar och tvål. Erik vill ha en midjeväska för plånboken och passen. – Det är inte snyggt, säger Mia. – Men det är praktiskt! säger Erik.'],
 [ch('q1', 'detail', 'Vad tar Leo med på tisdagar?', ['Sin gympapåse', 'En resväska', 'En datorväska', 'En tygkasse'],
     'Leo och Mia har ryggsäck till skolan, och på tisdagar tar Leo också med sin gympapåse.', '{火曜日|かようび}には、レオは{体操着入|たいそうぎい}れも{持|も}っていきます。'),
  ch('q2', 'inference', 'Varför vill Aiko ha en ryggsäck?', ['Den är bättre för ryggen.', 'Den är snyggare.', 'Den är billigare.', 'Den rymmer mer.'],
     'Den är bättre för ryggen.', 'パソコンバッグは{重|おも}いですが、リュックのほうが{背中|せなか}にいいからです。'),
  ch('q3', 'detail', 'Var har Erik mobilen?', ['I en innerficka', 'I ett fack', 'I handväskan', 'I gympapåsen'],
     'Han har nycklarna i ett fack och mobilen i en innerficka.', 'エリックは{携帯|けいたい}を{内|うち}ポケットに{入|い}れています。'),
  ch('q4', 'usage', 'Vilken väska har man runt magen?', ['En midjeväska', 'En axelväska', 'En resväska', 'En kasse'],
     'Erik vill ha en midjeväska för plånboken och passen.', 'おなかのまわりにつけるのはウエストポーチ（midjeväska）です。ショルダーバッグは{肩|かた}にかけます。'),
  tf('q5', 'inference', 'Mia tycker inte om midjeväskor.', True,
     '– Det är inte snyggt, säger Mia.', 'ミアはウエストポーチをかっこよくないと{思|おも}っています。')])
conv = ('Ni pratar om väskor: vilka väskor ni använder till jobbet, skolan, när ni handlar och när ni reser.',
 ['Vilken väska använder du varje dag?', 'Vad har du i din väska just nu?', 'Har du tygkasse när du handlar?', 'Hur många resväskor tar du med på en resa?'])
v3(10, 'vaskor-och-ryggsackar', 'Väskor och ryggsäckar', 'かばんとリュック',
   'Lär dig vad olika väskor heter, vilka delar de har och hur du pratar om att packa inför skolan, jobbet och resor.',
   'いろいろなかばんの{名前|なまえ}とそれぞれの{部分|ぶぶん}、{学校|がっこう}や{仕事|しごと}、{旅行|りょこう}のための{荷造|にづく}りについて{話|はな}せるようになります。',
   'A2', reading, conv, tags=['kläder'],
   factSources=[{'text': 'En plastkasse kostar pengar i butiken. Den svenska skatten på plastbärkassar togs bort den 1 november 2024, men butikerna tar fortfarande betalt för kassarna.', 'source': 'Skatteverket, ”Skatt på plastbärkassar avskaffas 1 november 2024”; Regeringskansliet, pressmeddelande 2023-09 ”Plastpåseskatten ska avskaffas”', 'checked': '2026-11-28', 'recheck': 'årligen'}])
