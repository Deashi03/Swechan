import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.pampig.1', defSv='Stor och stark, som på en stor fest, till exempel musik med många trummor eller ett slott.',
    defJa='{大|おお}きな{祝|いわ}いの{場|ば}のように、{大|おお}きくて{力強|ちからづよ}い。たとえば{太鼓|たいこ}がたくさん{入|はい}った{音楽|おんがく}や{城|しろ}。')

reading = ('Musik som berättar', [
 'Yuki och Johan går på bio och ser en äventyrsfilm. Redan i början märker Yuki hur viktig filmmusiken är. När hjälten rider över bergen blir musiken stor och pampig, och när han går in i en mörk skog blir den låg och läskig.',
 'Hjälten har ett eget ledmotiv, en kort melodi som kommer tillbaka flera gånger. Skurken har också sitt eget, med låga och mörka toner. – Man vet vem som kommer innan man ser honom, viskar Johan.',
 'I den mest dramatiska scenen blir det plötsligt helt tyst. Tystnaden gör spänningen nästan för stor. Sedan hörs ett högt ljud, och halva publiken hoppar till. Yuki tänker på hur mycket ljudeffekterna förstärker stämningen.',
 'Under eftertexterna stannar Yuki kvar. Hon vill höra hela musiken. På bilden ser man hur musiken spelades in: kompositören står i frack framför hundra musiker. – Han slog igenom med musik till ett spel, säger Johan och går för att köpa kaffe. – I Japan stannar många kvar till slutet, säger Yuki när han kommer tillbaka.',
 'Hemma tar Johan fram sin gamla spelkonsol. Han startar ett japanskt spel från 1985, och Yuki känner genast igen spelmusiken. Hon blir nostalgisk och sjunger tyst med. – Det här är bakgrundsmusiken till hela min barndom, skrattar hon.',
 ], [
 ch('q1', 'detail', 'Hur låter musiken när hjälten går in i skogen?', ['Låg och läskig', 'Stor och pampig', 'Snabb och rolig', 'Den hörs inte alls'],
    'När hjälten rider över bergen blir musiken stor och pampig, och när han går in i en mörk skog blir den låg och läskig.', '{森|もり}に{入|はい}ると、{音楽|おんがく}は{低|ひく}く{怖|こわ}くなります。'),
 ch('q2', 'usage', 'Vad menar Johan med att man vet vem som kommer innan man ser honom?', ['Man hör personens ledmotiv först', 'Man ser personens skugga', 'Någon i publiken säger det', 'Det står i eftertexterna'],
    '– Man vet vem som kommer innan man ser honom, viskar Johan.', '{人物|じんぶつ}のテーマ{曲|きょく}が{先|さき}に{聞|き}こえるからです。'),
 ch('q3', 'detail', 'Vad händer precis innan det höga ljudet?', ['Det blir helt tyst', 'Musiken blir glad', 'Hjälten sjunger', 'Ljuset tänds'],
    'I den mest dramatiska scenen blir det plötsligt helt tyst.', '{大|おお}きな{音|おと}の{直前|ちょくぜん}に、{急|きゅう}に{完全|かんぜん}に{静|しず}かになります。'),
 tf('q4', 'detail', 'Johan stannar kvar under eftertexterna.', False,
    'Under eftertexterna stannar Yuki kvar. … Johan går och köper kaffe.', 'エンドロールの{間|あいだ}に{残|のこ}るのはユキで、ヨハンはコーヒーを{買|か}いに{行|い}きます。'),
 tf('q5', 'inference', 'Yuki spelade spelet när hon var barn.', True,
    '– Det här är bakgrundsmusiken till hela min barndom, skrattar hon.', 'ユキは{子|こ}どものころ、そのゲームの{音楽|おんがく}をいつも{聞|き}いていました。'),
 ])
conv = ('Ni pratar om musik i filmer och spel.',
 ['Vilken filmmusik eller spelmusik kommer du ihåg?', 'Stannar du kvar under eftertexterna? Varför eller varför inte?', 'Kan musik göra en film läskig? Ge ett exempel.', 'Vilken musik gör dig nostalgisk?'])
v3(140, 'filmmusik-och-spelmusik', 'Filmmusik och spelmusik', '{映画音楽|えいがおんがく}とゲーム{音楽|おんがく}',
   'Du lär dig att prata om musik i filmer och spel: hur musik och ljud skapar stämning och spänning, hur en melodi kan höra till en viss person, och hur du beskriver vad du känner när du hör musiken.',
   '{映画|えいが}とゲームの{音楽|おんがく}について{話|はな}せるようになります。{音楽|おんがく}と{音|おと}がどのように{雰囲気|ふんいき}や{緊張感|きんちょうかん}を{作|つく}り{出|だ}すのか、メロディーがどのように{特定|とくてい}の{人物|じんぶつ}と{結|むす}びつくのか、そして{音楽|おんがく}を{聞|き}いたときの{気持|きも}ちをどう{表現|ひょうげん}するかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'film'])
