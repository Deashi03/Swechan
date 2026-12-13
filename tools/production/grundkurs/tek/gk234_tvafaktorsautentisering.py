import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.lösenordshanterare.1', defSv='En app som sparar alla ens lösenord på ett säkert ställe, så att man bara behöver komma ihåg ett enda lösenord.',
    defJa='すべてのパスワードを{安全|あんぜん}な{場所|ばしょ}に{保存|ほぞん}して、パスワードを{一|ひと}つだけ{覚|おぼ}えればよいようにするアプリ。',
    explanation={
    'sv': 'En lösenordshanterare kommer ihåg dina lösenord åt dig. Du låser den med ett enda starkt lösenord, som du måste komma ihåg själv. Appen kan också hitta på nya, långa lösenord som ingen kan gissa. Många mobiler och datorer har redan en lösenordshanterare.',
    'ja': '「lösenordshanterare」は、あなたの{代|か}わりにパスワードを{覚|おぼ}えておいてくれるものです。{自分|じぶん}で{覚|おぼ}えておく{強|つよ}いパスワード{一|ひと}つで、これにかぎをかけます。{誰|だれ}にも{当|あ}てられない{長|なが}い{新|あたら}しいパスワードを{作|つく}ってくれる{機能|きのう}もあります。{多|おお}くのスマートフォンやパソコンには、はじめからパスワード{管理|かんり}の{機能|きのう}が{入|はい}っています。'})
fix('s.tvåfaktorsautentisering.1', examples=[
    {'sv': 'Slå på tvåfaktorsautentisering på alla viktiga konton.', 'ja': '{大切|たいせつ}なアカウントには、すべて{二要素認証|にようそにんしょう}を{設定|せってい}してください。'},
    {'sv': 'Banken kräver tvåfaktorsautentisering när man går in på sitt konto.', 'ja': '{銀行|ぎんこう}は、{口座|こうざ}にログインするときに{二要素認証|にようそにんしょう}を{求|もと}めます。'}],
    explanation={
    'sv': 'Med tvåfaktorsautentisering räcker det inte att någon har ditt lösenord. Man behöver också något annat, till exempel en kod i mobilen, sitt finger eller en säkerhetsnyckel. När man visar vem man är med en app i mobilen och en egen kod använder man också två faktorer: mobilen och koden.',
    'ja': '{二要素認証|にようそにんしょう}では、{誰|だれ}かがあなたのパスワードを{知|し}っていても、それだけでは{入|はい}れません。スマートフォンに{届|とど}くコード、{指紋|しもん}、セキュリティキーなど、もう{一|ひと}つ{別|べつ}のものが{必要|ひつよう}です。スマートフォンのアプリと{自分|じぶん}のコードで{本人|ほんにん}であることを{示|しめ}すときも、スマートフォンとコードという{二|ふた}つの{要素|ようそ}を{使|つか}っています。'})
fix('s.inloggningsförsök.1', examples=[{'sv': 'Efter tre inloggningsförsök med fel lösenord låstes kontot.', 'ja': '{間違|まちが}ったパスワードで{三回|さんかい}ログインしようとしたあと、アカウントはロックされました。'}])
fix('s.legitimera-sig.1', examples=[
    {'sv': 'Man måste legitimera sig med BankID.', 'ja': 'バンクIDで{本人|ほんにん}{確認|かくにん}しなければなりません。'},
    {'sv': 'Du behöver legitimera dig när du hämtar ett brev på posten.', 'ja': '{郵便局|ゆうびんきょく}で{手紙|てがみ}を{受|う}け{取|と}るときは、{本人確認|ほんにんかくにん}が{必要|ひつよう}です。'}],
    explanation={
    'sv': 'Att legitimera sig betyder att man visar vem man är, till exempel med ett kort med bild eller BankID. Man måste legitimera sig när man hämtar medicin, öppnar ett bankkonto eller betalar på nätet.',
    'ja': '「legitimera sig」は、{写真|しゃしん}つきのカードやバンクIDなどで{自分|じぶん}が{誰|だれ}かを{示|しめ}すことです。{薬|くすり}の{受|う}け{取|と}り、{銀行口座|ぎんこうこうざ}の{開設|かいせつ}、ネットでの{支払|しはら}いのときに{必要|ひつよう}です。'})
