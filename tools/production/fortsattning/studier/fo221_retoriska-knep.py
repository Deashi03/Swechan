import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.vädja-till.1', explanation={'sv': 'Att vädja till något betyder att man försöker påverka någon genom en viss sida hos personen. Man kan vädja till känslor eller till någons rädsla. Den som samlar in pengar till fattiga kan vädja till människors vilja att hjälpa. Reklam kan vädja till drömmar om att bli lycklig, vacker eller fri.',
    'ja': '「vädja till」は、{人|ひと}のある{面|めん}に{働|はたら}きかけて、その{人|ひと}を{動|うご}かそうとすることです。{感情|かんじょう}や{恐|おそ}れなどに「{訴|うった}える」ことができます。{貧|まず}しい{人|ひと}のためにお{金|かね}を{集|あつ}める{人|ひと}は、{人|ひと}の「{助|たす}けたい」という{気持|きも}ちに{訴|うった}えます。{広告|こうこく}は、{幸|しあわ}せになりたい、きれいになりたい、{自由|じゆう}になりたいという{夢|ゆめ}によく{訴|うった}えかけます。'})
fix('s.lockbete.1', explanation={'sv': 'Ett lockbete är egentligen mat som man använder för att fånga djur eller fisk. Ordet används också om något som ska locka människor, till exempel en gratis present eller ett mycket lågt pris på en enda vara. När man har kommit in i butiken vill företaget sälja något annat. Ordet är negativt.',
    'ja': '「lockbete」は、もともと{動物|どうぶつ}や{魚|さかな}をつかまえるための{餌|えさ}のことです。{人|ひと}を{呼|よ}び{寄|よ}せるためのもの、たとえば{無料|むりょう}のプレゼントや、{一|ひと}つの{商品|しょうひん}だけのとても{安|やす}い{値段|ねだん}などにも{使|つか}われます。{店|みせ}に{入|はい}ると、{会社|かいしゃ}は{別|べつ}のものを{売|う}ろうとします。{否定的|ひていてき}な{言葉|ことば}です。'})
fix('s.skrämseltaktik.1', explanation={'sv': 'Skrämseltaktik betyder att man gör människor rädda för att de ska köpa något, rösta på något eller göra saker på ett annat sätt. En reklam kan till exempel visa farliga bakterier i köket för att sälja något att städa med. Ibland är rädslan rimlig, men ofta är faran mycket mindre än reklamen påstår. När man känner sig rädd är det svårare att tänka lugnt.',
    'ja': '「skrämseltaktik」は、{何|なに}かを{買|か}わせたり、{投票|とうひょう}させたり、やり{方|かた}を{変|か}えさせたりするために、{人|ひと}を{怖|こわ}がらせるやり{方|かた}です。たとえば{掃除用品|そうじようひん}を{売|う}るために、{台所|だいどころ}の{危険|きけん}な{細菌|さいきん}を{見|み}せる{広告|こうこく}があります。その{恐|おそ}れが{当然|とうぜん}のこともありますが、{実際|じっさい}の{危険|きけん}は{広告|こうこく}の{言|い}うよりずっと{小|ちい}さいことがよくあります。{怖|こわ}いと{感|かん}じているときは、{落|お}ち{着|つ}いて{考|かんが}えるのが{難|むずか}しくなります。'})

