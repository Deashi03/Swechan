import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.användargränssnitt.1', defSv='Det som användaren ser och trycker på i en app, till exempel knappar, menyer och bilder.',
    defJa='アプリで{利用者|りようしゃ}が{見|み}たり{押|お}したりする{部分|ぶぶん}。ボタン、メニュー、{画像|がぞう}など。',
    explanation={'sv': 'Användargränssnittet är den del av appen som människor använder: skärmen med knappar, fält och menyer. Ett bra användargränssnitt gör det lätt att hitta rätt utan att läsa någon hjälp. Ett API har inget användargränssnitt, eftersom det bara används av andra system.',
                 'ja': '「användargränssnitt（ユーザーインターフェース）」は、{人|ひと}が{使|つか}うアプリの{部分|ぶぶん}で、ボタンや{入力欄|にゅうりょくらん}、メニューのある{画面|がめん}のことです。よいユーザーインターフェースなら、{説明|せつめい}がなくても{正|ただ}しい{場所|ばしょ}がすぐ{見|み}つかります。APIはほかのシステムだけが{使|つか}うので、ユーザーインターフェースはありません。'})
fix('s.format.2', defSv='Det sätt som data eller en fil är ordnad på, så att en dator kan läsa den.',
    defJa='コンピューターが{読|よ}めるように、データやファイルが{並|なら}べられている{方法|ほうほう}。',
    explanation={'sv': 'Ett format bestämmer hur informationen ser ut i en fil eller ett meddelande: i vilken ordning sakerna kommer och vilka tecken som skiljer dem åt. Bilder kan ha olika format, och API:er skickar ofta data i ett format där varje värde har ett namn framför sig. Två system måste förstå samma format för att kunna skicka data till varandra.',
                 'ja': '「format」は、ファイルやメッセージの{中|なか}で{情報|じょうほう}がどう{並|なら}んでいるかを{決|き}めるものです。どんな{順番|じゅんばん}で{何|なに}が{来|く}るか、どんな{記号|きごう}で{区切|くぎ}るかを{表|あらわ}します。{画像|がぞう}にもいろいろな{形式|けいしき}があり、APIは、それぞれの{値|あたい}の{前|まえ}に{名前|なまえ}をつけた{形式|けいしき}でデータを{送|おく}ることがよくあります。{二|ふた}つのシステムがデータをやりとりするには、{同|おな}じ{形式|けいしき}を{理解|りかい}していなければなりません。'})
fix('s.format.3', defSv='Hur något som visas på tv eller hörs på radio är upplagt.', defJa='テレビやラジオの{番組|ばんぐみ}がどう{組|く}み{立|た}てられているか。',
    examples=[{'sv': 'Nyheterna på tv har fått ett nytt format i år.', 'ja': 'テレビのニュースは{今年|ことし}、{新|あたら}しい{形式|けいしき}になりました。'}])
fix('s.begäran.1', explanation={
    'sv': 'En begäran är när man ber om något, ofta skriftligt och formellt: en begäran om ledighet, en begäran om att få ut handlingar. När en app skickar en fråga till en server och väntar på svar kallas det också en begäran. Uttrycket på begäran betyder att något görs för att någon har bett om det.',
    'ja': '「begäran」は、{何|なに}かを{頼|たの}むことで、{多|おお}くは{書面|しょめん}での{正式|せいしき}な{依頼|いらい}です。{休暇|きゅうか}の{申請|しんせい}や{書類|しょるい}の{開示|かいじ}{請求|せいきゅう}などに{使|つか}います。アプリがサーバーに{問|と}い{合|あ}わせを{送|おく}って{返事|へんじ}を{待|ま}つことも「begäran（リクエスト）」と{言|い}います。「på begäran」は「{求|もと}めに{応|おう}じて」という{意味|いみ}です。'})
