import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Söndagsfrukost för alla', [
 'Aiko och Erik har bjudit vänner på en sen frukost på söndag. Aiko är morgonpigg och står i köket redan klockan sju. Erik är morgontrött och kommer ut först vid nio, med håret åt alla håll.',
 'Aiko har frågat gästerna om specialkost. Eriks syster Lisa tål inte gluten, så Aiko köper glutenfritt bröd och bakar en kaka med ris i stället för vete.',
 'Kenji är allergisk mot nötter. Hans nötallergi är farlig, och han kan få en stark reaktion av bara lite nötter. Därför läser Aiko alla förpackningar noga. Allergener står med fet stil, så de är lätta att se.',
 'På en påse med müsli står det att den kan innehålla nötter. – Den tar vi inte fram i dag, säger Aiko.',
 'När gästerna kommer skämtar Erik: – Jag har varit vaken i en hel timme. Det är rekord på en söndag! Alla skrattar.',
 'Bredvid varje rätt har Aiko skrivit en lapp om vad som finns i maten. Alla kan äta, och ingen behöver vara orolig.'],
 [ch('q1', 'detail', 'Vem är morgonpigg?', ['Aiko', 'Erik', 'Lisa', 'Kenji'],
     'Aiko är morgonpigg och står i köket redan klockan sju.', 'アイコは{朝型|あさがた}で、7{時|じ}にはもう{台所|だいどころ}にいます。'),
  ch('q2', 'detail', 'Varför köper Aiko glutenfritt bröd?', ['Lisa tål inte gluten.', 'Kenji är allergisk mot nötter.', 'Erik är morgontrött.', 'Det är billigare.'],
     'Eriks syster Lisa tål inte gluten, så Aiko köper glutenfritt bröd och bakar en kaka med ris i stället för vete.', 'エリックの{妹|いもうと}のリサはグルテンを{受|う}けつけないので、アイコはグルテンフリーのパンを{買|か}います。'),
  ch('q3', 'usage', 'Varför står allergener med fet stil på förpackningar?', ['Så att man lätt ser dem', 'För att de är billiga', 'För att de är glutenfria', 'För att de smakar gott'],
     'Allergener står med fet stil, så de är lätta att se.', 'アレルゲンは{太字|ふとじ}で{書|か}かれているので、すぐに{見|み}つけられます。'),
  tf('q4', 'inference', 'Erik menar inte på allvar att en timme är rekord.', True,
     'När gästerna kommer skämtar Erik: – Jag har varit vaken i en hel timme.', 'エリックは{冗談|じょうだん}を{言|い}っているので、{本気|ほんき}ではありません。'),
  tf('q5', 'detail', 'Aiko ställer fram müslin till Kenji.', False,
     '– Den tar vi inte fram i dag, säger Aiko.', 'ナッツが{入|はい}っているかもしれないので、アイコは{今日|きょう}はミューズリーを{出|だ}しません。')])
conv = ('Ni pratar om specialkost och allergier: vad man inte kan eller vill äta, hur man läser förpackningar, och om ni är morgonpigga eller morgontrötta.',
 ['Har du eller någon du känner en allergi?', 'Hur märker man allergener på förpackningar i Japan?', 'Vad tänker du på när du lagar mat till gäster?', 'Är du morgonpigg eller morgontrött?'])
v3(80, 'frukost-med-specialkost', 'Frukost med specialkost', '{特別食|とくべつしょく}のある{朝食|ちょうしょく}',
   'Lär dig fråga gäster om specialkost och allergier, läsa vad som står på förpackningar och prata om hur pigg du är på morgonen.',
   'お{客|きゃく}さんに{特別食|とくべつしょく}やアレルギーについて{聞|き}き、{包装|ほうそう}の{表示|ひょうじ}を{読|よ}み、{朝|あさ}どのくらい{元気|げんき}かを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat'],
   factSources=[{'text': 'De 14 allergener som anges i EU:s regler ska framhävas i ingrediensförteckningen, till exempel med fet stil.', 'source': 'Förordning (EU) nr 1169/2011 om livsmedelsinformation, artikel 21 och bilaga II; Livsmedelsverket', 'checked': '2026-11-28', 'recheck': 'årligen'}])
