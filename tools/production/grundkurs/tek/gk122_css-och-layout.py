import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tabell.2', defSv='En lista som visar i vilken ordning lagen ligger, till exempel i fotboll.')
fix('s.länk.1', defSv='En text eller en bild på en webbsida eller i ett meddelande, som man trycker på för att komma till en annan sida.',
    defJa='ウェブページやメッセージの{中|なか}の{文字|もじ}や{画像|がぞう}で、{押|お}すと{別|べつ}のページに{移|うつ}るもの。')
fix('s.länk.2', defSv='En av de ringar av metall som sitter ihop i en lång rad, till exempel i ett halsband.',
    defJa='ネックレスなどで、{長|なが}く{一列|いちれつ}につながった{金属|きんぞく}の{輪|わ}の{一|ひと}つ。',
    examples=[{'sv': 'En länk i halsbandet har gått sönder.', 'ja': 'ネックレスの{輪|わ}が{一|ひと}つ{壊|こわ}れました。'}])
fix('s.bädda-in.2', explanation={
    'sv': 'När man bäddar in något visas det på den egna sidan, men filmen eller kartan ligger kvar på en annan webbplats. Besökaren kan se filmen utan att lämna sidan. Det skiljer sig från en länk, som tar besökaren till den andra webbplatsen.',
    'ja': '{埋|う}め{込|こ}むと、{動画|どうが}や{地図|ちず}は{別|べつ}のサイトに{置|お}いたままで、{自分|じぶん}のページの{上|うえ}に{表示|ひょうじ}されます。{訪問者|ほうもんしゃ}はページを{離|はな}れずに{動画|どうが}を{見|み}られます。{相手|あいて}のサイトに{移動|いどう}させるリンクとは、そこが{違|ちが}います。'})
fix('s.publicera.1', usageNote={'sv': 'Publicera är ett ganska formellt ord. I vardagen säger man ofta lägga ut, till exempel lägga ut en bild på nätet.', 'ja': 'publicera はやや{改|あらた}まった{言葉|ことば}です。{日常|にちじょう}では、「lägga ut en bild på nätet（ネットに{写真|しゃしん}を{載|の}せる）」のように lägga ut をよく{使|つか}います。'})
fix('s.stilmall.1', defSv='En samling regler för hur alla sidor på en webbplats ska se ut, till exempel vilka färger och vilken storlek texten ska ha.',
    defJa='ウェブサイトのすべてのページをどう{見|み}せるか（{色|いろ}や{文字|もじ}の{大|おお}きさなど）の{決|き}まりをまとめたもの。',
    explanation={
    'sv': 'I en stilmall skriver man reglerna för hur sidorna ska se ut på ett ställe i stället för på varje sida. Om man vill byta färg på alla rubriker ändrar man bara en rad i stilmallen. Ordet används också om mallar för dokument.',
    'ja': 'スタイルシートには、{見|み}た{目|め}の{決|き}まりをページごとではなく、{一|ひと}か{所|しょ}にまとめて{書|か}きます。すべての{見出|みだ}しの{色|いろ}を{変|か}えたいときは、スタイルシートの{一行|いちぎょう}を{直|なお}すだけで{済|す}みます。{文書|ぶんしょ}のテンプレートについても{使|つか}われる{言葉|ことば}です。'})

reading = ('Ett kafé får en webbplats', [
 'Elin har ett litet kafé i Uppsala. Hon vill ha en webbplats, och hennes vän Omar har lovat att bygga den. Först ritar de en layout på papper. Varje sida ska ha ett sidhuvud med kaféets namn och en meny. Längst ner kommer en sidfot med adress och telefonnummer.',
 'Omar skriver sidorna i HTML. Sedan gör han en stilmall. Där bestämmer han vilka färger och vilken storlek texten ska ha. Kaféets skylt är mörkgrön, så han letar upp färgkoden för samma gröna färg. Eftersom alla sidor använder samma stilmall räcker det att skriva koden en gång.',
 'På sidan med öppettider gör Omar en tabell. Varje dag får en egen rad, och tiderna står bredvid. På samma sida vill Elin visa vägen till kaféet. Omar bäddar in en karta, så att besökarna kan se den utan att lämna sidan. Han lägger också till en länk till kaféets sida på sociala medier.',
 'Innan de publicerar webbplatsen förhandsgranskar de den både i datorn och i mobilen. I mobilen är menyn för stor, så Omar gör den mindre.',
 'Till sist trycker Elin på knappen, och sidan finns på nätet. Hon skickar länken till alla sina vänner.'],
 [ch('q1', 'detail', 'Vad står i sidfoten på Elins webbplats?', ['Adress och telefonnummer', 'Kaféets namn och en meny', 'En karta', 'Öppettiderna'],
     'Längst ner kommer en sidfot med adress och telefonnummer.', 'ページのいちばん{下|した}のフッターには、{住所|じゅうしょ}と{電話番号|でんわばんごう}が{入|はい}ります。'),
  tf('q2', 'detail', 'Omar använder en egen stilmall för varje sida.', False,
     'Eftersom alla sidor använder samma stilmall räcker det att skriva koden en gång.', 'すべてのページが{同|おな}じスタイルシートを{使|つか}っています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Kartan syns direkt på sidan, för Omar har … den.”', ['bäddat in', 'förhandsgranskat', 'publicerat', 'ritat'],
     'Omar bäddar in en karta, så att besökarna kan se den utan att lämna sidan.', 'ページを{離|はな}れずに{地図|ちず}が{見|み}られるのは、オマルが{地図|ちず}を{埋|う}め{込|こ}んだからです。'),
  tf('q4', 'inference', 'Om Omar inte hade förhandsgranskat sidan i mobilen hade menyn kanske varit för stor när sidan kom ut på nätet.', True,
     'I mobilen är menyn för stor, så Omar gör den mindre.', 'スマートフォンでプレビューしたので、メニューが{大|おお}きすぎることに{気|き}づいて{直|なお}せました。'),
  ch('q5', 'inference', 'Varför letar Omar upp en färgkod?', ['Webbplatsen ska ha samma gröna färg som skylten', 'Tabellen behöver fler rader', 'Länken fungerar inte', 'Kartan syns inte i mobilen'],
     'Kaféets skylt är mörkgrön, så han letar upp färgkoden för samma gröna färg.', 'カフェの{看板|かんばん}と{同|おな}じ{緑色|みどりいろ}をウェブサイトにも{使|つか}いたいので、カラーコードを{調|しら}べます。')])
conv = ('Ni pratar om webbplatser för små företag, till exempel kaféer och butiker.',
 ['Vad vill du kunna hitta på webbplatsen för ett kafé eller en restaurang?', 'Vilka färger och vilken layout tycker du gör en webbplats trevlig?',
  'Använder du oftast webbplatser i datorn eller i mobilen? Vad är skillnaden?', 'Skulle du hellre bygga en webbplats själv eller be någon annan? Varför?'])
gk(122, 'css-och-layout', 'CSS och layout', 'CSSとレイアウト',
   'Lär dig berätta hur en webbplats får sitt utseende och sin ordning, och följ hur en enkel webbplats planeras, prövas och kommer ut på nätet.',
   'ウェブサイトの{見|み}た{目|め}や{配置|はいち}がどのように{決|き}まるかを{説明|せつめい}できるようになります。また、{簡単|かんたん}なウェブサイトが{計画|けいかく}され、{確認|かくにん}され、{公開|こうかい}されるまでの{流|なが}れを{追|お}います。',
   'B1', reading, conv, tags=['programmering', 'webb', 'teknik'])
