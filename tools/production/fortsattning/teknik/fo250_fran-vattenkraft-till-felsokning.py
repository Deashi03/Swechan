import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.fjärrstart.1', explanation={
 'sv': 'I Sverige har många bilar en värmare för motorn, och med fjärrstart kan man sätta på den från köket på morgonen i stället för att gå ut till bilen. Då är både motorn och bilen inuti varma när man ska åka. Ordet används också om andra saker, till exempel en diskmaskin som man kan starta med en app. En fjärrkontroll är själva saken man håller i handen, medan fjärrstart är funktionen.',
 'ja': 'スウェーデンでは{多|おお}くの{車|くるま}にエンジンヒーターがついていて、リモートスタートを{使|つか}えば、{朝|あさ}、{車|くるま}まで{行|い}かずに{台所|だいどころ}からスイッチを{入|い}れられます。そうすると、{出|で}かけるときにはエンジンも{車内|しゃない}も{暖|あたた}まっています。アプリで{動|うご}かせる{食器洗|しょっきあら}い{機|き}など、{車|くるま}{以外|いがい}にも{使|つか}います。「fjärrkontroll（リモコン）」は{手|て}に{持|も}つ{物|もの}で、「fjärrstart」はその{機能|きのう}のことです。'})
fix('s.reparatör.1', defSv='En person som har som yrke att laga saker, till exempel mobiler eller apparater i hemmet.')
reading = ('Elen från älven och felen i köket', [
 'En stor del av elen i Sverige kommer från vattenkraft. De flesta stora vattenkraftverk ligger i norra Sverige, vid de långa älvarna som rinner från fjällen ner till havet.',
 'I älven bygger man en damm, en hög och stark vägg som stänger av vattnet. Bakom dammen blir det en stor sjö, ett vattenmagasin. På våren fylls sjön med vatten från snön som smälter. På vintern, när man behöver mest el, släpper man ut vattnet genom kraftverket, och då blir det el.',
 'Elen går sedan genom ledningar hela vägen till våra hem. En kall morgon kan man använda fjärrstart i mobilen för att sätta på värmaren i bilen redan vid frukosten. Men ibland går något fel. Om en apparat luktar bränt, ska man dra ur kontakten direkt. Om alla lampor i köket slocknar, kan det bero på en kortslutning i en sladd.',
 'Att hitta felet kallas att felsöka. Man drar ur alla sladdar och sätter sedan i en apparat i taget. På så sätt kan man utesluta de apparater som fungerar, tills bara en är kvar.',
 'Många moderna apparater visar en felkod på displayen när något är fel. I bruksanvisningen står det vad koden betyder. Om man inte kan lösa problemet själv, får man ringa en reparatör.'],
 [ch('q1', 'detail', 'Var ligger de flesta stora vattenkraftverk i Sverige?', ['I norra Sverige, vid älvarna', 'I städerna', 'Vid havet i söder', 'Under jorden i Stockholm'],
     'De flesta stora vattenkraftverk ligger i norra Sverige, vid de långa älvarna som rinner från fjällen ner till havet.', '{大|おお}きな{水力発電所|すいりょくはつでんしょ}の{多|おお}くは、スウェーデン{北部|ほくぶ}の{大|おお}きな{川|かわ}のそばにあります。'),
  tf('q2', 'detail', 'Man släpper ut mest vatten genom kraftverket på sommaren.', False,
     'På vintern, när man behöver mest el, släpper man ut vattnet genom kraftverket, och då blir det el.', '{電気|でんき}が{一番|いちばん}{必要|ひつよう}な{冬|ふゆ}に、{水|みず}を{流|なが}して{発電|はつでん}します。'),
  ch('q3', 'usage', 'Vad ska man göra om en apparat luktar bränt?', ['Dra ur kontakten direkt', 'Sätta på den igen', 'Använda fjärrstart', 'Bygga en damm'],
     'Om en apparat luktar bränt, ska man dra ur kontakten direkt.', '{焦|こ}げ{臭|くさ}いときは、すぐにプラグを{抜|ぬ}きます。'),
  tf('q4', 'inference', 'När man felsöker kan man hitta felet genom att prova en apparat i taget.', True,
     'På så sätt kan man utesluta de apparater som fungerar, tills bara en är kvar.', '{一台|いちだい}ずつ{試|ため}すと、{問題|もんだい}のない{機器|きき}を{除外|じょがい}できます。'),
  ch('q5', 'inference', 'Varför är en felkod bra?', ['Den visar vilket fel det är', 'Den gör el av vatten', 'Den stänger av strömmen', 'Den ringer en reparatör'],
     'I bruksanvisningen står det vad koden betyder.', 'エラーコードの{意味|いみ}が{説明書|せつめいしょ}に{書|か}いてあるので、どんなエラーかがわかります。')],
 )
conv = ('Ni pratar om var elen kommer ifrån och vad ni gör när något går sönder.',
 ['Var kommer elen ifrån i ditt land?', 'Har du varit med om en kortslutning eller ett strömavbrott? Vad hände?',
  'Försöker du laga saker själv, eller ringer du en reparatör?', 'Vad tycker du om att bygga dammar i stora älvar?'])
fo(250, 'fran-vattenkraft-till-felsokning', 'Från vattenkraft till felsökning', '{水力発電|すいりょくはつでん}から{故障|こしょう}の{原因探|げんいんさが}しまで',
   'Lär dig förklara hur el görs i ett vattenkraftverk och hur man letar efter felet när en apparat hemma inte fungerar.',
   '{水力発電所|すいりょくはつでんしょ}でどう{電気|でんき}が{作|つく}られるか、そして{家|いえ}の{機器|きき}が{動|うご}かないときにどう{原因|げんいん}を{探|さが}すかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'el', 'energi'])
