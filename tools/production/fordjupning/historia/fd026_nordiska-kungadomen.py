import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.rikssamling.1', explanation={'sv': 'Rikssamling är ett ord som man använder när man skriver om historia. Det beskriver hur små områden med egna hövdingar långsamt blev ett enda rike med en kung. I Norden skedde rikssamlingen från vikingatiden och in på medeltiden. Kristnandet och kyrkan hjälpte kungarna att samla makten.',
 'ja': '「rikssamling」は{歴史|れきし}について{書|か}くときに{使|つか}う{言葉|ことば}で、{首長|しゅちょう}がいる{小|ちい}さな{地域|ちいき}が、ゆっくりと{一人|ひとり}の{王|おう}をもつ{一|ひと}つの{国|くに}になっていく{過程|かてい}を{表|あらわ}します。{北欧|ほくおう}ではヴァイキング{時代|じだい}から{中世|ちゅうせい}にかけて{進|すす}みました。キリスト{教化|きょうか}と{教会|きょうかい}が、{王|おう}が{権力|けんりょく}をまとめるのを{助|たす}けました。'})
fix('s.jarl.1', examples=[
 {'sv': 'Birger jarl styrde Sverige i mitten av 1200-talet.', 'ja': 'ビルイェル・ヤールは、1200{年代|ねんだい}{半|なか}ばにスウェーデンを{治|おさ}めました。'},
 {'sv': 'Jarlen ledde kungens skepp när kungen var sjuk.', 'ja': '{王|おう}が{病気|びょうき}のときは、ヤールが{王|おう}の{船|ふね}を{率|ひき}いました。'}],
 explanation={'sv': 'En jarl var en man med mycket stor makt i Norden under vikingatiden och medeltiden. I Sverige var jarlen den som stod närmast kungen. Han ledde ofta kungens skepp i krig och kunde ibland ha mer makt än kungen själv. Den mest kända jarlen i Sverige är Birger jarl.',
 'ja': '「jarl」は、ヴァイキング{時代|じだい}と{中世|ちゅうせい}の{北欧|ほくおう}で、とても{力|ちから}をもっていた{人|ひと}です。スウェーデンではヤールは{王|おう}にいちばん{近|ちか}い{地位|ちい}にあり、{戦争|せんそう}では{王|おう}の{船|ふね}を{率|ひき}いることも{多|おお}く、{時|とき}には{王|おう}より{強|つよ}い{力|ちから}をもちました。スウェーデンでいちばん{有名|ゆうめい}なヤールはビルイェル・ヤールです。'})
fix('s.ledung.1', defSv='Förr i Norden: ett system där bönderna längs kusten skulle ge män, skepp och mat till kungen när det blev krig.',
 defJa='{昔|むかし}の{北欧|ほくおう}で、{海岸|かいがん}{沿|ぞ}いの{農民|のうみん}が、{戦争|せんそう}のときに{王|おう}のために{人|ひと}、{船|ふね}、{食料|しょくりょう}を{出|だ}さなければならなかった{制度|せいど}。',
 explanation={'sv': 'Ledungen var ett gammalt sätt i Norden att samla skepp till krig. Bönderna i ett område skulle tillsammans bygga ett skepp och ge män och mat när kungen behövde dem. Senare blev ledungen en skatt i stället, och kungen betalade själv för försvaret.',
 'ja': '「ledung」は、{北欧|ほくおう}で{戦争|せんそう}のための{船|ふね}を{集|あつ}める{古|ふる}いしくみでした。ある{地域|ちいき}の{農民|のうみん}がいっしょに{船|ふね}を{一隻|いっせき}{造|つく}り、{王|おう}が{必要|ひつよう}とするときに{人|ひと}と{食料|しょくりょう}を{出|だ}しました。のちにレドゥングは{税|ぜい}に{変|か}わり、{王|おう}が{自分|じぶん}で{防衛|ぼうえい}の{費用|ひよう}を{払|はら}うようになりました。'})
fix('s.rusttjänst.1', defSv='Förr i Sverige: att slåss för kungen till häst och med rustning, i stället för att betala skatt.',
 explanation={'sv': 'Rusttjänst betydde att man slogs för kungen i krig, till häst och med egen rustning. Det var dyrt, och därför slapp man betala skatt. Den som gjorde rusttjänst hörde till frälset. Ur frälset växte sedan adeln fram.',
 'ja': '「rusttjänst」は、{自分|じぶん}の{馬|うま}とよろいをもつ{騎兵|きへい}として、{戦争|せんそう}で{王|おう}に{仕|つか}えることでした。お{金|かね}がかかるので、そのかわりに{税|ぜい}が{免除|めんじょ}されました。{騎馬|きば}{兵役|へいえき}を{務|つと}める{人|ひと}は「frälse（{免税|めんぜい}{身分|みぶん}）」に{属|ぞく}し、そこから{後|あと}に{貴族|きぞく}が{生|う}まれました。'})
