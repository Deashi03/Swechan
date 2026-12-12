import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
TAGS[:]=['studiesvenska','villkor']
def textplan(*ids):
    # textord (kvalitetskontraktet K1, etapp 5): ingen bild, förklaring + två exempel
    p=D+'images/visualPlan.json'; vp=json.load(open(p))
    for i in ids: vp['plan'][i]={'kind':'text','by':'manual'}
    open(p,'w').write(json.dumps(vp,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"').replace('{"_comment"','{\n"_comment"',1)+'\n')
textplan('s.förutom.1','s.utöver.1','s.beroende-på.1','s.när-det-gäller.1','s.vad-gäller.1','s.med-hänsyn-till.1')
from vocfix import fix, link
# Strikt ordförråd: modulens ord skrivs om med grundord
fix('s.villkor.1', defSv='Det som måste gälla för att något ska vara okej, till exempel när man hyr en lägenhet.',
  defJa='たとえば{部屋|へや}を{借|か}りるときなどに、{何|なに}かが{認|みと}められるために{必要|ひつよう}なこと。',
  expl=('Villkor är det som måste gälla eller göras för att något ska vara okej, till exempel när man hyr en lägenhet eller får ett erbjudande. Man ska läsa villkoren noga innan man skriver under.',
        '「villkor」は、{部屋|へや}を{借|か}りるときや{特典|とくてん}を{受|う}けるときなどに、それが{有効|ゆうこう}であるために{守|まも}らなければならないことです。{署名|しょめい}する{前|まえ}に{条件|じょうけん}をよく{読|よ}むべきです。'))
fix('s.avgränsa.1', ex={1:('Vi avgränsar arbetet till elever i Malmö.','{私|わたし}たちは{研究|けんきゅう}の{対象|たいしょう}をマルメの{生徒|せいと}に{限定|げんてい}します。')},
  expl=('När man skriver en lång text på universitetet måste man avgränsa ämnet, annars blir arbetet för stort. Man kan avgränsa till en viss plats, en viss tid eller en viss grupp människor. Man säger avgränsa något till något: Vi avgränsar arbetet till år 2020.',
        '{大学|だいがく}で{長|なが}い{文章|ぶんしょう}を{書|か}くときは、テーマの{範囲|はんい}を{限定|げんてい}しなければなりません。そうしないと{作業|さぎょう}が{大|おお}きくなりすぎます。{場所|ばしょ}、{時期|じき}、{人|ひと}のグループなどで{絞|しぼ}ることができます。「avgränsa något till något（〜を〜に{限定|げんてい}する）」と{言|い}います。'),
  note=('Ofta avgränsar man ett ämne till en plats, en tid eller en grupp: Hon avgränsar ämnet till studenter i Lund.',
        'テーマを{場所|ばしょ}、{時期|じき}、グループに{限定|げんてい}することがよくあります：「Hon avgränsar ämnet till studenter i Lund（{彼女|かのじょ}はテーマをルンドの{学生|がくせい}に{限定|げんてい}する）」。'))
fix('s.i-förhållande-till.1', ex={2:('Rummet är litet i förhållande till huset.','{家|いえ}{全体|ぜんたい}と{比|くら}べると、その{部屋|へや}は{小|ちい}さいです。')})
fix('s.i-första-hand.1', defSv='Som det första man väljer, före annat.')
link('s.avgränsa.1','s.avgränsning.1')  # K5
E=[
x('förutom','preposition','A2',
  s('〜のほかに、〜に{加|くわ}えて','Och dessutom; när man lägger till något till det man redan har nämnt.','すでに{言|い}ったことに、さらに{何|なに}かを{加|くわ}えるときに{使|つか}う。',
    'Förutom svenska talar hon japanska och engelska.','スウェーデン{語|ご}のほかに、{彼女|かのじょ}は{日本語|にほんご}と{英語|えいご}を{話|はな}します。',
    ex2=('Förutom det ska ni läsa två artiklar.','それに{加|くわ}えて、{論文|ろんぶん}を{二|ふた}つ{読|よ}まなければなりません。'),
    note=('Förutom har två betydelser: och dessutom, eller utom. Vilken det är ser man av sammanhanget.','「förutom」には{二|ふた}つの{意味|いみ}があります。「〜のほかに（{加|くわ}えて）」か「〜を{除|のぞ}いて」かは、{文脈|ぶんみゃく}でわかります。'),
    expl=('Förutom lägger till något: Förutom kaffe köpte han en kaka betyder att han köpte både kaffe och en kaka. Dessutom betyder nästan samma sak men står ensamt: Han köpte kaffe och dessutom en kaka. Förutom kan också betyda utom, så läs alltid hela meningen.',
          '「förutom」は{何|なに}かを{付|つ}け{加|くわ}えます：「Förutom kaffe köpte han en kaka」は、コーヒーとケーキの{両方|りょうほう}を{買|か}ったという{意味|いみ}です。「dessutom（さらに）」もほぼ{同|おな}じ{意味|いみ}ですが、{後|うし}ろに{名詞|めいし}をとらず、{単独|たんどく}で{使|つか}います：「Han köpte kaffe och dessutom en kaka」。「förutom」には「〜を{除|のぞ}いて」という{意味|いみ}もあるので、いつも{文全体|ぶんぜんたい}を{読|よ}みましょう。'),
    lab='och dessutom',lv='B1',order=1),
  s('〜を{除|のぞ}いて','Utom; när någon eller något inte är med.','ある{人|ひと}やものを{除|のぞ}いて。',
    'Alla kom till festen förutom Ali.','アリを{除|のぞ}いて、{全員|ぜんいん}がパーティーに{来|き}ました。',
    lab='utom',lv='A2',order=2),
  inv=('SO',1)),
x('utöver','preposition','B2',
  s('〜に{加|くわ}えて、〜{以上|いじょう}に','Mer än det som redan har nämnts; som något extra.','すでに{言|い}ったものより{多|おお}く。{追加|ついか}として。',
    'Utöver kursboken ska ni läsa två artiklar.','{教科書|きょうかしょ}に{加|くわ}えて、{論文|ろんぶん}を{二|ふた}つ{読|よ}まなければなりません。',
    ex2=('Han arbetade tio timmar utöver det vanliga.','{彼|かれ}はいつもより10{時間|じかん}{多|おお}く{働|はたら}きました。'),
    coll=['utöver det','utöver det vanliga'],
    reg='formal',
    expl=('Utöver säger att något kommer till som extra, ovanpå det man redan har: Utöver lönen får hon pengar till resor. Utöver det vanliga betyder att något är ovanligt bra eller stort. Förutom kan användas på samma sätt i vardagen, men utöver är mer formellt och vanligt i regler och texter.',
          '「utöver」は、すでにあるものの{上|うえ}に、{追加|ついか}として{何|なに}かが{加|くわ}わることを{表|あらわ}します：「{給料|きゅうりょう}に{加|くわ}えて、{彼女|かのじょ}は{旅費|りょひ}ももらう」。「utöver det vanliga」は「ふつう{以上|いじょう}の、{並外|なみはず}れた」という{意味|いみ}です。ふだんは「förutom」も{同|おな}じように{使|つか}えますが、「utöver」のほうが{改|あらた}まっていて、{規則|きそく}や{文章|ぶんしょう}によく{出|で}てきます。')),
  inv='SO'),
x('beroende på','preposition','B1',
  s('〜によって、〜{次第|しだい}で','Används när något kan bli olika och det är en annan sak som bestämmer hur det blir.','{物事|ものごと}がいろいろに{変|か}わり、それをほかのことが{決|き}めるときに{使|つか}う。',
    'Beroende på vädret går vi ut eller stannar inne.','{天気|てんき}によって、{外|そと}に{出|で}かけるか{家|いえ}にいるかを{決|き}めます。',
    ex2=('Priset är olika beroende på hur långt man åker.','{料金|りょうきん}は、どれだけ{遠|とお}くまで{行|い}くかによって{違|ちが}います。'),
    note=('Beroende på står ofta först i meningen, och då kommer verbet direkt efter: Beroende på vädret går vi …','「beroende på」はよく{文|ぶん}の{最初|さいしょ}に{置|お}かれ、そのときはすぐ{後|あと}に{動詞|どうし}が{来|き}ます：「Beroende på vädret går vi …」。'),
    expl=('Med beroende på visar man att svaret inte alltid är detsamma, utan att en annan sak bestämmer det: Resan tar två eller tre timmar beroende på trafiken. Med verbet bero på blir det en egen mening: Det beror på trafiken. Beroende på står i stället framför det som bestämmer, inne i en längre mening.',
          '「beroende på」は、{答|こた}えがいつも{同|おな}じではなく、ほかのことによって{決|き}まることを{示|しめ}します：「{交通|こうつう}の{状況|じょうきょう}によって、{移動|いどう}には2〜3{時間|じかん}かかる」。{動詞|どうし}の「bero på」を{使|つか}うと、「Det beror på trafiken（それは{交通|こうつう}{次第|しだい}だ）」のように{独立|どくりつ}した{文|ぶん}になります。「beroende på」は、{長|なが}い{文|ぶん}の{中|なか}で、{決|き}め{手|て}となることの{前|まえ}に{置|お}きます。')),
  inv='SO'),
x('när det gäller','phrase','B1',
  s('〜に{関|かん}しては、〜について{言|い}えば','Används när man säger vilken sak man nu ska tala om.','これから{何|なに}について{話|はな}すのかを{示|しめ}すときに{使|つか}う。',
    'När det gäller boende kan universitetet hjälpa till.','{住|す}まいに{関|かん}しては、{大学|だいがく}が{手伝|てつだ}ってくれます。',
    ex2=('Han är bra på mycket, men inte när det gäller matte.','{彼|かれ}は{多|おお}くのことが{得意|とくい}ですが、{数学|すうがく}となると{別|べつ}です。'),
    note=('När det gäller står ofta först i meningen, och då kommer verbet direkt efter.','「när det gäller」はよく{文|ぶん}の{最初|さいしょ}に{置|お}かれ、そのときはすぐ{後|あと}に{動詞|どうし}が{来|き}ます。'),
    expl=('När det gäller pekar ut ämnet för det man ska säga: När det gäller mat är han svår att göra nöjd. Uttrycket är vanligt både i tal och i text. Vad gäller betyder samma sak men är kortare och mer formellt.',
          '「när det gäller」は、これから{言|い}うことのテーマを{示|しめ}します：「{食|た}べ{物|もの}に{関|かん}しては、{彼|かれ}を{満足|まんぞく}させるのは{難|むずか}しい」。{話|はな}し{言葉|ことば}でも{書|か}き{言葉|ことば}でもよく{使|つか}われます。「vad gäller」も{同|おな}じ{意味|いみ}ですが、より{短|みじか}く{改|あらた}まった{言|い}い{方|かた}です。')),
  inv='SO'),
x('vad gäller','phrase','B2',
  s('〜に{関|かん}しては','Används i formell text när man säger vilken sak man nu ska tala om.','{改|あらた}まった{文章|ぶんしょう}で、これから{何|なに}について{話|はな}すのかを{示|しめ}すときに{使|つか}う。',
    'Vad gäller språket har jag bara ett råd.','{言葉|ことば}{遣|づか}いに{関|かん}しては、{一|ひと}つだけアドバイスがあります。',
    ex2=('Vad gäller pengarna kommer vi att svara i nästa vecka.','お{金|かね}に{関|かん}しては、{来週|らいしゅう}お{答|こた}えします。'),
    note=('Vad gäller står nästan alltid först i meningen.','「vad gäller」は、ほとんどいつも{文|ぶん}の{最初|さいしょ}に{置|お}かれます。'),
    reg='formal',
    expl=('Vad gäller gör samma sak som när det gäller: det pekar ut ämnet för det som kommer sedan. Vad gäller tiden är vi klara i maj. Uttrycket är kortare och mer formellt och är vanligt i mejl och i texter på universitetet. I samtal säger man oftare när det gäller.',
          '「vad gäller」は「när det gäller」と{同|おな}じ{働|はたら}きをし、{後|あと}に{続|つづ}くことのテーマを{示|しめ}します：「{時期|じき}に{関|かん}しては、5{月|がつ}に{終|お}わります」。より{短|みじか}く{改|あらた}まった{言|い}い{方|かた}で、メールや{大学|だいがく}の{文章|ぶんしょう}でよく{使|つか}われます。{会話|かいわ}では「när det gäller」のほうがよく{使|つか}われます。')),
  inv='SO'),
x('med hänsyn till','preposition','B2',
  s('〜を{考慮|こうりょ}して、〜を{考|かんが}えると','När man tänker på något och låter det påverka det man bestämmer.','あることを{考|かんが}えに{入|い}れて、それを{決定|けってい}に{反映|はんえい}させるときに{使|つか}う。',
    'Med hänsyn till tiden måste vi sluta nu.','{時間|じかん}を{考|かんが}えると、もう{終|お}わりにしなければなりません。',
    ex2=('Mötet flyttades med hänsyn till dem som bor långt bort.','{遠|とお}くに{住|す}んでいる{人|ひと}たちのことを{考慮|こうりょ}して、{会議|かいぎ}の{日程|にってい}が{変更|へんこう}されました。'),
    note=('Uttrycket är formellt och vanligt i regler, beslut och texter på universitetet.','{改|あらた}まった{表現|ひょうげん}で、{規則|きそく}や{決定|けってい}、{大学|だいがく}の{文章|ぶんしょう}でよく{使|つか}われます。'),
    reg='formal',
    expl=('Med hänsyn till visar vad man har tänkt på när man bestämmer något: Med hänsyn till vädret ställdes matchen in. Det kan också visa att man tänker på andra människor och vill vara snäll mot dem. När det gäller säger bara vad man talar om, men med hänsyn till säger att det påverkar beslutet.',
          '「med hänsyn till」は、{何|なに}かを{決|き}めるときに{考|かんが}えに{入|い}れたことを{示|しめ}します：「{天気|てんき}を{考慮|こうりょ}して、{試合|しあい}は{中止|ちゅうし}された」。ほかの{人|ひと}に{配慮|はいりょ}して、{優|やさ}しくしたいときにも{使|つか}います。「när det gäller」は{何|なに}について{話|はな}すかを{示|しめ}すだけですが、「med hänsyn till」はそれが{決定|けってい}に{影響|えいきょう}することを{表|あらわ}します。')),
  inv='SO'),
]
words=['s.villkor.1','s.avgränsa.1','s.i-förhållande-till.1','s.i-första-hand.1','s.förutom.1','s.utöver.1','s.beroende-på.1','s.när-det-gäller.1','s.vad-gäller.1','s.med-hänsyn-till.1']
reading=('Ali måste avgränsa sitt ämne',
 ['Ali ska skriva en lång text om hur studenter i Sverige bor. Han har läst mycket och vill ta med allt. Men när han träffar Karin säger hon att ämnet är för stort i förhållande till tiden. – Du har bara fem veckor på dig, säger hon. Du måste avgränsa ämnet.',
  'Tillsammans bestämmer de att Ali i första hand ska skriva om studenter i Uppsala. Förutom det ska han kanske göra en kort jämförelse med en annan stad, beroende på hur mycket tid han har kvar.',
  'När det gäller texter ska han läsa både böcker och artiklar. Utöver kursboken ska han läsa minst två nya artiklar om studenters boende.',
  'Ali vill också ställa frågor till några studenter. Karin säger att det går bra på ett villkor: alla måste få veta vad svaren ska användas till och säga ja till det. Med hänsyn till dem som svarar ska han inte heller skriva deras namn.',
  'Vad gäller språket har Karin bara ett råd: – Skriv enkelt och tydligt. Ali går hem med en mindre men mycket bättre plan.'],
 [ch('q1','cause','Varför måste Ali avgränsa ämnet?',['Ämnet är för stort i förhållande till tiden','Han har inte läst något','Karin tycker inte om ämnet','Han vill skriva om en annan stad'],'Karin säger att ämnet är för stort i förhållande till tiden.','{時間|じかん}に{比|くら}べてテーマが{大|おお}きすぎるからです。'),
  ch('q2','detail','Vad ska Ali i första hand skriva om?',['Studenter i Uppsala','Studenter i hela Sverige','Studenter i Japan','Lärare i Uppsala'],'Tillsammans bestämmer de att Ali i första hand ska skriva om studenter i Uppsala.','まず{第一|だいいち}に、ウプサラの{学生|がくせい}について{書|か}くことになりました。'),
  ch('q3','usage','Vad betyder utöver kursboken?',['Och dessutom kursboken','Utan kursboken','I stället för kursboken','Före kursboken'],'Utöver kursboken ska han läsa minst två nya artiklar om studenters boende.','「utöver」は「〜に{加|くわ}えて」という{意味|いみ}です。{教科書|きょうかしょ}も{読|よ}み、さらに{論文|ろんぶん}を{二|ふた}つ{読|よ}みます。'),
  tf('q4','detail','Ali får skriva namnen på dem som svarar på hans frågor.',False,'Med hänsyn till dem som svarar ska han inte heller skriva deras namn.','{答|こた}える{人|ひと}たちに{配慮|はいりょ}して、{名前|なまえ}は{書|か}きません。'),
  tf('q5','inference','Det är inte säkert att Ali gör en jämförelse med en annan stad.',True,'Förutom det ska han kanske göra en kort jämförelse med en annan stad, beroende på hur mycket tid han har kvar.','{比較|ひかく}をするかどうかは、{残|のこ}りの{時間|じかん}{次第|しだい}です。')])
conv=('Ni planerar en uppsats och pratar om hur man avgränsar den.',
 ['Vad vill du i första hand skriva om, om du får välja ett ämne?','Hur avgränsar du ett ämne som är för stort?','Vilka villkor gäller när man intervjuar människor?','Vad är svårast för dig när det gäller att skriva på svenska?'])
module('villkor-och-avgransning','SWC-KUL-07-02-06','{条件|じょうけん}と{範囲|はんい}の{限定|げんてい}',
 'Du lär dig att säga vilka villkor som gäller, vad något beror på och vad som ska vara med eller inte, så att du kan avgränsa ett ämne och planera en uppsats.',
 'どんな{条件|じょうけん}があるか、{何|なに}によって{決|き}まるか、{何|なに}を{含|ふく}め{何|なに}を{除|のぞ}くかを{表|あらわ}す{言葉|ことば}を{学|まな}びます。テーマを{絞|しぼ}り{込|こ}んで、レポートの{計画|けいかく}を{立|た}てられるようになります。',
 'B1',[prev('m.sammanhang-och-ramar')],words,reading,conv,E,4867+13)
