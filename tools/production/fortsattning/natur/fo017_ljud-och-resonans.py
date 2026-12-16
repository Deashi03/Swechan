import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.infraljud.1',
 examples=[{'sv': 'Stora valar använder infraljud för att nå varandra över långa avstånd.', 'ja': '{大|おお}きなクジラは、{遠|とお}く{離|はな}れた{仲間|なかま}に{届|とど}くよう{超低周波音|ちょうていしゅうはおん}を{使|つか}います。'},
  {'sv': 'Infraljud kan komma från stora maskiner och från starka vindar.', 'ja': '{超低周波音|ちょうていしゅうはおん}は、{大|おお}きな{機械|きかい}や{強|つよ}い{風|かぜ}から{出|で}ることがあります。'}],
 explanation={
 'sv': 'Infraljud har en frekvens under ungefär 20 hertz, alltså lägre än vad örat kan uppfatta. Det kan komma från starka vindar, från vågor på havet och från stora maskiner. Vissa djur, som stora valar, använder infraljud. Motsatsen är ultraljud, som har för hög frekvens för att vi ska höra det.',
 'ja': '{超低周波音|ちょうていしゅうはおん}は、およそ20ヘルツより{低|ひく}い、{耳|みみ}では{聞|き}き{取|と}れない{音|おと}です。{強|つよ}い{風|かぜ}、{海|うみ}の{波|なみ}、{大|おお}きな{機械|きかい}などから{出|で}ることがあります。{大|おお}きなクジラなど、{超低周波音|ちょうていしゅうはおん}を{使|つか}う{動物|どうぶつ}もいます。{反対|はんたい}は{超音波|ちょうおんぱ}で、{振動数|しんどうすう}が{高|たか}すぎて{聞|き}こえない{音|おと}です。'})
fix('s.egenfrekvens.1',
 examples=[{'sv': 'En gunga svänger fram och tillbaka ungefär var tredje sekund; det är dess egenfrekvens.', 'ja': 'ぶらんこはおよそ3{秒|びょう}に1{回|かい}{往復|おうふく}し、それがぶらんこの{固有振動数|こゆうしんどうすう}です。'},
  {'sv': 'Varje bro har en egenfrekvens som man måste känna till när man bygger den.', 'ja': 'どの{橋|はし}にも、{建|た}てるときに{知|し}っておくべき{固有振動数|こゆうしんどうすう}があります。'}],
 explanation={
 'sv': 'Allt som kan svänga, till exempel en gunga, en bro eller ett högt hus, har en eller flera egenfrekvenser. Det är den takt som saken svänger i av sig själv. Man räknar ut egenfrekvenser med egenvärden. Det är viktigt att en bro inte svänger mycket när människor eller vind påverkar den.',
 'ja': 'ぶらんこ、{橋|はし}、{高|たか}い{建物|たてもの}など、{揺|ゆ}れることのできるものには、{一|ひと}つまたは{複数|ふくすう}の{固有振動数|こゆうしんどうすう}があります。それは、そのものが{自然|しぜん}に{揺|ゆ}れる{速|はや}さです。{固有振動数|こゆうしんどうすう}は{固有値|こゆうち}を{使|つか}って{計算|けいさん}します。{人|ひと}や{風|かぜ}の{力|ちから}で{橋|はし}が{大|おお}きく{揺|ゆ}れないようにするために{大切|たいせつ}です。'})
fix('s.resonans.1',
 defSv='När något börjar svänga mer och mer, eftersom det får små knuffar i samma takt som dess egenfrekvens.',
 defJa='{固有振動数|こゆうしんどうすう}と{同|おな}じ{速|はや}さで{小|ちい}さな{力|ちから}を{受|う}けるため、ものの{揺|ゆ}れがどんどん{大|おお}きくなること。')
