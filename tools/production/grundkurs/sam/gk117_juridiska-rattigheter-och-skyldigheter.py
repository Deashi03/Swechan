import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.lagstadgad.1', examples=[
    {'sv': 'Alla som arbetar har rätt till lagstadgad semester.', 'ja': '{働|はたら}く{人|ひと}は{全員|ぜんいん}、{法定|ほうてい}の{休暇|きゅうか}を{取|と}る{権利|けんり}があります。'},
    {'sv': 'Semestern är lagstadgad, så chefen kan inte ta bort den.', 'ja': '{休暇|きゅうか}は{法律|ほうりつ}で{決|き}められているので、{上司|じょうし}がなくすことはできません。'}],
    explanation={'sv': 'Något som är lagstadgat står i en lag. Därför måste alla följa det, och man kan inte komma överens om något annat. Man talar till exempel om lagstadgad semester och lagstadgad ålder.',
                 'ja': '「lagstadgad」は、{法律|ほうりつ}に{書|か}かれていることを{表|あらわ}します。そのため{全員|ぜんいん}が{守|まも}る{必要|ひつよう}があり、{別|べつ}の{取|と}り{決|き}めはできません。「{法定|ほうてい}の{休暇|きゅうか}」「{法定|ほうてい}の{年齢|ねんれい}」のように{使|つか}います。'})
fix('s.skyldig.3', examples=[
    {'sv': 'Föräldrar är skyldiga att se till att barnen går i skolan.', 'ja': '{親|おや}には、{子|こ}どもを{学校|がっこう}に{通|かよ}わせる{義務|ぎむ}があります。'},
    {'sv': 'Den som hittar något värdefullt är skyldig att lämna det till polisen.', 'ja': '{価値|かち}のある{物|もの}を{拾|ひろ}った{人|ひと}は、それを{警察|けいさつ}に{届|とど}ける{義務|ぎむ}があります。'}],
    explanation={'sv': 'Att vara skyldig att göra något betyder att man måste göra det, eftersom en lag, ett avtal eller en regel säger det. Uttrycket är vanligt i lagtexter och avtal: Den som hyr en lägenhet är skyldig att betala hyran i tid. Ordet skyldig har också andra betydelser: att man har lånat pengar, och att man har gjort något fel.',
                 'ja': '「vara skyldig att ＋{動詞|どうし}」は、{法律|ほうりつ}や{契約|けいやく}、{規則|きそく}が{決|き}めているので、そうしなければならないという{意味|いみ}です。{法律|ほうりつ}の{文章|ぶんしょう}や{契約書|けいやくしょ}でよく{使|つか}います：「Den som hyr en lägenhet är skyldig att betala hyran i tid（{部屋|へや}を{借|か}りる{人|ひと}は{期限|きげん}までに{家賃|やちん}を{払|はら}う{義務|ぎむ}がある）」。「skyldig」には、お{金|かね}を{借|か}りている、{悪|わる}いことをした、という{意味|いみ}もあります。'})
fix('s.plikt.1', defSv='Något som man måste göra, för att lagen säger det eller för att man tycker att det är rätt.',
    defJa='{法律|ほうりつ}が{求|もと}めるから、または{正|ただ}しいと{思|おも}うから、しなければならないこと。')
fix('s.förpliktelse.1', examples=[
    {'sv': 'Företaget kunde inte uppfylla sina förpliktelser.', 'ja': 'その{会社|かいしゃ}は{自分|じぶん}の{義務|ぎむ}を{果|は}たすことができませんでした。'},
    {'sv': 'Den som hyr en lägenhet har förpliktelser mot den som äger den, till exempel att betala hyran i tid.', 'ja': '{部屋|へや}を{借|か}りる{人|ひと}には、{期限|きげん}までに{家賃|やちん}を{払|はら}うなど、{持|も}ち{主|ぬし}に{対|たい}する{義務|ぎむ}があります。'}])
fix('s.berättigad.1', examples=[
    {'sv': 'Du är berättigad till pengar tillbaka om tåget är en timme eller mer försenat.', 'ja': '{電車|でんしゃ}が{一時間|いちじかん}{以上|いじょう}{遅|おく}れたら、お{金|かね}を{返|かえ}してもらう{権利|けんり}があります。'},
    {'sv': 'Alla som bor i Sverige är berättigade att få vård.', 'ja': 'スウェーデンに{住|す}んでいる{人|ひと}はみな、{医療|いりょう}を{受|う}ける{権利|けんり}があります。'}],
    explanation={'sv': 'Att vara berättigad till något betyder att man har rätt att få det, till exempel pengar tillbaka, pengar från en myndighet eller en plats. Ordet är formellt och vanligt i brev från myndigheter. Berättigad kan också betyda att något är rimligt, till exempel berättigad kritik.',
                 'ja': '「vara berättigad till ～」は、{返金|へんきん}、{役所|やくしょ}からのお{金|かね}、{席|せき}などを{受|う}ける{権利|けんり}がある、という{意味|いみ}です。かたい{言葉|ことば}で、{役所|やくしょ}からの{手紙|てがみ}によく{出|で}てきます。「berättigad kritik（もっともな{批判|ひはん}）」のように、「{正当|せいとう}な」という{意味|いみ}もあります。'})
