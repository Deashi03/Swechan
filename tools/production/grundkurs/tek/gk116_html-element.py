import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.underhålla.2', defSv='Ta hand om något så att det fortsätter att fungera bra, till exempel ett hus eller en app.',
    defJa='{家|いえ}やアプリなどが、よい{状態|じょうたい}で{動|うご}き{続|つづ}けるように{手入|てい}れをする。',
    explanation={
    'sv': 'Att underhålla något betyder att man tar hand om det hela tiden, så att det inte blir sämre. En app måste också underhållas: man rättar buggar, uppdaterar och ändrar koden när världen förändras. Kod som saknar kommentarer och dokumentation är svår att underhålla. Att uppdatera är en del av arbetet, men underhålla handlar om hela arbetet under lång tid.',
    'ja': '「underhålla」は、{悪|わる}くならないように、ずっと{手入|てい}れを{続|つづ}けることです。アプリもメンテナンスが{必要|ひつよう}です。バグを{直|なお}し、アップデートし、{世|よ}の{中|なか}の{変化|へんか}に{合|あ}わせてコードを{変|か}えます。コメントやドキュメントのないコードは、メンテナンスが{難|むずか}しくなります。「uppdatera（{更新|こうしん}する）」はその{仕事|しごと}の{一部|いちぶ}ですが、「underhålla」は{長|なが}い{期間|きかん}にわたる{仕事|しごと}{全体|ぜんたい}を{指|さ}します。'})
fix('s.kodgranskning.1', explanation={
    'sv': 'Vid en kodgranskning läser en kollega igenom koden och letar efter fel, otydliga namn och saker som kan göras enklare. Många företag har en regel att ingen kod får användas innan någon annan har granskat den. Granska är det vanliga verbet, medan kodgranskning är namnet på just det här arbetet.',
    'ja': 'コードレビューでは、{同僚|どうりょう}がコードを{読|よ}んで、{誤|あやま}り、わかりにくい{名前|なまえ}、もっと{簡単|かんたん}にできるところを{探|さが}します。{多|おお}くの{会社|かいしゃ}には、ほかの{人|ひと}が{確認|かくにん}するまでコードを{使|つか}ってはいけないという{決|き}まりがあります。「granska（よく{調|しら}べる）」は{一般的|いっぱんてき}な{動詞|どうし}で、「kodgranskning」はこの{作業|さぎょう}の{名前|なまえ}です。'})
fix('s.webbutvecklare.1', defSv='En person som bygger webbplatser och appar som fungerar i webbläsaren.',
    defJa='ウェブサイトや、ブラウザで{動|うご}くアプリを{作|つく}る{人|ひと}。')
fix('s.tagg.3', examples=[{'sv': 'Det fanns taggar på hela väggen.', 'ja': '{壁|かべ}じゅうに{落書|らくが}きのサインがありました。'}])
fix('s.tagg.1', examples=[{'sv': 'Rosen har vassa taggar.', 'ja': 'バラには{鋭|するど}いとげがあります。'}])
fix('s.attribut.3', explanation={
    'sv': 'Ett attribut ger mer information om ett element. Det står inne i taggen i början, med ett namn, ett likhetstecken och ett värde inom citattecken. En bild har till exempel ett attribut som talar om var bilden finns.',
    'ja': '{属性|ぞくせい}は、{要素|ようそ}についての{追加|ついか}の{情報|じょうほう}です。{始|はじ}めのタグの{中|なか}に、{名前|なまえ}、イコール、そして{引用符|いんようふ}で{囲|かこ}んだ{値|あたい}の{順|じゅん}に{書|か}きます。たとえば{画像|がぞう}には、その{画像|がぞう}がどこにあるかを{伝|つた}える{属性|ぞくせい}があります。'})
fix('s.stycke.1', defSv='En del av en text som börjar på en ny rad. I en lag är ett stycke en del av en regel med eget nummer.',
    explanation={
    'sv': 'Ett stycke är en del av en text, och ett nytt stycke börjar på en ny rad. I lagar är en regel med eget nummer ofta delad i flera stycken, och man säger till exempel 4 § andra stycket. Ordet stycke kan också betyda en bit av något, till exempel ett stycke tårta.',
    'ja': '「stycke」は{文章|ぶんしょう}の{一部分|いちぶぶん}で、{新|あたら}しい{段落|だんらく}は{新|あたら}しい{行|ぎょう}から{始|はじ}まります。{法律|ほうりつ}では、{番号|ばんごう}のついた{一|ひと}つの{条|じょう}がいくつかの「stycke」に{分|わ}かれていることが{多|おお}く、「4 § andra stycket（{第|だい}4{条|じょう}{第|だい}2{項|こう}）」のように{言|い}います。「ett stycke tårta（ケーキ{一切|ひとき}れ）」のように「{一部分|いちぶぶん}、{一切|ひとき}れ」という{意味|いみ}もあります。'})

