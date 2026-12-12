import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.driva.1', explanation={
    'sv': 'Att driva ett företag betyder att äga det och ta hand om det varje dag, till exempel om kunder, personal och pengar. Man kan driva en butik, en restaurang eller en gård.',
    'ja': '{会社|かいしゃ}を{経営|けいえい}するとは、{会社|かいしゃ}を{持|も}ち、お{客|きゃく}さん、{従業員|じゅうぎょういん}、お{金|かね}など{毎日|まいにち}のことの{面倒|めんどう}を{見|み}ることです。{店|みせ}やレストランや{農場|のうじょう}を{経営|けいえい}することもあります。'})
fix('s.starta-eget.1', defSv='Skapa ett eget företag och börja arbeta för sig själv.',
    explanation={'sv': 'Att starta eget betyder att sluta arbeta för någon annan och börja arbeta i sitt eget företag. Då har man ingen chef, men man måste själv hitta kunder och ta hand om allt.',
                 'ja': '{独立|どくりつ}して{起業|きぎょう}するとは、{人|ひと}に{雇|やと}われて{働|はたら}くのをやめて、{自分|じぶん}の{会社|かいしゃ}で{働|はたら}き{始|はじ}めることです。{上司|じょうし}はいませんが、お{客|きゃく}さん{探|さが}しも{含|ふく}めて、すべて{自分|じぶん}でしなければなりません。'})
fix('s.ta-steget.1', examples=[
    {'sv': 'Efter många år tog hon steget och flyttade utomlands.', 'ja': '{何年|なんねん}もたって、{彼女|かのじょ}は{思|おも}い{切|き}って{海外|かいがい}に{移|うつ}りました。'},
    {'sv': 'Efter många år tog han steget och startade eget.', 'ja': '{何年|なんねん}もたってから、{彼|かれ}は{思|おも}い{切|き}って{独立|どくりつ}し、{起業|きぎょう}しました。'}],
    explanation={'sv': 'Att ta steget betyder att man till slut gör något som man länge har tänkt på men som känns stort eller lite farligt, till exempel att byta jobb, flytta ihop eller starta eget. Uttrycket visar att man måste våga för att börja.',
                 'ja': '「ta steget（{一歩|いっぽ}を{踏|ふ}み{出|だ}す）」は、{転職|てんしょく}・{同居|どうきょ}・{起業|きぎょう}など、{長|なが}く{考|かんが}えていたけれど{大|おお}きく{少|すこ}し{危|あぶ}なく{感|かん}じることを、ついに{実行|じっこう}することです。{始|はじ}めるには{思|おも}い{切|き}る{必要|ひつよう}があることを{表|あらわ}す{表現|ひょうげん}です。'},
    usageNote={'sv': 'Ta steget är själva beslutet att börja. Man lämnar det som känns tryggt, och det nya är ofta svårt.',
               'ja': 'ta steget は、{始|はじ}めるという{決断|けつだん}そのものです。{安心|あんしん}できる{場所|ばしょ}を{離|はな}れるので、{新|あたら}しいことはたいてい{難|むずか}しいものです。'})
fix('s.startkapital.1', defSv='De pengar som man behöver i början, när man skapar ett nytt företag.',
    defJa='{新|あたら}しい{会社|かいしゃ}を{作|つく}るとき、{最初|さいしょ}に{必要|ひつよう}なお{金|かね}。')
