import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.algoritm.1', explanation={
 'sv': 'En algoritm är en rad steg som en dator följer. På sociala medier räknar algoritmen ut vad du tycker om, utifrån vad du har klickat på, gillat och tittat länge på. Sedan visar den mer av samma sak. Därför kan två personer se helt olika saker i samma app.',
 'ja': '「algoritm」は、コンピューターがたどる{一連|いちれん}の{手順|てじゅん}です。SNSでは、あなたがクリックしたもの、「いいね」したもの、{長|なが}く{見|み}たものから、アルゴリズムがあなたの{好|この}みを{計算|けいさん}し、{同|おな}じようなものをもっと{表示|ひょうじ}します。そのため、{同|おな}じアプリでも、{二人|ふたり}がまったく{違|ちが}うものを{見|み}ることがあります。'})
fix('s.instruktion.2', explanation={
 'sv': 'En instruktion till en dator är ett enda kort steg, till exempel ”gå ett steg fram” eller ”lägg ihop två tal”. Ett datorprogram består av många instruktioner, och datorn följer dem i ordning. Ordet instruktion används också om text som säger hur man ska göra något, till exempel när man bygger en möbel.',
 'ja': 'コンピューターへの「instruktion（{命令|めいれい}）」は、「{一歩|いっぽ}{前|まえ}に{進|すす}む」や「{二|ふた}つの{数|かず}を{足|た}す」のような、{一|ひと}つの{短|みじか}いステップです。プログラムはたくさんの{命令|めいれい}でできていて、コンピューターはそれを{順番|じゅんばん}に{実行|じっこう}します。「instruktion」は、{家具|かぐ}を{組|く}み{立|た}てるときのように、やり{方|かた}を{説明|せつめい}する{文章|ぶんしょう}にも{使|つか}います。'})
fix('s.regel.2', examples=[{'sv': 'Hon drog för regeln på dörren till garaget.', 'ja': '{彼女|かのじょ}はガレージのドアのかんぬきを{掛|か}けました。'}])
fix('s.regel.3', defSv='En lång, smal bit trä som står inne i en vägg. Många sådana står bredvid varandra och bildar väggens ram.')
fix('s.flödesschema.1', explanation={
 'sv': 'Ett flödesschema visar en process som en bild. Varje ruta är ett steg, pilarna visar vad som kommer sedan, och en ruta med fyra hörn som står på spetsen är en fråga med två svar, till exempel ja eller nej. Man använder flödesscheman både när man skriver datorprogram och på arbetsplatser, till exempel för att visa hur en ansökan behandlas. En instruktion är ett enda steg, medan flödesschemat visar alla steg på en gång.',
 'ja': 'フローチャートは、{手順|てじゅん}を{一枚|いちまい}の{図|ず}で{表|あらわ}したものです。{四角|しかく}の{一|ひと}つ{一|ひと}つが{一|ひと}つのステップで、{矢印|やじるし}が{次|つぎ}に{何|なに}をするかを{示|しめ}します。ひし{形|がた}は「はい・いいえ」のように{答|こた}えが{二|ふた}つある{質問|しつもん}です。フローチャートはプログラミングでも{職場|しょくば}でも{使|つか}われ、たとえば{申請|しんせい}がどう{処理|しょり}されるかを{示|しめ}すのに{使|つか}います。「instruktion（{命令|めいれい}）」は{一|ひと}つのステップですが、フローチャートはすべてのステップを{一度|いちど}に{見|み}せます。'})
fix('s.pseudokod.1', defSv='Stegen i ett datorprogram skrivna med vanliga ord, innan man skriver den riktiga koden.', explanation={
 'sv': 'Pseudokod är en plan för ett datorprogram. Man skriver stegen på svenska eller engelska, ofta med siffror och korta rader, till exempel ”1. Läs in alla namn. 2. Sortera namnen. 3. Visa listan.” Datorn kan inte köra pseudokod, men människor förstår den lätt, oavsett vilket språk för datorer de kan. Ett flödesschema visar samma sak med rutor och pilar, medan pseudokod är text.',
 'ja': '{擬似|ぎじ}コードは、プログラムの{計画|けいかく}です。{手順|てじゅん}をスウェーデン{語|ご}や{英語|えいご}で、たいてい{番号|ばんごう}をつけた{短|みじか}い{行|ぎょう}で{書|か}きます。たとえば「1. すべての{名前|なまえ}を{読|よ}み{込|こ}む。2. {名前|なまえ}を{並|なら}べ{替|か}える。3. リストを{表示|ひょうじ}する」のように{書|か}きます。コンピューターは{擬似|ぎじ}コードを{実行|じっこう}できませんが、{人|ひと}は、どのプログラミング{言語|げんご}を{知|し}っていても{簡単|かんたん}に{理解|りかい}できます。フローチャートは{同|おな}じことを{四角|しかく}と{矢印|やじるし}で{表|あらわ}しますが、{擬似|ぎじ}コードは{文章|ぶんしょう}です。'})
fix('s.problemlösning.1', examples=[
 {'sv': 'Att skriva datorprogram handlar mycket om problemlösning.', 'ja': 'プログラムを{書|か}くことは、{問題解決|もんだいかいけつ}と{深|ふか}く{関|かか}わっています。'},
 {'sv': 'I annonsen står det att man ska vara bra på problemlösning.', 'ja': 'その{広告|こうこく}には、{問題解決|もんだいかいけつ}が{得意|とくい}であることと{書|か}いてあります。'}])
