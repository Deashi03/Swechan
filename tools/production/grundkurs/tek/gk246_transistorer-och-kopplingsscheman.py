import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.nanometer.1', defSv='En mycket liten längd: en miljon nanometer är en millimeter.',
    defJa='とても{短|みじか}い{長|なが}さの{単位|たんい}。100{万|まん}ナノメートルが1ミリメートル。')
fix('s.chipbrist.1', defSv='Brist på mikrochip, så att fabriker inte kan tillverka så många bilar, mobiler och datorer som de vill.',
    defJa='マイクロチップが{足|た}りず、{工場|こうじょう}が{車|くるま}やスマホ、パソコンなどを{思|おも}うように{作|つく}れないこと。',
    explanation={
    'sv': 'Ordet blev vanligt i nyheterna runt 2021. Då ville många köpa ny elektronik, och fabrikerna som tillverkar mikrochip hann inte med. Biltillverkare fick stoppa sina fabriker, och kunder fick vänta länge på nya bilar. Man säger också halvledarbrist. Brist betyder att det inte finns tillräckligt av något.',
    'ja': 'この{言葉|ことば}は2021{年|ねん}ごろによくニュースに{出|で}るようになりました。そのころ{多|おお}くの{人|ひと}が{新|あたら}しい{電子機器|でんしきき}を{買|か}おうとして、チップを{作|つく}る{工場|こうじょう}が{追|お}いつかなかったのです。{自動車|じどうしゃ}メーカーは{工場|こうじょう}を{止|と}め、お{客|きゃく}さんは{新車|しんしゃ}を{長|なが}く{待|ま}たなければなりませんでした。「halvledarbrist」とも{言|い}います。「brist」は{何|なに}かが{十分|じゅうぶん}にないという{意味|いみ}です。'})
fix('s.chipfabrik.1', examples=[
    {'sv': 'Det kostar väldigt mycket pengar att bygga en ny chipfabrik.', 'ja': '{新|あたら}しい{半導体工場|はんどうたいこうじょう}を{建|た}てるには、ばく{大|だい}なお{金|かね}がかかります。'},
    {'sv': 'Taiwan har några av världens största chipfabriker.', 'ja': '{台湾|たいわん}には{世界最大級|せかいさいだいきゅう}の{半導体工場|はんどうたいこうじょう}がいくつもあります。'}],
    explanation={
    'sv': 'En chipfabrik är en av de dyraste fabrikerna som finns. Där inne måste luften vara renare än på ett sjukhus, och de som arbetar där bär dräkter som täcker hela kroppen. De flesta mikrochip tillverkas i Asien, och därför vill EU och USA bygga fler chipfabriker. Man säger också halvledarfabrik.',
    'ja': '{半導体工場|はんどうたいこうじょう}は、{世界|せかい}でもっともお{金|かね}のかかる{工場|こうじょう}の{一|ひと}つです。{中|なか}の{空気|くうき}は{病院|びょういん}よりもきれいでなければならず、そこで{働|はたら}く{人|ひと}は{全身|ぜんしん}を{覆|おお}う{服|ふく}を{着|き}ます。ほとんどのチップはアジアで{作|つく}られているので、EUやアメリカは{半導体工場|はんどうたいこうじょう}を{増|ふ}やしたいと{考|かんが}えています。「halvledarfabrik」とも{言|い}います。'})
fix('s.transistorradio.1', explanation={
    'sv': 'Före transistorn var en radio stor och tung, och inuti fanns stora delar av glas som blev varma. Med transistorer kunde radion bli liten och gå på batterier, och på 1950- och 1960-talen blev transistorradion populär över hela världen. Många av dem kom från Japan. I dag hörs ordet mest när man talar om gamla tider.',
    'ja': 'トランジスタができる{前|まえ}、ラジオは{大|おお}きくて{重|おも}く、{中|なか}には{熱|あつ}くなるガラスの{大|おお}きな{部品|ぶひん}（{真空管|しんくうかん}）が{入|はい}っていました。トランジスタのおかげでラジオは{小|ちい}さくなり、{電池|でんち}で{動|うご}くようになって、1950～60{年代|ねんだい}に{世界中|せかいじゅう}で{人気|にんき}になりました。その{多|おお}くは{日本製|にほんせい}でした。{今|いま}では{主|おも}に{昔|むかし}の{話|はなし}をするときに{聞|き}く{言葉|ことば}です。'})