reading = ('Hur en webbplats byggs', [
 'En webbutvecklare bygger webbplatser och appar som fungerar i webbläsaren. Grunden för nästan varje webbplats är HTML. HTML är ett märkspråk. Det betyder att det inte räknar eller fattar beslut, som ett programmeringsspråk gör. I stället visar det vad varje del av texten är, till exempel en rubrik, ett stycke eller en lista.',
 'För att visa det använder man taggar. En tagg står mellan tecknen < och >. Ett stycke text börjar med taggen <p> och slutar med taggen </p>. Lägg märke till snedstrecket: det visar att taggen stänger stycket. Om man glömmer att stänga en tagg kan resten av sidan se konstig ut.',
 'Taggarna och allt som står mellan dem kallas ett element. En rubrik med sin text är ett element, och en bild är ett annat. Ett element kan också ha attribut, alltså extra uppgifter inne i taggen. En länk har till exempel ett attribut som säger vilken adress länken går till.',
 'En webbplats är aldrig helt klar. Man måste underhålla den, och det betyder att man tar hand om den hela tiden. Man rättar fel och uppdaterar text och kod när något har ändrats.',
 'Innan ny kod läggs ut på webbplatsen gör många företag en kodgranskning. Då läser en annan webbutvecklare koden och letar efter fel. Två personer ser ofta mer än en.'],
 [ch('q1', 'detail', 'Vilket tecken visar att en tagg stänger ett element?', ['Ett snedstreck', 'Ett likhetstecken', 'Ett citattecken', 'En siffra'],
     'Lägg märke till snedstrecket: det visar att taggen stänger stycket.', 'スラッシュは、そのタグが{段落|だんらく}を{閉|と}じることを{示|しめ}します。'),
  tf('q2', 'detail', 'HTML kan räkna och fatta beslut, precis som ett programmeringsspråk.', False,
     'Det betyder att det inte räknar eller fattar beslut, som ett programmeringsspråk gör.', 'HTMLはマークアップ{言語|げんご}なので、{計算|けいさん}も{判断|はんだん}もしません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Adressen som länken går till står i ett … inne i taggen.”', ['attribut', 'stycke', 'snedstreck', 'märkspråk'],
     'En länk har till exempel ett attribut som säger vilken adress länken går till.', 'リンクの{行|い}き{先|さき}のアドレスは、タグの{中|なか}の{属性|ぞくせい}に{書|か}かれます。'),
  tf('q4', 'inference', 'En webbutvecklare har mycket arbete kvar även efter att webbplatsen har lagts ut på nätet.', True,
     'En webbplats är aldrig helt klar.', 'ウェブサイトは{決|けっ}して{完成|かんせい}しないので、{公開|こうかい}した{後|あと}もメンテナンスや{更新|こうしん}の{仕事|しごと}が{続|つづ}きます。'),
  ch('q5', 'inference', 'Varför gör många företag en kodgranskning?', ['För att en annan person kan hitta fel som man själv inte ser', 'För att HTML inte har några taggar', 'För att webbläsaren läser koden långsamt', 'För att koden ska bli längre'],
     'Två personer ser ofta mer än en.', '{二人|ふたり}で{見|み}ると、{一人|ひとり}では{気|き}づかない{誤|あやま}りが{見|み}つかりやすいからです。')])
conv = ('Ni pratar om webbplatser som ni använder ofta och om hur de är byggda.',
 ['Vilken webbplats använder du oftast? Vad tycker du om den?', 'Vad gör en webbplats lätt eller svår att använda?',
  'Har du sett en webbplats som inte var uppdaterad? Hur märkte du det?', 'Skulle du vilja lära dig att bygga en webbplats? Varför eller varför inte?'])
gk(116, 'html-element', 'HTML-element', 'HTMLの{要素|ようそ}',
   'Lär dig förstå hur HTML bygger upp en webbsida, så att du kan följa en nybörjarkurs i webbutveckling och berätta hur en webbplats sköts efter att den har publicerats.',
   'HTMLがウェブページをどのように{組|く}み{立|た}てるかを{理解|りかい}し、ウェブ{開発|かいはつ}の{入門|にゅうもん}{講座|こうざ}についていけるようになります。また、ウェブサイトが{公開|こうかい}された{後|あと}にどのように{管理|かんり}されるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['programmering', 'webb', 'teknik'])
