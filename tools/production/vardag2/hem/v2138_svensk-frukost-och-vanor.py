import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Söndagsfrukost', [
 'På söndagar äter Aiko och Erik en lång frukost med barnen. Erik dukar fram bröd, smör, juice och mycket pålägg: ost, skinka, gurka och leverpastej.',
 'Leo breder leverpastej på sin smörgås och lägger gurka ovanpå. Mia tar ost. Erik har kokat ägg, och varje ägg står i en egen äggkopp.',
 '– Vill du ha kaviar på ägget? frågar Erik. Aiko tar lite. När hon kom till Sverige tyckte hon att svensk kaviar var konstig. Den liknar japansk tarako, men den är mycket sötare.',
 'Sedan gör Erik en omelett. Han saltar och pepprar den och smakar av. – Lite mer salt, säger han och lägger i en nypa till.',
 'Aiko dricker te. Hon brukar söta det med lite honung. Mia vill prova. – Får jag provsmaka? Hon dricker lite. – Det är gott! Kan jag också få ett eget?',
 '– Ja, säger Aiko. Men bara om du äter upp din smörgås först.',
 ], [
  ch('q1', 'detail', 'Vad har Leo på sin smörgås?', ['Leverpastej och gurka', 'Ost och skinka', 'Kaviar', 'Smör och honung'],
     'Leo breder leverpastej på sin smörgås och lägger gurka ovanpå.', 'レオはパンにレバーペーストをぬって、その{上|うえ}にきゅうりをのせます。'),
  ch('q2', 'detail', 'Var står äggen?', ['I äggkoppar', 'På en tallrik', 'I en skål', 'I kylen'],
     'Erik har kokat ägg, och varje ägg står i en egen äggkopp.', 'ゆで{卵|たまご}はそれぞれエッグスタンドに{立|た}っています。'),
  tf('q3', 'detail', 'Svensk kaviar är saltare än japansk tarako.', False,
     'Den liknar japansk tarako, men den är mycket sötare.', 'スウェーデンのたらこペーストは{日本|にほん}のたらこよりずっと{甘|あま}いです。'),
  ch('q4', 'usage', 'Vad gör Erik när han smakar av omeletten?', ['Han smakar och lägger i mer salt.', 'Han äter upp den.', 'Han ger den till Leo.', 'Han slänger den.'],
     '– Lite mer salt, säger han och lägger i en nypa till.', '「smaka av」は{味見|あじみ}をして{味|あじ}を{整|ととの}えることです。エリックは{塩|しお}を{少|すこ}し{足|た}します。'),
  tf('q5', 'inference', 'Mia tycker om Aikos te.', True,
     '– Det är gott!', 'ミアは{味見|あじみ}をして「おいしい！」と{言|い}い、{自分|じぶん}の{分|ぶん}もほしがっています。'),
 ])
conv = ('Ni pratar om frukost och om vad man äter på morgonen i Sverige och Japan.',
 ['Vad äter du till frukost en vanlig dag? Och på helgen?', 'Vilket pålägg tycker du bäst om?', 'Har du smakat svensk kaviar? Vad tyckte du?', 'Hur ser en japansk frukost ut?'])
v2(138, 'svensk-frukost-och-vanor', 'Frukostmat och frukostvanor', '{朝食|ちょうしょく}の{食|た}べ{物|もの}と{習慣|しゅうかん}',
   'Lär dig prata om svensk frukost: vad man lägger på smörgåsen, hur man smakar av och kryddar maten och vad man dricker på morgonen.',
   'スウェーデンの{朝食|ちょうしょく}について{話|はな}せるようになります。パンに{何|なに}をのせるか、どう{味見|あじみ}をして{味|あじ}をつけるか、{朝|あさ}{何|なに}を{飲|の}むかなどです。',
   'B1', reading, conv, tags=['mat', 'frukost', 'familj'])