fix('s.integrera.2', explanation={
    'sv': 'Att integrera något är att ta in det i en helhet, så att delarna fungerar som en. Man integrerar en betaltjänst i en butik på nätet eller två system med varandra. Ordet används också om människor som blir en del av ett samhälle, och i matematiken betyder det att räkna ut en integral.',
    'ja': '「integrera」は、{何|なに}かを{全体|ぜんたい}に{組|く}み{込|こ}んで、{部分|ぶぶん}どうしが{一|ひと}つとして{働|はたら}くようにすることです。ネットショップに{決済|けっさい}サービスを{組|く}み{込|こ}んだり、{二|ふた}つのシステムを{連携|れんけい}させたりするときに{使|つか}います。{人|ひと}が{社会|しゃかい}の{一員|いちいん}になることや、{数学|すうがく}で{積分|せきぶん}することにも{使|つか}います。'})
fix('s.tredje-part.1',
    examples=[{'sv': 'Webbplatsen delar inte dina personuppgifter med tredje part.', 'ja': 'このウェブサイトは、あなたの{個人情報|こじんじょうほう}を{第三者|だいさんしゃ}と{共有|きょうゆう}しません。'},
              {'sv': 'Företag som är tredje part kan följa vad du gör på olika webbplatser.', 'ja': '{第三者|だいさんしゃ}の{会社|かいしゃ}は、いろいろなウェブサイトであなたの{行動|こうどう}を{追跡|ついせき}することがあります。'}],
    explanation={'sv': 'När du handlar på en webbplats är du och butiken de två parterna. Ett annat företag som också får dina uppgifter, till exempel ett företag som säljer annonser, är tredje part. Uttrycket är vanligt i villkor och i texter om personuppgifter. En part är någon som själv är med i en affär eller ett avtal; tredje part står utanför men får ändå något.',
                 'ja': 'ウェブサイトで{買|か}い{物|もの}をするとき、あなたとお{店|みせ}が{二|ふた}つの{当事者|とうじしゃ}です。あなたの{情報|じょうほう}を{受|う}け{取|と}るほかの{会社|かいしゃ}、たとえば{広告|こうこく}を{売|う}る{会社|かいしゃ}は「tredje part（{第三者|だいさんしゃ}）」です。{利用規約|りようきやく}や、{個人情報|こじんじょうほう}についての{文章|ぶんしょう}でよく{使|つか}われます。「part（{当事者|とうじしゃ}）」は{取引|とりひき}や{契約|けいやく}に{自分|じぶん}で{加|くわ}わっている{人|ひと}のことで、「tredje part」はその{外|そと}にいながら{何|なに}かを{得|え}る{人|ひと}です。'})
fix('s.API-nyckel.1', explanation={
    'sv': 'En API-nyckel är som ett lösenord för appar. Den skickas med varje gång appen anropar tjänsten, så att tjänsten vet vem som frågar och kan räkna hur mycket man använder. Om någon annan får tag i nyckeln kan de använda tjänsten på ditt konto, så den ska hållas hemlig.',
    'ja': '「API-nyckel（APIキー）」は、アプリのためのパスワードのようなものです。{呼|よ}び{出|だ}しのたびにいっしょに{送|おく}られるので、サービスはだれが{問|と}い{合|あ}わせているかを{知|し}り、{利用量|りようりょう}を{数|かぞ}えることができます。ほかの{人|ひと}にキーを{知|し}られると、あなたのアカウントでサービスを{使|つか}われてしまうので、{秘密|ひみつ}にしておく{必要|ひつよう}があります。'})

