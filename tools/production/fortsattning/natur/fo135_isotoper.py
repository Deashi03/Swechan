import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.deuterium.1', explanation={
 'sv': 'I naturen har väte tre isotoper. Vanligt väte har bara en proton i kärnan. Deuterium har en proton och en neutron, och därför kallas det ibland tungt väte. Den tredje isotopen har två neutroner. Deuterium går inte sönder av sig självt och finns i allt vatten, men bara i mycket små mängder.',
 'ja': '{自然界|しぜんかい}の{水素|すいそ}には{三|みっ}つの{同位体|どういたい}があります。ふつうの{水素|すいそ}は{原子核|げんしかく}に{陽子|ようし}が{一|ひと}つあるだけです。「deuterium（{重水素|じゅうすいそ}）」は{陽子|ようし}{一|ひと}つと{中性子|ちゅうせいし}{一|ひと}つをもつので、「tungt väte（{重|おも}い{水素|すいそ}）」とも{呼|よ}ばれます。{三|みっ}つ{目|め}の{同位体|どういたい}（{三重水素|さんじゅうすいそ}）は{中性子|ちゅうせいし}を{二|ふた}つもっています。{重水素|じゅうすいそ}はひとりでに{壊|こわ}れることはなく、すべての{水|みず}に{含|ふく}まれていますが、その{量|りょう}はごくわずかです。'})
fix('s.tungt-vatten.1', examples=[
 {'sv': 'Is av tungt vatten sjunker i ett glas med vanligt vatten.', 'ja': '{重水|じゅうすい}の{氷|こおり}は、ふつうの{水|みず}の{入|はい}ったコップの{中|なか}で{沈|しず}みます。'},
 {'sv': 'Tungt vatten väger ungefär tio procent mer än vanligt vatten.', 'ja': '{重水|じゅうすい}は、ふつうの{水|みず}より{約|やく}10パーセント{重|おも}いです。'}],
 explanation={
 'sv': 'Tungt vatten ser ut och smakar nästan som vanligt vatten, men väteatomerna i det är deuterium. Därför väger det mer: en liter tungt vatten väger ungefär 1,1 kilo. Is av tungt vatten flyter inte, utan sjunker i vanligt vatten. Man har använt tungt vatten när man gör el med kärnkraft.',
 'ja': '「tungt vatten（{重水|じゅうすい}）」は、{見|み}た{目|め}も{味|あじ}もふつうの{水|みず}とほとんど{同|おな}じですが、{水素|すいそ}{原子|げんし}が{重水素|じゅうすいそ}になっています。そのため{重|おも}く、1リットルでおよそ1.1キロあります。{重水|じゅうすい}の{氷|こおり}はふつうの{水|みず}に{浮|う}かず、{沈|しず}みます。{原子力発電|げんしりょくはつでん}で{使|つか}われてきました。'})
fix('s.stabil.2', explanation={
 'sv': 'I kemi och fysik är en atomkärna stabil om den aldrig går sönder av sig själv. De flesta atomer omkring oss, till exempel i vatten och luft, har stabila kärnor. Motsatsen är en instabil kärna, som förr eller senare går sönder och sänder ut små partiklar och energi.',
 'ja': '{化学|かがく}や{物理|ぶつり}では、{自然|しぜん}に{壊|こわ}れることのない{原子核|げんしかく}を「stabil（{安定|あんてい}した）」と{言|い}います。{水|みず}や{空気|くうき}など、{身|み}のまわりの{原子|げんし}のほとんどは{安定|あんてい}した{原子核|げんしかく}をもっています。{反対|はんたい}は「instabil（{不安定|ふあんてい}な）」{原子核|げんしかく}で、いつかは{崩壊|ほうかい}して{小|ちい}さな{粒子|りゅうし}やエネルギーを{出|だ}します。'})
fix('s.instabil.2', explanation={
 'sv': 'En instabil atomkärna har för många eller för få neutroner för att kunna hålla ihop för alltid. Förr eller senare går den sönder och sänder ut små partiklar och energi. Därför är instabila isotoper radioaktiva. Man kan inte veta när en viss kärna går sönder, men man vet hur lång tid det tar innan hälften av kärnorna har gått sönder.',
 'ja': '「instabil（{不安定|ふあんてい}な）」{原子核|げんしかく}は、{中性子|ちゅうせいし}が{多|おお}すぎたり{少|すく}なすぎたりして、ずっとまとまっていることができません。いつかは{崩壊|ほうかい}して{小|ちい}さな{粒子|りゅうし}やエネルギーを{出|だ}します。そのため、{不安定|ふあんてい}な{同位体|どういたい}は{放射性|ほうしゃせい}です。ある{一|ひと}つの{原子核|げんしかく}がいつ{壊|こわ}れるかはわかりませんが、{半分|はんぶん}が{崩壊|ほうかい}するまでの{時間|じかん}はわかっています。'})
