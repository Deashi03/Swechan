import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.gesällbrev.1', explanation={'sv': 'Gesällbrevet är ett papper som visar att man har klarat gesällprovet. För att få det gör man ett praktiskt arbete som granskas av erfarna yrkespersoner, till exempel en snickare som bygger ett skåp. I Sverige delas gesällbrev ut inom många hantverk.',
    'ja': '「gesällbrev」は、{職人試験|しょくにんしけん}に{合格|ごうかく}したことを{示|しめ}す{書類|しょるい}です。{取|と}るためには{実技|じつぎ}の{課題|かだい}を{行|おこな}い、{経験|けいけん}のある{専門家|せんもんか}に{審査|しんさ}されます。たとえば{大工|だいく}なら、{戸棚|とだな}を{作|つく}ります。スウェーデンでは{多|おお}くの{手仕事|てしごと}で{与|あた}えられています。'})
fix('s.produktplacering.1', defSv='När ett företag betalar för att dess vara ska synas eller användas i en film eller på tv.',
    defJa='{会社|かいしゃ}がお{金|かね}を{払|はら}って、{自分|じぶん}の{商品|しょうひん}を{映画|えいが}やテレビの{中|なか}で{見|み}せたり{使|つか}ってもらったりすること。',
    examples=[{'sv': 'Bilen i filmen är en tydlig produktplacering.', 'ja': '{映画|えいが}に{出|で}てくる{車|くるま}は、はっきりしたプロダクトプレイスメントです。'},
    {'sv': 'Det står i början av filmen att den innehåller produktplacering.', 'ja': 'その{映画|えいが}にプロダクトプレイスメントが{含|ふく}まれていることは、{最初|さいしょ}に{表示|ひょうじ}されています。'}],
    explanation={'sv': 'Produktplacering betyder att en vara syns i en film eller på tv för att ett företag har betalat för det. Den viktigaste personen i filmen kanske kör en viss bil eller dricker en viss läsk, och märket syns tydligt i bild. Det är ett sätt att göra reklam utan reklampaus. I Sverige måste det sägas i början och i slutet när det finns produktplacering på tv.',
    'ja': '「produktplacering」は、{会社|かいしゃ}がお{金|かね}を{払|はら}ったために、{商品|しょうひん}が{映画|えいが}やテレビに{出|で}てくることです。{主人公|しゅじんこう}が{特定|とくてい}の{車|くるま}に{乗|の}ったり、{特定|とくてい}のジュースを{飲|の}んだりして、ブランドがはっきり{画面|がめん}に{映|うつ}ります。CMの{時間|じかん}を{使|つか}わずに{宣伝|せんでん}する{方法|ほうほう}です。スウェーデンでは、プロダクトプレイスメントがあるとき、テレビ{局|きょく}は{番組|ばんぐみ}の{始|はじ}めと{終|お}わりにそのことを{知|し}らせなければなりません。'})
fix('s.provexemplar.1', explanation={'sv': 'Ett provexemplar är en vara som skickas gratis, till exempel till en journalist, en kund eller en person som skriver om varor på nätet. Företaget hoppas att personen ska tycka om varan och berätta om den för andra. Om någon visar en vara på nätet som hon har fått gratis, ska det synas att det är reklam, även om hon inte har fått några pengar.',
    'ja': '「provexemplar」は、{記者|きしゃ}、{客|きゃく}、ネットで{商品|しょうひん}について{書|か}く{人|ひと}などに{無料|むりょう}で{送|おく}られる{商品|しょうひん}です。{会社|かいしゃ}は、その{人|ひと}が{商品|しょうひん}を{気|き}に{入|い}って、ほかの{人|ひと}に{紹介|しょうかい}してくれることを{期待|きたい}しています。{無料|むりょう}でもらった{商品|しょうひん}をネットで{紹介|しょうかい}するときは、お{金|かね}をもらっていなくても、{広告|こうこく}だとわかるようにしなければなりません。'})

