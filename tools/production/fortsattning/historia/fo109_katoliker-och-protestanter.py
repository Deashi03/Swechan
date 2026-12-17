import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.avlat.1', explanation={'sv': 'På 1500-talet sålde den katolska kyrkan avlatsbrev. Människorna trodde att de skulle slippa straff efter döden om de köpte ett sådant brev. Kyrkan fick mycket pengar, bland annat till en ny stor kyrka i Rom. Martin Luther menade att man inte kunde köpa sig fri från sina synder med pengar, och hans kritik av avlaten blev början på reformationen.',
    'ja': '16{世紀|せいき}、カトリック{教会|きょうかい}は{免罪符|めんざいふ}を{売|う}っていました。{人々|ひとびと}は、それを{買|か}えば{死後|しご}の{罰|ばつ}を{受|う}けずにすむと{信|しん}じていました。{教会|きょうかい}は{多|おお}くのお{金|かね}を{得|え}て、ローマの{新|あたら}しい{大聖堂|だいせいどう}の{建設|けんせつ}などに{使|つか}いました。マルティン・ルターは、お{金|かね}で{罪|つみ}から{自由|じゆう}になることはできないと{考|かんが}えました。{免罪符|めんざいふ}への{彼|かれ}の{批判|ひはん}が、{宗教改革|しゅうきょうかいかく}の{始|はじ}まりになりました。'})
fix('s.kättare.1', examples=[{'sv': 'Förr kunde en kättare dömas till döden.', 'ja': '{昔|むかし}は、{異端者|いたんしゃ}が{死刑|しけい}になることがありました。'},
    {'sv': 'Kyrkan förklarade honom som kättare.', 'ja': '{教会|きょうかい}は{彼|かれ}を{異端者|いたんしゃ}と{宣言|せんげん}しました。'}])

reading = ('Kyrkan delas', [
 'Före reformationen var nästan alla i västra Europa katolska. Den katolska kyrkan leddes av påven i Rom, och den hade stor makt och mycket pengar.',
 'En del av pengarna kom från avlat. Människorna köpte ett brev från kyrkan och trodde att de då skulle slippa en del av straffet för sina synder. Martin Luther menade att man inte kunde köpa sig fri på det sättet. År 1521 bannlyste påven honom, och kyrkan kallade honom kättare.',
 'Luther fick ändå många som följde honom. Han översatte Bibeln till folkets eget språk, så att vanliga människor kunde läsa den själva. De som lämnade den katolska kyrkan kallades snart protestanter. De som stannade kvar kallas katoliker.',
 'I Sverige blev kyrkan luthersk under Gustav Vasa på 1500-talet. Kungen tog kyrkans jord och pengar, och kyrkan blev en statskyrka med kungen som högsta ledare. Gudstjänsten hölls på svenska, och man sjöng psalmer på svenska. År 1541 kom hela Bibeln på svenska.',
 'Svenska kyrkan var statskyrka ända fram till år 2000. I dag är den inte längre en del av staten, men den är fortfarande Sveriges största kyrka. Det finns också många katoliker i Sverige, och flera av dem har kommit från andra länder.',
 ], [
 ch('q1', 'detail', 'Vad trodde människorna att de fick när de köpte avlat?', ['De skulle slippa en del av straffet för sina synder', 'De skulle bli rika', 'De skulle få en ny kyrka', 'De skulle bli präster'],
    'Människorna köpte ett brev från kyrkan och trodde att de då skulle slippa en del av straffet för sina synder.',
    '{人々|ひとびと}は、{免罪符|めんざいふ}を{買|か}えば{罪|つみ}の{罰|ばつ}の{一部|いちぶ}を{受|う}けずにすむと{信|しん}じていました。'),
 ch('q2', 'usage', 'Vad betyder det att påven bannlyste Luther?', ['Luther fick inte längre vara med i kyrkan', 'Luther blev påve', 'Luther fick pengar av kyrkan', 'Luther blev kung'],
    'År 1521 bannlyste påven honom, och kyrkan kallade honom kättare.',
    '「bannlysa」は、{教会|きょうかい}がある{人|ひと}をもう{教会|きょうかい}の{一員|いちいん}と{認|みと}めないことです。'),
 tf('q3', 'detail', 'Luther översatte Bibeln till det språk som folket talade.', True,
    'Han översatte Bibeln till folkets eget språk, så att vanliga människor kunde läsa den själva.',
    'ルターは、ふつうの{人々|ひとびと}が{自分|じぶん}で{読|よ}めるように、{聖書|せいしょ}をドイツ{語|ご}に{訳|やく}しました。'),
 ch('q4', 'inference', 'Varför var det viktigt att Bibeln fanns på folkets eget språk?', ['Vanliga människor kunde läsa den själva', 'Prästerna ville inte läsa', 'Påven ville det', 'Den blev billigare än avlat'],
    'Han översatte Bibeln till folkets eget språk, så att vanliga människor kunde läsa den själva.',
    '{自分|じぶん}の{言葉|ことば}で{聖書|せいしょ}が{読|よ}めれば、{教会|きょうかい}に{頼|たよ}らずに{内容|ないよう}を{知|し}ることができます。'),
 tf('q5', 'inference', 'Svenska kyrkan är i dag en statskyrka.', False,
    'Svenska kyrkan var statskyrka ända fram till år 2000.',
    'スウェーデン{教会|きょうかい}は2000{年|ねん}に{国家|こっか}から{分離|ぶんり}されたので、{今|いま}は{国教会|こっきょうかい}ではありません。'),
 ])
conv = ('Ni pratar om reformationen och om religion i Sverige i dag.',
 ['Varför tror du att många människor följde Luther?', 'Vad betyder det att kunna läsa viktiga texter på sitt eget språk?',
  'Finns det en statskyrka i ditt land? Vad tycker du om det?', 'Hur ser man på religion i Sverige jämfört med i ditt land?'])
fo(109, 'katoliker-och-protestanter', 'Katoliker och protestanter', 'カトリックとプロテスタント',
   'Lär dig förklara varför kyrkan delades under reformationen och hur Sverige fick en luthersk statskyrka.',
   '{宗教改革|しゅうきょうかいかく}で{教会|きょうかい}がなぜ{分|わ}かれたのか、そしてスウェーデンがどのようにルター{派|は}の{国教会|こっきょうかい}を{持|も}つようになったのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'tidigmodern tid', 'religion'],
   factSources=[('Luther bannlystes av påven 1521 och översatte Bibeln till tyska (Nya testamentet 1522, hela Bibeln 1534).', 'Nationalencyklopedin, artikeln Martin Luther', 'aldrig'),
    ('Under Gustav Vasa blev kyrkan i Sverige luthersk och kronan tog kyrkans egendom; hela Bibeln kom på svenska 1541 (Gustav Vasas bibel). Svenska kyrkan skildes från staten år 2000.', 'Nationalencyklopedin, artiklarna Svenska kyrkan och Gustav Vasas bibel', 'aldrig')])
