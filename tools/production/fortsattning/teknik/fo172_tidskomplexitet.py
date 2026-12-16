import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.körtid.1', defSv='Den tid det tar för en dator att köra ett datorprogram eller en algoritm.', explanation={
 'sv': 'Körtid är hur lång tid ett datorprogram behöver från start till slut. Den beror både på hur snabb datorn är och på hur bra algoritmen är. Ordet kommer från verbet köra, som man också använder om datorer: man kör en app eller en algoritm på datorn.',
 'ja': '「körtid」は、プログラムが{始|はじ}まってから{終|お}わるまでにかかる{時間|じかん}です。コンピューターの{速|はや}さと、アルゴリズムのよさの{両方|りょうほう}で{決|き}まります。{動詞|どうし}「köra（{運転|うんてん}する）」から{来|き}た{言葉|ことば}で、コンピューターについても「köra en app（アプリを{実行|じっこう}する）」のように{使|つか}います。'})
fix('s.komplexitet.1', explanation={
 'sv': 'Komplexiteten säger inte hur många sekunder en algoritm tar, utan hur tiden växer när det som den ska arbeta med blir större. Om tiden fördubblas när listan blir dubbelt så lång, växer den i samma takt som listan. Om tiden i stället blir fyra gånger så lång, växer den med kvadraten. I vardagen betyder komplexitet hur svårt något är att förstå, till exempel komplexiteten i ett problem.',
 'ja': '「komplexitet」は、アルゴリズムが{何秒|なんびょう}かかるかではなく、{扱|あつか}うデータが{大|おお}きくなると{時間|じかん}がどう{増|ふ}えるかを{表|あらわ}します。リストが{二倍|にばい}になると{時間|じかん}も{二倍|にばい}になるなら、{時間|じかん}はリストと{同|おな}じ{割合|わりあい}で{増|ふ}えます。{時間|じかん}が{四倍|よんばい}になるなら{二乗|にじょう}で{増|ふ}えます。ふだんの{言葉|ことば}では「{複雑|ふくざつ}さ」という{意味|いみ}で、{問題|もんだい}の{複雑|ふくざつ}さなどについて{使|つか}います。'})
fix('s.tidskomplexitet.1', explanation={
 'sv': 'Tidskomplexitet handlar inte om hur många sekunder en algoritm tar på din dator, utan om hur tiden växer när indata blir större. Om listan blir tio gånger längre, tar det då tio gånger längre tid, hundra gånger längre tid eller nästan lika lång tid? Körtiden är den verkliga tiden en gång, medan tidskomplexiteten beskriver hur algoritmen beter sig när datamängden växer. Komplexitet kan också gälla minnet.',
 'ja': '{時間計算量|じかんけいさんりょう}とは、アルゴリズムがあなたのコンピューターで{何秒|なんびょう}かかるかではなく、{入力|にゅうりょく}データが{大|おお}きくなったときに{時間|じかん}がどう{増|ふ}えるかを{表|あらわ}すものです。リストが10{倍|ばい}{長|なが}くなったら、{時間|じかん}は10{倍|ばい}かかるのか、100{倍|ばい}かかるのか、それともほとんど{同|おな}じなのか、ということです。「körtid（{実行時間|じっこうじかん}）」は{一回|いっかい}の{実際|じっさい}の{時間|じかん}ですが、{時間計算量|じかんけいさんりょう}はデータが{増|ふ}えたときのアルゴリズムのふるまいを{表|あらわ}します。{計算量|けいさんりょう}はメモリについて{言|い}うこともあります。'})
fix('s.ta-tid-på.1', examples=[{'sv': 'Vi tar tid på hur länge datorn arbetar.', 'ja': 'コンピューターがどのくらいの{時間|じかん}{動|うご}くかを{計|はか}ります。'}],
 frame={'subject': 'Vi', 'complement': 'sökningen'})