fix('s.entreprenör.1', defSv='En person som gärna tänker ut nya idéer och skapar nya företag.',
    examples=[{'sv': 'Hon är en riktig entreprenör och har skapat tre företag.', 'ja': '{彼女|かのじょ}は{本物|ほんもの}の{起業家|きぎょうか}で、{会社|かいしゃ}を3つ{立|た}ち{上|あ}げました。'},
              {'sv': 'Som ung entreprenör sålde han glass på stranden varje sommar.', 'ja': '{若|わか}い{起業家|きぎょうか}として、{彼|かれ}は{毎年|まいとし}{夏|なつ}に{海辺|うみべ}でアイスクリームを{売|う}っていました。'}],
    explanation={'sv': 'En entreprenör är en person som ser en ny idé och vågar börja med något nytt. Ordet används oftast om den som skapar och driver företag, men man kan också säga det om någon som börjar med något nytt i en förening. Entreprenör kan också betyda ett företag som bygger något åt en kund, till exempel ett hus. Den betydelsen är vanligast när man talar om att bygga.',
                 'ja': '「entreprenör」は、{新|あたら}しいアイデアを{見|み}つけて、{新|あたら}しいことを{始|はじ}める{勇気|ゆうき}がある{人|ひと}です。たいていは{会社|かいしゃ}を{立|た}ち{上|あ}げて{経営|けいえい}する{人|ひと}に{使|つか}いますが、{団体|だんたい}の{中|なか}で{新|あたら}しいことを{始|はじ}める{人|ひと}にも{使|つか}えます。また、{家|いえ}などを{建|た}てる「{請負業者|うけおいぎょうしゃ}」という{意味|いみ}もあり、こちらは{主|おも}に{建設|けんせつ}の{話|はなし}で{使|つか}います。'})
fix('s.verksamhet.1', examples=[
    {'sv': 'Företagets verksamhet har vuxit snabbt.', 'ja': 'その{会社|かいしゃ}の{事業|じぎょう}は{急速|きゅうそく}に{大|おお}きくなりました。'},
    {'sv': 'De driver en verksamhet med båtturer på sommaren.', 'ja': '{彼|かれ}らは{夏|なつ}にボートツアーの{事業|じぎょう}を{営|いとな}んでいます。'}],
    explanation={'sv': 'Verksamhet är ett lite formellt ord för allt som ett företag, en myndighet eller en förening gör. Man säger att man driver en verksamhet, att verksamheten växer eller att verksamheten går bra. När man startar eget vill Skatteverket veta vilken verksamhet man ska ha, alltså vad man ska arbeta med.',
                 'ja': '「verksamhet」は、{会社|かいしゃ}、{役所|やくしょ}、{団体|だんたい}などが{行|おこな}うことすべてを{指|さ}す、{少|すこ}しかたい{言葉|ことば}です。「driva en verksamhet（{事業|じぎょう}を{営|いとな}む）」「verksamheten växer（{事業|じぎょう}が{大|おお}きくなる）」「verksamheten går bra（{事業|じぎょう}が{順調|じゅんちょう}だ）」のように{使|つか}います。{独立|どくりつ}して{起業|きぎょう}するとき、スウェーデン{税務庁|ぜいむちょう}（Skatteverket）は、どんな{事業|じぎょう}をするのか、つまり{何|なに}の{仕事|しごと}をするのかを{知|し}りたがります。'})

