import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.wifi.1', defSv='Ett sätt att komma ut på internet med datorn eller mobilen utan kabel, genom luften.',
    defJa='ケーブルを{使|つか}わずに、{空中|くうちゅう}を{通|とお}してパソコンやスマホをインターネットにつなぐしくみ。',
    examples=[{'sv': 'Har ni wifi på hotellet?', 'ja': 'このホテルにWi-Fiはありますか？'}],
    usageNote={'sv': 'I vardagen frågar man ofta: Vad är koden till wifit?', 'ja': 'ふだんは「Vad är koden till wifit?（Wi-Fiのパスワードは{何|なん}ですか）」とよく{聞|き}きます。'})
fix('s.router.1', defSv='En liten maskin som tar emot internet i bostaden och skickar det vidare till datorer och mobiler, ofta utan kabel.',
    defJa='{家|いえ}に{来|き}たインターネットを、パソコンやスマホに（たいていはケーブルなしで）{送|おく}る{小|ちい}さな{機械|きかい}。')
fix('s.fiber.2', usageNote={'sv': 'Man säger att man har fiber eller att huset har fiber, inte att man har en fiber.',
                            'ja': '「Vi har fiber（{光回線|ひかりかいせん}がある）」や「huset har fiber（{建物|たてもの}に{光回線|ひかりかいせん}がある）」のように{言|い}い、「en fiber」とは{言|い}いません。'},
    explanation={'sv': 'När en lägenhet har fiber går internetkabeln ända in i huset, och ljus i tunt glas bär informationen mycket snabbt. Fiber är en sorts bredband: bredband är det allmänna ordet för snabbt internet hemma, och fiber är det snabbaste och vanligaste sättet i svenska städer. Mobilt bredband går i stället genom mobilnätet.',
                 'ja': 'マンションに「fiber」があると、インターネットのケーブルが{建物|たてもの}の{中|なか}まで{来|き}ていて、{細|ほそ}いガラスの{中|なか}の{光|ひかり}が{情報|じょうほう}をとても{速|はや}く{運|はこ}びます。「fiber」はブロードバンドの{一種|いっしゅ}です。「bredband」は{家|いえ}で{使|つか}う{速|はや}いインターネット{全般|ぜんぱん}を{指|さ}し、「fiber」はスウェーデンの{町|まち}でいちばん{速|はや}くて{一般的|いっぱんてき}な{方法|ほうほう}です。「mobilt bredband」は、{代|か}わりに{携帯電話|けいたいでんわ}の{回線|かいせん}を{通|とお}ります。'})
fix('s.fiber.1', examples=[{'sv': 'Grönsaker har mycket fiber.', 'ja': '{野菜|やさい}には{食物繊維|しょくもつせんい}がたくさんあります。'},
                           {'sv': 'Fibrerna i brödet gör att man blir mätt.', 'ja': 'パンの{食物繊維|しょくもつせんい}のおかげで、おなかがいっぱいになります。'}])
fix('s.internetleverantör.1',
    examples=[{'sv': 'Vi bytte internetleverantör, eftersom den gamla var för dyr.', 'ja': '{前|まえ}のプロバイダーが{高|たか}すぎたので、プロバイダーを{変|か}えました。'},
              {'sv': 'Ring till din internetleverantör om routern inte fungerar.', 'ja': 'ルーターが{動|うご}かないときは、プロバイダーに{電話|でんわ}してください。'}],
    explanation={'sv': 'Det företag som du betalar för ditt bredband varje månad är din internetleverantör. I många svenska hus med fiber kan man välja mellan flera sådana företag, och man kan byta om priset blir för högt. Företaget skickar en router och hjälper till när internet inte fungerar. Samma företag säljer ofta också internet till mobilen.',
                 'ja': '{毎月|まいつき}ブロードバンドの{料金|りょうきん}を{払|はら}う{会社|かいしゃ}が、あなたの「internetleverantör」です。{光回線|ひかりかいせん}のあるスウェーデンの{建物|たてもの}の{多|おお}くでは、いくつかの{会社|かいしゃ}から{選|えら}ぶことができ、{料金|りょうきん}が{高|たか}くなったら{乗|の}り{換|か}えられます。{会社|かいしゃ}はルーターを{送|おく}ってくれて、インターネットがうまくつながらないときに{助|たす}けてくれます。{同|おな}じ{会社|かいしゃ}がスマホ{用|よう}のインターネットも{売|う}っていることがよくあります。'})
fix('s.trådlös.1', defSv='Som fungerar utan kabel.', defJa='ケーブルなしで{使|つか}える。',
    examples=[{'sv': 'Hon köper en trådlös mus.', 'ja': '{彼女|かのじょ}はワイヤレスマウスを{買|か}います。'}],
    explanation={'sv': 'Trådlösa saker har ingen kabel. De får ljud eller internet genom luften i stället.',
                 'ja': 'ワイヤレスのものにはケーブルがありません。そのかわりに、{音|おと}やインターネットを{空中|くうちゅう}を{通|とお}して{受|う}け{取|と}ります。'})
