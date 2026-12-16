import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.karboxylsyra.1', defSv='En svag syra med kol i molekylen. Molekylen har en grupp av en kolatom, två syreatomer och en väteatom.',
    defJa='{分子|ぶんし}に{炭素|たんそ}をもつ{弱|よわ}い{酸|さん}。{分子|ぶんし}に、{炭素|たんそ}{原子|げんし}{一|ひと}つ、{酸素|さんそ}{原子|げんし}{二|ふた}つ、{水素|すいそ}{原子|げんし}{一|ひと}つからなる{基|き}がある。')
reading = ('Syror i mat och natur', [
 'En alkohol känns igen på sin hydroxylgrupp, alltså en syreatom och en väteatom som sitter på en kolatom. Glycerol, som finns i fett och handkräm, har tre sådana grupper. Om en alkohol får reagera med syre kan den bli en annan sorts ämne: en karboxylsyra. Den har en grupp av en kolatom, två syreatomer och en väteatom i ena änden av molekylen.',
 'Det händer till exempel när en öppnad flaska vin står framme i flera dagar. Etanolen i vinet reagerar med syre från luften och blir ättiksyra. Vinet blir surt. Den ättika som vi köper i butiken är ättiksyra blandad med vatten, och man använder den när man lägger in sill och gurka.',
 'Karboxylsyror är svaga syror och finns överallt i naturen. Myrsyra är den minsta. Myror sprutar ut den när de försvarar sig, och den finns också i brännässlor. Citronsyra ger citroner deras sura smak. Mjölksyra bildas när bakterier jäser socker, och den gör att surkål och yoghurt blir sura.',
 'Många karboxylsyror gör det svårt för bakterier och mögel att växa. Därför används de som konserveringsmedel. Bensoesyra finns naturligt i lingon, och därför kan lingon som man bara har rört med socker hålla länge. I butiken står bensoesyra som E 210 på förpackningen.',
 'En karboxylsyra kan också reagera med en alkohol. Då bildas en ester och vatten. Små estrar doftar ofta gott, och de ger frukter som päron och bananer deras doft. Fett är också en sorts ester, av glycerol och långa karboxylsyror.'],
 [ch('q1', 'detail', 'Vad händer med vin som står öppnat i flera dagar?', ['Det blir surt', 'Det blir sött', 'Det blir starkare', 'Det börjar dofta päron'],
     'Etanolen i vinet reagerar med syre från luften och blir ättiksyra.', 'ワインのエタノールが{空気|くうき}の{酸素|さんそ}と{反応|はんのう}して{酢酸|さくさん}になり、ワインが{酸|す}っぱくなります。'),
  tf('q2', 'detail', 'Myrsyra finns bara hos myror.', False,
     'Myror sprutar ut den när de försvarar sig, och den finns också i brännässlor.', 'ギ{酸|さん}はアリだけでなく、イラクサにも{含|ふく}まれています。'),
  ch('q3', 'detail', 'Varför kan lingon med socker hålla länge?', ['De innehåller bensoesyra', 'De innehåller glycerol', 'De har jäst', 'De innehåller ättika'],
     'Bensoesyra finns naturligt i lingon, och därför kan lingon som man bara har rört med socker hålla länge.', 'コケモモには{自然|しぜん}に{安息香酸|あんそくこうさん}が{含|ふく}まれているので、{長|なが}く{持|も}ちます。'),
  ch('q4', 'usage', 'Vad bildas när en karboxylsyra reagerar med en alkohol?', ['En ester och vatten', 'Ättika och socker', 'Glycerol och syre', 'Myrsyra och fett'],
     'Då bildas en ester och vatten.', 'カルボン{酸|さん}とアルコールが{反応|はんのう}すると、エステルと{水|みず}ができます。'),
  tf('q5', 'inference', 'Surkål och ättika är sura av samma sorts ämne.', True,
     'Mjölksyra bildas när bakterier jäser socker, och den gör att surkål och yoghurt blir sura.', 'ザワークラウトの{乳酸|にゅうさん}も、{酢|す}の{酢酸|さくさん}も、どちらもカルボン{酸|さん}です。')])
conv = ('Ni pratar om sura smaker och hur man får mat att hålla.',
 ['Vilken sur mat tycker du om?', 'Hur gör man mat som håller länge i Japan, till exempel tsukemono?',
  'Läser du på förpackningen om det finns konserveringsmedel? Varför?', 'Har du blivit stucken av en myra eller en brännässla? Hur kändes det?'])
fd(193, 'karboxylsyror', 'Karboxylsyror', 'カルボン{酸|さん}',
   'Lär dig förklara hur alkoholer kan bli syror, ge exempel på syror i mat och natur och förstå hur de hjälper mat att hålla längre.',
   'アルコールがどのように{酸|さん}になるかを{説明|せつめい}し、{食|た}べ{物|もの}や{自然|しぜん}の{中|なか}の{酸|さん}の{例|れい}を{挙|あ}げ、それが{食品|しょくひん}を{長持|ながも}ちさせるしくみを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['kemi', 'organisk kemi'])
