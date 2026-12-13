import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.rutnät.1', defSv='Ett mönster av raka gator som går i räta vinklar mot varandra, så att kvarteren blir fyrkantiga.')
fix('s.rutnät.2', defSv='Ett nät av raka linjer som delar in en yta i många lika stora fyrkanter.',
    examples=[{'sv': 'Vi lade ut ett rutnät med snören på marken.', 'ja': '{私|わたし}たちはひもで{地面|じめん}にグリッドを{張|は}りました。'},
              {'sv': 'Varje fyrkant i rutnätet har ett eget nummer.', 'ja': 'マス{目|め}の{一|ひと}つ{一|ひと}つに、それぞれ{番号|ばんごう}がついています。'}],
    explanation={
    'sv': 'Ett rutnät är ett mönster av raka linjer som går i räta vinklar mot varandra, så att det blir många lika stora fyrkanter. Vid en utgrävning lägger man ofta ut ett rutnät med snören, till exempel med fyrkanter som är en meter på varje sida. Då kan man skriva exakt var ett fynd låg. Ordet kan också betyda ett mönster av gator.',
    'ja': '「rutnät」は、まっすぐな{線|せん}が{直角|ちょっかく}に{交|まじ}わって、{同|おな}じ{大|おお}きさのマスがたくさんできた{模様|もよう}です。{発掘|はっくつ}では、たとえば1メートル{四方|しほう}のマスになるように、ひもでグリッドを{張|は}ることがよくあります。そうすると、{遺物|いぶつ}がどこにあったかを{正確|せいかく}に{書|か}くことができます。{碁盤|ごばん}の{目|め}のような{街路|がいろ}のこともこう{呼|よ}びます。'})
fix('s.överlappa.1',
    examples=[{'sv': 'De två fåglarnas områden överlappar varandra.', 'ja': '{二|に}{羽|わ}の{鳥|とり}の{行動|こうどう}{範囲|はんい}は{重|かさ}なり{合|あ}っています。'},
              {'sv': 'Kurserna överlappade varandra med en vecka.', 'ja': 'その{二|ふた}つのコースは、{一週間|いっしゅうかん}{重|かさ}なっていました。'}],
    explanation={
    'sv': 'Två saker överlappar när de delvis ligger på samma plats eller handlar om samma sak, men inte helt. Om två djur till en del använder samma mat eller samma område, säger man att deras områden överlappar. Ordet används också om tider och ansvar: våra semestrar överlappar en vecka.',
    'ja': '「överlappa」は、{二|ふた}つのものが{完全|かんぜん}にではなく、{一部|いちぶ}だけ{同|おな}じ{場所|ばしょ}や{内容|ないよう}にかかることです。{二|に}{種類|しゅるい}の{動物|どうぶつ}が{同|おな}じ{食|た}べ{物|もの}や{場所|ばしょ}を{一部|いちぶ}{使|つか}うとき、その{範囲|はんい}が「överlappar（{重|かさ}なる）」と{言|い}います。{時間|じかん}や{責任|せきにん}にも{使|つか}います：「våra semestrar överlappar en vecka（{休暇|きゅうか}が{一週間|いっしゅうかん}{重|かさ}なる）」。'},
    frame={'subject': 'Områdena', 'complement': 'varandra'})
fix('s.enhetlig.1', examples=[
    {'sv': 'Alla sidor på webbplatsen har en enhetlig stil.', 'ja': 'そのウェブサイトは、すべてのページのスタイルが{統一|とういつ}されています。'},
    {'sv': 'Alla knappar ska vara enhetliga.', 'ja': 'ボタンはすべて{統一|とういつ}されていなければなりません。'}])
fix('s.pixel.1', defSv='En av de många små fyrkanter som en digital bild består av.',
    defJa='デジタルの{画像|がぞう}をつくっている、たくさんの{小|ちい}さな{四角|しかく}の{一|ひと}つ。',
    explanation={
    'sv': 'En digital bild består av tusentals små fyrkanter som kallas pixlar. Varje pixel har en enda färg. Datorn sparar bilden som en matris: varje element är ett tal som säger vilken färg pixeln har. Ju fler pixlar, desto skarpare bild.',
    'ja': 'デジタルの{画像|がぞう}は、ピクセルと{呼|よ}ばれる{何千|なんぜん}もの{小|ちい}さな{四角|しかく}でできています。{各|かく}ピクセルは{一|ひと}つの{色|いろ}だけをもちます。コンピューターは{画像|がぞう}を{行列|ぎょうれつ}として{保存|ほぞん}し、{各成分|かくせいぶん}がピクセルの{色|いろ}を{表|あらわ}す{数|かず}になります。ピクセルが{多|おお}いほど、{画像|がぞう}はくっきりします。'})

