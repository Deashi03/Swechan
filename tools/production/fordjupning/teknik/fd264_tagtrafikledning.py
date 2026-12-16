import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mättåg.1', explanation={'sv': 'Ett mättåg ser ut som ett vanligt tåg men är fullt av mätare och datorer. Det kör i vanlig hastighet och mäter om spåret ligger rätt och om kontaktledningen hänger på rätt höjd. Resultatet visar var banarbetarna behöver göra underhåll.',
 'ja': '{検測車|けんそくしゃ}はふつうの{列車|れっしゃ}のように{見|み}えますが、{中|なか}は{測定機器|そくていきき}やコンピューターでいっぱいです。ふつうの{速度|そくど}で{走|はし}りながら、{線路|せんろ}が{正|ただ}しい{位置|いち}にあるか、{架線|かせん}が{正|ただ}しい{高|たか}さにあるかを{測|はか}ります。その{結果|けっか}から、{保線係員|ほせんかかりいん}がどこを{整備|せいび}すればよいかがわかります。'})
fix('s.rälsslipning.1', defSv='När man slipar spåret med en särskild maskin så att det blir slätt och tågen går tystare.',
 explanation={'sv': 'Med tiden får spåret små sprickor och ojämnheter. Vid rälsslipning kör en maskin på spåret och slipar bort dem, så att spåret håller längre och tågen låter mindre. Skillnaden mot slipa är att slipa är det allmänna verbet, medan rälsslipning är ett bestämt arbete på järnvägen.',
 'ja': 'レールには{時間|じかん}がたつと{小|ちい}さなひびや{凸凹|でこぼこ}ができます。レール{削正|さくせい}では{機械|きかい}が{線路|せんろ}の{上|うえ}を{走|はし}ってそれを{削|けず}り{取|と}り、レールを{長持|ながも}ちさせ、{列車|れっしゃ}の{音|おと}を{小|ちい}さくします。「slipa（{研|と}ぐ、{磨|みが}く）」との{違|ちが}いは、「slipa」は{一般的|いっぱんてき}な{動詞|どうし}で、「rälsslipning」は{鉄道|てつどう}の{決|き}まった{作業|さぎょう}だということです。'})
reading = ('Vem bestämmer över tågen?', [
 'En vanlig dag kör flera tusen tåg på de svenska spåren. För att de inte ska krocka eller stå i vägen för varandra behövs en trafikledning. Där sitter trafikledare framför många skärmar och följer varje tåg.',
 'Trafikledaren har radiokontakt med förarna och bestämmer i vilken ordning tågen ska köra. På många sträckor finns bara ett spår. Där måste tåg som kör mot varandra mötas vid en station med två spår. Ett sådant tågmöte planeras i tidtabellen. Om det ena tåget är sent kan trafikledaren flytta tågmötet till en annan station, så att inte båda tågen blir sena.',
 'Ett tåg får inte lämna en station hur som helst. Först måste föraren ha klartecken från trafikledningen. Sedan kontrollerar tågvärden på perrongen att alla har gått på, och ger avgångssignal till föraren.',
 'Järnvägen måste också underhållas. Ett mättåg kör över hela landet och mäter om spåret ligger rätt och om kontaktledningen hänger på rätt höjd. Vid rälsslipning kör en maskin på spåret och slipar bort små sprickor, så att spåret håller längre. Tågen själva måste ibland in på översyn, där man går igenom hjul, bromsar och motorer.',
 'Större arbeten kräver ofta en avstängning av spåret. Då kör inga tåg på sträckan under en tid, och resenärerna får åka buss i stället. Avstängningar planeras långt i förväg och läggs gärna på helger. Ibland blir det ändå problem som inte är planerade, till exempel när tåg måste ställas in på grund av personalbrist.'],
 [ch('q1', 'detail', 'Vad kan trafikledaren göra om ett tåg är sent före ett tågmöte?', ['Flytta tågmötet till en annan station', 'Ge avgångssignal', 'Göra rälsslipning', 'Skicka ett mättåg'],
     'Om det ena tåget är sent kan trafikledaren flytta tågmötet till en annan station, så att inte båda tågen blir sena.', '{一方|いっぽう}の{列車|れっしゃ}が{遅|おく}れているときは、{両方|りょうほう}が{遅|おく}れないように、{指令員|しれいいん}が{行|ゆ}き{違|ちが}いの{駅|えき}を{変|か}えることができます。'),
  tf('q2', 'detail', 'Tågvärden ger avgångssignal innan föraren har fått klartecken.', False,
     'Först måste föraren ha klartecken från trafikledningen.', 'まず、{運転士|うんてんし}は{指令|しれい}からゴーサインをもらわなければなりません。'),
  ch('q3', 'usage', 'Vad mäter ett mättåg?', ['Om spåret och kontaktledningen ligger rätt', 'Hur många resenärer som åker', 'Hur sent tågen är', 'Hur mycket personal som finns'],
     'Ett mättåg kör över hela landet och mäter om spåret ligger rätt och om kontaktledningen hänger på rätt höjd.', '{検測車|けんそくしゃ}は{全国|ぜんこく}を{走|はし}り、{線路|せんろ}が{正|ただ}しい{位置|いち}にあるか、{架線|かせん}が{正|ただ}しい{高|たか}さにあるかを{測|はか}ります。'),
  ch('q4', 'inference', 'Varför läggs avstängningar gärna på helger?', ['Då påverkas färre resenärer', 'Då är det mer personal', 'Då är spåret varmare', 'Då kör mättågen'],
     'Avstängningar planeras långt i förväg och läggs gärna på helger.', '{線路|せんろ}の{閉鎖|へいさ}はずっと{前|まえ}から{計画|けいかく}され、できるだけ{週末|しゅうまつ}に{行|おこな}われます。'),
  tf('q5', 'inference', 'Alla problem i tågtrafiken går att planera i förväg.', False,
     'Ibland blir det ändå problem som inte är planerade, till exempel när tåg måste ställas in på grund av personalbrist.', 'それでも、たとえば{人手不足|ひとでぶそく}で{列車|れっしゃ}を{運休|うんきゅう}にしなければならないときのように、{計画|けいかく}していない{問題|もんだい}が{起|お}こることもあります。')])
conv = ('Ni pratar om hur tågtrafiken fungerar och vad som händer när den inte gör det.',
 ['Har du fått åka buss i stället för tåg? Hur var det?', 'Skulle du vilja arbeta som trafikledare? Varför?',
  'Vad tycker du är det bästa sättet att informera resenärer om förseningar?', 'Varför tror du att det är personalbrist på vissa yrken?'])
fd(264, 'tagtrafikledning', 'Tågtrafikledning', '{列車|れっしゃ}の{運行管理|うんこうかんり}',
   'Lär dig förklara hur tågtrafiken leds och hur järnvägen underhålls.',
   '{列車|れっしゃ}の{運行|うんこう}がどのように{管理|かんり}され、{鉄道|てつどう}がどのように{整備|せいび}されているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'järnväg'])