fix('s.optimera.1', explanation={
 'sv': 'Att optimera betyder att man förbättrar något tills det inte går att göra mycket bättre. En programmerare optimerar koden så att den går snabbare, ett företag optimerar sina transporter så att lastbilarna kör kortare vägar, och en webbsida kan vara optimerad för mobilen. Effektivisera handlar mest om att få mer gjort med mindre arbete, medan optimera betyder att man söker den bästa möjliga lösningen.',
 'ja': '「optimera（{最適化|さいてきか}する）」は、これ{以上|いじょう}あまり{良|よ}くできないところまで{改善|かいぜん}することです。プログラマーはコードがもっと{速|はや}く{動|うご}くように{最適化|さいてきか}し、{会社|かいしゃ}はトラックがもっと{短|みじか}い{道|みち}を{走|はし}るように{輸送|ゆそう}を{最適化|さいてきか}します。ウェブページがスマートフォン{向|む}けに{最適化|さいてきか}されていることもあります。「effektivisera（{効率化|こうりつか}する）」は{主|おも}に、より{少|すく}ない{労力|ろうりょく}でより{多|おお}くのことをすることですが、「optimera」は{最|もっと}も{良|よ}い{解決策|かいけつさく}を{探|さが}すことです。'})
reading = ('Vad är en algoritm?', [
 'En algoritm är en rad steg som löser ett problem. Varje steg är en instruktion, och datorn följer instruktionerna i ordning. Men algoritmer finns inte bara i datorer. Ett recept på en kaka är också en algoritm.',
 'När man ska skriva en algoritm börjar man med problemlösning. Först gäller det att bryta ner problemet i mindre delar. Sedan skriver man ofta stegen i pseudokod, alltså med vanliga ord, eller ritar ett flödesschema med rutor och pilar. Det gör det lättare att se om något saknas, innan man skriver den riktiga koden.',
 'Ett vanligt exempel är att sortera en lista med tal. En enkel algoritm har en regel: jämför två tal som står bredvid varandra. Om det första är större än det andra, får de byta plats. Datorn går igenom listan många gånger, tills inget tal behöver flytta.',
 'Ett annat exempel är kartan i mobilen. Där räknar en algoritm ut den kortaste vägen mellan två platser. Den kortaste vägen är inte alltid den snabbaste, och därför tar många appar också hänsyn till kö och vägarbeten.',
 'En algoritm som fungerar är inte alltid bra nog. Om listan har miljoner tal kan den enkla sorteringen ta mycket lång tid. Då försöker man optimera algoritmen, så att den gör samma sak med färre steg.'],
 [ch('q1', 'detail', 'Vad gör man ofta innan man skriver den riktiga koden?', ['Skriver pseudokod eller ritar ett flödesschema', 'Sorterar en lista', 'Byter dator', 'Frågar efter den kortaste vägen'],
     'Sedan skriver man ofta stegen i pseudokod, alltså med vanliga ord, eller ritar ett flödesschema med rutor och pilar.', '{本当|ほんとう}のコードの{前|まえ}に、{擬似|ぎじ}コードを{書|か}いたりフローチャートを{描|か}いたりします。'),
  tf('q2', 'detail', 'Algoritmer finns bara i datorer.', False,
     'Men algoritmer finns inte bara i datorer.', 'アルゴリズムはコンピューターの{中|なか}だけにあるわけではありません。ケーキのレシピもアルゴリズムです。'),
  ch('q3', 'usage', 'Vad händer med två tal i listan om det första är större?', ['De byter plats', 'De försvinner', 'De läggs ihop', 'De står kvar'],
     'Om det första är större än det andra, får de byta plats.', '{最初|さいしょ}の{数|かず}のほうが{大|おお}きければ、{二|ふた}つの{数|かず}の{場所|ばしょ}を{入|い}れ{替|か}えます。'),
  tf('q4', 'inference', 'Den kortaste vägen kan ta längre tid än en annan väg.', True,
     'Den kortaste vägen är inte alltid den snabbaste, och därför tar många appar också hänsyn till kö och vägarbeten.', '{最短経路|さいたんけいろ}でも、{渋滞|じゅうたい}や{工事|こうじ}があれば{時間|じかん}がかかることがあります。'),
  ch('q5', 'inference', 'Varför vill man optimera en algoritm?', ['För att den ska göra samma sak med färre steg', 'För att den ska få fler regler', 'För att listan ska bli längre', 'För att man ska slippa skriva kod'],
     'Då försöker man optimera algoritmen, så att den gör samma sak med färre steg.', '{少|すく}ないステップで{同|おな}じことができるように{最適化|さいてきか}します。')])
conv = ('Ni pratar om algoritmer i vardagen.',
 ['Vilka algoritmer i vardagen kan du komma på, till exempel recept eller vägbeskrivningar?', 'Hur bryter du ner en stor uppgift i mindre delar?',
  'Tar du alltid den kortaste vägen? Varför eller varför inte?', 'Skulle du vilja lära dig skriva kod? Varför?'])
fo(162, 'algoritmer', 'Algoritmer', 'アルゴリズム',
   'Lär dig förklara vad en algoritm är, hur man planerar den steg för steg och varför man vill göra den snabbare.',
   'アルゴリズムとは{何|なに}か、それを{一歩|いっぽ}ずつどう{計画|けいかく}するか、そしてなぜもっと{速|はや}くしたいのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering'])