reading = ('Yuki startar eget', [
 'Yuki har arbetat i en restaurangs kök i Göteborg i sex år. Hon har länge velat starta eget. I våras bestämde hon sig för att ta steget. Hon vill driva en liten restaurang med japansk lunch.',
 'Först skrev Yuki en affärsplan. Där skrev hon om vad hon ville sälja, vilka kunder hon ville ha och hur mycket allt skulle kosta. Hon behövde ett startkapital på ungefär 300 000 kronor. En del hade hon sparat själv, och resten lånade hon av banken.',
 'Yuki fick gratis råd av en kvinna som hjälper nya företagare i kommunen. – Räkna med att det tar tid innan verksamheten ger dig tillräckligt med pengar att leva på, sa kvinnan. Ha lite pengar kvar för de första månaderna.',
 'Sedan anmälde Yuki sitt företag till Skatteverket. Hon hyrde ett ställe nära en skola, med plats för tjugo personer. Eftersom hon ska sälja mat, måste restaurangen också anmälas till kommunen. För att få ställa bord ute på gatan på sommaren behövde hon lov från polisen.',
 'Nu är Yuki egenföretagare. Hon arbetar mycket och lägger all sin tid på restaurangen. – Jag är ingen entreprenör som vill ha tio företag, säger hon. Jag vill bara göra god mat i mitt eget företag.'],
 [ch('q1', 'detail', 'Vad skrev Yuki först?', ['En affärsplan', 'Ett brev till banken', 'En lista med mat', 'En bok om Japan'],
     'Först skrev Yuki en affärsplan.', 'ユキはまず{事業計画書|じぎょうけいかくしょ}を{書|か}きました。'),
  ch('q2', 'detail', 'Var fick Yuki sitt startkapital ifrån?', ['Hon hade sparat en del och lånade resten av banken', 'Hon fick allt av kommunen', 'Hon lånade allt av sina föräldrar', 'Hon fick allt av Skatteverket'],
     'En del hade hon sparat själv, och resten lånade hon av banken.', '{一部|いちぶ}は{自分|じぶん}で{貯|た}めたお{金|かね}で、{残|のこ}りは{銀行|ぎんこう}から{借|か}りました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”En person som har ett eget litet företag och arbetar i det själv är en …”', ['egenföretagare', 'affärsplan', 'startkapital', 'verksamhet'],
     'Nu är Yuki egenföretagare.', '{自分|じぶん}の{小|ちい}さな{会社|かいしゃ}を{持|も}ち、そこで{自分|じぶん}で{働|はたら}く{人|ひと}は「egenföretagare（{自営業者|じえいぎょうしゃ}）」です。'),
  tf('q4', 'inference', 'Kvinnan i kommunen trodde att Yuki skulle få mycket pengar redan den första månaden.', False,
     'Räkna med att det tar tid innan verksamheten ger dig tillräckligt med pengar att leva på, sa kvinnan.', '{女性|じょせい}は、{事業|じぎょう}で{生活|せいかつ}できるだけのお{金|かね}が{入|はい}るまでには{時間|じかん}がかかると{言|い}いました。'),
  tf('q5', 'inference', 'Yuki vill ha många olika företag.', False,
     'Jag vill bara göra god mat i mitt eget företag.', 'ユキは{自分|じぶん}の{会社|かいしゃ}でおいしい{料理|りょうり}を{作|つく}りたいだけです。')])
conv = ('Ni pratar om hur det är att starta eget.',
 ['Skulle du vilja starta eget? Vad skulle du göra i så fall?', 'Vad är bra och dåligt med att vara egenföretagare?',
  'Varför är det viktigt att skriva en affärsplan?', 'Känner du någon entreprenör? Vad har hen gjort?'])
gk(12, 'starta-foretag', 'Starta företag', '{起業|きぎょう}する',
   'Lär dig hur man går från idé till eget företag: planen, pengarna i början och vad man måste göra innan man kan öppna.',
   'アイデアから{自分|じぶん}の{会社|かいしゃ}を{持|も}つまでの{流|なが}れ、つまり{計画|けいかく}、{最初|さいしょ}のお{金|かね}、{開業|かいぎょう}の{前|まえ}にしなければならないことを{学|まな}びます。',
   'B1', reading, conv, tags=['ekonomi', 'företagande'],
   factSources=[('Den som startar ett företag i Sverige anmäler det till Skatteverket.', 'Skatteverket, skatteverket.se: Starta och driva företag', 'årligen'),
                ('En restaurang och andra livsmedelsanläggningar ska registreras hos kommunen innan verksamheten startar.', 'Livsmedelsverket, livsmedelsverket.se: Registrering av livsmedelsanläggning', 'årligen'),
                ('För att använda offentlig plats, till exempel för en uteservering, krävs tillstånd från Polismyndigheten.', 'Ordningslagen (1993:1617) 3 kap. 1 §', 'årligen')])