fix('s.kopplingsschema.1', defSv='En ritning som visar hur batterier, lampor och andra delar är kopplade till varandra, med ett enkelt tecken för varje del.',
    defJa='{電池|でんち}やランプなどの{部品|ぶひん}がどうつながっているかを、{部品|ぶひん}ごとの{簡単|かんたん}な{記号|きごう}で{示|しめ}した{図|ず}。',
    explanation={
    'sv': 'I ett kopplingsschema ritar man sladdarna som raka linjer. Ett batteri ritas som ett långt och ett kort streck, och en lampa som en ring med ett kryss. Tecknen är nästan likadana i hela världen, så de flesta kan läsa ett schema från ett annat land.',
    'ja': '{回路図|かいろず}では、コードをまっすぐな{線|せん}で{描|か}きます。{電池|でんち}は{長|なが}い{線|せん}と{短|みじか}い{線|せん}で、ランプは×の{入|はい}った{丸|まる}で{表|あらわ}します。{記号|きごう}は{世界|せかい}でほとんど{同|おな}じなので、{多|おお}くの{人|ひと}が{外国|がいこく}の{回路図|かいろず}も{読|よ}めます。'})
fix('s.komponent.2', defSv='En liten del som man bygger elektriska saker av, till exempel en radio eller en mobil.',
    defJa='ラジオやスマートフォンなど、{電気|でんき}で{動|うご}くものを{組|く}み{立|た}てるのに{使|つか}う{小|ちい}さな{部品|ぶひん}。',
    explanation={
    'sv': 'Komponenter är de små delarna i till exempel en radio eller en dator: motstånd, kondensatorer, små lampor och spolar. Man kopplar ihop dem med trådar eller på en platta. Ordet komponent har också andra betydelser, till exempel i matematik.',
    'ja': '{電子部品|でんしぶひん}とは、ラジオやパソコンなどの{中|なか}にある{抵抗器|ていこうき}、コンデンサー、{小|ちい}さなランプ、コイルといった{小|ちい}さな{部品|ぶひん}のことです。{線|せん}や{基板|きばん}でつなぎ{合|あ}わせます。「komponent」には、{数学|すうがく}の「{成分|せいぶん}」など、ほかの{意味|いみ}もあります。'})
fix('s.komponent.1', defSv='I matematik: en av de delar som en pil kan delas upp i, till exempel hur långt den går åt sidan och hur långt den går uppåt.',
    defJa='{数学|すうがく}で、{矢印|やじるし}（ベクトル）を{分|わ}けたときの{各部分|かくぶぶん}。たとえば{横|よこ}にどれだけ、{上|うえ}にどれだけ{進|すす}むか。',
    examples=[
    {'sv': 'Komponenterna 3 och 4 visar att pilen går 3 steg åt sidan och 4 steg uppåt.', 'ja': '{成分|せいぶん}3と4は、{矢印|やじるし}が{横|よこ}に3、{上|うえ}に4{進|すす}むことを{表|あらわ}しています。'},
    {'sv': 'Vindens komponent mot norr är 3 meter per sekund.', 'ja': '{風|かぜ}の{北向|きたむ}きの{成分|せいぶん}は{秒速|びょうそく}3メートルです。'}])
fix('s.komponent.3', examples=[
    {'sv': 'Vila är en viktig komponent i ett friskt liv.', 'ja': '{休息|きゅうそく}は{健康|けんこう}な{生活|せいかつ}の{大切|たいせつ}な{要素|ようそ}です。'},
    {'sv': 'Samarbete är en central komponent i arbetet.', 'ja': '{協力|きょうりょく}は、その{仕事|しごと}の{中心的|ちゅうしんてき}な{要素|ようそ}です。'}])
fix('s.seriekoppling.1', defSv='När batterier, lampor och andra delar sitter efter varandra på en enda rad, så att samma ström går genom alla.',
    defJa='{電池|でんち}やランプなどの{部品|ぶひん}が{一列|いちれつ}に{並|なら}び、すべてに{同|おな}じ{電流|でんりゅう}が{流|なが}れるつなぎ{方|かた}。',
    explanation={
    'sv': 'I en seriekoppling finns det bara en väg för strömmen. Om en lampa går sönder kan strömmen inte gå någonstans, och alla lampor slocknar. Batterier i en ficklampa sitter ofta i seriekoppling, och då blir spänningen högre.',
    'ja': '{直列接続|ちょくれつせつぞく}では、{電流|でんりゅう}の{通|とお}り{道|みち}は{一|ひと}つしかありません。ランプが{一|ひと}つ{切|き}れると、{電流|でんりゅう}はどこにも{流|なが}れなくなり、すべてのランプが{消|き}えます。{懐中電灯|かいちゅうでんとう}の{電池|でんち}はよく{直列|ちょくれつ}につながれていて、そうすると{電圧|でんあつ}が{高|たか}くなります。'})

