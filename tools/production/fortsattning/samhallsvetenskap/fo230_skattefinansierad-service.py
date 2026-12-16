import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.regional-utveckling.1', examples=[
    {'sv': 'Regionen lägger mycket pengar på regional utveckling.', 'ja': 'その{広域|こういき}{自治体|じちたい}は{地域|ちいき}{振興|しんこう}に{多|おお}くのお{金|かね}をかけています。'},
    {'sv': 'Pengarna ska gå till regional utveckling i norr.', 'ja': 'そのお{金|かね}は{北部|ほくぶ}の{地域振興|ちいきしんこう}に{使|つか}われます。'}])
fix('s.skattefinansierad.1', explanation={'sv': 'Skattefinansierad betyder att något betalas med de skatter som alla betalar. Den som använder det betalar ingenting eller bara en liten avgift. I Sverige är till exempel skolan, sjukvården och vården av äldre till största delen skattefinansierade.',
    'ja': '「skattefinansierad」は、みんなが{払|はら}う{税金|ぜいきん}で{何|なに}かの{費用|ひよう}が{払|はら}われることです。それを{使|つか}う{人|ひと}は{何|なに}も{払|はら}わないか、{少|すこ}しの{料金|りょうきん}だけを{払|はら}います。スウェーデンでは、たとえば{学校|がっこう}、{医療|いりょう}、{高齢者|こうれいしゃ}{介護|かいご}の{大部分|だいぶぶん}が{税金|ぜいきん}で{賄|まかな}われています。'})
fix('s.välfärd.1', defSv='Den trygghet och hjälp som samhället ger alla, till exempel skola, vård och hjälp till äldre.',
    defJa='{学校|がっこう}、{医療|いりょう}、{高齢者|こうれいしゃ}への{手助|てだす}けなど、{社会|しゃかい}がすべての{人|ひと}に{与|あた}える{安心|あんしん}と{支援|しえん}。',
    explanation={'sv': 'Välfärd betyder att människor har det bra och är trygga, och att samhället hjälper till när man behöver det. I svensk politik talar man ofta om välfärden som skolan, vården och hjälpen till äldre och sjuka, som till stor del sköts av kommunerna och regionerna.',
    'ja': '「välfärd」は、{人々|ひとびと}が{安心|あんしん}してよい{暮|く}らしをし、{必要|ひつよう}なときには{社会|しゃかい}が{助|たす}けることを{意味|いみ}します。スウェーデンの{政治|せいじ}では、{主|おも}に{市町村|しちょうそん}と{広域|こういき}{自治体|じちたい}が{担|にな}う{学校|がっこう}、{医療|いりょう}、{高齢者|こうれいしゃ}や{病人|びょうにん}への{手助|てだす}けのことをよく「välfärden」と{呼|よ}びます。'})
fix('s.äldreomsorg.1', usageNote={'sv': 'Äldreomsorg är hjälp och vård för äldre människor, inte för barn eller unga.',
    'ja': '「äldreomsorg」は{高齢者|こうれいしゃ}のための{手助|てだす}けと{介護|かいご}で、{子|こ}どもや{若者|わかもの}のためのものではありません。'})
reading = ('Vad går skatten till?', [
 'Varje månad dras kommunalskatt från lönen. En del går till kommunen och en del till regionen. Tillsammans är det oftast drygt 30 procent av inkomsten, men det skiljer mellan kommunerna. De flesta svenskar betalar bara kommunalskatt och ingen statlig inkomstskatt.',
 'Vad får skattebetalarna för pengarna? En stor del av välfärden i Sverige är skattefinansierad. Det betyder att den som använder skolan eller sjukvården betalar ingenting eller bara en liten avgift. Resten finansierar vi alla med skatten.',
 'Kommunerna ansvarar för äldreomsorgen. Den vanligaste formen är hemtjänst, där personal kommer hem till den som behöver hjälp, till exempel med mat, städning och dusch. Tanken är att människor ska kunna bo kvar hemma så länge som möjligt.',
 'Kommunernas största inkomst är skatten, men de får även statsbidrag från staten. Vissa statsbidrag får kommunen använda som den vill, andra bara till en viss sak, till exempel skolan. Regionerna använder sina pengar framför allt till sjukvården, men också till regional utveckling, till exempel bättre vägar och fler jobb.',
 'Den offentliga sektorn är alltså stor i Sverige, och den är en stor arbetsgivare. Hur stor den ska vara är en av de viktigaste frågorna i politiken.'],
 [ch('q1', 'detail', 'Vart går kommunalskatten?', ['Till kommunen och regionen', 'Bara till staten', 'Till företagen', 'Till skattebetalarna'],
     'En del går till kommunen och en del till regionen.', '{地方|ちほう}{所得税|しょとくぜい}の{一部|いちぶ}は{市町村|しちょうそん}に、{一部|いちぶ}は{広域|こういき}{自治体|じちたい}に{入|はい}ります。'),
  tf('q2', 'usage', 'Att något är skattefinansierat betyder att den som använder det betalar allt själv.', False,
     'Det betyder att den som använder skolan eller sjukvården betalar ingenting eller bara en liten avgift.', '{税金|ぜいきん}で{賄|まかな}われるので、{利用者|りようしゃ}は{何|なに}も{払|はら}わないか、{少|すこ}しだけ{払|はら}います。'),
  ch('q3', 'detail', 'Vad är den vanligaste formen av äldreomsorg?', ['Hemtjänst', 'Statsbidrag', 'Regional utveckling', 'Sjukhus'],
     'Den vanligaste formen är hemtjänst, där personal kommer hem till den som behöver hjälp, till exempel med mat, städning och dusch.', 'もっとも{一般的|いっぱんてき}なのは{訪問介護|ほうもんかいご}です。'),
  tf('q4', 'detail', 'Kommunerna får pengar både från skatten och från staten.', True,
     'Kommunernas största inkomst är skatten, men de får även statsbidrag från staten.', '{自治体|じちたい}は{税金|ぜいきん}のほかに、{国|くに}からの{補助金|ほじょきん}も{受|う}け{取|と}ります。'),
  ch('q5', 'inference', 'Varför är hemtjänsten viktig för många äldre?', ['De kan bo kvar hemma längre', 'De slipper betala skatt', 'De får arbeta i den offentliga sektorn', 'De får statsbidrag'],
     'Tanken är att människor ska kunna bo kvar hemma så länge som möjligt.', '{訪問介護|ほうもんかいご}のおかげで、できるだけ{長|なが}く{自宅|じたく}で{暮|く}らせるからです。')])
conv = ('Du har fått ditt första lönebesked i Sverige och undrar vad skatten går till.',
 ['Vad tycker du är viktigast att skatten betalar för?', 'Är det rätt att skatten är olika hög i olika kommuner?',
  'Hur tas de äldre om hand i ditt land?', 'Ska den offentliga sektorn vara stor eller liten? Varför?'])
fo(230, 'skattefinansierad-service', 'Skattefinansierad service', '{税金|ぜいきん}で{賄|まかな}われるサービス',
   'Lär dig förklara hur kommunerna och regionerna får sina pengar och vad skatten går till.',
   '{市町村|しちょうそん}と{広域|こういき}{自治体|じちたい}がどのようにお{金|かね}を{得|え}て、{税金|ぜいきん}が{何|なに}に{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'kommun', 'ekonomi'],
   factSources=[('Den sammanlagda kommunalskatten är i genomsnitt drygt 30 procent, och de flesta betalar ingen statlig inkomstskatt.', 'SCB, Kommunalskatter; Skatteverket, skiktgräns för statlig inkomstskatt', 'årligen')])
