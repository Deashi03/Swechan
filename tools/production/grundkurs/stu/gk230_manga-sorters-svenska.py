import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ton.3', defSv='Sättet som man talar eller skriver på, som visar om man är vänlig, arg, formell eller informell.',
 explanation={
 'sv': 'Tonen är känslan i hur något sägs eller skrivs. Samma innehåll kan skrivas i en vänlig, en sträng, en formell eller en skämtsam ton. När man ber en dator att skriva något kan man be om en viss ton, till exempel ”en artig ton till en kund”. Uttrycket ta ton betyder att säga ifrån bestämt. Ordet är en ton, tonen, toner; ett ton är en vikt på tusen kilo.',
 'ja': '「ton」は、{何|なに}かが{言|い}われたり{書|か}かれたりするときの{感|かん}じのことです。{同|おな}じ{内容|ないよう}でも、{親|した}しみやすい、{厳|きび}しい、かたい、ふざけた{口調|くちょう}で{書|か}くことができます。コンピューターに{何|なに}かを{書|か}いてもらうとき、「{客|きゃく}への{丁寧|ていねい}な{口調|くちょう}で」のように{口調|くちょう}を{指定|してい}できます。「ta ton」は、はっきりと{言|い}い{返|かえ}すという{意味|いみ}です。この{意味|いみ}では「en ton, tonen, toner」で、「ett ton」は1000キロの{重|おも}さです。'})
fix('s.fackspråk.1', defSv='Det språk med särskilda ord som människor inom ett yrke eller ett ämne använder, till exempel läkare eller forskare.',
 defJa='{医者|いしゃ}や{研究者|けんきゅうしゃ}など、ある{職業|しょくぎょう}や{分野|ぶんや}の{人|ひと}が{使|つか}う、{特別|とくべつ}な{言葉|ことば}を{含|ふく}んだ{言葉|ことば}づかい。')
fix('s.myndighetsspråk.1', explanation={
 'sv': 'Förr var myndighetsspråk ofta svårt att förstå. I dag säger språklagen att myndigheternas språk ska vara vårdat, enkelt och lätt att förstå, och arbetet med det kallas klarspråk.',
 'ja': '{以前|いぜん}は、お{役所|やくしょ}{言葉|ことば}はわかりにくいことがよくありました。{今|いま}は{言語法|げんごほう}で、{役所|やくしょ}の{言葉|ことば}は{丁寧|ていねい}で、{簡単|かんたん}で、わかりやすくなければならないと{決|き}められています。そのための{取|と}り{組|く}みを「klarspråk（わかりやすい{公用文|こうようぶん}）」と{言|い}います。'})
fix('s.klarspråk.1', explanation={
 'sv': 'Klarspråk betyder att man skriver så att läsaren förstår på en gång. Man använder vanliga ord, korta meningar och förklarar svåra begrepp. Man skriver till exempel du i stället för den sökande. Sverige har arbetat med klarspråk sedan 1970-talet, och språklagen säger att språket hos myndigheter ska vara lätt att förstå.',
 'ja': '「klarspråk」は、{読|よ}む{人|ひと}がすぐに{理解|りかい}できるように{書|か}くことです。ふつうの{言葉|ことば}と{短|みじか}い{文|ぶん}を{使|つか}い、{難|むずか}しい{概念|がいねん}は{説明|せつめい}します。たとえば「den sökande（{申請者|しんせいしゃ}）」ではなく「du（あなた）」と{書|か}きます。スウェーデンは1970{年代|ねんだい}からこの{取|と}り{組|く}みを{続|つづ}けており、{言語法|げんごほう}は{役所|やくしょ}の{言葉|ことば}がわかりやすくなければならないと{定|さだ}めています。'})
fix('s.variation.2', defSv='Ett musikstycke där en känd sång spelas på ett nytt sätt, där man har ändrat lite.')
fix('s.talspråk.1', examples=[{'sv': 'I talspråk säger många ”nåt” i stället för ”något”.', 'ja': '{話|はな}し{言葉|ことば}では、{多|おお}くの{人|ひと}が「något（{何|なに}か）」の{代|か}わりに「nåt」と{言|い}います。'}],
 explanation={
 'sv': 'Talspråk är inte fel, men det skiljer sig från hur man skriver. Man säger till exempel ofta ”nåt” och ”sen” men skriver ”något” och ”sedan”.',
 'ja': '{話|はな}し{言葉|ことば}はまちがいではありませんが、{書|か}くときの{言葉|ことば}とは{違|ちが}います。たとえば、よく「nåt」「sen」と{言|い}いますが、{書|か}くときは「något」「sedan」と{書|か}きます。'})
