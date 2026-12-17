import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.autonomi.1', explanation={
 'sv': 'Autonomi kommer från två gamla ord från Grekland, som betyder själv och lag: att ge sig själv lagar. En människa med autonomi tänker själv och följer regler som hon själv kan förstå och acceptera. Ordet används också om områden: Åland har autonomi, det vill säga ett visst självstyre.',
 'ja': '「autonomi」は、{古代|こだい}ギリシャの「{自分|じぶん}」と「{法|ほう}」という{二|ふた}つの{言葉|ことば}から{来|き}ていて、「{自分|じぶん}で{自分|じぶん}に{法|ほう}を{与|あた}える」という{意味|いみ}です。{自律|じりつ}した{人|ひと}は{自分|じぶん}で{考|かんが}え、{自分|じぶん}が{理解|りかい}して{受|う}け{入|い}れられる{規則|きそく}に{従|したが}います。{地域|ちいき}についても{使|つか}い、「Åland har autonomi（オーランドには{自治権|じちけん}がある）」のように{言|い}います。'})

reading = ('Hur fri ska man vara?', [
 'Frihet är ett av de viktigaste orden i politisk filosofi. Men vad betyder det att vara fri? Är man fri när ingen tvingar en, eller först när man verkligen kan välja hur man ska leva?',
 'Filosofen Isaiah Berlin talade 1958 om två sorters frihet. Negativ frihet är frihet från tvång: ingen stoppar dig. Positiv frihet är frihet till något: du har kunskap, pengar och hälsa nog att styra ditt eget liv. En människa som inte kan läsa lever kanske inte under förtryck, men hon har mindre positiv frihet.',
 'Redan 1859 skrev John Stuart Mill boken Om friheten. Där finns skadeprincipen: staten får bara begränsa en människas handlingsfrihet för att skydda andra. Om du skadar dig själv är det ditt eget val. Ett ingrepp i ditt liv för ditt eget bästa är enligt Mill fel.',
 'Men lagar begränsar vår frihet hela tiden. Vi måste betala skatt och gå i skolan, och vi får inte köra hur fort vi vill. Är det tvång? Många menar att det är rätt, så länge staten har legitimitet, alltså att folket accepterar dess makt. Men allt som är lagligt är inte alltid rätt.',
 'Kant talade om autonomi: en fri människa följer regler som hon själv kan förstå och acceptera. Därför är det fel att påtvinga någon en tro eller en åsikt. I historien har många folk kämpat för självbestämmande, och frågan om var gränsen går mellan frihet och tvång är fortfarande lika viktig.',
 ], [
 ch('q1', 'detail', 'Vad är negativ frihet enligt texten?', ['Frihet från tvång', 'Frihet att ha pengar', 'Frihet att gå i skolan', 'En dålig sorts frihet'],
    'Negativ frihet är frihet från tvång: ingen stoppar dig.',
    '{消極的自由|しょうきょくてきじゆう}とは、{強制|きょうせい}からの{自由|じゆう}です。'),
 ch('q2', 'detail', 'När får staten begränsa friheten enligt skadeprincipen?', ['För att skydda andra', 'För att skydda en själv', 'När man inte betalar skatt', 'Aldrig'],
    'Där finns skadeprincipen: staten får bara begränsa en människas handlingsfrihet för att skydda andra.',
    '{危害原理|きがいげんり}によれば、{国家|こっか}はほかの{人|ひと}を{守|まも}るためにだけ{自由|じゆう}を{制限|せいげん}できます。'),
 ch('q3', 'inference', 'Varför har en människa som inte kan läsa mindre positiv frihet?', ['Hon har svårare att styra sitt eget liv', 'Staten låter henne inte läsa', 'Hon lever under förtryck', 'Hon har ingen negativ frihet'],
    'Positiv frihet är frihet till något: du har kunskap, pengar och hälsa nog att styra ditt eget liv.',
    '{積極的自由|せっきょくてきじゆう}には{知識|ちしき}が{必要|ひつよう}なので、{字|じ}が{読|よ}めないと{自分|じぶん}の{人生|じんせい}を{決|き}めにくくなります。'),
 tf('q4', 'usage', 'Enligt texten är allt som är lagligt också rätt.', False,
    'Men allt som är lagligt är inte alltid rätt.',
    '{合法|ごうほう}なことがいつも{正|ただ}しいとはかぎりません。'),
 tf('q5', 'detail', 'Mill tyckte att staten ska stoppa människor från att skada sig själva.', False,
    'Om du skadar dig själv är det ditt eget val.',
    'ミルによれば、{自分|じぶん}を{傷|きず}つけるのはその{人|ひと}{自身|じしん}の{選択|せんたく}です。'),
 ])
conv = ('Ni diskuterar var gränsen ska gå mellan frihet och tvång i samhället.',
 ['Vilken frihet är viktigast för dig, negativ eller positiv frihet?', 'Ska staten få förbjuda något som bara skadar den som gör det?',
  'Finns det regler som gör dig friare?', 'Vad gör att en regering har legitimitet?'])
fo(253, 'frihet-och-tvang', 'Frihet och tvång', '{自由|じゆう}と{強制|きょうせい}',
   'Lär dig tala om olika sorters frihet och om när staten får begränsa den.',
   'いろいろな{種類|しゅるい}の{自由|じゆう}と、{国家|こっか}がそれを{制限|せいげん}してよいのはいつかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['filosofi', 'politisk filosofi', 'frihet'],
   factSources=[
    ('Isaiah Berlin skilde mellan negativ och positiv frihet i föreläsningen Two Concepts of Liberty (1958).', 'Nationalencyklopedin, uppslagsorden Berlin, Isaiah och frihet', 'aldrig'),
    ('John Stuart Mill formulerade skadeprincipen i On Liberty (1859, sv. Om friheten): makt får bara utövas över en människa mot hennes vilja för att hindra skada på andra.', 'Nationalencyklopedin, uppslagsordet Mill, John Stuart', 'aldrig'),
    ('Immanuel Kant beskrev människans autonomi som förmågan att ge sig själv den moraliska lagen genom förnuftet.', 'Nationalencyklopedin, uppslagsorden autonomi och Kant', 'aldrig')])
