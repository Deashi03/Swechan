import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Ett meddelande från föreningen', [
 'Hej alla som bor i huset! Det har blivit stökigt i soprummet igen, och det ligger sopor på golvet. Här kommer några påminnelser om hur vi tar hand om vårt avfall.',
 'Hushållssopor lägger ni i påsar i den stora behållaren. Matavfall har egna bruna påsar. Gamla tidningar och reklam är returpapper och ska ligga i den blå behållaren. Glas, plast och metall tar ni till återvinningsstationen vid busshållplatsen.',
 'Grovsopor får inte stå i soprummet. Förra veckan stod där en gammal soffa och två cyklar. Stora saker måste ni själva köra till en återvinningscentral.',
 'Farligt avfall, till exempel batterier, färg och lampor, ska inte heller slängas bland de vanliga soporna. Det är farligt för miljön. Lämna det på återvinningscentralen.',
 'Burkar och flaskor med pant ska ni inte slänga. Panta dem i affären i stället, så får ni pengar tillbaka. Om ni inte orkar kan ni ställa dem i en påse vid dörren. Barnen i huset samlar in dem till sin klass. Tack för hjälpen! Hälsningar, Karin i styrelsen'],
 [ch('q1', 'detail', 'Var ska man lägga gamla tidningar?', ['I den blå behållaren för returpapper', 'I påsar för matavfall', 'På återvinningscentralen', 'På golvet i soprummet'],
     'Gamla tidningar och reklam är returpapper och ska ligga i den blå behållaren.', '{古|ふる}い{新聞|しんぶん}やチラシは{古紙|こし}なので、{青|あお}い{容器|ようき}に{入|い}れます。'),
  tf('q2', 'detail', 'Man får ställa en gammal soffa i soprummet.', False,
     'Grovsopor får inte stå i soprummet.', '{粗大|そだい}ごみはごみ{置|お}き{場|ば}に{置|お}いてはいけません。'),
  ch('q3', 'usage', 'Vilket av dessa är farligt avfall?', ['Batterier', 'Tidningar', 'Matavfall', 'Glasburkar'],
     'Farligt avfall, till exempel batterier, färg och lampor, ska inte heller slängas bland de vanliga soporna.', '{電池|でんち}、ペンキ、{電球|でんきゅう}は{有害|ゆうがい}ごみです。'),
  ch('q4', 'usage', 'Vad betyder det att ”panta” en burk?', ['Lämna den i affären och få pengar tillbaka', 'Slänga den i soprummet', 'Köpa en ny burk', 'Ta den till återvinningscentralen'],
     'Panta dem i affären i stället, så får ni pengar tillbaka.', '「panta」は、{缶|かん}やボトルを{店|みせ}に{返|かえ}してお{金|かね}を{受|う}け{取|と}ることです。'),
  tf('q5', 'inference', 'Karin skriver meddelandet eftersom några inte sorterar rätt.', True,
     'Det har blivit stökigt i soprummet igen, och det ligger sopor på golvet.', 'ごみ{置|お}き{場|ば}がまた{散|ち}らかっているので、カーリンは{注意|ちゅうい}のメッセージを{書|か}いています。')])
conv = ('Ni pratar om sopor och återvinning hemma.',
 ['Hur sorterar du sopor där du bor?', 'Vad är svårast att sortera, tycker du?', 'Finns det pant på burkar och flaskor i Japan?', 'Hur gör man med grovsopor i Japan?'])
v3(119, 'sortera-och-slanga-sopor', 'Sortera och slänga sopor', 'ごみの{分別|ぶんべつ}と{捨|す}て{方|かた}',
   'Lär dig förstå hur man sorterar sopor i ett svenskt flerbostadshus, var olika saker ska lämnas och hur man pantar burkar och flaskor.',
   'スウェーデンの{集合住宅|しゅうごうじゅうたく}でのごみの{分別|ぶんべつ}の{仕方|しかた}や、いろいろな{物|もの}をどこに{出|だ}すか、{缶|かん}やボトルの{返却|へんきゃく}の{仕方|しかた}が{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'återvinning'])
