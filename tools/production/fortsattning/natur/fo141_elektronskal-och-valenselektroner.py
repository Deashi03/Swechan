import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kärnkraft.1', defSv='En sorts energi som man gör mycket el av, och som efteråt lämnar farliga ämnen som man måste ta hand om i mycket lång tid.',
 defJa='{大量|たいりょう}の{電気|でんき}を{作|つく}れるが、そのあと{非常|ひじょう}に{長|なが}い{間|あいだ}{管理|かんり}しなければならない{危険|きけん}な{物質|ぶっしつ}が{残|のこ}るエネルギー。')
fix('s.spårämne.1', explanation={
 'sv': 'Ett spårämne är ett ämne som man kan följa med en kamera eller en mätare. På sjukhus får patienter ibland ett radioaktivt spårämne i blodet. Med en särskild kamera ser man sedan var i kroppen ämnet samlas, till exempel i en tumör. Man väljer isotoper med kort halveringstid, så att ämnet snabbt slutar vara radioaktivt.',
 'ja': '「spårämne（トレーサー）」は、カメラや{測定器|そくていき}で{動|うご}きを{追|お}える{物質|ぶっしつ}です。{病院|びょういん}では、{放射性|ほうしゃせい}のトレーサーを{血液|けつえき}に{入|い}れることがあります。{特別|とくべつ}なカメラで、{体|からだ}のどこに{物質|ぶっしつ}が{集|あつ}まるか、たとえば{腫瘍|しゅよう}などがわかります。{放射能|ほうしゃのう}がすぐになくなるよう、{半減期|はんげんき}の{短|みじか}い{同位体|どういたい}が{選|えら}ばれます。'})
fix('s.stråldos.1', defSv='Hur mycket energi från radioaktiva ämnen eller röntgen som en människa har tagit emot.',
 explanation={
 'sv': 'Stråldosen säger hur mycket sådan energi kroppen har tagit emot. Alla får en liten stråldos varje år från marken och luften omkring oss. En röntgenbild eller en lång flygresa ger lite extra. Personal som arbetar med röntgen eller radioaktiva ämnen bär en liten mätare, så att man vet att deras stråldos inte blir för hög.',
 'ja': '「stråldos（{被曝線量|ひばくせんりょう}）」は、{体|からだ}がどれだけの{放射線|ほうしゃせん}を{受|う}けたかを{示|しめ}します。{誰|だれ}でも{毎年|まいとし}、まわりの{地面|じめん}や{空気|くうき}から{少|すこ}しの{放射線|ほうしゃせん}を{受|う}けています。レントゲン{撮影|さつえい}や{長|なが}い{飛行機|ひこうき}の{旅|たび}では、それが{少|すこ}し{増|ふ}えます。レントゲンや{放射性物質|ほうしゃせいぶっしつ}を{扱|あつか}う{仕事|しごと}の{人|ひと}は、{線量|せんりょう}が{高|たか}くなりすぎないように{小|ちい}さな{測定器|そくていき}を{身|み}につけています。'})
fix('s.avge.2', explanation={
 'sv': 'I kemi säger man att en atom avger en elektron när den ger bort den till en annan atom. Metaller avger gärna sina valenselektroner, eftersom de då får ett fullt skal längst ut. När en atom har avgett en elektron har den fler protoner än elektroner och får en positiv laddning. Ordet används också om att släppa ut gas, värme eller lukt.',
 'ja': '{化学|かがく}では、{原子|げんし}が{電子|でんし}をほかの{原子|げんし}に{渡|わた}すことを「avge」と{言|い}います。{金属|きんぞく}は{価電子|かでんし}を{放出|ほうしゅつ}しやすい{性質|せいしつ}があります。そうすると、いちばん{外側|そとがわ}の{電子殻|でんしかく}が{満|み}たされた{状態|じょうたい}になるからです。{電子|でんし}を{放出|ほうしゅつ}した{原子|げんし}は、{陽子|ようし}が{電子|でんし}より{多|おお}くなり、プラスの{電荷|でんか}をもつようになります。この{言葉|ことば}は、ガスや{熱|ねつ}、においを{出|だ}すという{意味|いみ}でも{使|つか}います。'})
