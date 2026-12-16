import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.pakethanterare.1', defSv='Mjukvara som hämtar paket, lägger in dem och håller reda på hur nya de är.',
    defJa='パッケージを{取|と}ってきて{入|い}れ、それぞれがどのくらい{新|あたら}しいかを{管理|かんり}するソフトウェア。',
    examples=[{'sv': 'Med en pakethanterare lägger man in ett bibliotek på några sekunder.', 'ja': 'パッケージマネージャーを{使|つか}えば、{数秒|すうびょう}でライブラリを{入|い}れられます。'},
              {'sv': 'Pakethanteraren visade en varning för ett paket med en känd bugg.', 'ja': 'パッケージマネージャーが、{既知|きち}のバグがあるパッケージについて{警告|けいこく}を{表示|ひょうじ}しました。'}],
    explanation={'sv': 'En pakethanterare är ett verktyg som laddar ner paket från internet, lägger in dem och kommer ihåg vilket nummer varje paket har. Den ser också till att de paket som ett paket själv behöver kommer med. Utan pakethanterare skulle man behöva ladda ner allt för hand.',
                 'ja': '「pakethanterare（パッケージマネージャー）」は、インターネットからパッケージをダウンロードして{入|い}れ、それぞれの{番号|ばんごう}を{覚|おぼ}えておく{道具|どうぐ}です。パッケージが{必要|ひつよう}とするほかのパッケージも、いっしょに{入|い}れてくれます。これがなければ、すべてを{手作業|てさぎょう}でダウンロードしなければなりません。'})
fix('s.beroende.3', explanation={
    'sv': 'Ett beroende är ett paket som ens egen app inte klarar sig utan. Om paketet slutar fungera eller får ett säkerhetsproblem påverkas också appen. Därför försöker man ha så få beroenden som möjligt. Ordet används annars om att vara beroende av något, till exempel av sina föräldrar.',
    'ja': '「beroende」は、{自分|じぶん}のアプリがそれなしでは{動|うご}かないパッケージのことです。そのパッケージが{動|うご}かなくなったり、セキュリティの{問題|もんだい}が{出|で}たりすると、アプリにも{影響|えいきょう}します。そのため、{依存|いぞん}パッケージはできるだけ{少|すく}なくしようとします。ふだんは、{親|おや}に{頼|たよ}るなど、{何|なに}かに{依存|いぞん}することにも{使|つか}う{言葉|ことば}です。'})
fix('s.öppen-källkod.1',
    examples=[{'sv': 'Många appar på våra datorer bygger på öppen källkod.', 'ja': 'わたしたちのパソコンの{多|おお}くのアプリは、オープンソースをもとにしています。'},
              {'sv': 'Företaget släppte sin app som öppen källkod.', 'ja': 'その{会社|かいしゃ}は{自社|じしゃ}のアプリをオープンソースとして{公開|こうかい}しました。'}],
    explanation={'sv': 'Öppen källkod betyder att källkoden är offentlig. Vem som helst får läsa den, rätta fel och använda den i egna appar, så länge man följer reglerna. Många stora projekt med öppen källkod sköts av frivilliga från hela världen tillsammans med företag.',
                 'ja': '「öppen källkod（オープンソース）」は、ソースコードが{公開|こうかい}されていることを{意味|いみ}します。{決|き}まりを{守|まも}れば、だれでも{読|よ}んだり、まちがいを{直|なお}したり、{自分|じぶん}のアプリに{使|つか}ったりできます。{大|おお}きなオープンソースのプロジェクトの{多|おお}くは、{世界中|せかいじゅう}のボランティアと{企業|きぎょう}がいっしょに{運営|うんえい}しています。'})
fix('s.licens.1', defSv='Ett tillstånd att använda något, till exempel en bild eller mjukvara, ofta mot betalning.',
    examples=[{'sv': 'Tidningen köper en licens för att använda bilden.', 'ja': '{新聞社|しんぶんしゃ}はその{写真|しゃしん}を{使|つか}うためにライセンスを{買|か}います。'},
              {'sv': 'Skolan betalar för en licens så att eleverna kan använda appen.', 'ja': '{生徒|せいと}たちがそのアプリを{使|つか}えるように、{学校|がっこう}はライセンス{料|りょう}を{払|はら}っています。'}],
    explanation={'sv': 'En licens säger exakt hur man får använda något: var, hur länge och hur många gånger. Vissa fotografer ger fria licenser, så att alla får använda deras bilder gratis om de skriver vem som har tagit dem.',
                 'ja': 'ライセンスには、どこで、どのくらいの{期間|きかん}、{何回|なんかい}{使|つか}ってよいかが{細|こま}かく{決|き}められています。{撮影者|さつえいしゃ}の{名前|なまえ}を{書|か}けば{誰|だれ}でも{無料|むりょう}で{写真|しゃしん}を{使|つか}えるように、{自由|じゆう}なライセンスを{出|だ}す{写真家|しゃしんか}もいます。'})
