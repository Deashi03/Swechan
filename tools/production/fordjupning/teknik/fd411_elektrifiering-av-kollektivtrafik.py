import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.elektrifiera.1', explanation={
 'sv': 'Man elektrifierar till exempel en järnväg genom att bygga kontaktledningar, eller en busslinje genom att byta till bussar som går på el och bygga laddare. Substantivet är elektrifiering. Ordet är vanligt i nyheter om klimat och kollektivtrafik.',
 'ja': 'たとえば{鉄道|てつどう}なら{架線|かせん}を{作|つく}って、バス{路線|ろせん}なら{電気|でんき}で{走|はし}るバスに{替|か}えて{充電器|じゅうでんき}を{置|お}いて{電化|でんか}します。{名詞|めいし}は「elektrifiering」です。{気候|きこう}や{公共交通|こうきょうこうつう}についてのニュースでよく{使|つか}われます。'})
fix('s.dieselbuss.1', examples=[
 {'sv': 'De gamla dieselbussarna byts ut mot bussar som går på el.', 'ja': '{古|ふる}いディーゼルバスは{電気|でんき}で{走|はし}るバスに{替|か}えられます。'}])
fix('s.utsläppsfri.1', examples=[
 {'sv': 'Målet är att all busstrafik i staden ska vara utsläppsfri.', 'ja': '{目標|もくひょう}は、{町|まち}のバスをすべてゼロエミッションにすることです。'},
 {'sv': 'En eldriven buss är utsläppsfri på gatan, men elen måste också produceras någonstans.', 'ja': '{電気|でんき}で{走|はし}るバスは{道路|どうろ}の{上|うえ}では{何|なに}も{出|だ}しませんが、その{電気|でんき}もどこかで{作|つく}られなければなりません。'}])
fix('s.tystgående.1', explanation={
 'sv': 'Tystgående används om maskiner och fordon som låter lite, till exempel en tystgående diskmaskin eller tystgående eldrivna bussar. Ordet är lite formellt och vanligt i reklam och nyheter. I vardagen säger man oftare att bussen går tyst.',
 'ja': '「tystgående」は、{食洗機|しょくせんき}や{電気|でんき}で{走|はし}るバスなど、あまり{音|おと}を{出|だ}さない{機械|きかい}や{乗|の}り{物|もの}について{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、{広告|こうこく}やニュースによく{出|で}てきます。ふだんは「bussen går tyst（バスは{静|しず}かに{走|はし}る）」とよく{言|い}います。'})
fix('s.depåladdning.1', explanation={
 'sv': 'Eldrivna bussar kan laddas på två sätt. Vid depåladdning laddas de länge och långsamt i depån, oftast på natten. Bussar på långa linjer snabbladdar också vid ändhållplatsen med en strömavtagare, några minuter i taget.',
 'ja': '{電気|でんき}で{走|はし}るバスの{充電|じゅうでん}には{二|ふた}つの{方法|ほうほう}があります。{車庫|しゃこ}での{充電|じゅうでん}では、たいてい{夜|よる}に{車庫|しゃこ}で{長|なが}い{時間|じかん}をかけてゆっくり{充電|じゅうでん}します。{長|なが}い{路線|ろせん}のバスは、{終点|しゅうてん}でパンタグラフを{使|つか}って{数分|すうふん}ずつ{急速|きゅうそく}{充電|じゅうでん}もします。'})
fix('s.trådbuss.1', defSv='En eldriven buss som får ström från två ledningar som hänger ovanför gatan.',
 defJa='{道路|どうろ}の{上|うえ}に{張|は}られた2{本|ほん}の{電線|でんせん}から{電気|でんき}をとって{走|はし}るバス。')