fix('s.skanna.1', examples=[{'sv': 'Skanna biljetten vid grinden.', 'ja': 'ゲートでチケットをスキャンしてください。'}])

reading = ('Mer än ett lösenord', [
 'Ett starkt lösenord är långt och svårt att gissa. Många webbplatser kräver att det har både versaler och gemener, alltså stora och små bokstäver, och minst en siffra och ett specialtecken, till exempel ett utropstecken. Men det är svårt att komma ihåg många sådana lösenord. Därför använder många en lösenordshanterare, en app som sparar alla lösenord på ett säkert ställe.',
 'Ett lösenord räcker ändå inte alltid. Med tvåfaktorsautentisering måste man visa vem man är på två olika sätt: med något man vet, som ett lösenord, och med något man har, som sin mobil. Efter lösenordet får man till exempel en engångskod i ett sms. Koden fungerar bara en gång och bara några minuter. Även om någon har ditt lösenord kommer hen alltså inte in.',
 'I Sverige legitimerar sig de flesta med BankID. När man ska gå in på en webbplats i datorn visas ofta en QR-kod på skärmen. Man skannar den med appen BankID i mobilen och skriver sin egen kod. Då vet webbplatsen att det verkligen är man själv.',
 'Om någon försöker komma in i ditt konto kan du få ett meddelande om ett inloggningsförsök. Har du inte själv försökt komma in, ska du byta lösenord direkt. Och legitimera dig aldrig med BankID för att någon okänd ringer och ber dig om det.'],
 [ch('q1', 'detail', 'Vad är en gemen?', ['En liten bokstav', 'En stor bokstav', 'En siffra', 'Ett utropstecken'],
     'Många webbplatser kräver att det har både versaler och gemener, alltså stora och små bokstäver, och minst en siffra och ett specialtecken, till exempel ett utropstecken.', '「gemen」は{小文字|こもじ}、「versal」は{大文字|おおもじ}のことです。'),
  tf('q2', 'detail', 'En engångskod kan användas många gånger.', False,
     'Koden fungerar bara en gång och bara några minuter.', 'ワンタイムパスワードは{一度|いちど}だけ、{数分間|すうふんかん}しか{使|つか}えません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Öppna appen och … QR-koden på skärmen.”', ['skanna', 'spara', 'knäck', 'kryptera'],
     'Man skannar den med appen BankID i mobilen och skriver sin egen kod.', 'QRコードはスマホで「skanna（スキャンする・{読|よ}み{取|と}る）」します。'),
  tf('q4', 'inference', 'Med tvåfaktorsautentisering kan en person som bara har ditt lösenord inte komma in i ditt konto.', True,
     'Även om någon har ditt lösenord kommer hen alltså inte in.', 'パスワードだけでなく、スマホなどもう{一|ひと}つの{要素|ようそ}が{必要|ひつよう}なので、パスワードを{知|し}っているだけでは{入|はい}れません。'),
  ch('q5', 'inference', 'Vad ska du göra om du får ett meddelande om ett inloggningsförsök som du inte själv har gjort?', ['Byta lösenord direkt', 'Legitimera dig med BankID', 'Skicka koden till banken', 'Vänta och se'],
     'Har du inte själv försökt komma in, ska du byta lösenord direkt.', '{自分|じぶん}でログインしようとしていないなら、すぐにパスワードを{変更|へんこう}するべきです。')])
conv = ('Ni pratar om lösenord och om att visa vem man är på nätet.',
 ['Hur kommer du ihåg alla dina lösenord?', 'Vilka konton har du tvåfaktorsautentisering på?',
  'Hur visar man vem man är på nätet i Japan? Finns det något som liknar BankID?', 'Vad skulle du göra om någon ringde och bad dig legitimera dig?'])
gk(234, 'tvafaktorsautentisering', 'Tvåfaktorsautentisering', '{二要素認証|にようそにんしょう}',
   'Lär dig förklara vad som gör ett lösenord starkt och hur man visar vem man är på nätet på mer än ett sätt.',
   '{強|つよ}いパスワードの{条件|じょうけん}と、{複数|ふくすう}の{方法|ほうほう}でネット{上|じょう}の{本人確認|ほんにんかくにん}をするしくみを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['säkerhet', 'nätet', 'teknik'])