fix('s.förstärka.1',
 examples=[{'sv': 'Stenväggarna förstärker ljudet i kyrkan.', 'ja': '{石|いし}の{壁|かべ}が、{教会|きょうかい}の{中|なか}の{音|おと}を{強|つよ}めます。'},
  {'sv': 'Vi måste förstärka taket före vintern.', 'ja': '{冬|ふゆ}の{前|まえ}に{屋根|やね}を{補強|ほきょう}しなければなりません。'}],
 explanation={
 'sv': 'Att förstärka betyder att göra något starkare. Man kan förstärka en vägg, en känsla eller en effekt. I fysik säger man ofta att något förstärker ett ljud eller en rörelse, alltså gör det större. Om man bara vill säga att något blir starkare av sig självt, säger man att det ökar.',
 'ja': '「förstärka」は{何|なに}かを{強|つよ}くすることです。{壁|かべ}、{気持|きも}ち、{効果|こうか}などを{強|つよ}めるときに{使|つか}います。{物理|ぶつり}では、{何|なに}かが{音|おと}や{動|うご}きを「{強|つよ}める」、つまり{大|おお}きくする、とよく{言|い}います。{何|なに}かがひとりでに{強|つよ}くなるだけなら、「öka（{増|ふ}える）」と{言|い}います。'})
fix('s.resonanslåda.1', explanation={
 'sv': 'En stämgaffel eller en sträng ensam sätter bara lite luft i rörelse, så ljudet blir svagt. En resonanslåda svänger med och sätter mycket mer luft i rörelse. Därför har till exempel ett piano en stor skiva av trä som svänger med. I skolan står stämgafflar ofta på en liten resonanslåda.',
 'ja': '{音叉|おんさ}や{弦|げん}だけでは、{少|すこ}しの{空気|くうき}しか{動|うご}かせないので、{音|おと}は{弱|よわ}くなります。{共鳴箱|きょうめいばこ}はいっしょに{振動|しんどう}して、ずっと{多|おお}くの{空気|くうき}を{動|うご}かします。だから、たとえばピアノには、いっしょに{振動|しんどう}する{大|おお}きな{木|き}の{板|いた}があるのです。{学校|がっこう}では、{音叉|おんさ}はよく{小|ちい}さな{共鳴箱|きょうめいばこ}の{上|うえ}に{立|た}っています。'})
fix('s.sträng-noun.1', explanation={
 'sv': 'Strängar finns till exempel i pianon. Tonhöjden beror på hur lång och tjock strängen är och hur hårt den sitter. En kort och tunn sträng som sitter hårt svänger snabbt och låter ljust. Det finns också ett adjektiv sträng, som betyder hård, till exempel en sträng lärare.',
 'ja': '{弦|げん}は、たとえばピアノの{中|なか}にあります。{音|おと}の{高|たか}さは、{弦|げん}の{長|なが}さと{太|ふと}さ、そしてどれだけ{強|つよ}く{張|は}られているかで{決|き}まります。{短|みじか}くて{細|ほそ}く、{強|つよ}く{張|は}られた{弦|げん}は{速|はや}く{振動|しんどう}し、{高|たか}い{音|おと}になります。「{厳|きび}しい」という{意味|いみ}の{形容詞|けいようし}「sträng」もあり、たとえば「en sträng lärare（{厳|きび}しい{先生|せんせい}）」と{言|い}います。'})
