import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.dop.1', defSv='Den ceremoni i kyrkan när man häller vatten på ett barn och barnet blir medlem i kyrkan.',
    defJa='{教会|きょうかい}で{子|こ}どもに{水|みず}をかけ、その{子|こ}が{教会|きょうかい}の{一員|いちいん}になる{儀式|ぎしき}。')
fix('s.hedning.1', usageNote={'sv': 'Ordet är gammaldags och sett från de kristnas sida. Om människor i dag kan det låta respektlöst.',
    'ja': '{古|ふる}い{言葉|ことば}で、キリスト{教徒|きょうと}の{側|がわ}から{見|み}た{言|い}い{方|かた}です。{今|いま}の{人|ひと}について{使|つか}うと、{失礼|しつれい}に{聞|き}こえることがあります。'})
fix('s.katakomb.1', explanation={'sv': 'Katakomberna i Rom är långa gångar under jorden, ibland i flera våningar. I väggarna finns platser där man lade de döda. De första kristna, och även människor med andra religioner, lade sina döda där. På väggarna kan man se tidiga kristna bilder, till exempel en fisk. Det är en myt att de kristna gömde sig och bodde i katakomberna.',
    'ja': 'ローマのカタコンベは{地下|ちか}にある{長|なが}い{通路|つうろ}で、{何層|なんそう}にもなっているところもあります。{壁|かべ}には{遺体|いたい}を{納|おさ}める{場所|ばしょ}があります。{初期|しょき}のキリスト{教徒|きょうと}や、{別|べつ}の{宗教|しゅうきょう}の{人々|ひとびと}も、そこに{死者|ししゃ}を{葬|ほうむ}りました。{壁|かべ}には、{魚|さかな}などの{初期|しょき}キリスト{教|きょう}の{絵|え}が{見|み}られます。キリスト{教徒|きょうと}がカタコンベに{隠|かく}れて{住|す}んでいたというのは{俗説|ぞくせつ}です。'})

reading = ('Från förföljelse till statsreligion', [
 'Kyrkan under de första århundradena efter Jesus kallas fornkyrkan. Den byggde på tron att Jesus hade dött och sedan blivit levande igen, alltså på uppståndelsen. De första kristna levde i Romarriket. De träffades i små församlingar i olika städer, ofta hemma hos någon. Den som ville bli kristen fick dop. Missionärer, som aposteln Paulus, reste runt och berättade om Jesus för hedningar, alltså människor som trodde på de gamla romerska gudarna.',
 'Under de första 300 åren var livet ibland farligt för de kristna. Det förekom förföljelse, eftersom de kristna bara trodde på en gud och inte ville se kejsaren som en gud. En del kristna dog för sin tro, och de kallas martyrer. I Rom lade de kristna sina döda i katakomber under jorden.',
 'Kejsaren Konstantin gjorde slut på förföljelsen. År 313 fick de kristna rätt att fritt tro som de ville. I slutet av 300-talet blev kristendomen statsreligion i Romarriket. Kyrkan växte snabbt och leddes av biskopar i de stora städerna.',
 'Biskoparna samlades på stora kyrkomöten för att bestämma vad kristna skulle tro. Det var inte alltid lätt att komma överens. På kyrkomötet i Nicaea år 325 skrev man en trosbekännelse, en kort text om det viktigaste i tron. En sådan text läses fortfarande i många kyrkor varje söndag.',
 ], [
 ch('q1', 'detail', 'Var träffades de första kristna ofta?', ['Hemma hos någon', 'I stora kyrkor', 'På torget i Rom', 'I katakomberna'],
    'De träffades i små församlingar i olika städer, ofta hemma hos någon.', '{誰|だれ}かの{家|いえ}でよく{集|あつ}まっていました。'),
 ch('q2', 'inference', 'Varför förekom det förföljelse av de kristna?', ['De ville inte se kejsaren som en gud', 'De ville inte betala skatt', 'De bodde i katakomberna', 'De talade grekiska'],
    '… eftersom de kristna bara trodde på en gud och inte ville se kejsaren som en gud.', '{皇帝|こうてい}を{神|かみ}として{認|みと}めなかったからです。'),
 tf('q3', 'detail', 'Kristendomen blev statsreligion i Romarriket redan år 100.', False,
    'I slutet av 300-talet blev kristendomen statsreligion i Romarriket.', '{国教|こっきょう}になったのは4{世紀|せいき}の{終|お}わりです。'),
 ch('q4', 'detail', 'Vad gjorde biskoparna i Nicaea år 325?', ['De skrev en trosbekännelse', 'De valde en ny kejsare', 'De byggde ett kloster', 'De flyttade till Egypten'],
    'På kyrkomötet i Nicaea år 325 skrev man en trosbekännelse.', '{信仰告白|しんこうこくはく}（{信条|しんじょう}）を{作|つく}りました。'),
 tf('q5', 'usage', 'Hedningar var i texten människor som trodde på de gamla romerska gudarna.', True,
    'Missionärer, som aposteln Paulus, reste runt och berättade om Jesus för hedningar, alltså människor som trodde på de gamla romerska gudarna.', 'テキストでは、{古|ふる}いローマの{神々|かみがみ}を{信|しん}じていた{人々|ひとびと}を「hedningar（{異教徒|いきょうと}）」と{呼|よ}んでいます。'),
 ])
conv = ('Ni pratar om hur en ny religion kan spridas och förändras.', ['Varför tror du att kristendomen spreds så snabbt i Romarriket?', 'Vad betyder religionsfrihet för dig?', 'Finns det människor i din kultur som lever ensamma för sin tro?', 'Varför tror du att kyrkan ville skriva ner exakt vad kristna skulle tro?'])
fo(3, 'fornkyrkan', 'Fornkyrkan', '{古代|こだい}キリスト{教会|きょうかい}',
   'Lär dig hur kristendomen spreds under de första århundradena, hur de kristna förföljdes och hur kyrkan till slut blev Romarrikets statsreligion.',
   '{最初|さいしょ}の{数百年|すうひゃくねん}にキリスト{教|きょう}がどのように{広|ひろ}まったか、キリスト{教徒|きょうと}がどのように{迫害|はくがい}されたか、そして{教会|きょうかい}が{最後|さいご}にローマ{帝国|ていこく}の{国教|こっきょう}になるまでを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'religion', 'kristendom'])