reading = ('Hur system talar med varandra', [
 'En app för att boka tid hos tandläkaren ser enkel ut. Användaren ser bara ett användargränssnitt med några knappar och en kalender. Men bakom skärmen pratar appen hela tiden med andra system. De lediga tiderna finns i en databas, alltså en samling uppgifter som är ordnade så att man snabbt kan söka i dem.',
 'När användaren trycker på en knapp skickar appen en begäran till en server: ”Vilka tider är lediga på fredag?” För att servern ska förstå frågan måste båda följa samma protokoll, alltså samma regler för hur meddelanden skickas och tas emot. Svaret kommer tillbaka i ett bestämt format, där varje uppgift har ett namn, till exempel tid och plats.',
 'Ofta vill man integrera tjänster från andra företag, till exempel en karta eller ett sätt att betala. Då utbyter appen data med företagets system genom ett API. För att få använda tjänsten behöver appen en API-nyckel. Nyckeln fungerar som ett lösenord och måste hållas hemlig.',
 'Ett företag som får uppgifter fast det inte är med i själva affären kallas tredje part. Om appen skickar dina uppgifter till en tredje part ska det stå i villkoren. I Sverige och resten av EU finns det regler för hur personuppgifter får delas.',
 'När man väljer en server att ha databasen på, läser man specifikationen noga. Den visar till exempel hur mycket data servern kan spara och hur snabb den är.'],
 [ch('q1', 'detail', 'Var finns de lediga tiderna enligt texten?', ['I en databas', 'I användargränssnittet', 'I API-nyckeln', 'Hos en tredje part'],
     'De lediga tiderna finns i en databas, alltså en samling uppgifter som är ordnade så att man snabbt kan söka i dem.', '{空|あ}いている{時間|じかん}は、すばやく{検索|けんさく}できるように{整理|せいり}されたデータベースに{入|はい}っています。'),
  tf('q2', 'detail', 'Man kan gärna visa API-nyckeln för andra.', False,
     'Nyckeln fungerar som ett lösenord och måste hållas hemlig.', 'APIキーはパスワードのようなもので、{秘密|ひみつ}にしておかなければなりません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Datorerna förstår varandra eftersom de följer samma ___.”', ['protokoll', 'specifikation', 'begäran', 'databas'],
     'För att servern ska förstå frågan måste båda följa samma protokoll, alltså samma regler för hur meddelanden skickas och tas emot.', 'メッセージの{送|おく}り{方|かた}と{受|う}け{取|と}り{方|かた}の{決|き}まりを「protokoll（プロトコル）」と{言|い}います。'),
  tf('q4', 'inference', 'Användaren ser inte de flesta av de system som appen talar med.', True,
     'Men bakom skärmen pratar appen hela tiden med andra system.', '{利用者|りようしゃ}に{見|み}えるのは{画面|がめん}だけで、その{裏|うら}でアプリはほかのシステムとやりとりしています。'),
  ch('q5', 'detail', 'Vad visar en servers specifikation?', ['Hur mycket data den kan spara och hur snabb den är', 'Vilka tider som är lediga', 'Vem som äger appen', 'Hur användargränssnittet ser ut'],
     'Den visar till exempel hur mycket data servern kan spara och hur snabb den är.', '{仕様|しよう}には、サーバーがどれだけのデータを{保存|ほぞん}できるか、どれだけ{速|はや}いかが{書|か}かれています。')])
conv = ('Ni pratar om appar ni använder och om vart era uppgifter tar vägen.',
 ['Vilken app tycker du har ett bra användargränssnitt? Varför?', 'Läser du villkoren innan du börjar använda en ny app?',
  'Vilka tjänster från andra företag har du sett inne i en app, till exempel kartor eller betalning?', 'Hur känns det att företag delar dina uppgifter med tredje part?'])
fo(69, 'hur-system-talar-med-varandra', 'Hur system talar med varandra', 'システムどうしのやりとり',
   'Lär dig förklara vad som händer bakom skärmen när en app hämtar och skickar uppgifter, och vilka regler som gäller när data delas.',
   'アプリが{情報|じょうほう}を{取|と}ってきたり{送|おく}ったりするとき{画面|がめん}の{裏|うら}で{何|なに}が{起|お}きているか、データを{共有|きょうゆう}するときにどんな{決|き}まりがあるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering', 'data'])