fix('s.licens.2', defSv='Ett tillstånd som man behöver för att få spela matcher i en liga.', defJa='リーグの{試合|しあい}に{出|で}るために{必要|ひつよう}な{許可|きょか}。')
fix('s.version.1', defSv='En av flera olika former av samma sak, till exempel en app som har ändrats och fått ett nytt nummer.',
    defJa='{同|おな}じものの、いくつかある{形|かたち}の{一|ひと}つ。たとえば、{変更|へんこう}されて{新|あたら}しい{番号|ばんごう}がついたアプリ。',
    explanation={'sv': 'Varje gång en app ändras får den en ny version med ett högre nummer. Den senaste versionen är oftast mest säker.',
                 'ja': 'アプリは{変更|へんこう}されるたびに、{大|おお}きな{番号|ばんごう}のついた{新|あたら}しいバージョンになります。{最新|さいしん}のバージョンが、たいていいちばん{安全|あんぜん}です。'})
fix('s.kompatibel.1', defSv='Som fungerar tillsammans med något annat, till exempel en app som fungerar i en viss dator.',
    defJa='ほかのものと{一緒|いっしょ}にきちんと{動|うご}く。たとえば、ある{種類|しゅるい}のパソコンで{動|うご}くアプリ。',
    examples=[{'sv': 'Appen är inte kompatibel med min gamla dator.', 'ja': 'そのアプリは、{私|わたし}の{古|ふる}いパソコンには{対応|たいおう}していません。'},
              {'sv': 'Är laddaren kompatibel med alla mobiler?', 'ja': 'その{充電器|じゅうでんき}は、どのスマホにも{対応|たいおう}していますか。'}])
fix('s.teknisk-skuld.1', explanation={
    'sv': 'Teknisk skuld är en bild för det som händer när man väljer en snabb men dålig lösning för att bli klar i tid. Det fungerar just nu, men senare måste man ”betala tillbaka” genom att skriva om koden, och ju längre man väntar, desto dyrare blir det, som ränta på ett lån. Uttrycket är vanligt bland dem som skriver kod och i diskussioner om gamla system hos myndigheter.',
    'ja': '「teknisk skuld（{技術的負債|ぎじゅつてきふさい}）」は、{期限|きげん}に{間|ま}に{合|あ}わせるために、{速|はや}いけれどよくない{方法|ほうほう}を{選|えら}んだときに{起|お}こることのたとえです。{今|いま}は{動|うご}いても、あとでコードを{書|か}き{直|なお}して「{返済|へんさい}」しなければならず、{借金|しゃっきん}の{利子|りし}のように、{待|ま}てば{待|ま}つほど{高|たか}くつきます。コードを{書|か}く{人|ひと}たちの{間|あいだ}や、{役所|やくしょ}の{古|ふる}いシステムについての{議論|ぎろん}でよく{使|つか}われる{表現|ひょうげん}です。'})
fix('s.API.1', defSv='Ett bestämt sätt för en app eller ett system att be ett annat system om information eller tjänster.',
    defJa='アプリやシステムがほかのシステムに{情報|じょうほう}やサービスを{頼|たの}むための、{決|き}められた{方法|ほうほう}。',
    examples=[{'sv': 'Väderappen hämtar sina data från ett API.', 'ja': '{天気|てんき}アプリは、APIからデータを{取|と}ってきます。'},
              {'sv': 'Myndigheten har öppnat ett API med data om bussar och tåg.', 'ja': 'その{機関|きかん}は、バスや{電車|でんしゃ}のデータを{提供|ていきょう}するAPIを{公開|こうかい}しました。'}],
    explanation={'sv': 'Ett API är en dörr in till ett system för andra system. Appen skickar en fråga i ett bestämt format, till exempel ”Hur blir vädret i Luleå i morgon?”, och tjänsten skickar tillbaka svaret. Användaren ser aldrig något API; det är system som talar med system. Ett API är en sorts gränssnitt, men ordet gränssnitt är bredare. Det uttalas som tre bokstäver: A, P och I.',
                 'ja': '「API」は、ほかのシステムのための、システムへの{入|い}り{口|ぐち}です。アプリは{決|き}まった{形式|けいしき}で「{明日|あした}のルーレオの{天気|てんき}は？」のような{質問|しつもん}を{送|おく}り、サービスが{答|こた}えを{返|かえ}します。{利用者|りようしゃ}がAPIを{目|め}にすることはなく、システムどうしのやりとりです。APIはインターフェースの{一種|いっしゅ}ですが、「gränssnitt（インターフェース）」はもっと{広|ひろ}い{意味|いみ}の{言葉|ことば}です。A、P、Iと{三|みっ}つの{文字|もじ}を{読|よ}みます。'})