reading = ('Elektroner i skal och en kärna med energi', [
 'En atom har en liten kärna i mitten och elektroner runt omkring. Elektronerna ligger i lager som kallas elektronskal. Skalet närmast kärnan kan rymma två elektroner, och nästa skal kan rymma åtta. Hur elektronerna är fördelade kallas elektronkonfiguration. Natrium har till exempel elektronkonfigurationen 2, 8, 1.',
 'Varje skal hör till en bestämd energinivå. Elektroner långt från kärnan har mer energi och sitter inte lika hårt fast som elektroner nära kärnan.',
 'Elektronerna i skalet längst ut kallas valenselektroner. Det är de som bestämmer hur atomen reagerar. Atomer som har ett fullt skal längst ut, som ädelgaserna, reagerar nästan aldrig. Natrium avger gärna sin enda valenselektron, och klor tar gärna upp en. Då får båda ett fullt skal.',
 'Kemiska reaktioner handlar alltså om elektronerna. Men i kärnkraft kommer energin från atomkärnan. När tunga kärnor delas, frigörs mycket mer energi än i en kemisk reaktion.',
 'Radioaktiva isotoper kan också hjälpa oss. På sjukhus används de som spårämne, för att se var ett ämne samlas i kroppen. Man väljer isotoper som snabbt försvinner, så att patientens stråldos blir låg.'],
 [ch('q1', 'detail', 'Hur många elektroner kan skalet närmast kärnan rymma?', ['Två', 'Åtta', 'En', 'Elva'],
     'Skalet närmast kärnan kan rymma två elektroner, och nästa skal kan rymma åtta.', 'いちばん{内側|うちがわ}の{殻|かく}には{電子|でんし}が2{個|こ}{入|はい}ります。'),
  ch('q2', 'usage', 'Vad kallas elektronerna i skalet längst ut?', ['Valenselektroner', 'Spårämnen', 'Energinivåer', 'Fulla skal'],
     'Elektronerna i skalet längst ut kallas valenselektroner.', 'いちばん{外側|そとがわ}の{殻|かく}の{電子|でんし}は「valenselektron（{価電子|かでんし}）」です。'),
  tf('q3', 'inference', 'Ädelgaserna reagerar sällan eftersom de har ett fullt skal längst ut.', True,
     'Atomer som har ett fullt skal längst ut, som ädelgaserna, reagerar nästan aldrig.', '{貴|き}ガスはいちばん{外側|そとがわ}が{閉殻|へいかく}なので、ほとんど{反応|はんのう}しません。'),
  tf('q4', 'detail', 'I kärnkraft kommer energin från elektronerna.', False,
     'Men i kärnkraft kommer energin från atomkärnan.', '{原子力|げんしりょく}のエネルギーは{原子核|げんしかく}から{来|き}ます。'),
  ch('q5', 'inference', 'Varför väljer man isotoper som snabbt försvinner på sjukhus?', ['Så att stråldosen blir låg', 'Så att de syns bättre', 'Så att de blir tyngre', 'Så att de får fler elektroner'],
     'Man väljer isotoper som snabbt försvinner, så att patientens stråldos blir låg.', '{患者|かんじゃ}が{受|う}ける{放射線|ほうしゃせん}の{量|りょう}を{少|すく}なくするためです。')])
conv = ('Ni pratar om atomer, energi och kärnkraft.',
 ['Hur får Japan och Sverige sin el i dag?', 'Vad tycker du om kärnkraft? Vilka fördelar och nackdelar ser du?',
  'Har du gjort en undersökning på sjukhus där man använde röntgen eller något liknande?', 'Varför tror du att det är viktigt att veta hur elektronerna sitter i en atom?'])
fo(141, 'elektronskal-och-valenselektroner', 'Elektronskal och valenselektroner', '{電子殻|でんしかく}と{価電子|かでんし}',
   'Lär dig förklara hur elektronerna är ordnade i en atom, varför valenselektronerna styr kemiska reaktioner och var energin i kärnkraft kommer ifrån.',
   '{原子|げんし}の{中|なか}で{電子|でんし}がどのように{並|なら}んでいるか、なぜ{価電子|かでんし}が{化学反応|かがくはんのう}を{決|き}めるのか、そして{原子力|げんしりょく}のエネルギーがどこから{来|く}るのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'kemi', 'atomer'])
