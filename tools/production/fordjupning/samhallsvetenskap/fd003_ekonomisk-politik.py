import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.finanspolitik.1', explanation={
    'sv': 'Finanspolitik handlar om statens pengar: hur mycket skatt man tar in och vad pengarna används till. I en lågkonjunktur kan staten sänka skatter eller använda mer pengar för att få fart på ekonomin. I Sverige är det regeringen och riksdagen som bestämmer finanspolitiken genom statsbudgeten.',
    'ja': '「finanspolitik（{財政政策|ざいせいせいさく}）」は{国|くに}のお{金|かね}についての{政策|せいさく}です。どれだけ{税金|ぜいきん}を{集|あつ}め、そのお{金|かね}を{何|なに}に{使|つか}うかを{決|き}めます。{不景気|ふけいき}のときは、{税金|ぜいきん}を{下|さ}げたり、もっとお{金|かね}を{使|つか}ったりして{経済|けいざい}を{元気|げんき}にすることができます。スウェーデンでは{政府|せいふ}と{国会|こっかい}が{国家予算|こっかよさん}を{通|つう}じて{財政政策|ざいせいせいさく}を{決|き}めます。'})
fix('s.skattesänkning.1', examples=[
    {'sv': 'Partiet lovar skattesänkningar för dem som har pension.', 'ja': 'その{政党|せいとう}は{年金|ねんきん}を{受|う}け{取|と}っている{人|ひと}への{減税|げんぜい}を{約束|やくそく}しています。'}])
fix('s.Riksbanken.1', defSv='Sveriges centralbank, som ger ut landets pengar och bestämmer styrräntan.',
    defJa='スウェーデンの{中央銀行|ちゅうおうぎんこう}。{国|くに}のお{金|かね}を{発行|はっこう}し、{政策金利|せいさくきんり}を{決|き}める。',
    examples=[{'sv': 'Riksbanken bestämmer vilka pengar som gäller i Sverige.', 'ja': 'スウェーデンでどのお{金|かね}が{使|つか}えるかは、スウェーデン{国立|こくりつ}{銀行|ぎんこう}が{決|き}めます。'}])
reading = ('Vem styr ekonomin?', [
 'Den ekonomiska politiken i Sverige har två delar. Finanspolitiken handlar om skatter och statens utgifter, och den bestäms av regeringen och riksdagen. Den andra delen handlar om räntor och priser, och den bestäms av Riksbanken.',
 'Varje höst lämnar finansministern ett förslag till statsbudget. Där står hur mycket staten ska få in i skatt och vad pengarna ska användas till. I en lågkonjunktur kan regeringen stimulera ekonomin, till exempel med skattesänkningar eller subventioner till företag. Då kan det bli ett budgetunderskott, och statsskulden växer.',
 'Efter krisen i början av 1990-talet hade Sverige en mycket stor statsskuld. Då sparade staten under flera år, och riksdagen bestämde regler för att statens budget inte ska få stora underskott år efter år.',
 'Riksbanken arbetar för att hålla priserna stabila. Regeringen får inte bestämma över Riksbanken. Riksbanken har ett inflationsmål på två procent. Om inflationen blir mycket högre än målet höjer Riksbanken styrräntan. Då blir det dyrare att låna, människor köper mindre och priserna stiger långsammare. Om priserna i stället börjar sjunka är det också dåligt för ekonomin, och då kan Riksbanken sänka styrräntan.',
 'Priserna i Sverige påverkas också av handeln med andra länder. Många varor kommer till Göteborgs hamn med containerfartyg, och på kött, frukt och grönsaker ska det stå vilket ursprungsland varan har. För några år sedan fick många leveranskedjor i världen problem. Varor blev försenade och dyrare, och det var en av orsakerna till att inflationen steg.'],
 [ch('q1', 'detail', 'Vem bestämmer styrräntan i Sverige?', ['Riksbanken', 'Regeringen', 'Riksdagen', 'Finansministern'],
     'Om inflationen blir mycket högre än målet höjer Riksbanken styrräntan.', '{政策金利|せいさくきんり}を{決|き}めるのはスウェーデン{国立|こくりつ}{銀行|ぎんこう}です。'),
  ch('q2', 'usage', 'Vilket ord passar? Regeringen sänker skatten för att … ekonomin.', ['stimulera', 'subventionera', 'låna', 'spara'],
     'I en lågkonjunktur kan regeringen stimulera ekonomin, till exempel med skattesänkningar eller subventioner till företag.', '{不景気|ふけいき}のとき、{政府|せいふ}は{減税|げんぜい}などで{経済|けいざい}を{刺激|しげき}できます。'),
  ch('q3', 'inference', 'Varför höjer Riksbanken styrräntan när inflationen är hög?', ['För att människor ska köpa mindre och priserna stiga långsammare', 'För att staten ska få mer skatt', 'För att statsskulden ska bli större', 'För att det ska bli lättare att låna'],
     'Då blir det dyrare att låna, människor köper mindre och priserna stiger långsammare.', '{借|か}りるのが{高|たか}くなり、{人|ひと}びとが{買|か}う{量|りょう}が{減|へ}って、{物価|ぶっか}の{上昇|じょうしょう}がゆっくりになるからです。'),
  tf('q4', 'detail', 'Regeringen får bestämma vad Riksbanken ska göra med räntan.', False,
     'Regeringen får inte bestämma över Riksbanken.', '{政府|せいふ}はスウェーデン{国立|こくりつ}{銀行|ぎんこう}に{指示|しじ}を{出|だ}すことはできません。'),
  tf('q5', 'inference', 'Skattesänkningar i en lågkonjunktur kan göra att statsskulden växer.', True,
     'Då kan det bli ett budgetunderskott, och statsskulden växer.', '{財政赤字|ざいせいあかじ}になり、{国|くに}の{借金|しゃっきん}が{増|ふ}えることがあります。')])
conv = ('Ni pratar om ekonomisk politik och om vad staten och Riksbanken gör.',
 ['Vad tycker du att staten ska göra i en lågkonjunktur?', 'Vad skulle du vilja att staten subventionerar mer?',
  'Varför tror du att det är bra att regeringen inte bestämmer över Riksbanken?', 'Brukar du titta på vilket ursprungsland en vara har när du handlar?'])
fd(3, 'ekonomisk-politik', 'Ekonomisk politik', '{経済政策|けいざいせいさく}',
   'Lär dig förklara hur regeringen och Riksbanken styr ekonomin med skatter, utgifter och räntor, och hur handeln med andra länder påverkar priserna.',
   '{政府|せいふ}と{中央銀行|ちゅうおうぎんこう}が{税金|ぜいきん}、{支出|ししゅつ}、{金利|きんり}を{使|つか}ってどのように{経済|けいざい}を{動|うご}かしているか、そして{外国|がいこく}との{貿易|ぼうえき}が{物価|ぶっか}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'politik'])
