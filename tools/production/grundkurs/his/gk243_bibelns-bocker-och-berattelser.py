import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud" och "helig" lärs ut först senare på vägen ("en helig skrift" är känt som fras); "symbol", "budskap",
# "gudstjänst", "stjäla", "ljuga", "korsa", "kedja", "jude", "undervisa", "uppståndelse" och "apostel" är inte heller kända.
# Texterna berättar därför om skapelsen i passiv form och om budorden utan att nämna Gud.
fix('s.bibel.1', defSv='Kristendomens viktigaste bok, en helig skrift som består av många böcker.',
    defJa='キリスト{教|きょう}のもっとも{大切|たいせつ}な{本|ほん}。たくさんの{書|しょ}からなる{聖典|せいてん}。',
    usageNote={'sv': 'Man skriver ofta Bibeln med stor bokstav när man menar den kristna boken.',
               'ja': 'キリスト{教|きょう}の{聖書|せいしょ}を{指|さ}すときは、よく{大文字|おおもじ}で「Bibeln」と{書|か}きます。'})
fix('s.Gamla-testamentet.1', explanation={'sv': 'Gamla testamentet är den första delen av Bibeln, och det skrevs innan Jesus föddes. Där finns berättelser om hur världen började, om Mose och om gamla kungar. Det är en helig skrift för kristna, och i nästan samma form också i judendomen.',
    'ja': '{旧約聖書|きゅうやくせいしょ}は{聖書|せいしょ}の{最初|さいしょ}の{部分|ぶぶん}で、イエスが{生|う}まれる{前|まえ}に{書|か}かれました。{世界|せかい}の{始|はじ}まり、モーセ、{昔|むかし}の{王|おう}たちの{話|はなし}が{入|はい}っています。キリスト{教徒|きょうと}にとって{聖典|せいてん}であり、ほぼ{同|おな}じ{形|かたち}でユダヤ{教|きょう}でも{聖典|せいてん}とされています。'})
fix('s.skapelseberättelse.1', defSv='En berättelse om hur världen och människorna kom till. I Bibeln är det berättelsen om hur allt skapades på sex dagar.',
    defJa='{世界|せかい}と{人間|にんげん}がどのように{生|う}まれたかについての{物語|ものがたり}。{聖書|せいしょ}では、すべてが{六日間|むいかかん}で{造|つく}られたという{物語|ものがたり}。',
    examples=[{'sv': 'Bibeln börjar med skapelseberättelsen.', 'ja': '{聖書|せいしょ}は{天地創造|てんちそうぞう}の{物語|ものがたり}から{始|はじ}まります。'},
              {'sv': 'Enligt skapelseberättelsen skapades världen på sex dagar.', 'ja': '{天地創造|てんちそうぞう}の{物語|ものがたり}によると、{世界|せかい}は{六日間|むいかかん}で{造|つく}られました。'}],
    explanation={'sv': 'Enligt skapelseberättelsen i Gamla testamentet skapades först ljuset, sedan himlen, jorden, växterna, djuren och till sist människan. Den sjunde dagen blev en dag för vila. Många religioner och kulturer har egna skapelseberättelser om hur världen började.',
                 'ja': '{旧約聖書|きゅうやくせいしょ}の{天地創造|てんちそうぞう}の{物語|ものがたり}によると、まず{光|ひかり}が、それから{天|てん}、{地|ち}、{植物|しょくぶつ}、{動物|どうぶつ}、そして{最後|さいご}に{人間|にんげん}が{造|つく}られました。{七日目|なのかめ}は{休|やす}みの{日|ひ}になりました。{多|おお}くの{宗教|しゅうきょう}や{文化|ぶんか}に、{世界|せかい}の{始|はじ}まりについての{独自|どくじ}の{創造|そうぞう}の{物語|ものがたり}があります。'})
fix('s.budord.1', defSv='En av de tio regler som Mose enligt Gamla testamentet fick på ett berg, till exempel att man inte ska döda.',
    defJa='{旧約聖書|きゅうやくせいしょ}によると、モーセが{山|やま}の{上|うえ}で{受|う}け{取|と}った{十|とお}の{決|き}まりの{一|ひと}つ。たとえば「{人|ひと}を{殺|ころ}してはならない」。',
    explanation={'sv': 'Enligt Gamla testamentet fick Mose de tio budorden på ett berg. Budorden var skrivna på två stentavlor. Några budord handlar om tron, andra om hur man ska leva med andra människor: man ska inte döda, inte ta det som är andras och man ska respektera sina föräldrar. Uttrycket de tio budorden är också vanligt om viktiga regler i allmänhet.',
                 'ja': '{旧約聖書|きゅうやくせいしょ}によると、モーセは{山|やま}の{上|うえ}で{十戒|じっかい}を{受|う}け{取|と}りました。{戒|いまし}めは{二枚|にまい}の{石|いし}の{板|いた}に{書|か}かれていました。{信仰|しんこう}についての{戒|いまし}めもあれば、{人|ひと}を{殺|ころ}さない、{他人|たにん}のものを{取|と}らない、{両親|りょうしん}を{敬|うやま}うといった、{人|ひと}と{生|い}きるうえでの{戒|いまし}めもあります。「de tio budorden」は、{一般|いっぱん}に{大切|たいせつ}な{決|き}まりという{意味|いみ}でも{使|つか}われます。'})