fix('s.radioaktivitet.1', defSv='När atomkärnor av sig själva går sönder och sänder ut små partiklar och energi.',
 defJa='{原子核|げんしかく}がひとりでに{壊|こわ}れて、{小|ちい}さな{粒子|りゅうし}やエネルギー（{放射線|ほうしゃせん}）を{出|だ}すこと。',
 explanation={
 'sv': 'Radioaktivitet betyder att vissa atomkärnor inte är stabila. De går sönder av sig själva och sänder då ut små partiklar och energi. Det finns lite radioaktivitet överallt omkring oss, i berget, i luften och i maten. Men stora mängder är farliga, eftersom partiklarna och energin kan skada kroppens celler. Ett ämne med radioaktivitet kallas radioaktivt.',
 'ja': '「radioaktivitet（{放射能|ほうしゃのう}）」とは、{不安定|ふあんてい}な{原子核|げんしかく}がひとりでに{壊|こわ}れ、そのときに{小|ちい}さな{粒子|りゅうし}やエネルギーを{出|だ}すことです。{岩|いわ}、{空気|くうき}、{食|た}べ{物|もの}など、{私|わたし}たちのまわりにはどこにでも{少|すこ}しの{放射能|ほうしゃのう}があります。しかし{量|りょう}が{多|おお}いと、それが{体|からだ}の{細胞|さいぼう}を{傷|きず}つけるので{危険|きけん}です。{放射能|ほうしゃのう}をもつ{物質|ぶっしつ}は「radioaktiv（{放射性|ほうしゃせい}の）」と{言|い}います。'})
fix('s.sönderfall.1', examples=[
 {'sv': 'Vid varje sönderfall sänds energi ut.', 'ja': '{崩壊|ほうかい}のたびにエネルギーが{出|で}ます。'},
 {'sv': 'En lång rad sönderfall kan till slut ge ett stabilt grundämne.', 'ja': '{崩壊|ほうかい}が{長|なが}く{続|つづ}くと、{最後|さいご}には{安定|あんてい}した{元素|げんそ}になることがあります。'}],
 explanation={
 'sv': 'Ett sönderfall är när en instabil atomkärna går sönder. Kärnan kastar ut en liten partikel eller energi och blir en annan kärna, ofta av ett annat grundämne. Man kan aldrig säga när en viss kärna ska falla sönder, men man vet hur lång tid det tar innan hälften av kärnorna har gjort det. Den tiden har ett eget namn.',
 'ja': '「sönderfall（{崩壊|ほうかい}）」は、{不安定|ふあんてい}な{原子核|げんしかく}が{壊|こわ}れることです。{原子核|げんしかく}は{小|ちい}さな{粒子|りゅうし}やエネルギーを{放出|ほうしゅつ}し、{別|べつ}の{原子核|げんしかく}、しばしば{別|べつ}の{元素|げんそ}になります。ある{一|ひと}つの{原子核|げんしかく}がいつ{崩壊|ほうかい}するかは{決|けっ}してわかりませんが、{半分|はんぶん}の{原子核|げんしかく}が{崩壊|ほうかい}するまでの{時間|じかん}はわかっています。その{時間|じかん}には{特別|とくべつ}な{名前|なまえ}があります。'})
fix('s.uran.1', defSv='En tung, radioaktiv metall som man använder som bränsle när man gör el med kärnkraft.',
 examples=[{'sv': 'Man använder uran som bränsle i kärnkraften.', 'ja': '{原子力発電|げんしりょくはつでん}ではウランを{燃料|ねんりょう}として{使|つか}います。'},
  {'sv': 'Alla isotoper av uran är radioaktiva.', 'ja': 'ウランの{同位体|どういたい}はすべて{放射性|ほうしゃせい}です。'}],
 explanation={
 'sv': 'Av alla grundämnen som finns i större mängd i naturen är det uran som väger mest. Alla isotoper av uran är instabila och därför radioaktiva. När man gör el med kärnkraft delar man kärnor av isotopen uran-235 i två delar, och då frigörs mycket energi som blir värme och el. Uran bryter man ur berget.',
 'ja': '「uran（ウラン）」は、{自然界|しぜんかい}にある{程度|ていど}まとまった{量|りょう}で{存在|そんざい}する{元素|げんそ}の{中|なか}で、いちばん{重|おも}いものです。ウランの{同位体|どういたい}はすべて{不安定|ふあんてい}で、{放射性|ほうしゃせい}があります。{原子力発電|げんしりょくはつでん}ではウラン235の{原子核|げんしかく}を{二|ふた}つに{分裂|ぶんれつ}させ、そのとき{出|で}る{大量|たいりょう}のエネルギーを{熱|ねつ}と{電気|でんき}に{変|か}えます。ウランは{岩|いわ}から{掘|ほ}り{出|だ}します。'})
