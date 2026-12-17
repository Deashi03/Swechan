import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.föranmälan.1', explanation={
    'sv': 'Föranmälan står ofta på affischer och webbsidor: ”Föranmälan krävs” betyder att man inte kan komma utan att ha anmält sig i förväg. Ordet betyder nästan samma sak som anmälan, men för- säger att det ska göras före. Motsatsen är när man bara kan komma, utan att anmäla sig.',
    'ja': '「föranmälan」はポスターやウェブページによく{書|か}かれています。「Föranmälan krävs」は、{前|まえ}もって{申|もう}し{込|こ}まないと{参加|さんか}できないという{意味|いみ}です。「anmälan」とほぼ{同|おな}じ{意味|いみ}ですが、「för-」が「{前|まえ}に」することを{表|あらわ}します。{反対|はんたい}は、{申|もう}し{込|こ}まずにそのまま{来|こ}られる{場合|ばあい}です。'})
fix('s.drop-in.1', examples=[
    {'sv': 'Frisören har drop-in på lördagar.', 'ja': 'その{美容院|びよういん}は{土曜日|どようび}は{予約|よやく}なしで{入|はい}れます。'},
    {'sv': 'Vi gick dit på drop-in i lördags.', 'ja': '{私|わたし}たちは{先週|せんしゅう}の{土曜日|どようび}、{予約|よやく}なしで{行|い}きました。'}],
    explanation={
    'sv': 'Drop-in betyder att man kan komma utan att ha bokat en tid i förväg. Man väntar på sin tur. Det står ofta på skyltar hos frisören och på vårdcentralen.',
    'ja': '「drop-in」は、{前|まえ}もって{予約|よやく}しなくても{行|い}けるという{意味|いみ}です。{自分|じぶん}の{番|ばん}を{待|ま}ちます。{美容院|びよういん}や{診療所|しんりょうじょ}の{看板|かんばん}などによく{書|か}いてあります。'})
reading = ('Kenji lär sig sticka', [
 'I augusti kommer de nya kursprogrammen från studieförbunden. Kenji bläddrar i ett av programmen. Kursverksamheten är stor: språk, matlagning, gitarr, målning och mycket mer. Kenji har alltid velat lära sig sticka, och han hittar en nybörjarkurs där man lär sig sticka. Studieförbundet har också en stickkväll med drop-in på torsdagar, men Kenji vill hellre gå en riktig kurs.',
 'Kursen har åtta kurstillfällen, en kväll i veckan under terminen. Kursstart är den 9 september. Kursavgiften är 1 200 kronor, och då ingår garn och stickor. Föranmälan krävs, eftersom gruppen bara får vara tolv personer. Kenji anmäler sig på nätet samma kväll.',
 'Två dagar senare får han ett mejl: ”Tack för din anmälan. Kursen är tyvärr fullbokad, men du står först på väntelistan.” Kenji är besviken. Men en vecka före kursstart ringer studieförbundet. En deltagare har lämnat återbud, och Kenji får platsen.',
 'Kursledaren heter Ingrid och har stickat i femtio år. Kenji är den enda mannen i gruppen, men det märks snart att ingen bryr sig om det.',
 'Efter kursen vill Kenji fortsätta. Han anmäler sig till fortsättningskursen i vår. Ingrid berättar också att några av deltagarna har startat en studiecirkel. Där träffas man hemma hos varandra, och en av dem är cirkelledare. En studiecirkel behöver bara minst tre deltagare, om man räknar med cirkelledaren.'],
 [ch('q1', 'detail', 'Hur många gånger träffas nybörjarkursen?', ['Åtta gånger', 'Tre gånger', 'Varje dag i en vecka', 'Femtio gånger'],
     'Kursen har åtta kurstillfällen, en kväll i veckan under terminen.', '{全|ぜん}8{回|かい}です。'),
  ch('q2', 'usage', 'Vad betyder det att stickkvällen har drop-in?', ['Man kan komma utan att anmäla sig.', 'Man måste anmäla sig i förväg.', 'Den är bara för nybörjare.', 'Den kostar 1 200 kronor.'],
     'Studieförbundet har också en stickkväll med drop-in på torsdagar, men Kenji vill hellre gå en riktig kurs.', '「drop-in」は{予約|よやく}や{申|もう}し{込|こ}みなしで{参加|さんか}できることです。'),
  ch('q3', 'inference', 'Varför får Kenji en plats till slut?', ['En deltagare har lämnat återbud', 'Kursledaren startar en ny grupp', 'Han betalar mer', 'Kursen flyttar till en större lokal'],
     'En deltagare har lämnat återbud, och Kenji får platsen.', '{参加者|さんかしゃ}の{一人|ひとり}がキャンセルしたからです。'),
  tf('q4', 'detail', 'Kenji anmäler sig till fortsättningskursen.', True,
     'Han anmäler sig till fortsättningskursen i vår.', '{春|はる}の{中級講座|ちゅうきゅうこうざ}に{申|もう}し{込|こ}みます。'),
  tf('q5', 'detail', 'En studiecirkel måste ha minst tio deltagare.', False,
     'En studiecirkel behöver bara minst tre deltagare, om man räknar med cirkelledaren.', 'リーダーを{含|ふく}めて{三人|さんにん}{以上|いじょう}でよいのです。')])
conv = ('Ni pratar om kurser på fritiden och om att anmäla sig till en kurs.',
 ['Har du gått en kurs på ett studieförbund? Vad lärde du dig?', 'Vilken nybörjarkurs skulle du vilja gå?', 'Vad gör du om kursen är fullbokad?', 'Finns det något liknande studiecirklar i Japan?'])
v4(42, 'kursverksamhet', 'Kursverksamhet', '{講座|こうざ}の{活動|かつどう}',
   'Lär dig hitta en kurs på fritiden och anmäla dig: läsa en kursbeskrivning, förstå när kursen börjar och vad man gör när den är fullbokad.',
   '{余暇|よか}の{講座|こうざ}を{見|み}つけて{申|もう}し{込|こ}めるようになります。{講座|こうざ}の{案内|あんない}を{読|よ}み、いつ{始|はじ}まるかを{理解|りかい}し、{定員|ていいん}がいっぱいのときにどうするかがわかります。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'kurs'],
   factSources=[('En studiecirkel har minst tre deltagare, om man räknar med cirkelledaren.', 'Folkbildningsrådet: villkor för statsbidrag till studieförbund (studiecirkel)', 'årligen')])