fix('s.evangelium.1', explanation={'sv': 'Det finns fyra evangelier i Nya testamentet. De berättar om Jesus liv: hur han föddes, vad han lärde ut och hur han dog. Ordet evangelium kommer från grekiska och betyder ungefär goda nyheter. I kyrkan läser man ofta en text ur evangelierna på söndagarna.',
    'ja': '{新約聖書|しんやくせいしょ}には{四|よっ}つの{福音書|ふくいんしょ}があります。イエスがどのように{生|う}まれ、{何|なに}を{教|おし}え、どのように{死|し}んだかという{生涯|しょうがい}を{伝|つた}えています。「evangelium」はギリシャ{語|ご}から{来|き}た{言葉|ことば}で、「よい{知|し}らせ」という{意味|いみ}です。{教会|きょうかい}では{日曜日|にちようび}に、よく{福音書|ふくいんしょ}の{一節|いっせつ}が{読|よ}まれます。'})
fix('s.evangelist.1', explanation={'sv': 'Evangelisterna är de fyra män som enligt traditionen skrev evangelierna i Nya testamentet. I gamla kyrkor visas de ofta som fyra figurer, till exempel en människa och en örn. Forskare menar att evangelierna skrevs många år efter Jesus död.',
    'ja': '{福音書記者|ふくいんしょきしゃ}とは、{伝統的|でんとうてき}に{新約聖書|しんやくせいしょ}の{福音書|ふくいんしょ}を{書|か}いたとされる{四人|よにん}の{男性|だんせい}です。{古|ふる}い{教会|きょうかい}では、{人|ひと}やワシなど{四|よっ}つの{姿|すがた}で{表|あらわ}されることがよくあります。{研究者|けんきゅうしゃ}は、{福音書|ふくいんしょ}はイエスの{死|し}から{何年|なんねん}も{後|あと}に{書|か}かれたと{考|かんが}えています。'})
fix('s.kors.1', defSv='Ett tecken eller en sak av två raka delar, en lång och en kort, som går över varandra. Korset är det viktigaste tecknet för kristendomen.',
    defJa='{長|なが}いものと{短|みじか}いもの、{二本|にほん}のまっすぐな{部分|ぶぶん}が{交|まじ}わった{印|しるし}や{物|もの}。{十字架|じゅうじか}はキリスト{教|きょう}のもっとも{大切|たいせつ}な{印|しるし}。',
    examples=[{'sv': 'Hon bär ett litet kors runt halsen.', 'ja': '{彼女|かのじょ}は{首|くび}に{小|ちい}さな{十字架|じゅうじか}をかけています。'},
              {'sv': 'Det står ett stort kors på kyrkans tak.', 'ja': '{教会|きょうかい}の{屋根|やね}に{大|おお}きな{十字架|じゅうじか}が{立|た}っています。'}])
fix('s.korsfästa.1', explanation={'sv': 'Att korsfästa någon var ett mycket hårt straff i Romarriket. Enligt evangelierna blev Jesus korsfäst på en plats utanför Jerusalem, på en fredag. Därför har korset blivit kristendomens viktigaste tecken. Ordet används nästan bara när man talar om historia och religion.',
    'ja': '{十字架|じゅうじか}にかけることは、ローマ{帝国|ていこく}でのとても{重|おも}い{刑罰|けいばつ}でした。{福音書|ふくいんしょ}によると、イエスはある{金曜日|きんようび}に、エルサレムの{外|そと}のある{場所|ばしょ}で{十字架|じゅうじか}にかけられました。そのため{十字架|じゅうじか}はキリスト{教|きょう}のもっとも{大切|たいせつ}な{印|しるし}になりました。この{言葉|ことば}は、ほとんど{歴史|れきし}や{宗教|しゅうきょう}の{話|はなし}でしか{使|つか}いません。'})

