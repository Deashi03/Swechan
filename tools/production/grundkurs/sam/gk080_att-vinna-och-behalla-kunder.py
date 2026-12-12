import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.nisch.2', examples=[{'sv': 'Det står en liten lampa i nischen.', 'ja': 'くぼみに{小|ちい}さなランプが{置|お}いてあります。'}])
fix('s.missnöjd.1', examples=[{'sv': 'Hon var missnöjd med håret efter besöket hos frisören.', 'ja': '{彼女|かのじょ}は{美容院|びよういん}に{行|い}ったあと、{髪|かみ}に{不満|ふまん}でした。'}],
    explanation={'sv': 'Missnöjd betyder att man inte är nöjd. Om man är missnöjd med håret kan man säga det till frisören.',
                 'ja': '「missnöjd」は、{満足|まんぞく}していないという{意味|いみ}です。{髪|かみ}に{不満|ふまん}があれば、{美容師|びようし}に{伝|つた}えることができます。'})
fix('s.nytänkande.1', explanation={
    'sv': 'Nytänkande betyder att man inte gör som man alltid har gjort, utan försöker hitta nya och bättre sätt. Ordet används ofta i texter om företag, skola och politik. Det är ett positivt ord: om någon visar nytänkande, tycker man att personen vågar göra nya saker och har bra idéer.',
    'ja': '「nytänkande」は、いつものやり{方|かた}を{続|つづ}けるのではなく、{新|あたら}しくてよりよい{方法|ほうほう}を{見|み}つけようとすることです。{会社|かいしゃ}、{学校|がっこう}、{政治|せいじ}についての{文章|ぶんしょう}によく{出|で}てきます。よい{意味|いみ}の{言葉|ことば}で、{誰|だれ}かが「nytänkande」を{示|しめ}すと、その{人|ひと}は{新|あたら}しいことをする{勇気|ゆうき}があり、よいアイデアを{持|も}っていると{思|おも}われます。'})

reading = ('Kunder som kommer tillbaka', [
 'Ett företag säljer varor eller arbete. Men det räcker inte att ha bra varor. Företaget måste också locka kunder och få dem att komma tillbaka. Sara driver ett litet kafé i Uppsala. Hon vet att det är lättare att behålla en kund än att hitta en ny.',
 'Sara har hittat en nisch: hon säljer bröd och kakor utan mjölk och ägg. Det finns inget annat kafé i stan som gör samma sak. Hennes idé är ett exempel på nytänkande, och den lockar kunder från hela stan.',
 'För att veta vad kunderna vill gör Sara en kundundersökning varje år. Hon frågar till exempel vad kunderna tycker om priserna och om personalens bemötande. Många svarar att personalen är vänlig och har tid att prata.',
 'Det har gjort att Sara har många stamkunder. En del har kommit varje morgon i fem år. De är lojala och väljer hennes kafé även när ett nytt kafé öppnar i närheten.',
 'Ibland får Sara ändå ett klagomål. En gång var en kund missnöjd, eftersom kakan var för torr. Sara sa förlåt och gav kunden en ny kaka. – En kund som klagar ger mig en chans att bli bättre, säger hon.'],
 [ch('q1', 'detail', 'Vad är Saras nisch?', ['Bröd och kakor utan mjölk och ägg', 'Billigt kaffe', 'Mat från Japan', 'Stora tårtor till fester'],
     'Sara har hittat en nisch: hon säljer bröd och kakor utan mjölk och ägg.', 'サラのニッチは、{牛乳|ぎゅうにゅう}と{卵|たまご}を{使|つか}わないパンとお{菓子|かし}です。'),
  ch('q2', 'usage', 'Vilket ord passar? ”En kund som ofta kommer tillbaka är en …”', ['stamkund', 'nisch', 'kundundersökning', 'vara'],
     'Det har gjort att Sara har många stamkunder.', 'よく{戻|もど}ってくるお{客|きゃく}さんは「stamkund（{常連客|じょうれんきゃく}）」です。'),
  tf('q3', 'detail', 'Sara gör en kundundersökning varje månad.', False,
     'För att veta vad kunderna vill gör Sara en kundundersökning varje år.', 'サラは{毎年|まいとし}{顧客調査|こきゃくちょうさ}をしています。'),
  ch('q4', 'inference', 'Varför har Sara många stamkunder, enligt texten?', ['Personalen är vänlig och har tid att prata', 'Kaféet är det billigaste i stan', 'Hon gör mycket reklam', 'Kaféet är öppet hela natten'],
     'Många svarar att personalen är vänlig och har tid att prata.', 'スタッフが{親切|しんせつ}で、{話|はな}す{時間|じかん}があると{答|こた}える{人|ひと}が{多|おお}いからです。'),
  tf('q5', 'inference', 'Sara tycker att klagomål bara är dåliga för företaget.', False,
     '– En kund som klagar ger mig en chans att bli bättre, säger hon.', 'サラは、{苦情|くじょう}を{言|い}うお{客|きゃく}さんはよくなるためのチャンスをくれると{考|かんが}えています。')])
conv = ('Ni pratar om varför man blir stamkund i en butik eller på ett kafé.',
 ['Är du stamkund någonstans? Varför kommer du tillbaka dit?', 'Vad gör du när du är missnöjd med en vara?',
  'Vad är ett gott bemötande, tycker du? Är det olika i Sverige och Japan?', 'Kan du komma på en nisch som ingen har hittat än?'])
gk(80, 'att-vinna-och-behalla-kunder', 'Att vinna och behålla kunder', '{客|きゃく}をつかみ、つなぎとめる',
   'Lär dig hur ett litet företag lockar kunder, tar reda på vad de tycker och får dem att komma tillbaka.',
   '{小|ちい}さな{会社|かいしゃ}がどのようにお{客|きゃく}さんを{引|ひ}きつけ、その{意見|いけん}を{知|し}り、また{来|き}てもらうのかを{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande'])
