import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.hårddisk.1', defSv='En del i en dator där filer, bilder och texter sparas länge, också när man stänger av datorn.',
 defJa='パソコンの{中|なか}で、ファイルや{写真|しゃしん}、{文書|ぶんしょ}を{長|なが}く{保存|ほぞん}しておく{部品|ぶひん}。パソコンの{電源|でんげん}を{切|き}っても{消|き}えない。')
fix('s.röstassistent.1', defSv='En tjänst i en mobil eller en högtalare som lyssnar på vad man säger och gör det man ber om, till exempel spelar musik eller berättar hur vädret blir.',
 defJa='スマートフォンやスピーカーに{入|はい}っている{機能|きのう}で、{話|はな}しかけると{言|い}われたことをする。たとえば{音楽|おんがく}をかけたり、{天気|てんき}を{教|おし}えたりする。')
fix('s.digital-signatur.1', explanation={
 'sv': 'En digital signatur fungerar ungefär som när man skriver sitt namn med penna, men den är mycket svårare att göra falsk. Den görs med personens hemliga nyckel och kan kontrolleras av alla som har personens öppna nyckel. I Sverige skriver många under avtal och papper till myndigheter med en legitimation i mobilen, som bygger på samma idé.',
 'ja': '{電子署名|でんししょめい}はペンで{名前|なまえ}を{書|か}くサインに{似|に}ていますが、{偽造|ぎぞう}するのはずっと{難|むずか}しいです。その{人|ひと}の{秘密|ひみつ}の{鍵|かぎ}で{作|つく}られ、その{人|ひと}の{公開鍵|こうかいかぎ}を{持|も}っている{人|ひと}なら{誰|だれ}でも{確|たし}かめられます。スウェーデンでは、{多|おお}くの{人|ひと}が{同|おな}じしくみのスマートフォンの{電子身分証明|でんしみぶんしょうめい}で、{契約|けいやく}や{役所|やくしょ}への{書類|しょるい}に{署名|しょめい}しています。'})
fix('s.id-kapning.1',
 examples=[{'sv': 'Hon blev utsatt för en id-kapning och fick räkningar för saker som hon aldrig hade köpt.', 'ja': '{彼女|かのじょ}はなりすましの{被害|ひがい}にあい、{買|か}ったことのない{物|もの}の{請求書|せいきゅうしょ}が{届|とど}きました。'},
  {'sv': 'Efter id-kapningen fick han nya kort från banken.', 'ja': 'なりすましの{被害|ひがい}のあと、{彼|かれ}は{銀行|ぎんこう}から{新|あたら}しいカードをもらいました。'}],
 explanation={
 'sv': 'Id-kapning (ofta skrivet ID-kapning) är ett vanligt brott i Sverige. Den som gör brottet kan beställa varor, ta lån eller öppna konton i offrets namn. Ett vanligt första tecken är att man får ett brev om ett lån eller en räkning som man inte känner till. Då ska man kontakta polisen och sin bank, så att ingen kan fortsätta att använda ens kort och konton.',
 'ja': '「id-kapning」（「ID-kapning」とも{書|か}く）は、スウェーデンでよくある{犯罪|はんざい}です。{犯人|はんにん}は{被害者|ひがいしゃ}の{名義|めいぎ}で{商品|しょうひん}を{注文|ちゅうもん}したり、お{金|かね}を{借|か}りたり、{口座|こうざ}を{開|ひら}いたりします。よくある{最初|さいしょ}のサインは、{身|み}に{覚|おぼ}えのない{借金|しゃっきん}や{請求書|せいきゅうしょ}についての{手紙|てがみ}が{届|とど}くことです。そのときは{警察|けいさつ}と{銀行|ぎんこう}に{連絡|れんらく}して、{誰|だれ}もカードや{口座|こうざ}を{使|つか}い{続|つづ}けられないようにします。'})
