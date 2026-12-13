import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ansiktsigenkänning.1', defSv='En teknik där en mobil eller en dator känner igen en människas ansikte med kameran, till exempel för att låsa upp mobilen.',
    defJa='スマートフォンやパソコンが、カメラで{人|ひと}の{顔|かお}を{見分|みわ}ける{技術|ぎじゅつ}。たとえばスマートフォンのロックを{解除|かいじょ}するために{使|つか}う。')
fix('s.säkerhetsnyckel.1', defSv='En liten sak som man bär med sig och sätter i datorn eller håller mot mobilen för att visa att det verkligen är man själv som vill komma in.',
    defJa='{持|も}ち{歩|ある}く{小|ちい}さな{道具|どうぐ}。パソコンに{差|さ}したりスマートフォンに{近|ちか}づけたりして、{本当|ほんとう}に{本人|ほんにん}であることを{示|しめ}す。',
    examples=[
    {'sv': 'På jobbet använder hon en säkerhetsnyckel för att komma in i systemet.', 'ja': '{職場|しょくば}では、{彼女|かのじょ}はシステムに{入|はい}るためにセキュリティキーを{使|つか}います。'},
    {'sv': 'Jag har tappat min säkerhetsnyckel och kan inte komma in i kontot.', 'ja': 'セキュリティキーをなくしてしまい、アカウントに{入|はい}れません。'}],
    explanation={
    'sv': 'En säkerhetsnyckel är en fysisk sak som man har med sig, ofta tillsammans med sina andra nycklar. Den fungerar som en extra nyckel till kontot. Även om någon har ditt lösenord kommer hen inte in utan nyckeln. Säkerhetsnycklar är vanliga på arbetsplatser som har höga krav på säkerhet.',
    'ja': 'セキュリティキーは{持|も}ち{歩|ある}く{物|もの}で、よくほかのかぎといっしょに{持|も}っています。アカウントの{追加|ついか}のかぎのような{働|はたら}きをします。{誰|だれ}かがあなたのパスワードを{知|し}っていても、このキーがなければ{入|はい}れません。セキュリティの{要求|ようきゅう}が{高|たか}い{職場|しょくば}でよく{使|つか}われています。'})
fix('s.nätfiske.1', defSv='När någon skickar falska mejl eller sms för att få ens kortnummer eller kod.',
    defJa='カード{番号|ばんごう}やコードを{手|て}に{入|い}れるために、{誰|だれ}かが{偽|にせ}のメールやSMSを{送|おく}ること。',
    examples=[
    {'sv': 'Mejlet med länken var nätfiske.', 'ja': 'リンクのついたそのメールは、フィッシング{詐欺|さぎ}でした。'},
    {'sv': 'Banken skriver på sin webbplats att man ska se upp för nätfiske i sms.', 'ja': '{銀行|ぎんこう}はウェブサイトで、SMSによるフィッシング{詐欺|さぎ}に{気|き}をつけるよう{書|か}いています。'}],
    explanation={
    'sv': 'Nätfiske är när någon skickar falska mejl eller sms som ser ut att komma från en bank, posten eller ett företag. Personen vill att man klickar på en länk och skriver in kortnummer eller koder.',
    'ja': '「nätfiske」は、{銀行|ぎんこう}や{郵便局|ゆうびんきょく}、{会社|かいしゃ}から{来|き}たように{見|み}せかけた{偽|にせ}のメールやSMSを、{誰|だれ}かが{送|おく}ることです。リンクをクリックさせて、カード{番号|ばんごう}やコードを{入力|にゅうりょく}させようとします。'},
    usageNote={
    'sv': 'Samma ord betyder också fiske med nät. Men när man talar om mejl, sms och länkar handlar det alltid om falska meddelanden.',
    'ja': '{同|おな}じ{言葉|ことば}が「{網|あみ}でする{漁|りょう}」も{意味|いみ}します。でも、メールやSMS、リンクの{話|はなし}では、{必|かなら}ず{偽|にせ}のメッセージのこと（{英語|えいご}の「phishing」）です。'})
fix('s.bedragare.1', defSv='En person som ljuger för andra för att få deras pengar.',
    defJa='お{金|かね}を{取|と}るために{人|ひと}にうそをつく{人|ひと}。')
fix('s.bluff-sms.1', defSv='Ett falskt sms som vill få en att till exempel trycka på en länk eller lämna ut en kod.',
    defJa='リンクを{押|お}させたり、コードを{教|おし}えさせたりしようとする{偽|にせ}のSMS。')