reading = ('Från hövdingar till kungadömen', [
 'Under vikingatiden fanns det många små områden i Norden, och varje område hade sina egna ledare. Under de följande århundradena växte tre kungadömen fram: Danmark, Norge och Sverige. Det kallas rikssamling. I Danmark gick rikssamlingen snabbast, och i Sverige tog den längst tid.',
 'Kristnandet hängde ihop med kungens makt. Kyrkan stödde kungarna, och kungarna skyddade kyrkan. Olof Skötkonung, som dog omkring år 1022, var den förste kungen i Sverige som var kristen. Lund fick en ärkebiskop strax efter år 1100, och Uppsala fick en egen ärkebiskop år 1164. Länderna delades in i stift, och bönderna betalade tionde till kyrkan.',
 'Sverige var ett valrike, och stormännen valde kungen. Under 1100- och 1200-talen slogs två ätter om makten i många tronstrider. Den som hade mest makt efter kungen var jarlen. Birger jarl styrde landet i mitten av 1200-talet, och hans son Valdemar valdes till kung år 1250. Det var ofta ärkebiskopen som fick kröna en ny kung, och skalder hyllade kungarna i långa verser.',
 'Förr byggde försvaret på ledungen: bönderna längs kusten skulle ge män och skepp till kungen när det blev krig. Senare blev ledungen en skatt. Omkring år 1280 bestämde kung Magnus Ladulås att den som gjorde rusttjänst, alltså slogs för kungen till häst och med rustning, inte behövde betala skatt. På så sätt uppstod frälset, och ur frälset växte adeln fram.',
 'Svenska kungar och stormän gjorde också korståg till Finland, som sedan blev en del av riket. Först gällde landskapslagarna, som var olika i varje landskap. I mitten av 1300-talet fick riket en gemensam lag under kung Magnus Eriksson. Kungen styrde tillsammans med riksrådet, där stormän och biskopar satt. År 1397 samlades Danmark, Norge och Sverige i Kalmarunionen under en gemensam unionskung.',
 ], [
  ch('q1', 'detail', 'I vilket land gick rikssamlingen snabbast?', ['Danmark', 'Sverige', 'Norge', 'Finland'],
     'I Danmark gick rikssamlingen snabbast, och i Sverige tog den längst tid.', 'デンマークでは{国家統一|こっかとういつ}がいちばん{早|はや}く{進|すす}みました。', correct=1),
  ch('q2', 'detail', 'När fick Uppsala en egen ärkebiskop?', ['År 1164', 'År 1022', 'År 1250', 'År 1280'],
     'Lund fick en ärkebiskop strax efter år 1100, och Uppsala fick en egen ärkebiskop år 1164.', 'ウプサラは1164{年|ねん}に{自分|じぶん}たちの{大司教|だいしきょう}をもちました。', correct=2),
  ch('q3', 'usage', 'Varför slapp vissa män betala skatt efter år 1280?', ['De gjorde rusttjänst för kungen', 'De var präster', 'De gav skepp till ledungen', 'De valde kungen'],
     'Omkring år 1280 bestämde kung Magnus Ladulås att den som gjorde rusttjänst, alltså slogs för kungen till häst och med rustning, inte behövde betala skatt.', '{騎馬|きば}{兵役|へいえき}を{務|つと}めた{人|ひと}は{税|ぜい}を{払|はら}わなくてよかったからです。', correct=3),
  tf('q4', 'detail', 'I Sverige gick makten som kung i arv från far till son, utan val.', False,
     'Sverige var ett valrike, och stormännen valde kungen.', 'スウェーデンは{選挙王制|せんきょおうせい}の{国|くに}で、{有力者|ゆうりょくしゃ}たちが{王|おう}を{選|えら}びました。'),
  tf('q5', 'inference', 'Kyrkan och kungarna hade nytta av varandra.', True,
     'Kyrkan stödde kungarna, och kungarna skyddade kyrkan.', '{教会|きょうかい}は{王|おう}を{支|ささ}え、{王|おう}は{教会|きょうかい}を{守|まも}りました。'),
 ])
conv = ('Ni pratar om hur de nordiska kungadömena växte fram under medeltiden.',
 ['Varför tror du att kungarna ville ha stöd av kyrkan?', 'Vad är bra och dåligt med ett valrike?', 'Hur samlades ditt land till ett rike?', 'Finns det något i ditt land som liknar frälset eller adeln?'])
fd(26, 'nordiska-kungadomen', 'Nordiska kungadömen', '{北欧|ほくおう}の{王国|おうこく}',
   'Lär dig hur Danmark, Norge och Sverige växte fram som kungadömen under medeltiden. Du får veta hur kyrkan och kungen stödde varandra, hur kungen valdes och hur frälset och adeln uppstod.',
   '{中世|ちゅうせい}にデンマーク、ノルウェー、スウェーデンがどのように{王国|おうこく}になっていったかを{学|まな}びます。{教会|きょうかい}と{王|おう}がどのように{支|ささ}え{合|あ}ったか、{王|おう}がどう{選|えら}ばれたか、そして{免税|めんぜい}{身分|みぶん}と{貴族|きぞく}がどのように{生|う}まれたかがわかります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'makt'])
