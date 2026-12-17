import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.samling.1', explanation={
    'sv': 'En samling är många saker av samma sort som någon har samlat under lång tid, till exempel tavlor, böcker eller gamla verktyg. Ett museum visar bara en del av sin samling, och resten finns i förråd. Man kan också säga att någon har en samling av något hemma.',
    'ja': '{絵|え}や{本|ほん}、{古|ふる}い{道具|どうぐ}など、{同|おな}じ{種類|しゅるい}のものを{長|なが}い{時間|じかん}をかけて{集|あつ}めたものです。{博物館|はくぶつかん}はコレクションの{一部|いちぶ}だけを{展示|てんじ}し、{残|のこ}りは{倉庫|そうこ}にしまってあります。{家|いえ}に{何|なに}かのコレクションを{持|も}っている{人|ひと}もいます。'})
fix('s.objekt.4', explanation={
    'sv': 'I koden är ett objekt en sak med egna egenskaper, till exempel en bok med titel, författare och antal sidor. Objektet skapas ofta från en klass, som är mallen för alla objekt av samma sort. Klassen beskriver hur en bok ska se ut, medan objektet är en bestämd bok.',
    'ja': 'コードの{中|なか}の「objekt（オブジェクト）」は、{自分|じぶん}の{属性|ぞくせい}を{持|も}つものです。たとえば、タイトル、{著者|ちょしゃ}、ページ{数|すう}を{持|も}つ{本|ほん}です。オブジェクトはたいてい「klass（クラス）」から{作|つく}られます。クラスは、{同|おな}じ{種類|しゅるい}のオブジェクトすべての{型|かた}です。クラスは{本|ほん}がどんなものかを{決|き}め、オブジェクトは{一冊|いっさつ}の{特定|とくてい}の{本|ほん}です。'})
fix('s.mall.1', defSv='Ett färdigt dokument med tomma platser, som man fyller i med sin egen text.',
    defJa='{空欄|くうらん}がすでにある{文書|ぶんしょ}。そこに{自分|じぶん}の{文章|ぶんしょう}を{入|い}れて{使|つか}う。',
    examples=[{'sv': 'Jag skrev brevet i en färdig mall.', 'ja': '{私|わたし}はできあいのテンプレートを{使|つか}って{手紙|てがみ}を{書|か}きました。'}])
fix('s.klass.4', defSv='En mall i koden som beskriver hur en viss sorts objekt ska se ut och vad de kan göra.',
    defJa='ある{種類|しゅるい}のオブジェクトがどんなもので{何|なに}ができるかを{決|き}める、コードの{中|なか}の{型|かた}。',
    explanation={'sv': 'En klass är som en mall: den bestämmer formen, och sedan kan man göra många objekt med samma form. Klassen Bok säger att alla böcker har en titel och en författare. Varje enskild bok i koden är sedan ett objekt av den klassen.',
                 'ja': 'クラスは{型|かた}のようなものです。{形|かたち}を{決|き}めておけば、{同|おな}じ{形|かたち}のオブジェクトをたくさん{作|つく}れます。クラス「Bok」は、どの{本|ほん}にもタイトルと{著者|ちょしゃ}があると{決|き}めます。そして、コードの{中|なか}の{一冊|いっさつ}{一冊|いっさつ}の{本|ほん}が、そのクラスのオブジェクトになります。'})
fix('s.klass.3', examples=[{'sv': 'Förr var skillnaden mellan klasserna i samhället större.', 'ja': '{昔|むかし}は、{社会|しゃかい}の{階級|かいきゅう}の{間|あいだ}の{差|さ}がもっと{大|おお}きかったです。'}])
fix('s.nyckel.3',
    examples=[{'sv': 'Med nyckeln namn hittar koden värdet Kenji.', 'ja': 'キー「namn（{名前|なまえ}）」を{使|つか}って、コードは「Kenji」という{値|あたい}を{見|み}つけます。'},
              {'sv': 'Varje nyckel får bara finnas en gång.', 'ja': '{同|おな}じキーは{一度|いちど}しか{使|つか}えません。'}],
    explanation={'sv': 'I koden sparar man ofta data i par: en nyckel och ett värde. Nyckeln är som namnet på en låda, och värdet är det som ligger i lådan. Med nyckeln telefon kan koden till exempel hitta en persons telefonnummer. Ett index är ett nummer för en plats i en lista, medan en nyckel kan vara ett ord.',
                 'ja': 'コードでは、データを「キー」と「{値|あたい}」の{組|く}み{合|あ}わせで{保存|ほぞん}することがよくあります。キーは{箱|はこ}の{名前|なまえ}のようなもので、{値|あたい}はその{箱|はこ}に{入|はい}っているものです。たとえば、キー「telefon（{電話|でんわ}）」を{使|つか}えば、コードはある{人|ひと}の{電話番号|でんわばんごう}を{見|み}つけられます。「index（インデックス）」はリストの{中|なか}の{位置|いち}を{示|しめ}す{番号|ばんごう}ですが、キーは{言葉|ことば}でもかまいません。'})
