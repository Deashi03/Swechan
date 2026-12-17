import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.concealer.1', defSv='En tjock kräm som man sminkar sig med för att man inte ska se små fläckar, till exempel en finne.',
    defJa='にきびなどの{小|ちい}さなしみが{見|み}えないように、{化粧|けしょう}をするときに{使|つか}う{濃|こ}いクリーム。',
    explanation={'sv': 'Concealer är en tjock kräm som man har på små ställen när man sminkar sig, för att man inte ska se till exempel en finne, en röd fläck eller mörka ringar under ögonen. Ordet kommer från engelska.',
                 'ja': '「concealer」は、にきびや{赤|あか}いしみ、{目|め}の{下|した}のくまなどが{見|み}えないように、{化粧|けしょう}をするとき{小|ちい}さな{部分|ぶぶん}に{塗|ぬ}る{濃|こ}いクリームです。{英語|えいご}から{来|き}た{言葉|ことば}です。'})
reading = ('En dag på biblioteket', [
 'Aiko har sovit dåligt, så hon har lite concealer under ögonen när hon går till biblioteket. Hon har ett bibliotekskort och lånar ofta böcker på svenska. Lånetiden är fyra veckor.',
 'En bok har hon inte läst klart. Hon kan låna om den i appen. Om man lämnar tillbaka en bok för sent kan man få en förseningsavgift.',
 'Aiko frågar bibliotekarien efter en japansk bok. ”Den finns inte här, men du kan beställa ett fjärrlån.” En annan bok är utlånad, så hon reserverar den.',
 'Biblioteket har också ljudböcker och e-böcker. Aiko lånar en ljudbok som hon lyssnar på när hon går till jobbet. Hon lånar böckerna i låneautomaten vid dörren.',
 'Leo pluggar på en studieplats, och Erik läser tidningen i läsesalen, där man måste vara tyst. De gamla böckerna lämnar Aiko i återlämningsautomaten.',
 'På kvällen går hon på språkcaféet. Där övar hon svenska med andra som lär sig språket. I kväll pratar de om arbete, och en man förklarar varför svartjobb är förbjudet i Sverige.'],
 [ch('q1', 'detail', 'Hur lång är lånetiden?', ['Fyra veckor', 'Två veckor', 'En månad', 'En vecka'],
     'Lånetiden är fyra veckor.', '{貸出期間|かしだしきかん}は4{週間|しゅうかん}です。'),
  ch('q2', 'detail', 'Vad kan Aiko göra med den japanska boken?', ['Beställa ett fjärrlån', 'Låna om den', 'Köpa den', 'Lyssna på den'],
     '”Den finns inte här, men du kan beställa ett fjärrlån.”', '{司書|ししょ}は、その{本|ほん}はここにはないけれど、ほかの{図書館|としょかん}から{取|と}り{寄|よ}せられると{言|い}っています。'),
  tf('q3', 'detail', 'Aiko reserverar en bok som är utlånad.', True,
     'En annan bok är utlånad, så hon reserverar den.', 'ほかの{本|ほん}は{貸出中|かしだしちゅう}なので、アイコは{予約|よやく}します。'),
  ch('q4', 'usage', 'Vad gör man med en återlämningsautomat?', ['Man lämnar tillbaka böcker.', 'Man lånar böcker.', 'Man reserverar böcker.', 'Man läser e-böcker.'],
     'De gamla böckerna lämnar Aiko i återlämningsautomaten.', '「återlämningsautomat」は、{自分|じぶん}で{本|ほん}を{返|かえ}す{機械|きかい}です。{借|か}りるときは「låneautomat」を{使|つか}います。'),
  tf('q5', 'inference', 'Aiko går på språkcaféet för att öva svenska.', True,
     'Där övar hon svenska med andra som lär sig språket.', 'アイコは、スウェーデン{語|ご}を{学|まな}んでいるほかの{人|ひと}たちと{一緒|いっしょ}に{練習|れんしゅう}するために{行|い}きます。')])
conv = ('Ni pratar om biblioteket: vad ni lånar, om ni lyssnar på ljudböcker och vilka tjänster biblioteket har i Sverige och Japan.',
 ['Har du ett bibliotekskort?', 'Lånar du hellre böcker, ljudböcker eller e-böcker?', 'Har du varit på ett språkcafé?', 'Hur skiljer sig japanska bibliotek från svenska?'])
v4(127, 'bibliotekstjanster', 'Bibliotekstjänster', '{図書館|としょかん}のサービス',
   'Lär dig hur du lånar och lämnar tillbaka böcker, och upptäck vad mer biblioteket kan erbjuda dig.',
   '{本|ほん}の{借|か}り{方|かた}や{返|かえ}し{方|かた}を{学|まな}び、{図書館|としょかん}にほかにどんなサービスがあるかを{知|し}ります。',
   'B1', reading, conv, tags=['tjänster', 'bibliotek'], factSources=[{'text': 'På folkbiblioteken är det gratis att låna, men biblioteket får ta ut en avgift om man lämnar tillbaka något för sent.', 'source': 'Bibliotekslag (2013:801) 9 §', 'checked': '2026-12-02', 'recheck': 'årligen'}])