reading = ('Ditt liv på nätet', [
 'Allt vi gör på nätet lämnar spår. Bilder, kommentarer, sökningar och köp blir tillsammans vårt digitala fotavtryck. En del spår lämnar vi själva, men många lämnar vi utan att märka det.',
 'Mobilen samlar mycket information. Många appar vill att man ska dela sin position, till exempel för att visa vädret där man är. En röstassistent lyssnar efter sitt namn hela tiden, och det man säger kan sparas. Det är bra att då och då kontrollera vad apparna får veta.',
 'Information kan skyddas med kryptering. Då görs texten om med en hemlig nyckel, så att bara den som har rätt nyckel kan läsa den. Motsatsen är klartext. Ett lösenord som skickas i klartext kan läsas av vem som helst som får tag på det. Därför bör man också kryptera hårddisken i en dator som man bär med sig. En digital signatur bygger på samma idé: den visar vem som har skickat en fil och att ingen har ändrat den.',
 'Om någon får tag på ens namn och personnummer kan det leda till id-kapning. Ett tecken på det kan vara en räkning för något som man aldrig har köpt.',
 'I hela EU finns dataskyddsförordningen. Den säger hur företag och myndigheter får samla in och använda uppgifter om människor. Enligt den har man rätt att få veta vilka uppgifter som finns om en själv.'],
 [ch('q1', 'detail', 'Vad gör kryptering med en text?', ['Gör om den så att bara den med rätt nyckel kan läsa den', 'Gör den kortare', 'Skickar den till alla', 'Sparar den på hårddisken'],
     'Då görs texten om med en hemlig nyckel, så att bara den som har rätt nyckel kan läsa den.', '{暗号化|あんごうか}は{秘密|ひみつ}の{鍵|かぎ}で{文章|ぶんしょう}を{変換|へんかん}し、{正|ただ}しい{鍵|かぎ}を{持|も}つ{人|ひと}だけが{読|よ}めるようにします。'),
  tf('q2', 'detail', 'Vi vet alltid om de spår som vi lämnar på nätet.', False,
     'En del spår lämnar vi själva, men många lämnar vi utan att märka det.', '{多|おお}くの{跡|あと}は、{気|き}づかないうちに{残|のこ}しています。'),
  ch('q3', 'usage', 'Vad kan vara ett tecken på id-kapning?', ['En räkning för något man aldrig har köpt', 'Ett lösenord i klartext', 'En röstassistent', 'En krypterad hårddisk'],
     'Ett tecken på det kan vara en räkning för något som man aldrig har köpt.', '{買|か}ったことのない{物|もの}の{請求書|せいきゅうしょ}は、なりすましのサインかもしれません。'),
  tf('q4', 'inference', 'Det är en risk att skicka sitt lösenord i ett vanligt mejl utan kryptering.', True,
     'Ett lösenord som skickas i klartext kan läsas av vem som helst som får tag på det.', '{暗号化|あんごうか}されていないパスワードは、{手|て}に{入|い}れた{人|ひと}なら{誰|だれ}でも{読|よ}めます。'),
  ch('q5', 'detail', 'Vad har man rätt till enligt dataskyddsförordningen?', ['Att få veta vilka uppgifter som finns om en själv', 'Att läsa andras mejl', 'Att slippa betala räkningar', 'Att stänga av andras appar'],
     'Enligt den har man rätt att få veta vilka uppgifter som finns om en själv.', '{自分|じぶん}についてどんな{情報|じょうほう}があるかを{知|し}る{権利|けんり}があります。')])
conv = ('Ni pratar om vad ni delar på nätet och hur ni skyddar er.',
 ['Delar du din position med någon? Varför eller varför inte?', 'Använder du en röstassistent? Vad tycker du om det?',
  'Hur stort tror du att ditt digitala fotavtryck är?', 'Vad gör du för att skydda dina lösenord?'])
fo(167, 'integritet-pa-natet', 'Integritet på nätet', 'ネット{上|じょう}のプライバシー',
   'Lär dig förklara vilka spår man lämnar på nätet, hur information kan skyddas och vilka rättigheter man har till uppgifter om sig själv.',
   'ネット{上|じょう}にどんな{跡|あと}を{残|のこ}すのか、{情報|じょうほう}をどう{守|まも}れるのか、そして{自分|じぶん}についての{情報|じょうほう}にどんな{権利|けんり}があるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'integritet', 'internet'])
