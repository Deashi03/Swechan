import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.stickprov.1',
 examples=[{'sv': 'När man scannar sina varor själv blir det ibland stickprov.', 'ja': '{自分|じぶん}で{商品|しょうひん}をスキャンすると、ときどき{抜|ぬ}き{取|と}り{検査|けんさ}があります。'},
  {'sv': 'Butiken gör stickprov på några kunder varje dag.', 'ja': 'その{店|みせ}では{毎日|まいにち}、{何人|なんにん}かのお{客|きゃく}さんに{抜|ぬ}き{取|と}り{検査|けんさ}をします。'}],
 explanation={
 'sv': 'Ett stickprov är när man kontrollerar bara några få av många, som man väljer utan att ha bestämt i förväg vilka. När man scannar sina varor själv i affären kan det bli stickprov, då personalen scannar om dina varor. I statistik är ett stickprov de personer man väljer ut och frågar.',
 'ja': '「stickprov」は、たくさんの{中|なか}から、{前|まえ}もって{決|き}めずに{選|えら}んだ{少|すこ}しだけを{調|しら}べることです。{店|みせ}で{自分|じぶん}で{商品|しょうひん}をスキャンすると、ときどき{店員|てんいん}がスキャンし{直|なお}す{抜|ぬ}き{取|と}り{検査|けんさ}があります。{統計|とうけい}では、{選|えら}び{出|だ}して{質問|しつもん}する{人|ひと}たち（{標本|ひょうほん}）のことです。'})
fix('s.välja-ut.1',
 examples=[{'sv': 'Läraren väljer ut tjugo bilder till utställningen.', 'ja': '{先生|せんせい}は{展覧会|てんらんかい}のために20{枚|まい}の{写真|しゃしん}を{選|えら}び{出|だ}します。'}],
 frame={'subject': 'Läraren', 'complement': 'bilderna'})
fix('s.misstolka.1', explanation={
 'sv': 'Att misstolka betyder att man tolkar fel, alltså att man tror att något betyder en sak när det betyder något annat. Man kan misstolka ett meddelande, en blick eller ett skämt. Det är vanligt i meddelanden, där man inte hör rösten, och mellan människor från olika kulturer.',
 'ja': '「misstolka」は、{解釈|かいしゃく}を{間違|まちが}える、つまり{実際|じっさい}とは{違|ちが}う{意味|いみ}だと{思|おも}ってしまうことです。メッセージ・{視線|しせん}・{冗談|じょうだん}などを{誤解|ごかい}します。{声|こえ}の{調子|ちょうし}が{聞|き}こえない{書|か}き{言葉|ことば}や、{文化|ぶんか}の{違|ちが}う{人|ひと}どうしでよく{起|お}こります。'})
fix('s.spelteori.1', examples=[
 {'sv': 'Med spelteori kan man förstå varför två butiker sänker sina priser samtidigt.', 'ja': 'ゲーム{理論|りろん}を{使|つか}うと、{二|ふた}つの{店|みせ}がなぜ{同時|どうじ}に{値下|ねさ}げするのかがわかります。'},
 {'sv': 'Inom spelteorin räknar man på vilket val som är bäst för var och en.', 'ja': 'ゲーム{理論|りろん}では、それぞれにとってどの{選択|せんたく}が{最善|さいぜん}かを{計算|けいさん}します。'}])
