import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.lökkupol.1', explanation={'sv': 'Lökkupoler är typiska för kyrkor i Ryssland och Ukraina. De har ofta guld eller är målade i starka färger, och överst sitter ett kors. Formen gör att snön lätt glider av. Även i Sverige finns några ortodoxa kyrkor med lökkupoler.',
    'ja': '{玉|たま}ねぎ{形|がた}のドームは、ロシアやウクライナの{教会|きょうかい}の{特徴|とくちょう}です。{金|きん}が{使|つか}われていたり、あざやかな{色|いろ}で{塗|ぬ}られていたりすることが{多|おお}く、{一番上|いちばんうえ}には{十字架|じゅうじか}がついています。この{形|かたち}だと{雪|ゆき}が{滑|すべ}り{落|お}ちやすくなります。スウェーデンにも、{玉|たま}ねぎ{形|がた}のドームを{持|も}つ{正教会|せいきょうかい}の{教会|きょうかい}がいくつかあります。'})
fix('s.ikon.2', defSv='En liten bild på en skärm som man trycker eller klickar på för att öppna en app.',
    defJa='{画面|がめん}の{上|うえ}にある{小|ちい}さな{絵|え}で、{押|お}したりクリックしたりすると、アプリが{開|ひら}くもの。',
    examples=[{'sv': 'Tryck på ikonen för att öppna appen.', 'ja': 'アプリを{開|ひら}くには、アイコンを{押|お}してください。'},
    {'sv': 'Ikonerna för mina appar ligger längst ner på skärmen.', 'ja': '{私|わたし}のアプリのアイコンは、{画面|がめん}のいちばん{下|した}に{並|なら}んでいます。'}])
fix('s.nåd.1', defSv='Enligt kristen tro: att Gud älskar människan och förlåter henne, som en gåva som hon inte kan köpa eller arbeta för.',
    explanation={'sv': 'Nåd är ett av de viktigaste orden i reformationen. Luther menade att man inte kan köpa Guds kärlek eller arbeta för att Gud ska förlåta en. Det får man av nåd, alltså som en gåva, om man tror. Ordet finns också i uttrycket Guds nåde, som man använde förr när man talade om kungar: kung av Guds nåde.',
    'ja': '「nåd（{恵|めぐ}み）」は、{宗教改革|しゅうきょうかいかく}でいちばん{大切|たいせつ}な{言葉|ことば}の{一|ひと}つです。ルターは、{神|かみ}の{愛|あい}はお{金|かね}で{買|か}えず、{神|かみ}に{赦|ゆる}してもらうために{働|はたら}いても{手|て}に{入|い}らないと{考|かんが}えました。{信|しん}じる{者|もの}は、それを{恵|めぐ}みとして、つまり{贈|おく}り{物|もの}として{受|う}け{取|と}るのです。{昔|むかし}は{王|おう}について「kung av Guds nåde（{神|かみ}の{恩寵|おんちょう}による{王|おう}）」という{表現|ひょうげん}も{使|つか}われました。'})
fix('s.bibelöversättning.1', explanation={'sv': 'Före reformationen läste man oftast Bibeln på latin, som de flesta inte förstod. Reformatorerna ville att alla skulle kunna läsa Bibeln själva. Därför kom det många bibelöversättningar, till exempel Luthers bibel i Tyskland och Gustav Vasas bibel i Sverige. De betydde mycket för hur språken i de olika länderna utvecklades. Den senaste svenska bibelöversättningen kom år 2000.',
    'ja': '{宗教改革|しゅうきょうかいかく}の{前|まえ}は、{聖書|せいしょ}はたいてい、ほとんどの{人|ひと}がわからないラテン{語|ご}で{読|よ}まれていました。{改革者|かいかくしゃ}たちは、{誰|だれ}もが{自分|じぶん}で{聖書|せいしょ}を{読|よ}めるようにしたいと{考|かんが}えました。そのため、ルターのドイツ{語|ご}{訳|やく}やグスタフ・ヴァーサの{聖書|せいしょ}（スウェーデン{語|ご}{訳|やく}）など、{多|おお}くの{翻訳|ほんやく}が{生|う}まれました。これらは{各国|かっこく}の{言語|げんご}の{発展|はってん}に{大|おお}きな{影響|えいきょう}を{与|あた}えました。{最新|さいしん}のスウェーデン{語|ご}{訳|やく}は2000{年|ねん}に{出|で}ました。'})