reading = ('En bok med många böcker', [
 'Bibeln är en helig skrift för de kristna. Men Bibeln är egentligen inte en enda bok. Den består av många olika böcker som skrevs av olika personer under mer än tusen år. Bibeln har två delar: Gamla testamentet och Nya testamentet.',
 'Gamla testamentet är den äldsta delen. Det börjar med skapelseberättelsen, som berättar hur världen skapades på sex dagar. Där finns också berättelsen om Mose och de tio budorden.',
 'Nya testamentet skrevs på grekiska och handlar om Jesus och de första kristna. Det börjar med fyra evangelier. Enligt traditionen skrevs de av evangelisterna Matteus, Markus, Lukas och Johannes. Evangelierna berättar att Jesus gick omkring med sina tolv lärjungar och lärde människor om tron. Han berättade liknelser, och enligt evangelierna gjorde han också mirakel.',
 'Evangelierna berättar att romarna korsfäste Jesus i Jerusalem. Kristna tror att han blev levande igen på tredje dagen. Den tron är mycket viktig för kristna, och korset blev kristendomens viktigaste tecken.',
 'Efter Jesus död reste hans efterföljare, till exempel Petrus och Paulus, runt och berättade om honom. Så blev de kristna fler och fler. I dag finns hela Bibeln på mer än 700 språk, och delar av den på ännu fler.'],
 [ch('q1', 'detail', 'Vilka två delar har Bibeln?', ['Gamla testamentet och Nya testamentet', 'Evangelierna och budorden', 'Skapelseberättelsen och liknelserna', 'Jesus och Mose'],
     'Bibeln har två delar: Gamla testamentet och Nya testamentet.', '{旧約聖書|きゅうやくせいしょ}と{新約聖書|しんやくせいしょ}の{二|ふた}つです。'),
  ch('q2', 'detail', 'Hur börjar Gamla testamentet?', ['Med skapelseberättelsen', 'Med de fyra evangelierna', 'Med breven från Paulus', 'Med de tio budorden'],
     'Det börjar med skapelseberättelsen, som berättar hur världen skapades på sex dagar.', '{旧約聖書|きゅうやくせいしょ}は{天地創造|てんちそうぞう}の{物語|ものがたり}から{始|はじ}まります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Matteus, Markus, Lukas och Johannes kallas de fyra …”', ['evangelisterna', 'budorden', 'evangelierna', 'miraklen'],
     'Enligt traditionen skrevs de av evangelisterna Matteus, Markus, Lukas och Johannes.', '{福音書|ふくいんしょ}を{書|か}いたとされる{四人|よにん}は「evangelister（{福音書記者|ふくいんしょきしゃ}）」と{呼|よ}ばれます。'),
  ch('q4', 'inference', 'Varför blev korset kristendomens viktigaste tecken?', ['Enligt evangelierna korsfästes Jesus', 'Efterföljarna bar kors när de reste', 'Mose fick ett kors på berget', 'Bibeln har formen av ett kors'],
     'Evangelierna berättar att romarna korsfäste Jesus i Jerusalem.', '{福音書|ふくいんしょ}によると、イエスは{十字架|じゅうじか}にかけられたからです。'),
  tf('q5', 'inference', 'Jesus efterföljare hjälpte till att sprida kristendomen.', True,
     'Så blev de kristna fler och fler.', 'イエスの{信奉者|しんぽうしゃ}たちが{各地|かくち}でイエスのことを{伝|つた}えたので、キリスト{教徒|きょうと}が{増|ふ}えました。')])
conv = ('Ni pratar om Bibeln och om berättelser från den som ni känner till.',
 ['Vilka berättelser från Bibeln har du hört talas om?', 'Finns det en skapelseberättelse i Japan? Vad handlar den om?',
  'Vilket av de tio budorden tycker du är viktigast i dag?', 'Varför tror du att Bibeln har översatts till så många språk?'])
gk(243, 'bibelns-bocker-och-berattelser', 'Bibelns böcker och berättelser', '{聖書|せいしょ}の{書|しょ}と{物語|ものがたり}',
   'Lär dig hur Bibeln är uppbyggd, vad de två delarna handlar om, vad evangelierna berättar om Jesus och hur kristendomen spreds.',
   '{聖書|せいしょ}がどのような{構成|こうせい}になっているか、{二|ふた}つの{部分|ぶぶん}には{何|なに}が{書|か}かれているか、{福音書|ふくいんしょ}がイエスについて{何|なに}を{語|かた}っているか、そしてキリスト{教|きょう}がどのように{広|ひろ}まったかを{学|まな}びます。',
   'B1', reading, conv, tags=['religion', 'kristendom', 'bibeln'],
   factSources=[('Bibeln består av Gamla testamentet, som till största delen är skrivet på hebreiska (vissa delar på arameiska), och Nya testamentet, som är skrivet på grekiska.', 'Nationalencyklopedin, Bibeln', 'aldrig'),
                ('Bibelns texter tillkom under mer än tusen år.', 'Svenska bibelsällskapet, Om Bibeln', 'aldrig'),
                ('Nya testamentet inleds med de fyra evangelierna, som traditionen tillskriver Matteus, Markus, Lukas och Johannes.', 'Nationalencyklopedin, evangelium', 'aldrig'),
                ('Enligt evangelierna korsfästes Jesus i Jerusalem under den romerske ståthållaren Pontius Pilatus; tron på uppståndelsen är central i kristendomen.', 'Nationalencyklopedin, Jesus', 'aldrig'),
                ('Hela Bibeln finns översatt till drygt 750 språk och delar av den till över 3 700 språk.', 'Wycliffe Global Alliance, statistik 2024', 'årligen')])
