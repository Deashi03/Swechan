import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.granulat.1', examples=[
 {'sv': 'Maskinen fylls med granulat av plast.', 'ja': '{機械|きかい}にプラスチックのペレットを{入|い}れます。'},
 {'sv': 'Gummigranulatet på fotbollsplanen kan spridas till naturen.', 'ja': 'サッカー{場|じょう}のゴムチップは{自然|しぜん}の{中|なか}に{広|ひろ}がることがあります。'}],
 explanation={'sv': 'Granulat ser ut som små pärlor eller korn och är lätt att hälla och väga. Plastfabriker köper plast som granulat och smälter den i maskinerna. Ordet används också om små bitar av gummi på fotbollsplaner. Skillnaden mot pulver är att kornen i ett granulat är större och man kan se varje korn.',
 'ja': 'ペレットは{小|ちい}さな{玉|たま}や{粒|つぶ}のようなもので、{注|そそ}いだり{量|はか}ったりしやすいです。プラスチック{工場|こうじょう}はプラスチックをペレットの{形|かたち}で{買|か}い、{機械|きかい}で{溶|と}かします。サッカー{場|じょう}にまく{小|ちい}さなゴムチップにも{使|つか}う{言葉|ことば}です。{粉|こな}との{違|ちが}いは、{粒|つぶ}が{大|おお}きく、ひとつひとつが{見|み}えることです。'})
fix('s.engångsartikel.1', explanation={'sv': 'Typiska engångsartiklar är muggar, bestick, tallrikar och sugrör. De är billiga och praktiska, men de blir snabbt sopor och skräpar ner i naturen. Därför har EU förbjudit flera engångsartiklar av plast. Ordet är vanligt i nyheter om miljö. Skillnaden mot en förbrukningsvara, till exempel papper, är att engångsartikeln är en färdig sak som slängs efter att man har använt den en gång.',
 'ja': '{代表的|だいひょうてき}な{使|つか}い{捨|す}て{用品|ようひん}は、コップ、フォークやスプーン、{皿|さら}、ストローです。{安|やす}くて{便利|べんり}ですが、すぐにごみになり、{自然|しぜん}を{汚|よご}します。そのため、EUはいくつかのプラスチックの{使|つか}い{捨|す}て{用品|ようひん}を{禁止|きんし}しました。{環境|かんきょう}のニュースでよく{聞|き}く{言葉|ことば}です。{紙|かみ}などの{消耗品|しょうもうひん}との{違|ちが}いは、{完成|かんせい}した{一|ひと}つの{物|もの}を、{一回|いっかい}{使|つか}っただけで{捨|す}てることです。'})
reading = ('Hur plastsaker blir till', [
 'Nästan alla saker av plast omkring oss har gjorts på samma sätt: genom formsprutning. Lock till flaskor, leksaker och många delar i bilar tillverkas så.',
 'Plasten kommer till fabriken som granulat, alltså små korn som är lätta att hälla och väga. I maskinen smälts kornen och trycks med högt tryck in i en form av stål. Inne i formen finns ett hålrum som har exakt samma form som den färdiga saken. Plasten svalnar, formen öppnas och saken faller ut. Sedan börjar allt om.',
 'Tiden för ett helt varv kallas cykeltid. För ett enkelt lock kan den vara bara några sekunder. Därför passar formsprutning när man vill massproducera, alltså tillverka mycket stora mängder likadana saker. En byggkloss för barn kan tillverkas i miljontals exemplar som passar exakt ihop.',
 'Formen är däremot dyr. Den görs av en verktygsmakare, som fräser och slipar stålet med mycket hög precision. En liten miss i formen syns på varje sak som maskinen tillverkar. Därför lönar det sig bara att göra en form när man ska tillverka många saker.',
 'Den som bara behöver en enda sak kan i stället använda en 3D-skrivare. Den smälter ett filament, en lång tråd av plast, och bygger saken lager för lager. Det tar mycket längre tid, men man behöver ingen dyr form. Billig massproduktion har också en baksida. Många engångsartiklar av plast, som sugrör och muggar, används bara en gång och blir sedan sopor. Därför har EU förbjudit flera av dem.'],
 [ch('q1', 'detail', 'I vilken form kommer plasten till fabriken?', ['Som granulat', 'Som filament', 'Som byggklossar', 'Som färdiga lock'],
     'Plasten kommer till fabriken som granulat, alltså små korn som är lätta att hälla och väga.', 'プラスチックは、{注|そそ}いだり{量|はか}ったりしやすい{小|ちい}さな{粒|つぶ}、つまりペレットとして{工場|こうじょう}に{届|とど}きます。'),
  tf('q2', 'detail', 'Hålrummet i formen har samma form som den färdiga saken.', True,
     'Inne i formen finns ett hålrum som har exakt samma form som den färdiga saken.', '{型|かた}の{中|なか}には、{完成品|かんせいひん}とまったく{同|おな}じ{形|かたち}の{空洞|くうどう}があります。'),
  ch('q3', 'usage', 'Vad kallas tiden för ett helt varv i maskinen?', ['Cykeltid', 'Hålrum', 'Formsprutning', 'Precision'],
     'Tiden för ett helt varv kallas cykeltid.', 'ひと{回|まわ}りの{作業|さぎょう}にかかる{時間|じかん}をサイクルタイムと{言|い}います。'),
  ch('q4', 'inference', 'När är en 3D-skrivare bättre än formsprutning?', ['När man bara behöver en enda sak', 'När man behöver miljontals saker', 'När cykeltiden ska vara kort', 'När man vill göra engångsartiklar'],
     'Den som bara behöver en enda sak kan i stället använda en 3D-skrivare.', '{一|ひと}つだけ{必要|ひつよう}な{人|ひと}は、{代|か}わりに3Dプリンターを{使|つか}うことができます。'),
  tf('q5', 'inference', 'Formsprutning har bara fördelar.', False,
     'Billig massproduktion har också en baksida.', '{安|やす}い{大量生産|たいりょうせいさん}には{悪|わる}い{面|めん}もあります。')])
conv = ('Ni pratar om plast, tillverkning och miljö.',
 ['Hur många saker av plast har du omkring dig just nu?', 'Har du använt en 3D-skrivare? Vad gjorde du?',
  'Vilka engångsartiklar använder du, och vilka kan du sluta med?', 'Är massproducerade saker sämre än saker gjorda för hand, tycker du?'])
fd(270, 'formsprutning-och-3d-skrivare', 'Formsprutning och 3D-skrivare', '{射出成形|しゃしゅつせいけい}と3Dプリンター',
   'Lär dig förklara hur saker av plast tillverkas i stora mängder och när en 3D-skrivare passar bättre.',
   'プラスチック{製品|せいひん}がどのように{大量|たいりょう}に{作|つく}られるか、そして3Dプリンターのほうが{向|む}いているのはどんなときかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'industri'])
