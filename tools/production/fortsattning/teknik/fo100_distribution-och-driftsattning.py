import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.testmiljö.1', explanation={
    'sv': 'En testmiljö är en plats där man kan göra fel utan att det spelar någon roll. Den liknar det riktiga systemet, men data är påhittade och inga riktiga kunder använder den. Skillnaden mot det riktiga systemet är just det: där är allt på riktigt.',
    'ja': '「testmiljö（テスト{環境|かんきょう}）」は、まちがえても{問題|もんだい}にならない{場所|ばしょ}です。{本物|ほんもの}のシステムに{似|に}ていますが、データは{作|つく}りもので、{本当|ほんとう}の{顧客|こきゃく}は{使|つか}っていません。{本物|ほんもの}のシステムとの{違|ちが}いはまさにそこで、そちらではすべてが{本物|ほんもの}です。'})
fix('s.produktionsmiljö.1', explanation={
    'sv': 'Produktionsmiljön är det riktiga systemet, där kunderna handlar, betalar och loggar in. Allt som går fel där märks direkt. Därför provar man ny kod i en testmiljö först. Man säger att den nya versionen ligger i produktionsmiljön när användarna har fått den.',
    'ja': '「produktionsmiljö（{本番環境|ほんばんかんきょう}）」は{本物|ほんもの}のシステムで、{顧客|こきゃく}が{買|か}い{物|もの}をしたり、{支払|しはら}ったり、ログインしたりします。そこで{起|お}きたまちがいはすぐに{気|き}づかれます。そのため、{新|あたら}しいコードはまずテスト{環境|かんきょう}で{試|ため}します。{利用者|りようしゃ}に{新|あたら}しいバージョンが{届|とど}いたとき、「そのバージョンは{本番環境|ほんばんかんきょう}にある」と{言|い}います。'})
fix('s.driftsättning.1', defSv='När man lägger in en ny version av en app på de servrar där användarna använder den.',
    defJa='{利用者|りようしゃ}が{使|つか}っているサーバーに、アプリの{新|あたら}しいバージョンを{入|い}れること。')
fix('s.drift.1',
    examples=[{'sv': 'Det nya sjukhuset tas i drift i december.', 'ja': '{新|あたら}しい{病院|びょういん}は12{月|がつ}に{運用|うんよう}が{始|はじ}まります。'},
              {'sv': 'Hon har ansvar för driften av alla servrar.', 'ja': '{彼女|かのじょ}はすべてのサーバーの{運用|うんよう}を{担当|たんとう}しています。'}],
    explanation={'sv': 'Drift betyder att något används och fungerar, och det arbete som krävs för att det ska fortsätta så. Man tar en fabrik eller ett datasystem i drift när det börjar användas. På ett företag som gör appar är det driften som ser till att servrarna fungerar hela tiden, dag och natt, medan andra skriver ny kod. Ordet finns i många sammansättningar, till exempel driftstörning och driftkostnad.',
                 'ja': '「drift」は、{何|なに}かが{動|うご}いて{働|はたら}いていること、またそれを{続|つづ}けるために{必要|ひつよう}な{仕事|しごと}を{表|あらわ}します。{工場|こうじょう}やコンピューターシステムを{使|つか}い{始|はじ}めるとき「ta i drift（{運用|うんよう}を{始|はじ}める）」と{言|い}います。アプリを{作|つく}る{会社|かいしゃ}では、ほかの{人|ひと}が{新|あたら}しいコードを{書|か}いている{間|あいだ}、{運用|うんよう}{担当|たんとう}がサーバーを{昼|ひる}も{夜|よる}も{動|うご}かし{続|つづ}けます。「driftstörning（{運用障害|うんようしょうがい}）」「driftkostnad（{運用費|うんようひ}）」など、たくさんの{複合語|ふくごうご}があります。'})
fix('s.övervaka.1', examples=[{'sv': 'Fredsstyrkan övervakar att eldupphöret hålls.', 'ja': '{国連|こくれん}{部隊|ぶたい}は、{停戦|ていせん}が{守|まも}られているかを{監視|かんし}します。'},
                              {'sv': 'Kameror övervakar parkeringen dag och natt.', 'ja': 'カメラが{駐車場|ちゅうしゃじょう}を{昼|ひる}も{夜|よる}も{監視|かんし}しています。'}])
fix('s.logg.2', defSv='En fil där en app eller ett system automatiskt skriver ner vad som händer, till exempel fel och när någon loggar in.',
    defJa='エラーやログインなど、{起|お}きたことをアプリやシステムが{自動的|じどうてき}に{書|か}き{込|こ}むファイル。',
    explanation={'sv': 'En logg är en lång lista där ett system skriver en rad för varje sak som händer, med datum och klockslag: när någon loggar in, ett fel, en betalning. När något har gått fel läser man loggen för att förstå vad som hände. Ordet kommer från fartygens loggbok.',
                 'ja': '「logg（ログ）」は、ログイン、エラー、{支払|しはら}いなど、{起|お}きたことを{一|ひと}つずつ{日時|にちじ}といっしょにシステムが{一行|いちぎょう}ずつ{書|か}いていく{長|なが}い{一覧|いちらん}です。{何|なに}か{問題|もんだい}が{起|お}きたとき、{何|なに}があったかを{知|し}るためにログを{読|よ}みます。もとは{船|ふね}の{航海日誌|こうかいにっし}から{来|き}た{言葉|ことば}です。'})