reading = ('Två sätt att fira gudstjänst', [
 'Den som går in i en ortodox kyrka i Ryssland ser ofta först lökkupolerna på taket. De är runda som en lök och har ofta guld eller starka färger. Överst sitter ett kors.',
 'Inne i kyrkan finns det många ikoner, målade bilder av Jesus, Maria och helgonen. Längst fram står ikonostasen, en vägg full av ikoner. Många gör korstecknet när de kommer in och tänder ett ljus framför en ikon.',
 'Gudstjänsten i en ortodox kyrka kallas liturgi. Den är ofta lång, nästan allt sjungs, och många står upp hela tiden.',
 'I en protestantisk kyrka ser det ofta annorlunda ut. Reformatorerna menade att människan inte kan köpa eller arbeta sig till frälsningen. Den kommer av Guds nåd, som en gåva till den som tror. Därför blev Bibeln och predikan det viktigaste i gudstjänsten.',
 'Reformatorerna ville att alla skulle kunna läsa Bibeln själva, och därför kom det många bibelöversättningar. De reformerta kyrkorna, som följer Jean Calvin, är ofta mycket enkla inuti. Där finns inga ikoner eller bilder på väggarna.',
 ], [
 ch('q1', 'detail', 'Var står ikonostasen i en ortodox kyrka?', ['Längst fram', 'På taket', 'Utanför kyrkan', 'Vid dörren'],
    'Längst fram står ikonostasen, en vägg full av ikoner.',
    'イコノスタシスは{教会|きょうかい}のいちばん{前|まえ}に{立|た}つ、イコンでいっぱいの{壁|かべ}です。'),
 ch('q2', 'usage', 'Vad gör man när man gör korstecknet?', ['Gör ett kors med handen framför sig', 'Tänder ett ljus', 'Sjunger en sång', 'Läser i Bibeln'],
    'Många gör korstecknet när de kommer in och tänder ett ljus framför en ikon.',
    '「korstecken」は、{手|て}で{自分|じぶん}の{前|まえ}に{十字|じゅうじ}を{描|えが}くことです。'),
 tf('q3', 'detail', 'Under en ortodox liturgi sitter alla ner hela tiden.', False,
    'Den är ofta lång, nästan allt sjungs, och många står upp hela tiden.',
    '{正教会|せいきょうかい}の{奉神礼|ほうしんれい}では、{多|おお}くの{人|ひと}がずっと{立|た}っています。'),
 ch('q4', 'inference', 'Varför blev Bibeln så viktig i protestantiska kyrkor?', ['Man menade att frälsningen kommer genom tron', 'Det fanns inga ikoner att titta på', 'Påven bestämde det', 'Kungen ville sälja böcker'],
    'Den kommer av Guds nåd, som en gåva till den som tror.',
    '{救|すく}いは{信仰|しんこう}と{神|かみ}の{恵|めぐ}みによると{考|かんが}えたので、{信仰|しんこう}の{土台|どだい}である{聖書|せいしょ}が{大切|たいせつ}になりました。'),
 tf('q5', 'inference', 'En reformert kyrka har oftast fler bilder än en ortodox kyrka.', False,
    'Där finns inga ikoner eller bilder på väggarna.',
    '{改革派|かいかくは}の{教会|きょうかい}にはイコンも{絵|え}もありませんが、{正教会|せいきょうかい}にはイコンがたくさんあります。'),
 ])
conv = ('Ni jämför hur gudstjänster och kyrkor ser ut i olika traditioner.',
 ['Har du sett en kyrka med lökkupoler eller ikoner? Var?', 'Vad tror du att ikonerna betyder för den som ber?',
  'Varför tror du att reformatorerna ville ha enkla kyrkor?', 'Hur ser religiösa byggnader ut i ditt land?'])
fo(165, 'ortodoxa-och-protestantiska-kyrkor', 'Ortodoxa och protestantiska kyrkor', '{正教会|せいきょうかい}とプロテスタントの{教会|きょうかい}',
   'Lär dig beskriva hur en ortodox kyrka och en gudstjänst där ser ut, och jämföra med de protestantiska kyrkornas tankar och traditioner.',
   '{正教会|せいきょうかい}の{教会|きょうかい}と{礼拝|れいはい}のようすを{説明|せつめい}し、プロテスタントの{教会|きょうかい}の{考|かんが}え{方|かた}や{伝統|でんとう}と{比|くら}べられるようになります。',
   'C1', reading, conv, tags=['historia', 'religion', 'kristendom'],
   factSources=[('Ortodoxa kyrkor har en ikonostas framför altaret; gudstjänsten kallas liturgi och sjungs till stor del. Lökkupoler är typiska för rysk kyrkoarkitektur.', 'Nationalencyklopedin, artiklarna ortodoxa kyrkor, ikonostas och lökkupol', 'aldrig'),
    ('Reformerta kyrkor bygger på Jean Calvins lära och har ofta enkla kyrkorum utan bilder.', 'Nationalencyklopedin, artikeln reformerta kyrkor', 'aldrig')])