reading = ('Bussar, båtar och tåg utan avgaser', [
 'Kollektivtrafiken i Sverige håller på att förändras. Man började elektrifiera järnvägen för mer än hundra år sedan, och nu är det bussarnas och båtarnas tur. I många städer har regionen bestämt att alla nya bussar ska vara eldrivna. De gamla dieselbussarna byts ut lite i taget.',
 'En eldriven buss är utsläppsfri på gatan, alltså släpper den inte ut några avgaser där den kör. Luften i staden blir renare. Bussarna är också tystgående, och det tycker både resenärer och förare om. Men det finns en risk: fotgängare som inte hör bussen kan gå ut framför den. Därför har nya bussar ofta ett svagt ljud när de kör långsamt.',
 'Bussarna kan laddas på olika sätt. Vid depåladdning laddas de länge och långsamt i depån, oftast på natten. Bussar på långa linjer laddar också några minuter vid ändhållplatsen. Det finns också trådbussar, som får ström från två ledningar som hänger ovanför gatan. I Sverige finns de bara i Landskrona.',
 'Även till sjöss blir det mer el. Några färjor, till exempel mellan Sverige och Danmark över Öresund, är elfärjor. De drivs med stora batterier som laddas varje gång färjan ligger i hamnen.',
 'Batterier är tunga, och för långa resor eller tunga fordon kan vätgas vara ett alternativ. I en bränslecell möts vätgas och syre från luften, och då blir det el och vatten. Elen driver en elmotor. En vätgasbil tankar alltså vätgas i stället för att laddas, och det enda som kommer ut är vatten. Ännu finns det dock få vätgasbilar och få ställen där man kan tanka dem.'],
 [ch('q1', 'detail', 'Vad har många regioner bestämt om nya bussar?', ['De ska vara eldrivna', 'De ska gå på diesel', 'De ska vara trådbussar', 'De ska gå på vätgas'],
     'I många städer har regionen bestämt att alla nya bussar ska vara eldrivna.', '{多|おお}くの{地域|ちいき}では、{新|あたら}しいバスはすべて{電気|でんき}で{走|はし}るものにすると{決|き}めています。'),
  tf('q2', 'inference', 'Att bussarna är tystgående kan vara farligt för fotgängare.', True,
     'Men det finns en risk: fotgängare som inte hör bussen kan gå ut framför den.', 'バスの{音|おと}が{聞|き}こえない{歩行者|ほこうしゃ}が、バスの{前|まえ}に{出|で}てしまうことがあるからです。'),
  ch('q3', 'usage', 'Vad betyder depåladdning?', ['Att bussarna laddas i depån', 'Att bussarna laddas vid hållplatsen', 'Att bussarna tankar vätgas', 'Att bussarna får ström från ledningar'],
     'Vid depåladdning laddas de länge och långsamt i depån, oftast på natten.', '{車庫|しゃこ}での{充電|じゅうでん}とは、{夜|よる}に{車庫|しゃこ}でゆっくり{充電|じゅうでん}することです。'),
  tf('q4', 'detail', 'En elfärja laddas bara en gång i veckan.', False,
     'De drivs med stora batterier som laddas varje gång färjan ligger i hamnen.', '{電気|でんき}フェリーは、{港|みなと}に{着|つ}くたびに{充電|じゅうでん}されます。'),
  ch('q5', 'detail', 'Vad kommer ut ur en vätgasbil?', ['Bara vatten', 'Avgaser', 'Vätgas', 'Olja'],
     'En vätgasbil tankar alltså vätgas i stället för att laddas, och det enda som kommer ut är vatten.', '{水素|すいそ}{自動車|じどうしゃ}から{出|で}るのは{水|みず}だけです。')])
conv = ('Ni pratar om kollektivtrafik och om fordon utan avgaser.',
 ['Har du åkt med en eldriven buss eller färja? Märkte du någon skillnad?', 'Vad tycker du är bäst: batterier eller vätgas? Varför?',
  'Vem ska betala för att kollektivtrafiken blir eldriven?', 'Hur ser kollektivtrafiken ut i din hemstad i Japan?'])
fd(411, 'elektrifiering-av-kollektivtrafik', 'Elektrifiering av kollektivtrafik', '{公共交通|こうきょうこうつう}の{電化|でんか}',
   'Lär dig förklara hur bussar och färjor går över till el, vad det betyder för staden och varför vätgas kan vara ett alternativ.',
   'バスやフェリーがどのように{電気|でんき}に{切|き}り{替|か}わっているか、それが{町|まち}にとって{何|なに}を{意味|いみ}するか、そしてなぜ{水素|すいそ}がもう{一|ひと}つの{選択肢|せんたくし}になりうるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kollektivtrafik', 'el', 'miljö'])