reading = ('Hur en webbsida får sitt utseende', [
 'När man öppnar en webbsida i en webbläsare ser man först sidans utseende: färger, bilder och text. Bakom utseendet finns regler i en stilmall. Där skriver den som bygger sidan till exempel vilken bakgrundsfärg sidan ska ha och vilken teckenstorlek texten ska ha.',
 'Många webbplatser bygger sina sidor på ett rutnät. Rutnätet syns inte för besökaren, men det delar in sidan i lika breda delar. En bild kan ta upp två delar och en text en del. Rutnätet gör det lätt att placera saker på samma sätt på alla sidor.',
 'Ofta vill man centrera en rubrik eller en knapp, så att den hamnar mitt på sidan. Ibland ser det ändå inte helt rätt ut. Då får man justera avståndet lite. Storlekar och avstånd anges ofta i pixlar. En pixel är en av de små fyrkanter som en bild på en dator består av.',
 'Ett vanligt fel är att två saker överlappar varandra. En bild kan till exempel delvis täcka en text, så att texten blir svår att läsa. Det kan hända när fönstret i webbläsaren är smalt.',
 'Till sist bör utseendet vara enhetligt. Alla sidor ska ha samma färger, samma typ av knappar och samma teckenstorlek i rubrikerna. Då känner besökaren igen sig och hittar lättare på webbplatsen.'],
 [ch('q1', 'detail', 'Var skriver man vilken bakgrundsfärg en sida ska ha?', ['I en stilmall', 'I webbläsaren', 'I en bild', 'I rutnätet'],
     'Där skriver den som bygger sidan till exempel vilken bakgrundsfärg sidan ska ha och vilken teckenstorlek texten ska ha.', 'スタイルシートに、{背景色|はいけいしょく}や{文字|もじ}の{大|おお}きさなどの{決|き}まりを{書|か}きます。'),
  tf('q2', 'detail', 'Besökaren kan se rutnätet på sidan.', False,
     'Rutnätet syns inte för besökaren, men det delar in sidan i lika breda delar.', 'グリッドは{訪問者|ほうもんしゃ}には{見|み}えませんが、ページを{同|おな}じ{幅|はば}の{部分|ぶぶん}に{分|わ}けています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Rubriken står inte mitt på sidan. Kan du … den?”', ['centrera', 'överlappa', 'skriva om', 'dela in'],
     'Ofta vill man centrera en rubrik eller en knapp, så att den hamnar mitt på sidan.', '{見出|みだ}しをページの{真|ま}ん{中|なか}に{置|お}きたいときは「centrera」を{使|つか}います。'),
  tf('q4', 'inference', 'Om en bild överlappar en text kan det bli svårt att läsa texten.', True,
     'En bild kan till exempel delvis täcka en text, så att texten blir svår att läsa.', '{画像|がぞう}が{文字|もじ}に{重|かさ}なると、{文字|もじ}が{読|よ}みにくくなります。'),
  ch('q5', 'inference', 'Varför bör en webbplats ha ett enhetligt utseende?', ['Besökaren känner igen sig och hittar lättare', 'Sidan blir snabbare', 'Bilderna får fler pixlar', 'Texten blir större'],
     'Då känner besökaren igen sig och hittar lättare på webbplatsen.', '{見|み}た{目|め}が{統一|とういつ}されていると、{訪問者|ほうもんしゃ}は{迷|まよ}わずに{目的|もくてき}のページを{見|み}つけやすくなります。')])
conv = ('Ni pratar om hur webbplatser och appar ser ut.',
 ['Vilken webbplats tycker du har ett snyggt utseende? Varför?', 'Vilken teckenstorlek och bakgrundsfärg är lättast att läsa för dig?',
  'Har du sett en sida där text och bilder överlappar varandra? Vad hände?', 'Är det viktigt att en webbplats är enhetlig, eller kan varje sida se olika ut?'])
gk(129, 'webbsidans-utseende', 'Webbsidans utseende', 'ウェブページの{見|み}た{目|め}',
   'Lär dig beskriva hur en webbsida får sina färger, sin text och sin ordning, och vad man gör när något hamnar fel på sidan.',
   'ウェブページの{色|いろ}や{文字|もじ}、{配置|はいち}がどのように{決|き}まるか、そしてページの{上|うえ}で{何|なに}かがずれたときにどうするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['webb', 'design', 'teknik'])