fix('s.konstant-adj.1', explanation={
 'sv': 'Konstant betyder att något är lika stort hela tiden. I vardagen talar man om konstant fart, konstant temperatur eller ett konstant ljud. När man skriver kod säger man att en algoritm tar konstant tid när den är lika snabb oavsett hur mycket data det finns, till exempel när man tar det första elementet i en lista. Substantivet en konstant är ett tal som inte ändras; adjektivet beskriver något som inte ändras.',
 'ja': '「konstant」は、いつも{同|おな}じ{大|おお}きさであることです。ふだんは、{一定|いってい}の{速度|そくど}、{一定|いってい}の{温度|おんど}、{絶|た}え{間|ま}ない{音|おと}などについて{言|い}います。コードを{書|か}くときは、データがどれだけあっても{同|おな}じ{速|はや}さで{終|お}わるアルゴリズムを「konstant tid（{定数時間|ていすうじかん}）」と{言|い}います。たとえばリストの{最初|さいしょ}の{要素|ようそ}を{取|と}るときです。{名詞|めいし}の「en konstant」は{変|か}わらない{数|かず}（{定数|ていすう}）で、{形容詞|けいようし}は{変|か}わらないものを{説明|せつめい}します。'})
fix('s.kvadratisk.2', explanation={
 'sv': 'En algoritm är kvadratisk när den jämför varje sak med alla andra saker. Med tio namn blir det ungefär hundra jämförelser, och med tusen namn ungefär en miljon. Därför fungerar en kvadratisk algoritm bra med lite data men blir mycket långsam när datamängden växer. En linjär algoritm växer bara lika mycket som indata, och en algoritm vars tid fördubblas för varje ny sak växer ännu mycket snabbare än en kvadratisk.',
 'ja': 'アルゴリズムが{二乗|にじょう}になるのは、それぞれのものをほかのすべてのものと{比|くら}べるときです。{名前|なまえ}が10{個|こ}なら{比較|ひかく}はおよそ100{回|かい}、1000{個|こ}ならおよそ100{万回|まんかい}になります。そのため、{二乗|にじょう}のアルゴリズムはデータが{少|すく}なければうまくいきますが、データが{増|ふ}えるととても{遅|おそ}くなります。「linjär（{線形|せんけい}の）」アルゴリズムは{入力|にゅうりょく}と{同|おな}じだけしか{増|ふ}えず、ものが{一|ひと}つ{増|ふ}えるたびに{時間|じかん}が{二倍|にばい}になるアルゴリズムは、{二乗|にじょう}よりもさらにずっと{速|はや}く{増|ふ}えます。'})
fix('s.logaritmisk.1', explanation={
 'sv': 'En logaritmisk algoritm halverar problemet i varje steg, som när man letar efter ett ord i en ordbok genom att öppna den på mitten. Med tusen ord behövs ungefär tio steg och med en miljon ord ungefär tjugo. Därför är logaritmiska algoritmer mycket snabba, även med stora datamängder. Motsatsen är tillväxt som går snabbare och snabbare, till exempel när något fördubblas i varje steg.',
 'ja': '{対数|たいすう}のアルゴリズムは、{辞書|じしょ}を{真|ま}ん{中|なか}で{開|ひら}いて{言葉|ことば}を{探|さが}すときのように、{一歩|いっぽ}ごとに{問題|もんだい}を{半分|はんぶん}にします。{言葉|ことば}が1000{語|ご}ならおよそ10ステップ、100{万語|まんご}でもおよそ20ステップで{済|す}みます。そのため、{対数|たいすう}のアルゴリズムは{大量|たいりょう}のデータでもとても{速|はや}いのです。その{反対|はんたい}は、たとえば{一歩|いっぽ}ごとに{二倍|にばい}になるような、どんどん{速|はや}くなる{増加|ぞうか}です。'})
fix('s.minnesanvändning.1', defSv='Hur mycket av datorns minne som ett datorprogram använder.',
 explanation={
 'sv': 'Minnesanvändning visar hur mycket plats en app tar i datorns minne medan den körs. Om en app har hög minnesanvändning kan datorn bli seg, eftersom andra appar inte får plats. Man kan se minnesanvändningen i en app som visar vad datorn arbetar med. Hur snabbt datorn arbetar beror på många saker, och minnesanvändningen är bara en av dem.',
 'ja': 'メモリ{使用量|しようりょう}は、アプリが{動|うご}いている{間|あいだ}にコンピューターのメモリをどのくらい{占|し}めているかを{表|あらわ}します。メモリ{使用量|しようりょう}が{多|おお}いと、ほかのアプリが{入|はい}りきらないので、コンピューターの{動|うご}きが{遅|おそ}くなることがあります。メモリ{使用量|しようりょう}は、コンピューターの{作業|さぎょう}を{表示|ひょうじ}するアプリで{見|み}ることができます。コンピューターがどのくらい{速|はや}く{動|うご}くかは{多|おお}くのことで{決|き}まり、メモリ{使用量|しようりょう}はその{一|ひと}つにすぎません。'})