fix('s.åligga.1', examples=[
    {'sv': 'Det åligger den som hyr att vara rädd om lägenheten.', 'ja': '{部屋|へや}を{大切|たいせつ}に{使|つか}うのは{借|か}りる{人|ひと}の{義務|ぎむ}です。'},
    {'sv': 'Ansvaret för skolan åligger kommunen.', 'ja': '{学校|がっこう}の{責任|せきにん}は{市町村|しちょうそん}にあります。'}],
    frame={'subject': 'Det', 'complement': 'oss att betala'})

reading = ('Rätt och plikt', [
 'Kenji går fortfarande på kursen om svensk lag. I dag pratar läraren Anders om rättigheter och skyldigheter. – En rättighet är något som man har rätt till, säger han. Alla barn har till exempel rätt till skola, och den som arbetar har rätt till lagstadgad semester.',
 '– Men vi har också skyldigheter, fortsätter Anders. Enligt lag är föräldrar skyldiga att se till att barnen går i skolan. Det kallas skolplikt. En plikt är något som man måste göra. Om man skriver på ett avtal, får man också förpliktelser, till exempel att betala hyran i tid.',
 '– Ibland åligger det en myndighet att hjälpa oss. Om du är berättigad till pengar från en myndighet, måste myndigheten betala dem. Myndigheter har befogenhet att fatta beslut, men bara så som lagen säger.',
 'Kenji frågar vad man kan göra om man tycker att en myndighet har fattat fel beslut. – Då kan man vända sig till en domstol, svarar Anders. Domstolen kan upphäva beslutet om det inte följer lagen.',
 'Till sist säger Anders att rättigheter och skyldigheter hör ihop. – Ett samhälle fungerar bara om alla gör sin plikt och respekterar andras rätt.'],
 [ch('q1', 'detail', 'Vad har den som arbetar rätt till, enligt Anders?', ['Lagstadgad semester', 'Gratis mat', 'En bil', 'Mer lön'],
     'Alla barn har till exempel rätt till skola, och den som arbetar har rätt till lagstadgad semester.', '{働|はたら}く{人|ひと}には、{法律|ほうりつ}で{決|き}められた{休暇|きゅうか}の{権利|けんり}があります。'),
  ch('q2', 'usage', 'Vad betyder det att vara berättigad till pengar från en myndighet?', ['Att man har rätt att få pengarna', 'Att man måste betala pengarna', 'Att man har lånat pengarna', 'Att man inte får pengarna'],
     'Om du är berättigad till pengar från en myndighet, måste myndigheten betala dem.', '「berättigad」は、そのお{金|かね}を{受|う}け{取|と}る{権利|けんり}があるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Föräldrar måste enligt lag se till att barnen går i skolan.', True,
     'Enligt lag är föräldrar skyldiga att se till att barnen går i skolan.', '{法律|ほうりつ}により、{親|おや}には{子|こ}どもを{学校|がっこう}に{通|かよ}わせる{義務|ぎむ}があります。'),
  ch('q4', 'inference', 'Vad kan en domstol göra med ett beslut som inte följer lagen?', ['Upphäva det', 'Göra det till lag', 'Ge det till riksdagen', 'Ingenting'],
     'Domstolen kan upphäva beslutet om det inte följer lagen.', '{法律|ほうりつ}に{従|したが}っていない{決定|けってい}は、{裁判所|さいばんしょ}が{取|と}り{消|け}すことができます。'),
  tf('q5', 'inference', 'Myndigheter får bestämma vad de vill.', False,
     'Myndigheter har befogenhet att fatta beslut, men bara så som lagen säger.', '{役所|やくしょ}には{決定|けってい}をする{権限|けんげん}がありますが、{法律|ほうりつ}の{定|さだ}めるとおりにしかできません。')])
conv = ('Ni pratar om rättigheter och skyldigheter i vardagen.',
 ['Vilka rättigheter har du som student eller som anställd?', 'Vilka skyldigheter har man när man hyr en lägenhet?',
  'Har du någon gång fått ett beslut från en myndighet som du inte höll med om? Vad gjorde du?', 'Vad är en plikt som inte står i någon lag, tycker du?'])
gk(117, 'juridiska-rattigheter-och-skyldigheter', 'Juridiska rättigheter och skyldigheter', '{法的|ほうてき}な{権利|けんり}と{義務|ぎむ}',
   'Lär dig tala om vad man har rätt till och vad man måste göra enligt lag och avtal, och vad man kan göra när en myndighet beslutar fel.',
   '{法律|ほうりつ}や{契約|けいやく}によって{何|なに}を{受|う}ける{権利|けんり}があり、{何|なに}をしなければならないのか、そして{役所|やくしょ}が{間違|まちが}った{決定|けってい}をしたときにどうすればよいのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['juridik', 'lag', 'rättigheter'],
   factSources=[('En arbetstagare har rätt till 25 semesterdagar per år.', 'Semesterlagen (1977:480) 4 § (riksdagen.se)', 'årligen'),
                ('Vårdnadshavare ska se till att ett barn med skolplikt fullgör sin skolgång.', 'Skollagen (2010:800) 7 kap. 20 § (riksdagen.se)', 'årligen'),
                ('Många beslut från myndigheter kan överklagas till förvaltningsdomstol, som kan upphäva eller ändra beslutet.', 'Förvaltningslagen (2017:900) 40–46 § (riksdagen.se)', 'årligen')])
