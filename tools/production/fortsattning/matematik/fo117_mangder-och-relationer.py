import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.klammerparentes.1', explanation={
 'sv': 'Klammerparenteser ser ut som { och }. I matematik skriver man en mängd inom klammerparenteser, till exempel {1, 2, 3}. I vanlig text ser man dem sällan. Andra parenteser är vanliga parenteser ( ) och hakparenteser [ ].',
 'ja': '「klammerparentes」は ｛ と ｝ の{形|かたち}をしたかっこです。{数学|すうがく}では、｛1, 2, 3｝ のように{集合|しゅうごう}を{波|なみ}かっこの{中|なか}に{書|か}きます。ふつうの{文章|ぶんしょう}ではあまり{見|み}かけません。ほかのかっこには、ふつうのかっこ ( ) と{角|かく}かっこ [ ] があります。'})
reading = ('Grupper i matematiken', [
 'Inom statistik beskriver man ofta en grupp med ett medelvärde och en standardavvikelse. Om studenterna i en grupp i genomsnitt är 172 centimeter långa och standardavvikelsen är 7 centimeter, ligger de flesta mellan 165 och 179 centimeter. Men först måste man veta exakt vilka som hör till gruppen. Då behöver man mängder.',
 'En mängd är en samling saker som man räknar som en helhet. Sakerna kallas element. Man kan räkna upp elementen inom klammerparenteser: {Ali, Elsa, Nils}. Ordningen spelar ingen roll, och varje element räknas bara en gång.',
 'Anta att A är de studenter på en kurs som dricker kaffe, och B de som dricker te. Eftersom alla i A går på kursen, är A en delmängd av mängden av alla studenter på kursen. Snittet av A och B är de som dricker både kaffe och te. Unionen av A och B är alla som dricker minst en av dem.',
 'Komplementet till A är de studenter på kursen som inte dricker kaffe. Man måste alltså alltid veta vilken helhet man talar om.',
 'Mellan elementen kan det också finnas en relation, en regel som säger vilka som hör ihop två och två. ”Är äldre än” är en relation mellan människor, och ”är mindre än” är en relation mellan tal.'],
 [ch('q1', 'detail', 'Mellan vilka längder ligger de flesta studenterna i gruppen?', ['165 och 179 centimeter', '170 och 174 centimeter', '158 och 186 centimeter', '172 och 179 centimeter'],
     'Om studenterna i en grupp i genomsnitt är 172 centimeter långa och standardavvikelsen är 7 centimeter, ligger de flesta mellan 165 och 179 centimeter.', '{平均|へいきん}172センチ、{標準偏差|ひょうじゅんへんさ}7センチなら、ほとんどの{人|ひと}は165〜179センチです。'),
  tf('q2', 'detail', 'I en mängd spelar ordningen mellan elementen roll.', False,
     'Ordningen spelar ingen roll, och varje element räknas bara en gång.', '{集合|しゅうごう}では{要素|ようそ}の{順番|じゅんばん}は{関係|かんけい}ありません。'),
  ch('q3', 'usage', 'Vad kallas de studenter som dricker både kaffe och te?', ['Snittet av A och B', 'Unionen av A och B', 'Komplementet till A', 'En relation'],
     'Snittet av A och B är de som dricker både kaffe och te.', 'コーヒーも{紅茶|こうちゃ}も{飲|の}む{学生|がくせい}は、AとBの{共通部分|きょうつうぶぶん}です。'),
  ch('q4', 'detail', 'Vilka studenter finns i komplementet till A?', ['De som inte dricker kaffe', 'De som dricker kaffe', 'De som dricker te', 'Alla studenter på kursen'],
     'Komplementet till A är de studenter på kursen som inte dricker kaffe.', 'Aの{補集合|ほしゅうごう}は、コーヒーを{飲|の}まない{学生|がくせい}です。'),
  tf('q5', 'inference', '”Är mindre än” är ett exempel på en relation.', True,
     '”Är äldre än” är en relation mellan människor, och ”är mindre än” är en relation mellan tal.', '「〜より{小|ちい}さい」は{数|かず}どうしの{関係|かんけい}です。')])
conv = ('Ni pratar om grupper och mängder i vardagen.',
 ['Vilka mängder tillhör du, till exempel i skolan, på jobbet eller på fritiden?', 'Vad är snittet av dina intressen och en väns intressen?',
  'Kan du räkna upp fem saker som är element i mängden ”svensk mat”?', 'Vilka relationer mellan människor finns det i en familj?'])
fo(117, 'mangder-och-relationer', 'Mängder och relationer', '{集合|しゅうごう}と{関係|かんけい}',
   'Lär dig beskriva grupper som mängder, räkna ut vad två mängder har gemensamt och vad de har tillsammans, och förklara vad en relation mellan element är.',
   'グループを{集合|しゅうごう}として{表|あらわ}し、2つの{集合|しゅうごう}の{共通部分|きょうつうぶぶん}や{和集合|わしゅうごう}を{求|もと}め、{要素|ようそ}どうしの{関係|かんけい}とは{何|なに}かを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'logik'])
