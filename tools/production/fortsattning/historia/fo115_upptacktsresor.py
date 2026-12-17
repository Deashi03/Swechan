import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.splittring.1', synonyms=[{'senseId': 's.polariserad.1', 'relation': 'related'}],
    usageNote={'sv': 'Splittring säger att en grupp som hörde ihop delas i flera delar. Man säger att det blir splittring i en grupp eller att en fråga skapar splittring.',
    'ja': '「splittring」は、まとまっていたグループがいくつかに{分|わ}かれることを{表|あらわ}します。「det blir splittring i en grupp（グループが{分裂|ぶんれつ}する）」「en fråga skapar splittring（ある{問題|もんだい}が{分裂|ぶんれつ}を{生|う}む）」のように{言|い}います。'})
fix('s.besättning.1', explanation={'sv': 'Besättningen är alla som arbetar på fartyget, från den som styr till den som lagar maten. De som bara reser med fartyget hör inte till besättningen. Ordet är ett samlingsord: man säger besättningen var trött, inte besättningarna, när man menar alla på ett fartyg.',
    'ja': '「besättning」は、{船|ふね}を{動|うご}かす{人|ひと}から{料理|りょうり}をする{人|ひと}まで、{乗|の}り{物|もの}の{中|なか}で{働|はたら}くすべての{人|ひと}です。ただ{乗|の}って{旅|たび}をするだけの{人|ひと}は{含|ふく}まれません。{集合名詞|しゅうごうめいし}なので、{一|ひと}つの{船|ふね}の{全員|ぜんいん}を{指|さ}すときは「besättningen var trött（{乗組員|のりくみいん}は{疲|つか}れていた）」のように{単数形|たんすうけい}で{言|い}います。'})

reading = ('Över havet mot okända kuster', [
 'På 1400-talet ville många i Europa ha guld, kryddor och fina tyger från Asien. Men vägen över land var lång och dyr. Därför började Portugal och Spanien leta efter en väg över havet. Det blev början på de stora upptäcktsresorna.',
 'Upptäcktsresande som Christofer Columbus och Vasco da Gama seglade ut på havet med små segelfartyg. På varje fartyg fanns en kapten och en besättning. De navigerade med kompass, sjökort och stjärnorna, men sjökorten var ofta fel.',
 'Resorna var farliga. I flera veckor såg sjömännen bara vatten åt alla håll. Maten blev dålig, och många blev sjuka eftersom de inte åt frukt eller grönsaker.',
 'År 1492 kom Columbus till en ö i Karibien. Han trodde att han hade kommit till Indien, men det var en världsdel som folk i Europa inte kände till: Amerika. Några år senare seglade da Gama runt Afrika och kom fram till Indien.',
 'År 1519 började Magellans expedition med fem fartyg. Under resan blev det splittring i besättningen, och ett av fartygen vände hem till Spanien. Magellan själv dog på vägen, och bara ett fartyg kom tillbaka tre år senare. Det var första gången som någon hade seglat runt hela jorden.',
 ], [
 ch('q1', 'detail', 'Varför letade Portugal och Spanien efter en väg över havet?', ['Vägen över land till Asien var lång och dyr', 'De ville flytta till Asien', 'De hade inga fartyg', 'Kungen ville se havet'],
    'Men vägen över land var lång och dyr.',
    'アジアへの{陸|りく}の{道|みち}は{長|なが}くて、お{金|かね}がかかったからです。'),
 ch('q2', 'usage', 'Vad betyder det att de navigerade med kompass och sjökort?', ['De använde dem för att hitta rätt väg', 'De sålde dem i Asien', 'De ritade dem för barnen', 'De lagade fartygen med dem'],
    'De navigerade med kompass, sjökort och stjärnorna, men sjökorten var ofta fel.',
    '「navigera」は、{自分|じぶん}の{位置|いち}を{知|し}り、{進|すす}む{道|みち}を{決|き}めることです。'),
 tf('q3', 'detail', 'Columbus visste att han hade kommit till Amerika.', False,
    'Han trodde att han hade kommit till Indien, men det var en världsdel som folk i Europa inte kände till: Amerika.',
    'コロンブスはインドに{着|つ}いたと{思|おも}っていました。'),
 ch('q4', 'inference', 'Varför blev många sjömän sjuka?', ['De åt inte frukt eller grönsaker', 'Det var för varmt i Asien', 'De drack för mycket vatten', 'Kaptenen var sjuk'],
    'Maten blev dålig, och många blev sjuka eftersom de inte åt frukt eller grönsaker.',
    '{長|なが}い{航海|こうかい}で{果物|くだもの}や{野菜|やさい}を{食|た}べられなかったので、{病気|びょうき}になりました。'),
 tf('q5', 'inference', 'Magellans expedition förlorade de flesta av sina fartyg.', True,
    'Magellan själv dog på vägen, och bara ett fartyg kom tillbaka tre år senare.',
    '5{隻|せき}で{出発|しゅっぱつ}しましたが、{戻|もど}ってきたのは1{隻|せき}だけでした。'),
 ])
conv = ('Ni pratar om upptäcktsresorna och hur man ser på dem i dag.',
 ['Varför tror du att människor ville göra så farliga resor?', 'Är ”upptäcka” ett bra ord för resorna? Varför eller varför inte?',
  'Hur navigerar du själv när du ska hitta till ett nytt ställe?', 'Vilken plats i världen skulle du vilja göra en upptäcktsresa till?'])
fo(115, 'upptacktsresor', 'Upptäcktsresor', '{大航海時代|だいこうかいじだい}の{探検|たんけん}',
   'Lär dig berätta om de stora sjöresorna på 1400- och 1500-talet: varför de gjordes, hur sjömännen hittade vägen och vad som hände.',
   '15{世紀|せいき}から16{世紀|せいき}の{大|おお}きな{航海|こうかい}について、なぜ{行|おこな}われたのか、{船乗|ふなの}りがどのように{道|みち}を{見|み}つけたのか、そして{何|なに}が{起|お}こったのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'tidigmodern tid', 'sjöfart'],
   factSources=[('Columbus nådde en ö i Karibien 1492; Vasco da Gama seglade runt Afrika till Indien 1497–1498.', 'Nationalencyklopedin, artiklarna Christofer Columbus och Vasco da Gama', 'aldrig'),
    ('Magellans expedition lämnade Spanien 1519 med fem fartyg. Ett fartyg (San Antonio) vände hem efter myteri, Magellan dödades på Filippinerna 1521, och bara Victoria kom tillbaka 1522 efter den första jordenruntseglingen.', 'Nationalencyklopedin, artikeln Ferdinand Magellan', 'aldrig')])
