import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.lathund.1', explanation={
    'sv': 'En lathund är en liten hjälp för den som inte vill läsa hela manualen. Den kan sitta på väggen vid en maskin eller ligga i en mapp. En checklista bockar man av, men en lathund läser man när man har glömt hur man gör.',
    'ja': '「lathund」は、マニュアルを{全部|ぜんぶ}{読|よ}みたくない{人|ひと}のためのちょっとした{助|たす}けです。{機械|きかい}のそばの{壁|かべ}に{貼|は}ってあったり、ファイルに{入|はい}っていたりします。「checklista（チェックリスト）」は{項目|こうもく}に{印|しるし}を{付|つ}けていくものですが、「lathund」はやり{方|かた}を{忘|わす}れたときに{読|よ}むものです。'})
fix('s.verk.1', explanation={
    'sv': 'Verk är ett ganska formellt ord. I vardagen säger man oftare bok, låt eller tavla. Enligt lagen är ett verk något där den som har skapat det har gjort egna val. Ordet verk kan också betyda en myndighet eller en fabrik.',
    'ja': '「verk」はかなりかたい{言葉|ことば}で、ふだんは「bok（{本|ほん}）」「låt（{曲|きょく}）」「tavla（{絵|え}）」などとよく{言|い}います。{法律|ほうりつ}の{上|うえ}では、{作|つく}った{人|ひと}が{自分|じぶん}で{工夫|くふう}したことがわかるものが「verk」です。「verk」には、{役所|やくしょ}や{工場|こうじょう}という{意味|いみ}もあります。'})
reading = ('Texter som hjälper och texter som bedömer', [
 'Många texter i vardagen ska hjälpa oss att göra något. En instruktion består nästan bara av uppmaningar, till exempel Tryck på knappen! eller Vänta tio sekunder! Den som skriver bör numrera stegen, så att läsaren ser i vilken ordning de kommer.',
 'För uppgifter som man gör ofta passar en checklista, där man bockar av varje sak när den är gjord. Vid en kaffemaskin på jobbet kan det sitta en lathund, en kort sammanfattning av hur man gör. På en webbplats finns ofta en sida med vanliga frågor, där man kan hitta svar utan att ringa.',
 'En helt annan sorts text är recensionen. En recensent läser en bok, ser en film eller äter på en restaurang och skriver sedan vad hon tycker. Att recensera tar tid, eftersom man ska förklara varför man tycker som man gör.',
 'Ofta betygsätter recensenten också det hon har sett, till exempel med en till fem stjärnor. Men betyget säger inte allt. Många läsare tittar mer på vad recensenten tycker är bra och dåligt än på hur många stjärnor det blev.',
 'På nätet kan alla skriva ett omdöme om en vara eller en resa. Det är bra, men man ska komma ihåg att varje omdöme bara är en persons åsikt. Även ett stort verk, som en känd bok, kan få både mycket bra och mycket dåliga omdömen.'],
 [ch('q1', 'detail', 'Varför bör man numrera stegen i en instruktion?', ['Så att läsaren ser i vilken ordning de kommer', 'Så att texten blir längre', 'Så att recensenten blir nöjd', 'Så att man slipper vanliga frågor'],
     'Den som skriver bör numrera stegen, så att läsaren ser i vilken ordning de kommer.', '{手順|てじゅん}に{番号|ばんごう}を{付|つ}けると、{読|よ}む{人|ひと}に{順番|じゅんばん}がわかります。'),
  tf('q2', 'detail', 'En lathund är en lång och noggrann manual.', False,
     'Vid en kaffemaskin på jobbet kan det sitta en lathund, en kort sammanfattning av hur man gör.', '「lathund」は{長|なが}いマニュアルではなく、やり{方|かた}の{短|みじか}いまとめです。'),
  ch('q3', 'usage', 'Vilket ord passar? Meningen ”Tryck på knappen!” är en …', ['uppmaning', 'recensent', 'checklista', 'lathund'],
     'En instruktion består nästan bara av uppmaningar, till exempel Tryck på knappen! eller Vänta tio sekunder!', '「ボタンを{押|お}して！」は、{何|なに}かをするように{言|い}う「uppmaning」です。'),
  tf('q4', 'inference', 'Antalet stjärnor säger allt om vad recensenten tycker.', False,
     'Men betyget säger inte allt.', '{星|ほし}の{数|かず}だけでは、{批評家|ひひょうか}の{考|かんが}えはすべてわかりません。'),
  ch('q5', 'inference', 'Varför ska man vara försiktig med omdömen på nätet?', ['Varje omdöme är bara en persons åsikt', 'De är alltid falska', 'De har aldrig stjärnor', 'De skrivs bara av recensenter'],
     'Det är bra, men man ska komma ihåg att varje omdöme bara är en persons åsikt.', 'ネットの{評価|ひょうか}は、それぞれ{一人|ひとり}の{人|ひと}の{意見|いけん}にすぎないからです。')])
conv = ('Ni pratar om instruktioner och recensioner som ni läser.',
 ['Läser du omdömen på nätet innan du köper något? Litar du på dem?', 'Har du gjort en egen lathund eller checklista för något?',
  'Vilken film eller bok skulle du vilja recensera? Vilket betyg skulle du ge?', 'Hur skriver man en bra instruktion, tycker du?'])
fo(114, 'instruktioner-och-recensioner', 'Instruktioner och recensioner', '{説明書|せつめいしょ}とレビュー',
   'Lär dig förstå och skriva korta instruktioner och läsa recensioner och omdömen med kritiska ögon.',
   '{短|みじか}い{説明書|せつめいしょ}を{理解|りかい}して{書|か}き、レビューや{評価|ひょうか}を{批判的|ひはんてき}に{読|よ}めるようになります。',
   'B2', reading, conv, tags=['litteratur', 'recension', 'texttyper'])