fix('s.trådbunden.1',
    examples=[{'sv': 'Trådbundet internet är ofta snabbare än wifi.', 'ja': '{有線|ゆうせん}のインターネットは、たいていWi-Fiより{速|はや}いです。'},
              {'sv': 'Jag köpte en trådbunden mus, för batteriet i den trådlösa tog alltid slut.', 'ja': 'ワイヤレスのマウスはいつも{電池|でんち}が{切|き}れてしまうので、{有線|ゆうせん}のマウスを{買|か}いました。'}],
    explanation={'sv': 'Om datorn sitter ihop med routern med en nätverkskabel har du trådbundet internet. Det är ofta snabbare än wifi och fungerar bättre, och därför kopplar många in datorn eller tv:n med kabel när de kan. Motsatsen är trådlös, som betyder att signalen går genom luften utan kabel.',
                 'ja': 'パソコンがLANケーブルでルーターとつながっていれば、それは{有線|ゆうせん}のインターネットです。Wi-Fiより{速|はや}くて{調子|ちょうし}がよいことが{多|おお}いので、できるときはパソコンやテレビをケーブルでつなぐ{人|ひと}がたくさんいます。{反対|はんたい}の{言葉|ことば}は「trådlös（{無線|むせん}の）」で、ケーブルなしで{信号|しんごう}が{空中|くうちゅう}を{通|とお}ることです。'})
fix('s.koppla-in.1', defSv='Sätta ihop en maskin med el eller vatten, så att den fungerar.')

reading = ('Så kommer internet in i bostaden', [
 'För att få internet hem behöver man först en internetleverantör. Det är ett företag som man betalar varje månad. Företaget ger bostaden bredband, alltså snabbt internet.',
 'Det finns flera sorters bredband. I många svenska städer är fiber vanligt. Då går internet in i huset genom tunna kablar av glas. Ljus bär informationen genom glaset, och därför går det mycket snabbt. Fiber är alltså en sorts bredband, inte ett annat ord för det.',
 'Inne i bostaden finns en router. Den tar emot internet och skickar det vidare till datorer, mobiler och tv. Alla maskiner som är kopplade till routern bildar tillsammans ett nätverk. I ett nätverk kan till exempel datorn skicka en bild till skrivaren.',
 'De flesta använder wifi. Med wifi går signalen genom luften, så man behöver ingen kabel och kan röra sig fritt i bostaden. Wifi är alltså ett trådlöst nätverk. Men tjocka väggar kan göra wifi långsamt, och det blir sämre ju längre bort från routern man är.',
 'Om datorn står nära routern kan man koppla in den med en nätverkskabel. Ett sådant trådbundet nätverk är ofta snabbare än wifi och fungerar bättre. Därför kopplar många in tv:n eller datorn med kabel, men använder wifi för mobilen.'],
 [ch('q1', 'detail', 'Vad bär informationen genom fiber?', ['Ljus', 'El', 'Vatten', 'Luft'],
     'Ljus bär informationen genom glaset, och därför går det mycket snabbt.', 'ガラスの{中|なか}を{光|ひかり}が{情報|じょうほう}を{運|はこ}ぶので、とても{速|はや}いです。'),
  tf('q2', 'detail', 'Fiber och bredband betyder exakt samma sak.', False,
     'Fiber är alltså en sorts bredband, inte ett annat ord för det.', '{光回線|ひかりかいせん}はブロードバンドの{一種|いっしゅ}で、ブロードバンドの{別|べつ}の{言|い}い{方|かた}ではありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Wifi är ett … nätverk.”', ['trådlöst', 'trådbundet', 'tjockt', 'långsamt'],
     'Wifi är alltså ett trådlöst nätverk.', 'Wi-Fiはケーブルを{使|つか}わない{無線|むせん}のネットワークです。'),
  tf('q4', 'inference', 'Om datorn står långt från routern kan wifi bli långsamt.', True,
     'Men tjocka väggar kan göra wifi långsamt, och det blir sämre ju längre bort från routern man är.', 'ルーターから{遠|とお}くなるほどWi-Fiは{悪|わる}くなるので、{遅|おそ}くなることがあります。'),
  ch('q5', 'inference', 'Varför kopplar många in tv:n med en nätverkskabel?', ['Det är ofta snabbare än wifi', 'Tv:n kan inte använda el annars', 'Det är billigare än bredband', 'Routern behöver en tv'],
     'Ett sådant trådbundet nätverk är ofta snabbare än wifi och fungerar bättre.', '{有線|ゆうせん}のネットワークは、たいていWi-Fiより{速|はや}くて{調子|ちょうし}がよいからです。')])
conv = ('Ni pratar om internet hemma: vilken sorts uppkoppling ni har och vad ni gör när den inte fungerar.',
 ['Var står routern hemma hos dig, och fungerar wifi bra i alla rum?', 'Har du någon gång kopplat in en dator med kabel? Varför?',
  'Hur väljer man internetleverantör i Japan och i Sverige?', 'Vad gör du först när internet slutar fungera?'])
gk(11, 'wi-fi-och-router', 'Wi-Fi och router', 'Wi-Fiとルーター',
   'Lär dig förklara hur internet kommer in i en bostad, vad en router gör och vad skillnaden är mellan ett trådlöst och ett trådbundet nätverk.',
   'インターネットがどのように{家|いえ}に{届|とど}くか、ルーターが{何|なに}をするか、そして{無線|むせん}と{有線|ゆうせん}のネットワークの{違|ちが}いを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['datorer', 'internet', 'nätverk'])
