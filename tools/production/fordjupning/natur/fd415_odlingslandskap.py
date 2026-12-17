import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.odlingsröse.1', explanation={'sv': 'Förr plockade bönderna bort stenar från åkrarna för att kunna plöja. Stenarna lades i högar, som kallas odlingsrösen, eller i stenmurar. Många odlingsrösen är flera hundra år gamla och visar hur människor har brukat jorden. Ett odlingsröse är inte samma sak som ett röse, som är en mycket gammal grav av stenar.',
  'ja': '{昔|むかし}、{農民|のうみん}は{畑|はたけ}を{耕|たがや}せるように、{畑|はたけ}から{石|いし}を{取|と}り{除|のぞ}きました。{石|いし}は「odlingsröse」と{呼|よ}ばれる{山|やま}や、{石垣|いしがき}に{積|つ}まれました。{多|おお}くは{何百年|なんびゃくねん}も{前|まえ}のもので、{人々|ひとびと}がどのように{土地|とち}を{使|つか}ってきたかを{示|しめ}しています。とても{古|ふる}い{石|いし}のお{墓|はか}である「röse（{積石塚|つみいしづか}）」とは{違|ちが}います。'})
fix('s.betesdjur.1', explanation={'sv': 'Ett betesdjur är ett djur som äter gräs och andra växter ute på marken, alltså betar. Ordet används mest om kor, får, getter och hästar som bönder har. Betesdjuren är viktiga för naturen, eftersom de håller ängar och betesmarker öppna och därmed skapar plats för många blommor och insekter.',
  'ja': '「betesdjur」は、{外|そと}で{草|くさ}や{植物|しょくぶつ}を{食|た}べる{動物|どうぶつ}のことです。おもに{農家|のうか}が{飼|か}う{牛|うし}、{羊|ひつじ}、ヤギ、{馬|うま}について{使|つか}います。{放牧|ほうぼく}される{家畜|かちく}は、{草地|くさち}や{放牧地|ほうぼくち}を{開|ひら}けたままに{保|たも}ち、{多|おお}くの{花|はな}や{昆虫|こんちゅう}が{生|い}きられる{場所|ばしょ}を{作|つく}るので、{自然|しぜん}にとって{大切|たいせつ}です。'})
fix('s.hagmark.1', explanation={'sv': 'En hagmark är en gammal sorts betesmark i Sverige. Där står stora ekar och andra träd lite här och där, och mellan dem växer gräs och blommor. Djuren håller marken öppen när de betar. I hagmarker finns ofta väldigt många olika arter, och det finns många gamla hagmarker i södra Sverige.',
  'ja': '「hagmark」は、スウェーデンの{昔|むかし}ながらの{放牧地|ほうぼくち}の{一種|いっしゅ}です。オークなどの{大|おお}きな{木|き}がところどころに{立|た}ち、その{間|あいだ}に{草|くさ}や{花|はな}が{生|は}えています。{家畜|かちく}が{草|くさ}を{食|た}べることで、{土地|とち}が{開|ひら}けたままに{保|たも}たれます。{生|い}き{物|もの}の{種類|しゅるい}がとても{多|おお}いことが{多|おお}く、{南|みなみ}スウェーデンには{古|ふる}い{放牧地|ほうぼくち}がたくさんあります。'})
