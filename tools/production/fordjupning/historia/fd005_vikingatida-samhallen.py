import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.viking.1', usageNote={'sv': 'Förr kallade man alla människor i Norden under vikingatiden för vikingar. I dag menar forskare oftast bara de som reste ut i världen.',
 'ja': '{昔|むかし}はヴァイキング{時代|じだい}の{北欧|ほくおう}の{人|ひと}をみな「viking」と{呼|よ}んでいましたが、いまの{研究者|けんきゅうしゃ}は{多|おお}くの{場合|ばあい}、{外|そと}の{世界|せかい}へ{出|で}かけた{人|ひと}だけをそう{呼|よ}びます。'})
fix('s.plundring.1', examples=[
 {'sv': 'När soldaterna hade tagit staden följde tre dagar av plundring.', 'ja': '{兵士|へいし}たちが{町|まち}を{攻|せ}め{落|お}としたあと、{三日間|みっかかん}の{略奪|りゃくだつ}が{続|つづ}きました。'},
 {'sv': 'Plundringen pågick i flera dagar.', 'ja': '{略奪|りゃくだつ}は{何日|なんにち}も{続|つづ}きました。'}])
fix('s.ting.1', defSv='En sak eller ett föremål; något som finns.')
fix('s.asatro.1', explanation={'sv': 'Asatro är den religion som människorna i Norden hade före kristendomen. Man trodde på många gudar, till exempel Oden och Tor. Det fanns inga kyrkor och ingen bok med religionens regler. I stället hade man stora fester där man offrade till gudarna.',
 'ja': '「asatro」は、キリスト{教|きょう}の{前|まえ}に{北欧|ほくおう}の{人々|ひとびと}が{信|しん}じていた{宗教|しゅうきょう}です。オーディンやトールなど、たくさんの{神々|かみがみ}を{信|しん}じていました。{教会|きょうかい}も、{決|き}まりを{書|か}いた{本|ほん}もなく、そのかわりに{大|おお}きな{祭|まつ}りを{開|ひら}いて{神々|かみがみ}に{供|そな}え{物|もの}をしました。'})
fix('s.blot.1', defSv='En fest i asatron där man offrade djur till gudarna och åt tillsammans.',
 explanation={'sv': 'Ett blot var en religiös fest i asatron, den gamla religionen i Norden. Man offrade djur, ofta grisar eller hästar, till gudarna och åt sedan köttet tillsammans. Man höll blot vid viktiga tider på året, till exempel på vintern, och bad om god skörd, fred och seger. Det mesta vi vet om blot kommer från texter som kristna skrev efteråt.',
 'ja': '「blot」は、{北欧|ほくおう}の{古|ふる}い{宗教|しゅうきょう}の{祭|まつ}りです。{豚|ぶた}や{馬|うま}などの{動物|どうぶつ}を{神々|かみがみ}に{捧|ささ}げ、そのあと{肉|にく}をみんなで{食|た}べました。{冬|ふゆ}など{一年|いちねん}の{大切|たいせつ}な{時期|じき}に{行|おこな}い、{豊作|ほうさく}、{平和|へいわ}、{勝利|しょうり}を{祈|いの}りました。ブロットについてわかっていることの{多|おお}くは、{後|のち}にキリスト{教徒|きょうと}が{書|か}いた{文章|ぶんしょう}によるものです。'})