reading = ('Samma ämne, olika kärnor', [
 'Alla atomer av ett grundämne har lika många protoner i kärnan. Men antalet neutroner kan vara olika. Atomer av samma grundämne med olika många neutroner kallas isotoper. De fungerar nästan likadant kemiskt, men de väger olika mycket.',
 'Väte har tre isotoper i naturen. Den vanligaste har bara en proton i kärnan. Deuterium har en proton och en neutron. Vatten där väteatomerna är deuterium kallas tungt vatten. Det väger ungefär tio procent mer än vanligt vatten.',
 'De flesta isotoper är stabila. Men en del har en instabil kärna, som går sönder efter en tid och sänder ut små partiklar och energi. Det kallas sönderfall, och förmågan att göra så kallas radioaktivitet. Tiden det tar innan hälften av kärnorna har gått sönder kallas halveringstid.',
 'Det kan forskare använda. Växter och djur tar upp kol medan de lever, och en liten del är isotopen kol 14. När de dör minskar kol 14 långsamt, och halveringstiden är ungefär 5 700 år. Med radiokolmetoden kan man därför räkna ut hur gammalt till exempel ett ben eller en bit trä är.',
 'Uran är ett tungt grundämne där alla isotoper är radioaktiva. Kärnor av isotopen uran-235 går lätt att dela, och då frigörs mycket energi. Därför används uran som bränsle i kärnkraften.'],
 [ch('q1', 'detail', 'Vad skiljer olika isotoper av samma grundämne åt?', ['Antalet neutroner', 'Antalet protoner', 'Färgen', 'Hur de fungerar kemiskt'],
     'Atomer av samma grundämne med olika många neutroner kallas isotoper.', '{同位体|どういたい}どうしは、{中性子|ちゅうせいし}の{数|かず}が{違|ちが}います。'),
  tf('q2', 'detail', 'Tungt vatten väger mer än vanligt vatten.', True,
     'Det väger ungefär tio procent mer än vanligt vatten.', '{重水|じゅうすい}はふつうの{水|みず}より{約|やく}10パーセント{重|おも}いです。'),
  ch('q3', 'usage', 'Vad händer med en instabil kärna?', ['Den går sönder efter en tid', 'Den blir tyngre', 'Den blir till vatten', 'Den ändras aldrig'],
     'Men en del har en instabil kärna, som går sönder efter en tid och sänder ut små partiklar och energi.', '{不安定|ふあんてい}な{原子核|げんしかく}は、しばらくすると{壊|こわ}れます。'),
  ch('q4', 'inference', 'Varför kan man inte datera en sten med radiokolmetoden?', ['Stenen har aldrig levt och tagit upp kol', 'Stenen är för tung', 'Stenen är radioaktiv', 'Stenen har ingen kärna'],
     'Växter och djur tar upp kol medan de lever, och en liten del är isotopen kol 14.', 'この{方法|ほうほう}は、{生|い}きている{間|あいだ}に{炭素|たんそ}を{取|と}り{込|こ}んだ{生物|せいぶつ}にしか{使|つか}えません。'),
  tf('q5', 'detail', 'Uran har en isotop som inte är radioaktiv.', False,
     'Uran är ett tungt grundämne där alla isotoper är radioaktiva.', 'ウランの{同位体|どういたい}はすべて{放射性|ほうしゃせい}です。')])
conv = ('Ni pratar om isotoper, radioaktivitet och hur man tar reda på hur gammalt något är.',
 ['Vad skulle du vilja datera med radiokolmetoden, om du fick välja?', 'Vad tycker du om kärnkraft? Varför?',
  'Vad vet du om hur man mäter radioaktivitet i maten i Japan?', 'Varför tror du att många är rädda för radioaktivitet?'])
fo(135, 'isotoper', 'Isotoper', '{同位体|どういたい}',
   'Lär dig förklara vad isotoper är, varför vissa kärnor går sönder och hur man kan använda det för att ta reda på hur gammalt något är.',
   '{同位体|どういたい}とは{何|なに}か、なぜ{壊|こわ}れる{原子核|げんしかく}があるのか、そしてそれを{使|つか}ってものの{古|ふる}さをどう{調|しら}べるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'kemi', 'atomer'])