reading = ('Hur snabb är en algoritm?', [
 'När man vill veta hur snabb en algoritm är, kan man ta tid på den. Man får då algoritmens körtid, alltså hur många sekunder den behöver. Men körtiden beror också på datorn och på hur mycket data som finns. Därför talar man om tidskomplexitet: hur mycket längre tid algoritmen behöver när indata blir större.',
 'Den bästa sorten är konstant tid. Att hämta det första elementet i en lista tar lika lång tid, oavsett om listan har tio eller tio miljoner element.',
 'Om man letar efter ett namn genom att gå igenom en lista från början, är tiden linjär. När listan blir dubbelt så lång, tar det ungefär dubbelt så lång tid. En algoritm som jämför varje namn med alla andra namn är kvadratisk. Om listan blir dubbelt så lång, tar det fyra gånger så lång tid.',
 'En logaritmisk algoritm halverar problemet i varje steg, som när man öppnar en ordbok på mitten och sedan bara letar i den ena halvan. Med en miljon ord behövs bara ungefär tjugo steg. Värst är exponentiell tid, där tiden fördubblas för varje ny sak. Sådana algoritmer klarar bara mycket små problem.',
 'Komplexitet gäller inte bara tid. Minnesanvändning, alltså hur mycket av datorns minne algoritmen behöver, kan också växa när indata blir större.'],
 [ch('q1', 'detail', 'Varför räcker det inte att ta tid på en algoritm?', ['Körtiden beror också på datorn och mängden data', 'Det tar för lång tid', 'Datorn kan inte mäta tid', 'Algoritmen ändras varje gång'],
     'Men körtiden beror också på datorn och på hur mycket data som finns.', '{実行時間|じっこうじかん}はコンピューターやデータの{量|りょう}にも{左右|さゆう}されるからです。'),
  tf('q2', 'detail', 'Att hämta det första elementet tar längre tid i en lång lista.', False,
     'Att hämta det första elementet i en lista tar lika lång tid, oavsett om listan har tio eller tio miljoner element.', '{最初|さいしょ}の{要素|ようそ}を{取|と}り{出|だ}す{時間|じかん}は、リストの{長|なが}さに{関係|かんけい}なく{同|おな}じです。'),
  ch('q3', 'usage', 'Hur växer tiden för en kvadratisk algoritm när listan blir dubbelt så lång?', ['Den blir fyra gånger så lång', 'Den blir dubbelt så lång', 'Den är lika lång', 'Den ökar med ett steg'],
     'Om listan blir dubbelt så lång, tar det fyra gånger så lång tid.', '{二乗|にじょう}のアルゴリズムでは、リストが2{倍|ばい}になると{時間|じかん}は4{倍|ばい}になります。'),
  tf('q4', 'inference', 'En logaritmisk algoritm passar bra för mycket stora datamängder.', True,
     'Med en miljon ord behövs bara ungefär tjugo steg.', '100{万語|まんご}でも{約|やく}20ステップで{済|す}むので、{大量|たいりょう}のデータに{向|む}いています。'),
  ch('q5', 'inference', 'Vilken sorts algoritm klarar sämst ett stort problem?', ['En exponentiell', 'En logaritmisk', 'En linjär', 'En med konstant tid'],
     'Sådana algoritmer klarar bara mycket små problem.', '{指数関数的|しすうかんすうてき}なアルゴリズムは、とても{小|ちい}さな{問題|もんだい}しか{扱|あつか}えません。')])
conv = ('Ni pratar om hur man letar och sorterar, i datorer och i vardagen.',
 ['Hur letar du efter ett ord i en ordbok?', 'Har du märkt att en app blir långsammare med tiden? Vad tror du att det beror på?',
  'Vad i vardagen växer i samma takt, och vad växer mycket snabbare?', 'Är det viktigare att en app är snabb eller att den använder lite minne?'])
fo(172, 'tidskomplexitet', 'Tidskomplexitet', '{時間計算量|じかんけいさんりょう}',
   'Lär dig beskriva hur snabb en algoritm är när datamängden växer, och jämföra olika sätt som tiden kan växa på.',
   'データが{増|ふ}えたときにアルゴリズムがどのくらい{速|はや}いかを{説明|せつめい}し、{時間|じかん}の{増|ふ}え{方|かた}のいろいろな{種類|しゅるい}を{比|くら}べられるようになります。',
   'C1', reading, conv, tags=['teknik', 'programmering', 'algoritmer'])