reading = ('Reklamens knep', [
 'Reklam är en sorts retorik: den vill övertala oss att köpa något. För att lyckas använder den några knep som har funnits länge. Om man känner igen dem blir det lättare att tänka själv.',
 'Det vanligaste knepet är överdriften. En annons kan säga att en kräm gör huden tio år yngre. Det är överdrivet, men orden fastnar. Lika vanliga är floskler, alltså fina meningar som inte säger något, som ”Vi sätter dig i centrum”.',
 'Ett annat knep är att vädja till känslor i stället för till förnuftet. En reklamfilm visar en lycklig familj vid havet och vill att vi ska tänka på våra egna drömmar. Men känslor kan också användas på ett hårdare sätt. Reklam för ett larm kan visa en mörk natt och ett inbrott. Det kallas skrämseltaktik: reklamen spelar på vår rädsla.',
 'Ibland lovar en annons något gratis, till exempel en mobil. Den gratis mobilen är ofta ett lockbete. I det finstilta står det att man måste betala för ett abonnemang i två år. Därför är det klokt att alltid läsa villkoren innan man skriver under.',
 'Till sist finns det reklam som inte ser ut som reklam alls. Många företag sponsrar idrottslag, konserter och festivaler. Sponsring ger företaget en chans att visa sitt namn i ett positivt sammanhang, och vi tänker sällan på att det är ett sätt att påverka oss.',
 ], [
 ch('q1', 'detail', 'Vad är en floskel, enligt texten?', ['En fin mening som inte säger något', 'Ett lågt pris', 'En bild av en expert', 'En film om en familj'],
    'Lika vanliga är floskler, alltså fina meningar som inte säger något, som ”Vi sätter dig i centrum”.',
    '{中身|なかみ}のない、きれいな{決|き}まり{文句|もんく}のことです。'),
 ch('q2', 'usage', 'Vilket knep använder reklamen för larmet?', ['Skrämseltaktik', 'Sponsring', 'Ett lockbete', 'En floskel'],
    'Det kallas skrämseltaktik: reklamen spelar på vår rädsla.',
    '{恐怖|きょうふ}をあおる{手口|てぐち}です。'),
 tf('q3', 'inference', 'Den gratis mobilen är egentligen inte gratis.', True,
    'I det finstilta står det att man måste betala för ett abonnemang i två år.',
    '{細|こま}かい{字|じ}の{部分|ぶぶん}に、2{年間|ねんかん}の{契約|けいやく}が{必要|ひつよう}だと{書|か}いてあります。'),
 tf('q4', 'detail', 'Reklamfilmen med familjen vid havet vill främst vädja till förnuftet.', False,
    'En reklamfilm visar en lycklig familj vid havet och vill att vi ska tänka på våra egna drömmar.',
    'その{映像|えいぞう}は{理性|りせい}ではなく、{夢|ゆめ}や{感情|かんじょう}に{訴|うった}えています。'),
 ch('q5', 'inference', 'Varför sponsrar företag festivaler, enligt texten?', ['För att visa sitt namn i ett positivt sammanhang', 'För att få pengar från staten', 'För att lagen kräver det', 'För att sälja biljetter'],
    'Sponsring ger företaget en chans att visa sitt namn i ett positivt sammanhang, och vi tänker sällan på att det är ett sätt att påverka oss.',
    'よいイメージの{中|なか}で{社名|しゃめい}を{見|み}せるためです。'),
 ])
conv = ('Ni pratar om hur reklam försöker påverka er.', ['Vilka knep i reklam märker du oftast?', 'Har du någon gång blivit lurad av ett lockbete?', 'Kan du hitta en floskel i en reklam du har sett?', 'Är det okej att reklam spelar på människors rädsla?'])
fo(221, 'retoriska-knep', 'Retoriska knep', 'レトリックの{手口|てぐち}',
   'Du lär dig känna igen och förklara knepen som reklam använder för att påverka dig, från överdrifter och skrämseltaktik till det finstilta och sponsring.',
   '{広告|こうこく}があなたに{影響|えいきょう}を{与|あた}えるために{使|つか}う{手口|てぐち}を{見抜|みぬ}き、{説明|せつめい}できるようになります。{誇張|こちょう}や{恐怖|きょうふ}をあおるやり{方|かた}から、{細|こま}かい{字|じ}の{部分|ぶぶん}やスポンサー{活動|かつどう}までを{扱|あつか}います。',
   'B2', reading, conv, tags=['medier', 'reklam'])