fix('s.gränssnitt.1', explanation={
    'sv': 'Ett gränssnitt är gränsen där två saker kopplas ihop: kontakten mellan laddare och telefon, eller reglerna för hur två moduler skickar information till varandra. Man behöver inte veta hur delen fungerar inuti, bara hur gränssnittet ser ut. Ett API är ett gränssnitt mellan system, och det man ser på skärmen är ett gränssnitt mellan människa och dator.',
    'ja': '「gränssnitt（インターフェース）」は、{二|ふた}つのものがつながる{境目|さかいめ}です。{充電器|じゅうでんき}と{電話|でんわ}の{接続部|せつぞくぶ}や、{二|ふた}つのモジュールが{情報|じょうほう}を{送|おく}り{合|あ}う{決|き}まりなどを{指|さ}します。{中|なか}がどう{動|うご}いているかを{知|し}らなくても、インターフェースの{形|かたち}さえわかれば{使|つか}えます。APIはシステムどうしのインターフェースで、{画面|がめん}に{見|み}えているものは{人|ひと}とコンピューターの{間|あいだ}のインターフェースです。'})

reading = ('Att bygga med andras kod', [
 'Nästan ingen app byggs i dag från början. Utvecklare använder färdiga bibliotek och lägger in dem som paket. En pakethanterare hämtar paketen och kommer ihåg vilken version av varje paket appen använder. Man importerar sedan koden på första raden och kan använda den direkt.',
 'Varje paket som appen behöver kallas ett beroende. Ett beroende kan i sin tur ha egna beroenden, så en liten app kan till slut vara beroende av hundratals paket. Det är praktiskt, men det är också en risk. Om ett av paketen får ett säkerhetsproblem påverkas alla appar som använder det.',
 'Många paket är öppen källkod. Alla får läsa koden, rätta fel och använda den. Men det betyder inte att man får göra vad som helst. Varje paket har en licens som säger hur koden får användas, till exempel att man måste skriva vem som har skrivit den.',
 'När ett paket kommer i en ny version är den inte alltid kompatibel med den gamla. Då kan appen sluta fungera när man uppdaterar. Om man väntar för länge med att uppdatera växer en teknisk skuld: ju längre man väntar, desto mer arbete blir det till slut, ungefär som ränta på ett lån.',
 'Delar som ska fungera tillsammans behöver tydliga gränssnitt. Ett gränssnitt säger hur två delar ska skicka information till varandra. Ett API är ett sådant gränssnitt mellan två system. En väderapp kan till exempel fråga en vädertjänst om vädret i Kiruna och få svaret på mindre än en sekund, utan att veta hur tjänsten fungerar inuti.'],
 [ch('q1', 'detail', 'Vad gör en pakethanterare?', ['Hämtar paket och kommer ihåg vilken version appen använder', 'Skriver ny kod åt utvecklaren', 'Skyddar appen mot virus', 'Ritar det man ser på skärmen'],
     'En pakethanterare hämtar paketen och kommer ihåg vilken version av varje paket appen använder.', 'パッケージマネージャーはパッケージを{取|と}ってきて、アプリがそれぞれのどのバージョンを{使|つか}っているかを{覚|おぼ}えています。'),
  tf('q2', 'detail', 'Öppen källkod betyder att man får göra vad man vill med koden.', False,
     'Men det betyder inte att man får göra vad som helst.', 'オープンソースでも、ライセンスの{決|き}まりを{守|まも}らなければなりません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Laddaren fungerar inte med min mobil. Den är inte ___.”', ['kompatibel', 'öppen', 'beroende', 'gammal'],
     'När ett paket kommer i en ny version är den inte alltid kompatibel med den gamla.', 'いっしょにきちんと{動|うご}くことを「kompatibel（{対応|たいおう}している）」と{言|い}います。'),
  tf('q4', 'inference', 'Ju fler beroenden en app har, desto fler säkerhetsproblem kan påverka den.', True,
     'Om ett av paketen får ett säkerhetsproblem påverkas alla appar som använder det.', '{依存|いぞん}パッケージのどれかにセキュリティの{問題|もんだい}が{出|で}ると、それを{使|つか}うアプリすべてに{影響|えいきょう}します。'),
  ch('q5', 'detail', 'Vad behöver väderappen inte veta enligt texten?', ['Hur vädertjänsten fungerar inuti', 'Vilken stad man frågar om', 'Hur man skickar en fråga', 'Vilket API den ska fråga'],
     'En väderapp kan till exempel fråga en vädertjänst om vädret i Kiruna och få svaret på mindre än en sekund, utan att veta hur tjänsten fungerar inuti.', '{天気|てんき}アプリは、サービスの{中|なか}がどう{動|うご}いているかを{知|し}らなくても{答|こた}えを{受|う}け{取|と}れます。')])
conv = ('Ni pratar om appar, uppdateringar och fri kod.',
 ['Uppdaterar du dina appar direkt, eller väntar du? Varför?', 'Har en app eller en laddare inte varit kompatibel med din telefon någon gång?',
  'Tycker du att kod ska vara öppen källkod? Varför eller varför inte?', 'Vilka appar tror du hämtar data från ett API?'])
fo(62, 'paket-licenser-och-api-er', 'Paket, licenser och API:er', 'パッケージ、ライセンス、API',
   'Lär dig förklara hur appar byggs med färdig kod från andra, vilka regler och risker som följer med, och hur system talar med varandra.',
   'アプリがほかの{人|ひと}の{既製|きせい}のコードでどう{作|つく}られるか、それにともなう{決|き}まりやリスク、システムどうしがどうやりとりするかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering'])