fix('s.bugg.1', defSv='Ett fel i koden, som gör att en app eller en dator inte fungerar som den ska.',
    defJa='コードの{中|なか}の{間違|まちが}いで、アプリやコンピューターがきちんと{動|うご}かなくなる{原因|げんいん}になるもの。')
fix('s.felmeddelande.1', explanation={
    'sv': 'Ett felmeddelande kommer upp när datorn, appen eller webbplatsen inte kan göra det du vill. Det säger ofta vad som är fel, till exempel att sidan inte finns eller att man har glömt att skriva något.',
    'ja': 'エラーメッセージは、パソコンやアプリ、ウェブサイトが、あなたのしたいことをできないときに{表示|ひょうじ}されます。たいてい、ページが{存在|そんざい}しない、{何|なに}かを{書|か}き{忘|わす}れているなど、{何|なに}が{問題|もんだい}なのかを{教|おし}えてくれます。'})

reading = ('Objekt, klasser och buggar', [
 'Tänk dig en app för en samling böcker. Varje bok har en titel, en författare och en kategori, till exempel kokbok eller barnbok. I koden kan varje bok vara ett objekt. Ett objekt är en sak i koden som har egna värden.',
 'Alla böcker har samma sorts värden. Därför skriver man först en klass. En klass är som en mall: den säger vilka värden alla böcker ska ha. Sedan kan man skapa många objekt från samma klass, ett för varje bok. Klassen Bok beskriver alltså böcker i allmänhet, medan ett objekt är en bestämd bok.',
 'För att hitta ett värde i ett objekt använder man ofta en nyckel. Med nyckeln titel hittar koden bokens titel, och med nyckeln kategori hittar den bokens kategori. Då kan appen till exempel sortera böckerna efter kategori eller visa alla kokböcker.',
 'Ibland kan det gå fel. Ett fel i koden kallas bugg. En bugg kan göra att appen stängs eller ger fel svar. Ofta kommer det upp ett felmeddelande på skärmen. Det säger vad som har hänt, till exempel att en bok inte finns.',
 'Det är inte alltid lätt att hitta en bugg. Datorn gör precis det som står i koden, även när det inte är det som programmeraren menade. Därför testar man koden noga.'],
 [ch('q1', 'detail', 'Vad är en klass, enligt texten?', ['En mall för objekt av samma sort', 'En bestämd bok', 'Ett fel i koden', 'En kategori av böcker'],
     'En klass är som en mall: den säger vilka värden alla böcker ska ha.', 'クラスは{型|かた}のようなもので、すべての{本|ほん}がどんな{値|あたい}を{持|も}つかを{決|き}めます。'),
  tf('q2', 'detail', 'Ett felmeddelande säger ofta vad som har hänt.', True,
     'Det säger vad som har hänt, till exempel att en bok inte finns.', 'エラーメッセージは、{何|なに}が{起|お}こったかを{教|おし}えてくれます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Med … titel hittar koden bokens titel.”', ['nyckeln', 'buggen', 'mallen', 'samlingen'],
     'Med nyckeln titel hittar koden bokens titel, och med nyckeln kategori hittar den bokens kategori.', 'キー「titel」を{使|つか}うと、コードは{本|ほん}のタイトルを{見|み}つけます。'),
  tf('q4', 'inference', 'Om appen har tusen böcker behöver man tusen klasser.', False,
     'Sedan kan man skapa många objekt från samma klass, ett för varje bok.', 'クラスは{一|ひと}つで{十分|じゅうぶん}です。{本|ほん}{一冊|いっさつ}ごとにオブジェクトを{作|つく}ります。'),
  ch('q5', 'inference', 'Varför kan det vara svårt att hitta en bugg?', ['Datorn gör det som står, inte det man menade', 'Datorn visar aldrig felmeddelanden', 'Buggar finns bara i stora appar', 'Koden ändrar sig själv'],
     'Datorn gör precis det som står i koden, även när det inte är det som programmeraren menade.', 'コンピューターはプログラマーの{意図|いと}ではなく、コードに{書|か}かれたとおりに{動|うご}くからです。')])
conv = ('Ni pratar om hur man ordnar saker i grupper och vad man gör när något går fel i en app.',
 ['Har du en samling av något hemma? Hur sorterar du den?', 'Vilka kategorier skulle du använda för att ordna dina böcker eller din musik?',
  'Har du sett ett konstigt felmeddelande i en app? Vad stod det?', 'Vad gör du när något går fel i en app som du behöver?'])
gk(98, 'objekt-klasser-och-buggar', 'Objekt, klasser och buggar', 'オブジェクト、クラス、バグ',
   'Lär dig förklara hur koden beskriver saker med objekt och klasser, hur man hittar och sorterar värden och vad som händer när något går fel.',
   'コードがオブジェクトとクラスを{使|つか}ってものをどう{表|あらわ}すか、{値|あたい}をどう{見|み}つけて{並|なら}べ{替|か}えるか、そして{何|なに}かがうまくいかないときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'datorer'])