fix('s.logg.1', examples=[{'sv': 'På fartyget skrev man om stormen i loggen.', 'ja': '{船|ふね}では、{嵐|あらし}のことを{航海日誌|こうかいにっし}に{書|か}きました。'}])

reading = ('Från testmiljö till användare', [
 'När ny kod är klar kan användarna ännu inte använda den. Först måste den testas, och sedan måste den komma ut till de servrar där appen körs. Det sista steget kallas driftsättning.',
 'Ny kod provas alltid först i en testmiljö. Det är en kopia av systemet där uppgifterna är påhittade och inga riktiga kunder finns. Ofta består testmiljön av virtuella servrar, alltså servrar som bara finns som mjukvara inne i en större dator. Då kan man snabbt starta en ny kopia när man behöver den.',
 'När allt fungerar flyttas koden till produktionsmiljön, det riktiga system som användarna använder varje dag. Många företag gör det på natten, när få använder tjänsten. Om något går fel kan man då återställa den gamla versionen innan morgonen.',
 'Sedan börjar driften, arbetet med att se till att systemet fungerar. De som arbetar med drift övervakar servrarna dag och natt. Varje system skriver en logg, en lista över allt som händer, till exempel när någon loggar in och när något blir fel. Om många fel plötsligt syns i loggen vet man att något är på väg att gå sönder.',
 'Ibland kommer det plötsligt många fler användare, till exempel när biljetterna till en populär konsert börjar säljas. Då måste systemet skala upp och starta fler servrar. Om det inte går tillräckligt snabbt blir det en driftstörning: sidan blir långsam eller fungerar inte alls. En bra arkitektur gör att systemet kan växa utan att stanna.'],
 [ch('q1', 'detail', 'Vad är en testmiljö?', ['En kopia av systemet med påhittade uppgifter', 'Det system som kunderna använder', 'En lista över allt som händer', 'En server som är trasig'],
     'Det är en kopia av systemet där uppgifterna är påhittade och inga riktiga kunder finns.', 'テスト{環境|かんきょう}は、データが{作|つく}りもので{本当|ほんとう}の{顧客|こきゃく}がいない、システムのコピーです。'),
  tf('q2', 'detail', 'Många företag flyttar ny kod till produktionsmiljön mitt på dagen.', False,
     'Många företag gör det på natten, när få använder tjänsten.', '{多|おお}くの{会社|かいしゃ}は、{使|つか}う{人|ひと}が{少|すく}ない{夜|よる}に{行|おこな}います。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Vi läste ___ för att se exakt när felet började.”', ['loggen', 'driften', 'testmiljön', 'användaren'],
     'Varje system skriver en logg, en lista över allt som händer, till exempel när någon loggar in och när något blir fel.', '{起|お}きたことを{記録|きろく}した{一覧|いちらん}が「logg（ログ）」です。'),
  tf('q4', 'inference', 'Om systemet inte kan skala upp i tid kan användarna få problem.', True,
     'Om det inte går tillräckligt snabbt blir det en driftstörning: sidan blir långsam eller fungerar inte alls.', 'スケールアップが{間|ま}に{合|あ}わないと{障害|しょうがい}が{起|お}き、ページが{遅|おそ}くなったり{使|つか}えなくなったりします。'),
  ch('q5', 'detail', 'Vad gör de som arbetar med drift?', ['De övervakar servrarna dag och natt', 'De skriver all ny kod', 'De säljer biljetter', 'De gör påhittade uppgifter'],
     'De som arbetar med drift övervakar servrarna dag och natt.', '{運用|うんよう}{担当|たんとう}は、サーバーを{昼|ひる}も{夜|よる}も{監視|かんし}しています。')])
conv = ('Ni pratar om när appar och webbplatser slutar fungera.',
 ['Har du råkat ut för en driftstörning, till exempel på banken eller när du skulle köpa biljetter?', 'Vad gör du när en webbplats inte fungerar?',
  'Varför tror du att många företag uppdaterar sina system på natten?', 'Skulle du vilja arbeta med drift och vara redo att hjälpa till mitt i natten?'])
fo(100, 'distribution-och-driftsattning', 'Distribution och driftsättning', '{配布|はいふ}とデプロイ',
   'Lär dig förklara hur ny kod går från test till de riktiga användarna, hur man ser till att ett system fortsätter att fungera och vad som händer när det inte gör det.',
   '{新|あたら}しいコードがテストから{本当|ほんとう}の{利用者|りようしゃ}に{届|とど}くまでの{流|なが}れ、システムを{動|うご}かし{続|つづ}ける{方法|ほうほう}、うまく{動|うご}かないときに{何|なに}が{起|お}きるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering', 'drift'])