fix('s.svordom.1', explanation={
 'sv': 'Många svenska svordomar kommer från religionen. Man bör undvika svordomar i formella situationer, till exempel på ett möte på jobbet.',
 'ja': 'スウェーデン{語|ご}のののしり{言葉|ことば}には、{宗教|しゅうきょう}から{来|き}たものが{多|おお}くあります。{職場|しょくば}の{会議|かいぎ}のような{改|あらた}まった{場面|ばめん}では、ののしり{言葉|ことば}を{使|つか}わないほうがいいです。'})
reading = ('Många sorters svenska', [
 'Det finns inte bara en svenska. Det finns stor variation i hur människor talar, beroende på var de kommer ifrån, hur gamla de är och vem de pratar med.',
 'En dialekt är ett sätt att tala som hör till en viss del av landet. I Skåne låter svenska annorlunda än i Stockholm eller i Norrland. Förr kunde människor från olika delar av landet ha svårt att förstå varandra. Genom skolan, tidningarna och radion lärde sig alla till slut ett gemensamt riksspråk.',
 'Det finns också skillnad mellan talspråk och skriftspråk. När vi pratar säger många ”sen”, men i skriftspråket skriver man ”sedan”. Talspråk är inte fel, men det passar inte alltid i en text.',
 'Olika grupper har också sitt eget språk. Läkare och forskare använder fackspråk med ord som andra inte förstår. Förr var myndighetsspråk ofta krångligt, med långa meningar och svåra ord. I dag arbetar myndigheterna med klarspråk, så att alla ska kunna förstå deras brev.',
 'Till sist spelar tonen stor roll. Samma sak kan sägas i en vänlig eller en arg ton. Och en svordom kan vara helt normal bland vänner, men den passar inte på ett möte på jobbet.'],
 [ch('q1', 'usage', 'Vad är en dialekt?', ['Ett sätt att tala som hör till en del av landet', 'Ett språk som läkare använder', 'Det språk som man skriver', 'Ett fult ord'],
     'En dialekt är ett sätt att tala som hör till en viss del av landet.', '{方言|ほうげん}は、{国|くに}のある{地域|ちいき}に{特有|とくゆう}の{話|はな}し{方|かた}です。'),
  ch('q2', 'detail', 'Hur lärde sig alla ett gemensamt riksspråk?', ['Genom skolan, tidningarna och radion', 'Genom att flytta till Stockholm', 'Genom att läsa myndighetsspråk', 'Genom att tala dialekt'],
     'Genom skolan, tidningarna och radion lärde sig alla till slut ett gemensamt riksspråk.', '{学校|がっこう}や{新聞|しんぶん}、ラジオを{通|つう}じて、みんなが{共通|きょうつう}の{標準語|ひょうじゅんご}を{身|み}につけました。'),
  tf('q3', 'detail', 'Enligt texten är talspråk fel.', False,
     'Talspråk är inte fel, men det passar inte alltid i en text.', '{話|はな}し{言葉|ことば}はまちがいではありませんが、{文章|ぶんしょう}にはいつも{合|あ}うわけではありません。'),
  tf('q4', 'inference', 'Brev från myndigheter är lättare att förstå i dag än förr.', True,
     'I dag arbetar myndigheterna med klarspråk, så att alla ska kunna förstå deras brev.', '{今|いま}は{役所|やくしょ}がわかりやすい{言葉|ことば}で{書|か}くように{取|と}り{組|く}んでいます。'),
  ch('q5', 'usage', 'Var passar en svordom inte, enligt texten?', ['På ett möte på jobbet', 'Bland vänner', 'Hemma i köket', 'I ett samtal med en syster'],
     'Och en svordom kan vara helt normal bland vänner, men den passar inte på ett möte på jobbet.', 'ののしり{言葉|ことば}は{友|とも}だちの{間|あいだ}ではふつうでも、{職場|しょくば}の{会議|かいぎ}には{合|あ}いません。')])
conv = ('Ni pratar om olika sorters svenska och japanska.',
 ['Vilka dialekter finns det i Japan? Kan du någon?', 'Vilka skillnader mellan talspråk och skriftspråk finns det på japanska?',
  'Har du fått ett brev från en myndighet som var svårt att förstå?', 'I vilka situationer är tonen extra viktig?'])
gk(230, 'manga-sorters-svenska', 'Många sorters svenska', 'いろいろなスウェーデン{語|ご}',
   'Lär dig hur svenskan varierar mellan olika delar av landet, mellan tal och skrift och mellan olika grupper i samhället.',
   'スウェーデン{語|ご}が、{地域|ちいき}によって、{話|はな}し{言葉|ことば}と{書|か}き{言葉|ことば}で、そして{社会|しゃかい}のグループによってどう{違|ちが}うのかを{学|まな}びます。',
   'B2', reading, conv, tags=['språk', 'dialekter'])
