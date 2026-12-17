import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.i-bästa-fall.1', explanation={
    'sv': 'I bästa fall används när man beskriver det bästa som kan hända, ofta för att visa att det kanske inte blir så. ”I bästa fall kommer bussen om tio minuter” betyder att det kan ta längre tid. Uttrycket används ofta tillsammans med i värsta fall när man jämför olika möjligheter.',
    'ja': '「i bästa fall」は、{起|お}こりうるいちばんよいことを{表|あらわ}すときに{使|つか}い、{実際|じっさい}にはそうならないかもしれないことを{示|しめ}すことがよくあります。「i bästa fall kommer bussen om tio minuter（うまくいけば10{分|ぷん}でバスが{来|く}る）」は、もっと{時間|じかん}がかかるかもしれないという{意味|いみ}です。いろいろな{可能性|かのうせい}を{比|くら}べるとき、「i värsta fall（{最悪|さいあく}の{場合|ばあい}）」と{一緒|いっしょ}によく{使|つか}います。'})
fix('s.ljuspunkt.1', explanation={
    'sv': 'En ljuspunkt är något positivt som lyser upp en annars mörk eller jobbig tid, som en liten lampa i mörkret. Det kan vara ett trevligt sms, ett besök eller en solig dag mitt i vintern. Man säger ofta att något var dagens eller veckans ljuspunkt.',
    'ja': '「ljuspunkt（{光|ひかり}の{点|てん}）」は、{暗|くら}い{中|なか}の{小|ちい}さな{明|あか}かりのように、{暗|くら}い・つらい{時期|じき}を{明|あか}るくしてくれるよいことです。うれしいメッセージ、{誰|だれ}かの{訪問|ほうもん}、{冬|ふゆ}の{晴|は}れた{日|ひ}などです。「{今日|きょう}の（{今週|こんしゅう}の）{明|あか}るい{出来事|できごと}だった」とよく{言|い}います。'})
reading = ('Två vänner på kafé', [
 'Ida och hennes bästa vän Lisa sitter på ett kafé. Ida ser ledsen ut. – Det är min pojkvän Simon, säger hon. I lördags var vi på fest, och han flörtade med en annan tjej hela kvällen.',
 '– Tror du att han är otrogen? frågar Lisa. – Jag vet inte. Han säger att han alltid har varit trogen och att de bara pratade om jobbet. Men jag kan inte sluta tänka på det.',
 'Lisa berättar att hon också har det svårt just nu. Hon har letat efter jobb i ett halvår. – Jag avundas alla som har ett jobb att gå till, säger hon. Men jag vill inte ge upp hoppet. I bästa fall får jag svar från ett företag nästa vecka.',
 '– Och i värsta fall? frågar Ida. – I värsta fall får jag skicka fler ansökningar. Det är inte hela världen.',
 'Ida skrattar lite. – Du har rätt. Jag ska prata med Simon i kväll. – Bra, säger Lisa. Det ordnar sig, ska du se. – Tack, säger Ida. Den här stunden med dig är veckans ljuspunkt.'],
 [ch('q1', 'detail', 'Vad gjorde Simon på festen?', ['Han flörtade med en annan tjej', 'Han dansade med Lisa', 'Han gick hem tidigt', 'Han pratade med Idas mamma'],
     'I lördags var vi på fest, och han flörtade med en annan tjej hela kvällen.', 'シモンはパーティーで{一晩中|ひとばんじゅう}、ほかの{女|おんな}の{子|こ}に{気|き}のあるそぶりをしていました。'),
  tf('q2', 'detail', 'Simon säger att han har varit otrogen.', False,
     'Han säger att han alltid har varit trogen och att de bara pratade om jobbet.', 'シモンは、ずっと{浮気|うわき}はしていないと{言|い}っています。'),
  ch('q3', 'usage', 'Vem avundas Lisa?', ['Alla som har ett jobb', 'Ida', 'Simon', 'Alla som har en pojkvän'],
     '– Jag avundas alla som har ett jobb att gå till, säger hon.', 'リサは、{通|かよ}う{仕事|しごと}がある{人|ひと}たちがうらやましいと{言|い}います。'),
  tf('q4', 'inference', 'Lisa tycker att det inte är så farligt om hon inte får jobbet.', True,
     'Det är inte hela världen.', 'リサは、{最悪|さいあく}の{場合|ばあい}でもたいしたことではないと{思|おも}っています。'),
  ch('q5', 'inference', 'Varför säger Lisa ”det ordnar sig”?', ['Hon vill att Ida ska känna sig lugn', 'Hon vill att Ida ska gå hem', 'Hon är arg på Simon', 'Hon har fått ett nytt jobb'],
     'Det ordnar sig, ska du se.', 'リサはイーダを{安心|あんしん}させようとして、「なんとかなるよ」と{言|い}っています。')])
conv = ('Ni pratar om svartsjuka och om att hoppas.',
 ['Är det okej att flörta när man har en pojkvän eller flickvän?', 'Vad säger du till en vän som är ledsen?',
  'Finns det något uttryck på japanska som liknar ”det ordnar sig”?', 'Vad var din ljuspunkt den här veckan?'])
vd(184, 'otrogen-eller-inte', 'Otrogen eller inte?', '{浮気|うわき}？それとも{誤解|ごかい}？',
   'Lär dig prata om oro i ett förhållande, och trösta någon genom att tänka på det bästa och det värsta som kan hända.',
   '{恋愛|れんあい}の{不安|ふあん}について{話|はな}し、{最善|さいぜん}と{最悪|さいあく}の{場合|ばあい}を{考|かんが}えながら{人|ひと}を{励|はげ}ませるようになります。',
   'B1', reading, conv, tags=['känslor', 'relationer', 'vänskap'])