reading = ('Ett landskap format av människor', [
 'Mycket av den natur vi ser i södra Sverige är inte orörd. Den är ett odlingslandskap, som människor har format under tusentals år genom att odla och ha djur. Där finns åkrar, ängar, betesmarker och gårdar.',
 'Stenarna berättar mycket om landskapets historia. Under istiden lämnade isen kvar massor av sten i jorden. När bönderna ville plöja, plockade de bort stenarna och lade dem i högar vid åkerkanten. Sådana högar kallas odlingsrösen. Andra stenar blev en stenmur runt åkern. Där berget gick upp ur marken, eller där det fanns för mycket sten, blev det kvar en åkerholme, en liten ö med träd och buskar mitt i fältet.',
 'Förr hade nästan varje gård både åkrar och ängar. På slåtterängen slog man gräset varje sommar och torkade det till hö åt djuren på vintern. På sommaren gick korna i en hagmark, där stora ekar stod lite här och där. En gärdsgård av trä höll betesdjuren borta från säden.',
 'Det gamla odlingslandskapet är ett viktigt hem för många växter och djur. Ormar och ödlor trivs i varma odlingsrösen, och fåglar häckar i åkerholmarna. I dag är många ängar och betesmarker hotade. När ingen slår gräset och inga djur betar, börjar marken växa igen: först kommer högt gräs, sedan buskar och till sist skog. Då försvinner blommorna, och insekterna som lever av dem.',
 'Andra djur har inte alls behov av människans landskap. Lämmeln, en liten gnagare med svart och gulbrun päls, lever högt uppe i fjällen, långt från åkrar och gårdar.'],
 [ch('q1', 'detail', 'Vad gjorde bönderna med stenarna från åkrarna?', ['De lade dem i högar eller murar', 'De sålde dem', 'De kastade dem i sjön', 'De lät dem ligga kvar'],
     'När bönderna ville plöja, plockade de bort stenarna och lade dem i högar vid åkerkanten.', '{農民|のうみん}は{石|いし}を{取|と}り{除|のぞ}いて、{畑|はたけ}の{端|はし}に{積|つ}み{上|あ}げました。'),
  ch('q2', 'usage', 'Vad kallas en äng där man slår gräset varje sommar?', ['En slåtteräng', 'En hagmark', 'En åkerholme', 'Ett odlingsröse'],
     'På slåtterängen slog man gräset varje sommar och torkade det till hö åt djuren på vintern.', '{毎年|まいとし}{夏|なつ}に{草|くさ}を{刈|か}る{草地|くさち}は「slåtteräng（{採草地|さいそうち}）」です。'),
  tf('q3', 'detail', 'Gärdsgården skulle hålla djuren borta från säden.', True,
     'En gärdsgård av trä höll betesdjuren borta från säden.', '{木|き}の{柵|さく}は、{家畜|かちく}を{穀物|こくもつ}の{畑|はたけ}に{入|い}れないためのものでした。'),
  ch('q4', 'inference', 'Varför försvinner blommorna när marken växer igen?', ['Buskar och skog tar över', 'Djuren äter upp dem', 'Bönderna plockar dem', 'Det blir för torrt'],
     'När ingen slår gräset och inga djur betar, börjar marken växa igen: först kommer högt gräs, sedan buskar och till sist skog.', '{草刈|くさか}りも{放牧|ほうぼく}もしないと、{低木|ていぼく}や{森|もり}に{覆|おお}われて、{花|はな}が{育|そだ}たなくなります。'),
  tf('q5', 'detail', 'Lämmeln lever nära åkrar och gårdar.', False,
     'Lämmeln, en liten gnagare med svart och gulbrun päls, lever högt uppe i fjällen, långt från åkrar och gårdar.', 'レミングは{畑|はたけ}や{農家|のうか}から{遠|とお}い{高|たか}い{山|やま}にすんでいます。')])
conv = ('Ni pratar om landskapet på landet.',
 ['Hur ser landskapet ut på landet i Japan, till exempel runt risfälten?', 'Har du sett en gärdsgård eller en stenmur i Sverige?',
  'Varför tror du att det är viktigt att bevara gamla ängar?', 'Skulle du vilja hjälpa till med slåtter en sommar?'])
fd(415, 'odlingslandskap', 'Odlingslandskap', '{農村景観|のうそんけいかん}',
   'Lär dig beskriva hur människor har format landskapet på landet och förklara varför det gamla odlingslandskapet är viktigt för naturen.',
   '{人|ひと}が{農村|のうそん}の{景色|けしき}をどのようにつくってきたかを{説明|せつめい}し、{昔|むかし}ながらの{農村景観|のうそんけいかん}がなぜ{自然|しぜん}にとって{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'landskap'])
