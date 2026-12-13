import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.aktiekapital.1', defSv='De pengar som ägarna sätter in när ett nytt aktiebolag bildas.')
fix('s.kompanjon.1', examples=[
    {'sv': 'Han driver företaget tillsammans med en kompanjon från skolan.', 'ja': '{彼|かれ}は{学校|がっこう}{時代|じだい}の{仲間|なかま}と{一緒|いっしょ}に{会社|かいしゃ}を{経営|けいえい}しています。'}])
fix('s.ekonomisk-förening.1', explanation={
    'sv': 'En ekonomisk förening har minst tre medlemmar. Medlemmarna sätter in pengar och får hjälp genom föreningens verksamhet, till exempel billigare varor eller hjälp att sälja det som de gör. Föreningen har en styrelse och ska registreras hos en myndighet. Oftast har varje medlem en röst, hur mycket pengar man än har satt in. I Sverige är många föreningar som äger hus med lägenheter, och vissa matbutiker, ekonomiska föreningar.',
    'ja': '「ekonomisk förening」には、{少|すく}なくとも3{人|にん}の{組合員|くみあいいん}がいます。{組合員|くみあいいん}はお{金|かね}を{出|だ}し、{組合|くみあい}の{事業|じぎょう}を{通|つう}じて、{安|やす}い{商品|しょうひん}を{買|か}えたり、{自分|じぶん}たちが{作|つく}ったものを{売|う}る{手助|てだす}けを{受|う}けたりします。{組合|くみあい}には{理事会|りじかい}があり、{役所|やくしょ}に{登録|とうろく}しなければなりません。たいてい、いくら{出資|しゅっし}したかに{関係|かんけい}なく、{組合員|くみあいいん}は{一人|ひとり}1{票|ぴょう}を{持|も}ちます。スウェーデンでは、アパートの{建物|たてもの}を{持|も}つ{多|おお}くの{組合|くみあい}や{一部|いちぶ}のスーパーが、この{形|かたち}です。'})

