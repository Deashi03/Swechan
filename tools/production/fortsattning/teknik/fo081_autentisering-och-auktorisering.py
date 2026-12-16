import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.autentisering.1', examples=[
    {'sv': 'Appen använder ditt ansikte för autentisering.', 'ja': 'そのアプリは{本人確認|ほんにんかくにん}にあなたの{顔|かお}を{使|つか}います。'},
    {'sv': 'Banken kräver stark autentisering när man betalar stora belopp.', 'ja': '{銀行|ぎんこう}は、{高額|こうがく}の{支払|しはら}いをするときに{強力|きょうりょく}な{本人確認|ほんにんかくにん}を{求|もと}めます。'}])
fix('s.session.1', examples=[{'sv': 'Parlamentet samlas till en ny session i september.', 'ja': '{議会|ぎかい}は9{月|がつ}に{新|あたら}しい{会期|かいき}を{迎|むか}えます。'}])
fix('s.kapa.1', defSv='Skära av något, till exempel en bräda eller ett rep.', defJa='{板|いた}やロープなどを{切|き}って{短|みじか}くする。')
fix('s.intrång.2',
    examples=[{'sv': 'Det har skett ett intrång i skolans datorer.', 'ja': '{学校|がっこう}のコンピューターに{不正侵入|ふせいしんにゅう}がありました。'},
              {'sv': 'Larmet gick när någon gjorde intrång i lagret i natt.', 'ja': '{昨夜|さくや}、だれかが{倉庫|そうこ}に{侵入|しんにゅう}したとき{警報|けいほう}が{鳴|な}りました。'}],
    explanation={'sv': 'Ett intrång är när någon tar sig in där de inte får vara: i ett hus, på ett område eller i ett datorsystem. Om det gäller datorer säger man också dataintrång, och det är ett brott i Sverige. Man säger göra intrång i något. Ordet används också om att kränka någons rättigheter, till exempel rätten till en bild eller en text.',
                 'ja': '「intrång」は、{入|はい}ってはいけない{場所|ばしょ}に{入|はい}り{込|こ}むことで、{家|いえ}や{区域|くいき}やコンピューターシステムについて{使|つか}います。コンピューターの{場合|ばあい}は「dataintrång（{不正|ふせい}アクセス）」とも{言|い}い、スウェーデンでは{犯罪|はんざい}です。「göra intrång i …（～に{侵入|しんにゅう}する）」と{言|い}います。{写真|しゃしん}や{文章|ぶんしょう}についての{権利|けんり}など、だれかの{権利|けんり}を{侵害|しんがい}することにも{使|つか}われます。'})
fix('s.intrång.1', examples=[{'sv': 'Att använda bilden utan lov är ett intrång i fotografens rätt.', 'ja': '{許可|きょか}なしにその{写真|しゃしん}を{使|つか}うことは、{写真家|しゃしんか}の{権利|けんり}の{侵害|しんがい}です。'},
                             {'sv': 'Företaget fick betala för intrånget.', 'ja': 'その{会社|かいしゃ}は、{権利|けんり}{侵害|しんがい}の{代償|だいしょう}を{払|はら}わなければなりませんでした。'}])
fix('s.administratör.2', defSv='Den som får bestämma allt i en dator, till exempel lägga in nya appar och ändra inställningar för andra användare.',
    defJa='パソコンですべてを{決|き}めることができる{人|ひと}。たとえば、{新|あたら}しいアプリを{入|い}れたり、ほかの{利用者|りようしゃ}の{設定|せってい}を{変|か}えたりできる。')