reading = ('Att lära sig ett yrke på riktigt', [
 'Inte alla vill läsa vidare på universitetet. Många väljer i stället en yrkesutbildning. I Sverige kan man gå ett yrkesprogram på gymnasiet, och efter gymnasiet finns yrkeshögskolan. Där görs utbildningarna tillsammans med arbetslivet, och en stor del av tiden är eleverna på en arbetsplats.',
 'I andra länder ser det olika ut. I Tyskland är lärlingsutbildningen mycket vanlig. Eleverna arbetar några dagar i veckan på ett företag och går i yrkesskola resten av veckan. I gamla hantverk, som snickare, kan man göra ett prov och få ett gesällbrev, som visar att man kan yrket.',
 'Praktik är en viktig del av nästan all yrkesutbildning. Ta Johan, som läser marknadsföring på yrkeshögskolan. Under sin praktik arbetar han på ett företag som hjälper andra företag att sälja sina varor. Där lär han sig hur kommersiella budskap fungerar.',
 'En av hans uppgifter är att skicka provexemplar av en ny kräm till personer som skriver om hudvård på nätet. Han lär sig också om produktplacering: ett företag betalar för att krämen ska synas i en film. – I skolan läste vi om det, men här ser jag hur det går till, säger Johan.',
 'Johan tycker att en praktisk utbildning passar honom. I grundskolan hade han svårt med prov och tog privatlektioner i matte. En gång blev en klasskamrat underkänd för att hon hade fuskat med en fusklapp. – På praktiken finns inga fusklappar. Antingen kan man jobbet eller inte, säger han.',
 ], [
 ch('q1', 'detail', 'Hur är en lärlingsutbildning i Tyskland ordnad?', ['Eleverna arbetar på ett företag några dagar och går i skola resten av veckan', 'Eleverna går bara i skola', 'Eleverna arbetar bara på ett företag', 'Eleverna läser på universitetet'],
    'Eleverna arbetar några dagar i veckan på ett företag och går i yrkesskola resten av veckan.',
    '{週|しゅう}に{数日|すうじつ}は{会社|かいしゃ}で{働|はたら}き、{残|のこ}りの{日|ひ}は{職業学校|しょくぎょうがっこう}に{通|かよ}います。'),
 ch('q2', 'usage', 'Vad är ett gesällbrev?', ['Ett papper som visar att man kan ett hantverk', 'Ett brev från en kund', 'En lapp med svar på ett prov', 'Ett kontrakt för en praktik'],
    'I gamla hantverk, som snickare, kan man göra ett prov och få ett gesällbrev, som visar att man kan yrket.',
    '{手仕事|てしごと}の{技術|ぎじゅつ}があることを{示|しめ}す{書類|しょるい}です。'),
 ch('q3', 'detail', 'Vad skickar Johan till personer som skriver om hudvård på nätet?', ['Provexemplar av en ny kräm', 'En film', 'Privatlektioner', 'Ett gesällbrev'],
    'En av hans uppgifter är att skicka provexemplar av en ny kräm till personer som skriver om hudvård på nätet.',
    '{新|あたら}しいクリームのサンプルを{送|おく}ります。'),
 tf('q4', 'inference', 'Johan lär sig mer om reklam på praktiken än han gjorde i skolan.', True,
    'I skolan läste vi om det, men här ser jag hur det går till, säger Johan.',
    '{学校|がっこう}では{読|よ}んだだけでしたが、{実習|じっしゅう}では{実際|じっさい}のやり{方|かた}が{見|み}られます。'),
 tf('q5', 'detail', 'Johan tyckte att prov var lätta i grundskolan.', False,
    'I grundskolan hade han svårt med prov och tog privatlektioner i matte.',
    '{小中学校|しょうちゅうがっこう}では{試験|しけん}が{苦手|にがて}で、{数学|すうがく}の{個人|こじん}レッスンを{受|う}けていました。'),
 ])
conv = ('Ni pratar om yrkesutbildning och praktik.', ['Har du gjort praktik någon gång? Vad lärde du dig?', 'Är det bättre att lära sig ett yrke i skolan eller på en arbetsplats?', 'Märker du när en film innehåller produktplacering?', 'Vilket hantverk skulle du vilja lära dig?'])
fo(200, 'yrkesutbildning-och-praktik', 'Yrkesutbildning och praktik', '{職業教育|しょくぎょうきょういく}と{実習|じっしゅう}',
   'Du lär dig beskriva olika vägar till ett yrke i Sverige och i andra länder och förklara vad man kan lära sig under en praktik, till exempel hur företag gör reklam för sina varor.',
   'スウェーデンや{他|ほか}の{国|くに}で{職業|しょくぎょう}に{就|つ}くためのさまざまな{道|みち}を{説明|せつめい}し、{会社|かいしゃ}が{商品|しょうひん}をどう{宣伝|せんでん}するかなど、{実習|じっしゅう}で{何|なに}が{学|まな}べるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'arbete'], factSources=[
   ('Yrkeshögskolans utbildningar utformas tillsammans med arbetslivet och innehåller lärande i arbete.', 'Myndigheten för yrkeshögskolan (myh.se)', 'årligen'),
   ('Produktplacering i tv-program ska anges i början och slutet av programmet.', 'Radio- och tv-lagen (2010:696) 7 kap.', 'årligen')])
