import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.uttryck.2', explanation={'sv': 'Uttryck är det som gör att musiken säger något: att den låter glad, arg, lugn eller sorgsen. En musiker kan spela alla toner rätt men utan uttryck, och då låter det tråkigt. Man ger uttryck för en känsla när man visar den.',
    'ja': '「uttryck」は、{音楽|おんがく}が{楽|たの}しそう、{怒|おこ}っている、{穏|おだ}やか、{悲|かな}しいなど、{何|なに}かを{語|かた}るようにするものです。{音楽家|おんがくか}がすべての{音|おと}を{正|ただ}しく{弾|ひ}いても、{表現|ひょうげん}がなければつまらなく{聞|き}こえます。「ge uttryck för ～」は、{気持|きも}ちを{表|あらわ}すことです。'})
fix('s.scennärvaro.1', explanation={'sv': 'Scennärvaro har den som man inte kan sluta titta på när den står på scenen. Det handlar mer om hur man står och tittar och om energi än om svåra steg, och det kan tränas. Utstrålning liknar det, men gäller en person också utanför scenen; scennärvaro gäller bara på scen.',
    'ja': '「scennärvaro」は、{舞台|ぶたい}に{立|た}つと{目|め}が{離|はな}せなくなるような{人|ひと}がもっている{力|ちから}です。{難|むずか}しいステップより、{立|た}ち{方|かた}や{目線|めせん}、エネルギーが{大切|たいせつ}で、{練習|れんしゅう}で{身|み}につけることもできます。「utstrålning（オーラ）」は{似|に}ていますが、{舞台|ぶたい}の{外|そと}の{人|ひと}にも{使|つか}い、「scennärvaro」は{舞台|ぶたい}の{上|うえ}だけのことです。'})
fix('s.klang.1', examples=[{'sv': 'Kyrkan är känd för sin fina klang.', 'ja': 'その{教会|きょうかい}は{響|ひび}きのよさで{知|し}られています。'},
    {'sv': 'Hennes röst har en mörk och varm klang.', 'ja': '{彼女|かのじょ}の{声|こえ}は{暗|くら}く{温|あたた}かい{響|ひび}きをしています。'}])
fix('s.dov.1', explanation={'sv': 'Ett dovt ljud är lågt och mjukt, som om det kom genom en vägg, till exempel stora trummor, åska långt bort eller musik från grannens lägenhet. Motsatsen är ett gällt ljud. Dov kan också betyda svag men tung på andra sätt, som i en dov smärta.',
    'ja': '「dov」な{音|おと}は、{壁|かべ}{越|ご}しに{聞|き}こえるような、{低|ひく}くてやわらかい{音|おと}です。たとえば{大太鼓|おおだいこ}、{遠|とお}くの{雷|かみなり}、{隣|となり}の{部屋|へや}から{聞|き}こえる{音楽|おんがく}などです。{反対|はんたい}は「gäll（{甲高|かんだか}い）」{音|おと}です。「en dov smärta（{鈍|にぶ}い{痛|いた}み）」のように、{弱|よわ}いけれど{重|おも}い{感|かん}じを{表|あらわ}すこともあります。'})
reading = ('Från steg till föreställning', [
 'Lena är koreograf och gör dansen till en ny föreställning i Malmö. Första dagen står hon framför spegeln i ett stort rum med tolv dansare. – Fem, sex, sju, åtta! räknar hon och visar de första stegen.',
 'Svårast är att vara i synk. – Ni ska andas tillsammans, säger Lena. Efter en vecka börjar de byta formation: från en rak linje till två ringar och till sist ett stort V.',
 'Musiken börjar med dova trummor, som låter som en stad långt borta. Sedan kommer ett piano med en ljus och klar klang. Lena pratar mycket om uttryck: dansarna ska visa en stad som vaknar på morgonen, och det ska synas i hela kroppen.',
 'Lena vill ha mer än rätt steg. – Lyssna på musiken! Jag vill se musikalitet, säger hon. När musiken blir starkare ska rörelserna bli större. I slutet kommer ett långt diminuendo, och då ska dansarna röra sig mindre och mindre tills allt är stilla.',
 'På den första föreställningen märker Lena att en ung dansare som aldrig har dansat ensam har fått en enorm scennärvaro. Publiken tittar bara på henne. – Det kan man inte lära ut, säger Lena efteråt. Men man kan våga visa det man har.',
 ], [
  ch('q1', 'detail', 'Vad gör Lena första dagen?', ['Hon räknar och visar de första stegen', 'Hon skriver musiken', 'Hon säljer biljetter', 'Hon spelar piano'],
     '– Fem, sex, sju, åtta! räknar hon och visar de första stegen.', 'カウントを{取|と}って、{最初|さいしょ}のステップを{見|み}せます。'),
  ch('q2', 'usage', 'Vad betyder det att dansarna byter formation?', ['De ställer sig på ett nytt sätt i förhållande till varandra', 'De byter kläder', 'De lär sig nya steg', 'De byter musik'],
     'Efter en vecka börjar de byta formation: från en rak linje till två ringar och till sist ett stort V.', 'ダンサーたちの{並|なら}び{方|かた}（{立|た}ち{位置|いち}）が{変|か}わるという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vad ska dansarna göra när musiken blir svagare i slutet?', ['Röra sig mindre och mindre', 'Hoppa högre', 'Dansa snabbare', 'Sjunga med'],
     'I slutet kommer ett långt diminuendo, och då ska dansarna röra sig mindre och mindre tills allt är stilla.', '{音楽|おんがく}がだんだん{弱|よわ}くなると、ダンサーの{動|うご}きもだんだん{小|ちい}さくなり、{最後|さいご}は{止|と}まります。'),
  tf('q4', 'detail', 'Musiken börjar med ett ljust piano.', False,
     'Musiken börjar med dova trummor, som låter som en stad långt borta.', '{音楽|おんがく}は{低|ひく}くこもった{太鼓|たいこ}の{音|おと}で{始|はじ}まります。'),
  tf('q5', 'inference', 'Lena blev överraskad av den unga dansaren.', True,
     'På den första föreställningen märker Lena att en ung dansare som aldrig har dansat ensam har fått en enorm scennärvaro.', '{一人|ひとり}で{踊|おど}ったことのない{若|わか}いダンサーに、{思|おも}いがけない{存在感|そんざいかん}がありました。'),
 ])
conv = ('Ni pratar om dans, musik och om vad som gör att en dansare syns på scenen.',
 ['Har du lärt dig en dans, till exempel till en låt eller på ett bröllop?', 'Vad är svårast: att komma ihåg stegen eller att vara i synk med andra?', 'Vad tror du ger en dansare scennärvaro?', 'Vilken musik har en klang som du tycker särskilt mycket om?'])
v3(44, 'koreografi-och-scenuttryck', 'Koreografi och scenuttryck', '{振付|ふりつけ}と{舞台|ぶたい}{表現|ひょうげん}',
   'Lär dig tala om hur en dans skapas och övas in, hur musiken låter och vad uttryck, musikalitet och scennärvaro betyder på scenen.',
   'ダンスがどう{作|つく}られ{練習|れんしゅう}されるか、{音楽|おんがく}がどう{聞|き}こえるか、そして{舞台|ぶたい}での{表現|ひょうげん}、{音楽性|おんがくせい}、{存在感|そんざいかん}とは{何|なに}かを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['dans', 'musik', 'fritid'])