fix('s.bluff-sms.1', examples=[
    {'sv': 'Jag fick ett bluff-sms om att jag hade vunnit en ny mobil.', 'ja': '{新|あたら}しいスマートフォンが{当|あ}たったという{詐欺|さぎ}SMSが{届|とど}きました。'}])

reading = ('Ett sms från ”banken”', [
 'Naoko får ett sms från sin ”bank”. Där står det att hennes konto är stängt och att hon måste trycka på en länk i dag. Det låter viktigt, men hon blir misstänksam. Hon har aldrig fått ett sådant sms från banken förut.',
 'Det var ett bluff-sms. Att skicka falska mejl och sms för att få andras koder och kortnummer kallas nätfiske. Bedragare skickar samma meddelande till väldigt många människor för att lura dem. De behöver bara att några få gör som de säger.',
 'Det finns flera varningstecken. Meddelandet säger att man måste göra något snabbt, det har ofta stavfel, och länken leder till en sida som bara ser ut som bankens. Ett riktigt företag ber aldrig om din kod i ett sms eller i ett samtal.',
 'Ibland ringer bedragaren i stället och utger sig för att vara från banken eller polisen. Hen kan låta snäll och säker. Men du ska aldrig lämna ut en kod eller ett lösenord till någon som ringer. Lägg på och ring själv till banken på det nummer som står på bankens webbplats.',
 'Det går också att skydda sig på andra sätt. Om kontot kräver ansiktsigenkänning eller en säkerhetsnyckel, räcker det inte att bedragaren har ditt lösenord. Hen behöver också ditt ansikte eller nyckeln. En säkerhetsnyckel kan inte heller luras av en falsk sida: den fungerar bara på den riktiga webbplatsen.'],
 [ch('q1', 'detail', 'Varför blir Naoko misstänksam?', ['Hon har aldrig fått ett sådant sms från banken förut', 'Meddelandet har ingen länk', 'Hennes konto är tomt', 'Banken ringer henne samma dag'],
     'Hon har aldrig fått ett sådant sms från banken förut.', 'ナオコは、{銀行|ぎんこう}からそんなSMSを{受|う}け{取|と}ったことが{一度|いちど}もなかったので、あやしいと{思|おも}いました。'),
  tf('q2', 'detail', 'Bedragare skickar samma meddelande till bara en eller två personer.', False,
     'Bedragare skickar samma meddelande till väldigt många människor för att lura dem.', '{詐欺師|さぎし}は、{同|おな}じメッセージをとても{多|おお}くの{人|ひと}に{送|おく}ります。'),
  ch('q3', 'usage', 'Vilket uttryck passar? ”Mannen i telefonen … att vara polis, men han är det inte.”', ['utger sig för', 'lämnar ut', 'ringer till', 'litar på'],
     'Ibland ringer bedragaren i stället och utger sig för att vara från banken eller polisen.', '「utge sig för att vara 〜」で「〜になりすます」という{意味|いみ}です。'),
  tf('q4', 'inference', 'Om någon från ”banken” ringer och ber om en kod, är det bäst att lägga på och själv ringa till banken.', True,
     'Lägg på och ring själv till banken på det nummer som står på bankens webbplats.', '{電話|でんわ}を{切|き}って、{銀行|ぎんこう}のウェブサイトにある{番号|ばんごう}に{自分|じぶん}でかけ{直|なお}すのが{安全|あんぜん}です。'),
  ch('q5', 'inference', 'Varför skyddar en säkerhetsnyckel bra mot nätfiske?', ['Den fungerar bara på den riktiga webbplatsen', 'Den skickar ett sms till banken', 'Den byter lösenord varje dag', 'Den känner igen ens ansikte'],
     'En säkerhetsnyckel kan inte heller luras av en falsk sida: den fungerar bara på den riktiga webbplatsen.', 'セキュリティキーは{本物|ほんもの}のウェブサイトでしか{働|はたら}かないので、{偽|にせ}のサイトにだまされません。')])
conv = ('Ni pratar om falska sms, mejl och samtal.',
 ['Har du fått ett bluff-sms eller ett konstigt mejl? Vad stod det i det?', 'Vilka varningstecken brukar du titta efter?',
  'Hur försöker bedragare lura människor i Japan?', 'Vad skulle du säga till en vän som redan har lämnat ut sin kod?'])
gk(240, 'natfiske', 'Nätfiske', 'フィッシング{詐欺|さぎ}',
   'Lär dig känna igen falska sms och samtal, beskriva varningstecknen och förklara hur man kan skydda sitt konto.',
   '{偽|にせ}のSMSや{電話|でんわ}を{見分|みわ}け、{危険|きけん}のサインを{説明|せつめい}し、アカウントを{守|まも}る{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['säkerhet', 'nätet', 'teknik'])