reading = ('Vem är du, och vad får du göra?', [
 'När man loggar in på skolans system eller på banken händer två olika kontroller. Den första kallas autentisering. Systemet kontrollerar att du verkligen är den du säger att du är. Det kan ske med något du vet, som ett lösenord, något du har, som en kod i mobilen, eller något du är, som ditt ansikte.',
 'Den andra kontrollen kallas auktorisering. När systemet vet vem du är, kontrollerar det vilken behörighet du har. En lärare får ändra betyg, men en elev får bara läsa sina egna. Om du försöker öppna en sida som du inte får se, visar systemet att du inte har åtkomst.',
 'Det är en administratör som bestämmer vem som får göra vad. Administratören kan ge nya användare behörighet och ta bort den när någon slutar. Ju färre som har stor behörighet, desto bättre skyddat är systemet.',
 'Från det att du loggar in tills du loggar ut pågår en session. Under sessionen kommer systemet ihåg vem du är, så att du inte behöver logga in på varje sida. Många banker avslutar sessionen själva efter en stund om du inte gör något. Därför är det viktigt att logga ut, särskilt på en dator som andra också använder.',
 'Om en obehörig får tag i ditt lösenord kan hon eller han kapa ditt konto och låtsas vara du. Det är ett intrång, och dataintrång är ett brott i Sverige. Ett bra skydd är att använda en kod i mobilen utöver lösenordet. Då räcker det inte att någon känner till lösenordet.'],
 [ch('q1', 'detail', 'Vad kontrollerar systemet vid autentisering?', ['Att du är den du säger att du är', 'Vilka betyg du har', 'Hur länge sessionen pågår', 'Vem som är administratör'],
     'Systemet kontrollerar att du verkligen är den du säger att du är.', 'システムは、あなたが{本当|ほんとう}に{本人|ほんにん}であるかどうかを{確|たし}かめます。'),
  tf('q2', 'detail', 'En elev får ändra sina egna betyg.', False,
     'En lärare får ändra betyg, men en elev får bara läsa sina egna.', '{成績|せいせき}を{変|か}えられるのは{先生|せんせい}で、{生徒|せいと}は{自分|じぶん}の{成績|せいせき}を{見|み}るだけです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Jag kommer inte in i mitt konto. Någon har ___ det.”', ['kapat', 'loggat ut', 'lånat', 'köpt'],
     'Om en obehörig får tag i ditt lösenord kan hon eller han kapa ditt konto och låtsas vara du.', 'ほかの{人|ひと}のアカウントを{奪|うば}って{使|つか}うことを「kapa（{乗|の}っ{取|と}る）」と{言|い}います。'),
  tf('q4', 'inference', 'Om man inte loggar ut på en dator som andra använder, kan någon annan komma in i ens konto.', True,
     'Därför är det viktigt att logga ut, särskilt på en dator som andra också använder.', 'ほかの{人|ひと}も{使|つか}うパソコンでは、ログアウトしないとセッションが{残|のこ}り、ほかの{人|ひと}に{使|つか}われるおそれがあります。'),
  ch('q5', 'detail', 'Vem bestämmer vem som får göra vad i systemet?', ['En administratör', 'Varje elev', 'Banken', 'Polisen'],
     'Det är en administratör som bestämmer vem som får göra vad.', 'だれが{何|なに}をしてよいかを{決|き}めるのは{管理者|かんりしゃ}です。')])
conv = ('Ni pratar om hur ni loggar in och skyddar era konton.',
 ['Hur loggar du in på banken och på andra viktiga tjänster?', 'Brukar du logga ut, eller är du alltid inloggad i mobilen?',
  'Har du eller någon du känner fått sitt konto kapat? Vad hände?', 'Vilken behörighet frågar appar oftast om i din mobil? Säger du ja?'])
fo(81, 'autentisering-och-auktorisering', 'Autentisering och auktorisering', '{認証|にんしょう}と{認可|にんか}',
   'Lär dig förklara skillnaden mellan att visa vem man är och att få göra något i ett system, och hur man skyddar sitt konto.',
   'システムで{本人|ほんにん}であることを{示|しめ}すことと、{何|なに}かをする{許可|きょか}を{得|え}ることの{違|ちが}い、そして{自分|じぶん}のアカウントを{守|まも}る{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'säkerhet', 'it'])
