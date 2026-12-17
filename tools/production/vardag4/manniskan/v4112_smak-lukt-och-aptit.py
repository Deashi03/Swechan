import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Lukter i trapphuset', [
 'Jonas har varit förkyld i en vecka. Smaksinnet är nästan borta, och han har ingen aptit. Allt han äter smakar papper.',
 'En kväll går han ut med soporna. Redan i trapphuset kan han känna lukten av fisk. Grannen på andra våningen lagar mat, och matoset sitter kvar i hela huset. – I alla fall känner jag lukter igen, tänker Jonas.',
 'I soprummet är det värre. Någon har lämnat en öppen påse på golvet, och stanken är så stark att han håller för näsan. Han ställer påsen i rätt kärl och skriver en lapp till de andra i huset: ”Snälla, lämna inga illaluktande påsar på golvet.”',
 'Uppe i lägenheten öppnar han kylskåpet. Han sniffar på mjölken. Den har en bismak, så han häller ut den.',
 'Nästa dag ringer grannen på. Hon har bakat bröd och vill tacka för lappen. Hela lägenheten luktar gott, och plötsligt får Jonas aptit igen. Det är bättre med matlukt än med matos, tänker han.'],
 [ch('q1', 'detail', 'Varför har Jonas ingen aptit?', ['Han är förkyld.', 'Han har ätit för mycket.', 'Det luktar fisk i huset.', 'Mjölken är gammal.'],
     'Jonas har varit förkyld i en vecka.', 'ヨナスは{一週間|いっしゅうかん}{風邪|かぜ}をひいているので、{食欲|しょくよく}がありません。'),
  tf('q2', 'detail', 'Det luktar fisk i trapphuset.', True,
     'Redan i trapphuset kan han känna lukten av fisk.', '{階段|かいだん}ですでに{魚|さかな}のにおいがしています。'),
  ch('q3', 'usage', 'Vilket ord används om en lukt av mat som är trevlig?', ['matlukt', 'matos', 'stank', 'bismak'],
     'Det är bättre med matlukt än med matos, tänker han.', '「matlukt」はいいにおいのこともありますが、「matos」はこもった{嫌|いや}なにおいです。'),
  tf('q4', 'inference', 'Jonas dricker mjölken.', False,
     'Den har en bismak, så han häller ut den.', '{牛乳|ぎゅうにゅう}は{変|へん}な{味|あじ}がしたので、{捨|す}てました。'),
  ch('q5', 'inference', 'Varför får Jonas aptit igen?', ['Det luktar nybakat bröd.', 'Han har sniffat på mjölken.', 'Grannen lagar fisk.', 'Han har städat soprummet.'],
     'Hela lägenheten luktar gott, och plötsligt får Jonas aptit igen.', '{焼|や}きたてのパンのいいにおいで、ヨナスは{急|きゅう}に{食欲|しょくよく}が{戻|もど}りました。')])
conv = ('Ni pratar om lukter och smaker hemma och i huset där ni bor.',
 ['Vilken matlukt tycker du bäst om?', 'Vad gör du för att bli av med matos hemma?',
  'Hur känns det när smaksinnet är borta?', 'Vilka lukter tänker du på när du tänker på Japan?'])
v4(112, 'smak-lukt-och-aptit', 'Smak, lukt och aptit', '{味|あじ}とにおいと{食欲|しょくよく}',
   'Lär dig beskriva lukter och smaker, både goda och dåliga, och säga hur de påverkar lusten att äta.',
   'よいにおいや{嫌|いや}なにおい、{味|あじ}を{説明|せつめい}し、それが{食欲|しょくよく}にどう{影響|えいきょう}するかを{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'sinnen', 'mat'])