reading = ('Siffror, chans och modeller', [
 'Sannolikhet handlar om hur stor chansen är att något händer. Om man slår en vanlig tärning är chansen en på sex att få en sexa. Slår man tärningen många gånger får man en sexa i genomsnitt var sjätte gång. Men om man bara slår några gånger kan resultatet bli avvikande, till exempel tre sexor i rad. Det betyder inte att tärningen är fel.',
 'Ofta kan man inte fråga alla i ett land. Då gör man ett stickprov: man väljer ut några tusen personer och frågar dem. Det är viktigt att man väljer ut dem på ett sätt som inte påverkar svaren. Om man bara frågar personer som tränar på ett gym hur mycket svenskar tränar, blir bilden förvrängd.',
 'Även när siffrorna är rätt kan man misstolka dem. En tidning kan överdriva en liten skillnad med en stor rubrik, eller visa en graf där y-axeln inte börjar på noll. Då ser skillnaden större ut än den är. Den som läser statistik bör därför alltid fråga hur siffrorna har tagits fram.',
 'Matematiken används också för att göra modeller av verkligheten. Köteori räknar på köer: hur länge man får vänta och hur många kassor en affär behöver ha öppna. Spelteori studerar hur personer eller företag väljer när resultatet också beror på vad andra väljer, till exempel när två butiker bestämmer sina priser.',
 'En modell är alltid enklare än verkligheten. Den kan ge bra svar, men bara om man vet vad den inte tar med.'],
 [ch('q1', 'detail', 'Hur ofta får man en sexa i genomsnitt med en vanlig tärning?', ['Var sjätte gång', 'Varannan gång', 'Var tredje gång', 'Var tionde gång'],
     'Slår man tärningen många gånger får man en sexa i genomsnitt var sjätte gång.', '{何度|なんど}も{振|ふ}ると、{平均|へいきん}して6{回|かい}に1{回|かい}6が{出|で}ます。'),
  tf('q2', 'inference', 'Tre sexor i rad visar att tärningen är fel.', False,
     'Det betyder inte att tärningen är fel.', '{短|みじか}い{回数|かいすう}では{珍|めずら}しい{結果|けっか}も{出|で}るので、サイコロがおかしいとは{限|かぎ}りません。'),
  ch('q3', 'usage', 'Vad gör man när man gör ett stickprov?', ['Väljer ut några personer och frågar dem', 'Frågar alla i landet', 'Räknar på köer i en affär', 'Slår en tärning många gånger'],
     'Då gör man ett stickprov: man väljer ut några tusen personer och frågar dem.', '{抜|ぬ}き{取|と}り{調査|ちょうさ}では、{数千人|すうせんにん}を{選|えら}び{出|だ}して{質問|しつもん}します。'),
  ch('q4', 'inference', 'Varför blir bilden förvrängd om man bara frågar personer på ett gym?', ['De tränar mer än andra', 'De svarar inte på frågor', 'De är för få', 'De bor inte i Sverige'],
     'Om man bara frågar personer som tränar på ett gym hur mycket svenskar tränar, blir bilden förvrängd.', 'ジムに{来|く}る{人|ひと}は{他|ほか}の{人|ひと}より{多|おお}く{運動|うんどう}しているので、{結果|けっか}がゆがみます。'),
  tf('q5', 'detail', 'Köteori kan visa hur många kassor en affär behöver ha öppna.', True,
     'Köteori räknar på köer: hur länge man får vänta och hur många kassor en affär behöver ha öppna.', '{待|ま}ち{行列|ぎょうれつ}{理論|りろん}は、レジをいくつ{開|あ}けておくべきかを{計算|けいさん}します。')])
conv = ('Ni pratar om statistik i nyheterna och om hur man kan förstå den.',
 ['Har du sett en graf eller en rubrik som överdrev något?', 'Hur skulle du välja ut personer till en undersökning om sömn?',
  'Var i vardagen får du stå i kö, och hur skulle man kunna göra köerna kortare?', 'Har du någon gång misstolkat en siffra i en nyhet?'])
fo(12, 'siffror-som-kan-vilseleda', 'Statistik, urval och modeller', '{統計|とうけい}、{標本|ひょうほん}、モデル',
   'Lär dig förklara hur slump och urval påverkar statistik, varför siffror kan ge en felaktig bild och hur matematiska modeller används i samhället.',
   '{偶然|ぐうぜん}や{標本|ひょうほん}の{選|えら}び{方|かた}が{統計|とうけい}にどう{影響|えいきょう}するか、なぜ{数字|すうじ}が{誤|あやま}ったイメージを{与|あた}えることがあるか、{数学|すうがく}のモデルが{社会|しゃかい}でどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'statistik'])
