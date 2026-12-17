import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När folken blev fria', [
 'Under kolonialtiden styrde länder i Europa stora delar av Afrika och Asien. Gränserna drogs ofta utan att man frågade folket som bodde där. Människorna levde under förtryck och hade få rättigheter.',
 'Efter andra världskriget började avkoloniseringen på allvar. I Indien hade frihetskampen pågått länge. Mahatma Gandhi trodde på icke-våld och civil olydnad. År 1930 gick han och tusentals andra till havet för att göra eget salt, fast det var förbjudet.',
 'År 1947 fick Indien sin självständighet. Samtidigt delades landet, och Pakistan blev en egen stat. Gränsdragningen ledde till att miljoner människor flydde, och många dödades i våldet mellan olika folkgrupper.',
 'År 1957 utropade Ghana sin självständighet, och år 1960 blev 17 länder i Afrika fria. Några länder fick först styra sig själva delvis. På andra håll blev det långa krig, till exempel i Algeriet, och efter självständigheten drabbades flera länder av inbördeskrig.',
 'I Sydafrika fortsatte förtrycket på ett annat sätt. Under apartheid delade lagar upp människor efter hudfärg, och rasismen var en del av staten. Först år 1994 fick alla rösta, och Nelson Mandela valdes till landets ledare. Många av de nya staterna var utvecklingsländer. Samtidigt byggde Sverige upp sitt välfärdssamhälle, och landet började också ge bistånd till fattiga länder.',
 ], [
  ch('q1', 'detail', 'Vad trodde Gandhi på?', ['Icke-våld och civil olydnad', 'Krig mot Storbritannien', 'Apartheid', 'Att Indien skulle styras av Europa'],
     'Mahatma Gandhi trodde på icke-våld och civil olydnad.', '{非暴力|ひぼうりょく}と{市民的不服従|しみんてきふふくじゅう}を{信|しん}じていました。', correct=0),
  ch('q2', 'inference', 'Varför flydde miljoner människor år 1947?', ['På grund av gränsdragningen mellan Indien och Pakistan', 'För att det inte fanns mat', 'För att Gandhi bad dem', 'För att de ville arbeta i Europa'],
     'Gränsdragningen ledde till att miljoner människor flydde, och många dödades i våldet mellan olika folkgrupper.', 'インドとパキスタンの{国境|こっきょう}の{引|ひ}き{方|かた}が{原因|げんいん}でした。', correct=3),
  ch('q3', 'usage', 'Vad betyder det att Ghana utropade sin självständighet?', ['Ghana sa officiellt att landet var självständigt', 'Ghana förlorade ett krig', 'Ghana blev en del av ett annat land', 'Ghana fick bistånd'],
     'År 1957 utropade Ghana sin självständighet, och år 1960 blev 17 länder i Afrika fria.', '{独立|どくりつ}を{公式|こうしき}に{宣言|せんげん}したという{意味|いみ}です。', correct=0),
  tf('q4', 'detail', 'Apartheid tog slut i början av 1960-talet.', False,
     'Först år 1994 fick alla rösta, och Nelson Mandela valdes till landets ledare.', 'アパルトヘイトが{終|お}わったのは1990{年代|ねんだい}です。'),
  tf('q5', 'inference', 'Alla länder blev fria utan våld.', False,
     'På andra håll blev det långa krig, till exempel i Algeriet, och efter självständigheten drabbades flera länder av inbördeskrig.', 'アルジェリアなどでは{長|なが}い{戦争|せんそう}がありました。'),
 ])
conv = ('Ni pratar om avkoloniseringen och om vad kolonialtiden betyder för världen i dag.',
 ['Varför tror du att icke-våld kan fungera mot en stark motståndare?', 'När är civil olydnad rätt, tycker du?', 'Hur kan gamla gränser skapa problem i dag?', 'Vad tycker du att rika länder borde göra för utvecklingsländer?'])
fd(148, 'avkolonisering', 'Avkolonisering', '{脱植民地化|だつしょくみんちか}',
   'Lär dig berätta om hur länder i Afrika och Asien blev fria efter kolonialtiden, om Gandhis icke-våld och kampen mot apartheid, och om problemen som gamla gränser skapade.',
   'アフリカやアジアの{国々|くにぐに}が{植民地時代|しょくみんちじだい}のあとにどのように{独立|どくりつ}したか、ガンディーの{非暴力|ひぼうりょく}やアパルトヘイトとの{闘|たたか}い、そして{古|ふる}い{国境|こっきょう}が{生|う}んだ{問題|もんだい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'politik'])

fix('s.avkolonisering.1', defSv='När länder som har styrts av ett annat land blir fria och får styra sig själva.',
    explanation={'sv':'Av- i början av ett ord betyder ofta att något tas bort. Efter andra världskriget var länderna i Europa svaga, och folken i Afrika och Asien krävde att få styra sig själva. Sedan 1945 har mer än 80 tidigare kolonier blivit fria stater.', 'ja':'{言葉|ことば}の{初|はじ}めの「av-」は、{何|なに}かを{取|と}り{除|のぞ}くという{意味|いみ}をよく{表|あらわ}します。{第二次世界大戦後|だいにじせかいたいせんご}、ヨーロッパの{国々|くにぐに}は{弱|よわ}くなっていて、アフリカやアジアの{人々|ひとびと}は{自分|じぶん}たちで{国|くに}を{治|おさ}めることを{求|もと}めました。1945{年|ねん}{以降|いこう}、80を{超|こ}える{元|もと}{植民地|しょくみんち}が{独立|どくりつ}しました。'})
fix('s.utvecklingsland.1', explanation={'sv':'Ordet utvecklingsland betyder ett land som håller på att utvecklas. Många av länderna som blev fria efter kolonialtiden var fattiga.', 'ja':'「utvecklingsland」は「{発展|はってん}している{途中|とちゅう}の{国|くに}」という{意味|いみ}です。{植民地時代|しょくみんちじだい}の{後|あと}に{独立|どくりつ}した{国|くに}の{多|おお}くは{貧|まず}しい{国|くに}でした。'})