reading = ('Svängningar som växer', [
 'Ljud är svängningar som går genom luften. Antalet svängningar per sekund kallas frekvens. Människor hör ljud från ungefär 20 till 20 000 hertz. Ljud med högre frekvens kallas ultraljud, och ljud med lägre frekvens kallas infraljud. Hundar kan höra ultraljud, och stora valar använder infraljud.',
 'Allt som kan svänga har en egenfrekvens, alltså en takt som det helst svänger i. Det gäller en gunga, en bro och en sträng i ett piano. En stämgaffel är gjord för att svänga med en enda bestämd frekvens, ofta 440 hertz.',
 'Om något får små knuffar i samma takt som sin egenfrekvens, blir svängningen större och större. Det kallas resonans. Ett barn på en gunga kommer högre och högre om man knuffar i rätt ögonblick. Om man slår på en stämgaffel kan en annan stämgaffel med samma frekvens börja låta av sig själv.',
 'Resonans kan förstärka ljud. En stämgaffel ensam hörs nästan inte. Men om man ställer den på en resonanslåda av trä, svänger lådan med och sätter mer luft i rörelse. Då hör alla i rummet tonen.',
 'Resonans kan också vara farligt. Därför går soldater inte i takt över en bro. I hus vill man i stället stoppa ljud. Med god ljudisolering i väggar och golv hör man inte grannarna. Tunga och tjocka material fungerar bäst, eftersom de inte börjar svänga så lätt.'],
 [ch('q1', 'detail', 'Vad kallas ljud med så låg frekvens att människor inte hör det?', ['Infraljud', 'Ultraljud', 'Resonans', 'Egenfrekvens'],
     'Ljud med högre frekvens kallas ultraljud, och ljud med lägre frekvens kallas infraljud.', '{人|ひと}に{聞|き}こえないほど{低|ひく}い{音|おと}は「infraljud（{超低周波音|ちょうていしゅうはおん}）」です。'),
  tf('q2', 'detail', 'En stämgaffel låter starkare när den står på en resonanslåda.', True,
     'Men om man ställer den på en resonanslåda av trä, svänger lådan med och sätter mer luft i rörelse.', '{共鳴箱|きょうめいばこ}がいっしょに{振動|しんどう}して、より{多|おお}くの{空気|くうき}を{動|うご}かすからです。'),
  ch('q3', 'inference', 'Varför kommer barnet på gungan högre och högre?', ['Man knuffar i samma takt som gungans egenfrekvens', 'Gungan blir lättare', 'Barnet blir tyngre', 'Gungan har en resonanslåda'],
     'Om något får små knuffar i samma takt som sin egenfrekvens, blir svängningen större och större.', 'ぶらんこの{固有振動数|こゆうしんどうすう}と{同|おな}じリズムで{押|お}すので、{共振|きょうしん}が{起|お}こり、{揺|ゆ}れが{大|おお}きくなります。'),
  ch('q4', 'usage', 'Vilket uttryck betyder att alla rör sig samtidigt efter samma rytm?', ['I takt', 'I rörelse', 'Av sig själv', 'I rätt ögonblick'],
     'Därför går soldater inte i takt över en bro.', '「i takt」は、{全員|ぜんいん}が{同|おな}じリズムで{同時|どうじ}に{動|うご}くことです。'),
  tf('q5', 'inference', 'Lätta och tunna väggar ger den bästa ljudisoleringen.', False,
     'Tunga och tjocka material fungerar bäst, eftersom de inte börjar svänga så lätt.', '{防音|ぼうおん}には、{重|おも}くて{厚|あつ}い{材料|ざいりょう}がいちばん{効果的|こうかてき}です。')])
conv = ('Ni pratar om ljud, svängningar och resonans i vardagen.',
 ['Har du hört något börja skaka eller låta av sig själv, till exempel ett fönster när en lastbil kör förbi?', 'Hur bra är ljudisoleringen där du bor?',
  'Spelar du något instrument med strängar? Hur ändrar man tonen?', 'Varför tror du att det är farligt om en bro börjar svänga mycket?'])
fo(17, 'ljud-och-resonans', 'Ljud och resonans', '{音|おと}と{共振|きょうしん}',
   'Lär dig förklara vad egenfrekvens och resonans är, hur resonans kan göra ett ljud starkare och varför man ibland vill stoppa svängningar.',
   '{固有振動数|こゆうしんどうすう}と{共振|きょうしん}とは{何|なに}か、{共振|きょうしん}で{音|おと}がどう{大|おお}きくなるか、そしてなぜ{振動|しんどう}を{止|と}めたい{場合|ばあい}があるのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'fysik', 'ljud'])