reading = ('Från radio till mikrochip', [
 'Transistorn är en av 1900-talets viktigaste uppfinningar. Den är en liten komponent av kisel som kan göra en svag signal starkare eller slå av och på strömmen mycket snabbt. Tack vare transistorn kunde radion bli liten. På 1950- och 1960-talen blev transistorradion populär, eftersom man kunde ta med den till stranden och låta den gå på batterier.',
 'Sedan dess har transistorerna krympt år efter år. I dag är de bara några nanometer stora, och på ett enda mikrochip finns väldigt många av dem. Därför kan en mobil i dag göra mer än de stora datorerna på 1960-talet.',
 'Mikrochip tillverkas i en chipfabrik, där luften måste vara mycket ren. Det tar lång tid och kostar mycket pengar att bygga en sådan fabrik. När många människor ville köpa ny elektronik samtidigt, runt år 2021, hann fabrikerna inte med. Chipbristen gjorde att flera biltillverkare fick stoppa sina fabriker en tid.',
 'Den som vill koppla ihop batterier, lampor och sladdar börjar ofta med ett kopplingsschema. Det är en ritning där varje komponent har sin egen symbol: ett batteri är ett långt och ett kort streck, och en lampa är en ring med ett kryss. Sladdarna ritas som raka linjer.',
 'Schemat visar också hur delarna sitter. I en seriekoppling sitter de efter varandra, så att strömmen bara har en väg. Om en lampa i en seriekoppling går sönder, slocknar därför alla lamporna.'],
 [ch('q1', 'detail', 'Varför blev transistorradion populär?', ['Man kunde ta med den och låta den gå på batterier', 'Den kunde visa filmer', 'Den tillverkades i en chipfabrik', 'Den behövde inga komponenter'],
     'På 1950- och 1960-talen blev transistorradion populär, eftersom man kunde ta med den till stranden och låta den gå på batterier.', '{持|も}ち{運|はこ}べて{電池|でんち}で{動|うご}くので、トランジスタラジオは{人気|にんき}になりました。'),
  tf('q2', 'detail', 'I en chipfabrik måste luften vara mycket ren.', True,
     'Mikrochip tillverkas i en chipfabrik, där luften måste vara mycket ren.', '{半導体工場|はんどうたいこうじょう}の{中|なか}の{空気|くうき}は、とてもきれいでなければなりません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Tröjan … i tvätten och blev för liten.”', ['krympte', 'växte', 'slocknade', 'kopplade'],
     'Sedan dess har transistorerna krympt år efter år.', '「krympa」は{小|ちい}さくなるという{意味|いみ}です。{服|ふく}にもトランジスタにも{使|つか}えます。'),
  tf('q4', 'inference', 'Om en lampa i en seriekoppling går sönder, lyser de andra lamporna fortfarande.', False,
     'Om en lampa i en seriekoppling går sönder, slocknar därför alla lamporna.', '{直列接続|ちょくれつせつぞく}では{電流|でんりゅう}の{通|とお}り{道|みち}が{一|ひと}つしかないので、ランプが{一|ひと}つ{切|き}れるとすべて{消|き}えます。'),
  ch('q5', 'inference', 'Varför fick biltillverkare stoppa sina fabriker?', ['Det fanns inte tillräckligt med mikrochip', 'Luften i fabrikerna var inte ren', 'Bilarna hade för många lampor', 'Ingen ville köpa nya bilar'],
     'Chipbristen gjorde att flera biltillverkare fick stoppa sina fabriker en tid.', 'マイクロチップが{足|た}りなかったので、{車|くるま}を{作|つく}れなくなりました。')])
conv = ('Ni pratar om elektronik förr och nu.',
 ['Har din familj någon gammal elektronik hemma, till exempel en transistorradio?', 'Vilken uppfinning tycker du är viktigast för ditt liv?',
  'Har du ritat eller läst ett kopplingsschema? Var det svårt?', 'Varför tror du att många länder vill bygga egna chipfabriker?'])
gk(246, 'transistorer-och-kopplingsscheman', 'Transistorer och kopplingsscheman', 'トランジスタと{回路図|かいろず}',
   'Lär dig förklara hur transistorer och mikrochip har förändrat elektroniken och hur man läser ett enkelt kopplingsschema.',
   'トランジスタとマイクロチップが{電子機器|でんしきき}をどう{変|か}えたか、そして{簡単|かんたん}な{回路図|かいろず}の{読|よ}み{方|かた}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['elektronik', 'teknik'],
   factSources=[('Chipbristen var störst runt år 2021.', 'Europeiska kommissionen, förslaget till EU:s chipakt (European Chips Act, 2022), om halvledarbristen 2020–2022', 'aldrig'),
                ('Transistorradion blev populär på 1950- och 1960-talen.', 'Nationalencyklopedin, ”transistorradio”', 'aldrig')])