reading = ('Vem äger och vem leder?', [
 'När flera personer driver ett företag tillsammans måste de bestämma hur ansvaret ska delas. De som driver företaget kallas ofta kompanjoner. Om de äger en del var, är de delägare. Innan de börjar är det klokt att skriva ett avtal om vem som gör vad och hur vinsten ska delas.',
 'Ett handelsbolag har minst två delägare. Man behöver inte sätta in några pengar från början. Men delägarna har personligt ansvar. Det betyder att var och en av dem kan få betala alla bolagets skulder med sina egna pengar, om bolaget inte kan betala.',
 'I ett aktiebolag är det annorlunda. Ägarna sätter in ett aktiekapital, och mer än det kan de i regel inte förlora. Ett aktiebolag måste ha en styrelse som fattar de viktigaste besluten. Styrelsen kan välja en vd, som leder arbetet varje dag.',
 'En ekonomisk förening har ett annat mål. Den ska hjälpa sina medlemmar, till exempel bönder som vill sälja sin mjölk tillsammans. Ofta har varje medlem en röst, hur mycket pengar man än har satt in.',
 'Ett bolag eller en förening som registreras hos en myndighet får ett organisationsnummer. Numret visar vilket företag det är, ungefär som ett personnummer visar vem en person är.'],
 [ch('q1', 'detail', 'Vad betyder personligt ansvar i ett handelsbolag?', ['Delägarna kan få betala bolagets skulder med sina egna pengar', 'Bara vd:n bestämmer', 'Bolaget betalar ingen skatt', 'Delägarna får ingen del av vinsten'],
     'Det betyder att var och en av dem kan få betala alla bolagets skulder med sina egna pengar, om bolaget inte kan betala.', '{会社|かいしゃ}が{払|はら}えないとき、{共同所有者|きょうどうしょゆうしゃ}のそれぞれが、{自分|じぶん}のお{金|かね}で{会社|かいしゃ}の{借金|しゃっきん}を{全部|ぜんぶ}{払|はら}わされる{可能性|かのうせい}があるという{意味|いみ}です。'),
  tf('q2', 'detail', 'Det är styrelsen som kan välja en vd i ett aktiebolag.', True,
     'Styrelsen kan välja en vd, som leder arbetet varje dag.', '{取締役会|とりしまりやくかい}が、{毎日|まいにち}の{仕事|しごと}を{指揮|しき}する{社長|しゃちょう}を{選|えら}ぶことができます。'),
  ch('q3', 'usage', 'Vad är ett organisationsnummer till för?', ['Att visa vilket företag det är', 'Att räkna hur många som arbetar där', 'Att visa hur stor vinsten är', 'Att ringa till företaget'],
     'Numret visar vilket företag det är, ungefär som ett personnummer visar vem en person är.', '{個人番号|こじんばんごう}が{人|ひと}を{区別|くべつ}するように、この{番号|ばんごう}はどの{会社|かいしゃ}かを{示|しめ}します。'),
  ch('q4', 'inference', 'Varför är det klokt att skriva ett avtal innan man börjar?', ['Så att alla vet vem som gör vad och hur vinsten delas', 'Så att bolaget slipper betala skatt', 'Så att man får ett aktiekapital', 'Så att styrelsen kan välja en vd'],
     'Innan de börjar är det klokt att skriva ett avtal om vem som gör vad och hur vinsten ska delas.', '{誰|だれ}が{何|なに}をするのか、{利益|りえき}をどう{分|わ}けるのかを、{始|はじ}める{前|まえ}に{決|き}めておくためです。'),
  tf('q5', 'inference', 'I en ekonomisk förening får den som har satt in mest pengar alltid flest röster.', False,
     'Ofta har varje medlem en röst, hur mycket pengar man än har satt in.', '{多|おお}くの{場合|ばあい}、{出資額|しゅっしがく}に{関係|かんけい}なく、{組合員|くみあいいん}は{一人|ひとり}1{票|ぴょう}です。')])
conv = ('Ni pratar om att driva ett företag tillsammans med andra.',
 ['Vem skulle du vilja ha som kompanjon, och varför?', 'Vad skulle ni skriva i ett avtal mellan delägare?',
  'Skulle du hellre ha ett handelsbolag eller ett aktiebolag? Varför?', 'Finns det föreningar i Japan som liknar en ekonomisk förening?'])
gk(136, 'bolagets-agare-och-ledning', 'Bolagets ägare och ledning', '{会社|かいしゃ}の{所有者|しょゆうしゃ}と{経営陣|けいえいじん}',
   'Lär dig förklara hur ägare delar ansvar och vinst i olika bolag, vem som leder ett aktiebolag och vad en ekonomisk förening är till för.',
   'さまざまな{会社|かいしゃ}で{所有者|しょゆうしゃ}が{責任|せきにん}と{利益|りえき}をどう{分|わ}けるのか、{株式会社|かぶしきがいしゃ}を{誰|だれ}が{率|ひき}いるのか、そして{経済組合|けいざいくみあい}が{何|なん}のためにあるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['företag', 'ekonomi', 'juridik'],
   factSources=[('Delägarna i ett handelsbolag svarar personligen och solidariskt för bolagets skulder.', 'Lagen (1980:1102) om handelsbolag och enkla bolag 2 kap. 20 § (riksdagen.se)', 'årligen'),
                ('Ett aktiebolag ska ha en styrelse; ett publikt aktiebolag måste ha en vd, ett privat får ha en.', 'Aktiebolagslagen (2005:551) 8 kap. 1 och 27 §§ (riksdagen.se)', 'årligen'),
                ('En ekonomisk förening har i regel en röst per medlem.', 'Lagen (2018:672) om ekonomiska föreningar 7 kap. 1 § (riksdagen.se)', 'årligen')])