reading = ('Ett samhälle av ätter och ting', [
 'Vikingatiden varade i Norden från omkring år 800 till omkring år 1050. Ordet viking används oftast om dem som reste ut med skepp. Ett vikingatåg kunde gå till England eller Frankrike, och då var plundring ofta målet. År 793 plundrade vikingar ett kloster på en liten ö i England.',
 'Men de flesta människor i Norden var inte vikingar. De var bönder och bodde på gårdar, ofta i ett långhus med djuren i ena delen. Längst ner i samhället stod trälarna, som inte var fria. Högst upp stod hövdingar och rika män med många skepp.',
 'Långskeppen gjorde det möjligt att resa långt. Svenska vikingar reste ofta mot öster, längs floderna i dagens Ryssland och Ukraina. De köpte och sålde varor längs handelsvägarna ända till Konstantinopel. Birka i Mälaren var en viktig handelsplats, och där har man hittat mycket hacksilver och mynt från arabiska länder. På Island och Grönland gjorde människor från Norden nya bosättningar.',
 'Familjen var viktig. Varje människa hörde till en ätt, och om någon blev dödad skulle ätten få betalt eller ta hämnd. Tvister löstes på tinget, där de fria männen samlades. Lagmannen kunde lagen utantill och läste upp den. På Island grundades omkring år 930 ett gemensamt ting för hela ön, alltinget.',
 'Religionen kallar vi i dag asatro. Människorna trodde på gudar som Oden och Tor, och vid stora fester, blot, offrade de djur. Poeter berättade om kungar och strider i långa dikter. Mycket av det vi vet kommer från runstenar och från berättelser som skrevs ner flera hundra år senare.',
 ], [
  ch('q1', 'detail', 'Vad hände år 793?', ['Vikingar plundrade ett kloster i England', 'Birka grundades', 'Alltinget grundades på Island', 'Vikingatiden tog slut'],
     'År 793 plundrade vikingar ett kloster på en liten ö i England.', '793{年|ねん}に、ヴァイキングがイングランドの{小|ちい}さな{島|しま}の{修道院|しゅうどういん}を{襲|おそ}いました。', correct=0),
  ch('q2', 'detail', 'Vart reste svenska vikingar oftast?', ['Mot öster, längs floderna', 'Till Grönland', 'Till Frankrike', 'Till Island'],
     'Svenska vikingar reste ofta mot öster, längs floderna i dagens Ryssland och Ukraina.', 'スウェーデンのヴァイキングは、よく{東|ひがし}へ、{川|かわ}に{沿|そ}って{旅|たび}をしました。', correct=1),
  ch('q3', 'usage', 'Vad gjorde lagmannen?', ['Han läste upp lagen på tinget', 'Han styrde ett långskepp', 'Han berättade om kungar i verser', 'Han offrade djur till gudarna'],
     'Lagmannen kunde lagen utantill och läste upp den.', 'ラーグマンは{法|ほう}を{暗記|あんき}していて、それを{唱|とな}えました。', correct=2),
  tf('q4', 'detail', 'De flesta människor i Norden under vikingatiden var bönder.', True,
     'De var bönder och bodde på gårdar, ofta i ett långhus med djuren i ena delen.', '{北欧|ほくおう}の{人々|ひとびと}の{多|おお}くは{農民|のうみん}でした。'),
  tf('q5', 'inference', 'Vi vet mycket om vikingatiden från böcker som vikingarna själva skrev.', False,
     'Mycket av det vi vet kommer från runstenar och från berättelser som skrevs ner flera hundra år senare.', '{知識|ちしき}の{多|おお}くは、ルーン{石碑|せきひ}と、{何百年|なんびゃくねん}も{後|あと}に{書|か}かれた{物語|ものがたり}から{来|き}ています。'),
 ])
conv = ('Ni pratar om vikingatiden och om hur samhället fungerade.',
 ['Vad tänker du på när du hör ordet viking?', 'Vad var bra och dåligt med att lösa tvister på tinget?', 'Skulle du vilja resa med ett långskepp? Varför eller varför inte?', 'Finns det något som liknar tinget i ditt lands historia?'])
fd(5, 'vikingatida-samhallen', 'Vikingatida samhällen', 'ヴァイキング{時代|じだい}の{社会|しゃかい}',
   'Lär dig hur samhället i Norden fungerade under vikingatiden: vem som var viking, hur människor levde på gårdarna och hur man löste tvister på tinget. Du får också veta vart vikingarna reste och vad de trodde på.',
   'ヴァイキング{時代|じだい}の{北欧|ほくおう}の{社会|しゃかい}がどのようなものだったかを{学|まな}びます。だれがヴァイキングだったのか、{人々|ひとびと}が{農場|のうじょう}でどう{暮|く}らしていたのか、ティングで{争|あらそ}いをどう{解決|かいけつ}したのかがわかります。また、ヴァイキングがどこへ{旅|たび}をし、{何|なに}を{信|しん}じていたかも{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'vikingatiden', 'samhälle'])
