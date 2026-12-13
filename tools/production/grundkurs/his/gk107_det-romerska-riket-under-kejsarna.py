import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förföljelse.1', defSv='När människor blir illa behandlade eller fängslade på grund av till exempel sin tro, vad de tycker eller vilken grupp de tillhör.')
fix('s.gudomlig.1', defSv='Som man tror har krafter som ingen människa har, och som man ber till i en religion.',
    defJa='{人間|にんげん}を{超|こ}えた{力|ちから}を{持|も}ち、{宗教|しゅうきょう}で{祈|いの}りの{対象|たいしょう}となる。{神|かみ}の、{神|かみ}のような。',
    explanation={'sv': 'Gudomlig betyder att något har samma krafter och samma plats i en religion som de högsta makterna, eller är som dem. Romarna kunde förklara en död kejsare gudomlig, och då byggde man tempel åt honom.',
                 'ja': '「gudomlig」は、{宗教|しゅうきょう}でもっとも{高|たか}い{存在|そんざい}と{同|おな}じ{力|ちから}や{地位|ちい}を{持|も}つ、またはそれに{似|に}ているという{意味|いみ}です。つまり「{神|かみ}の、{神|かみ}のような」ということです。ローマ{人|じん}は{亡|な}くなった{皇帝|こうてい}を{神|かみ}と{宣言|せんげん}することがあり、そうすると{神殿|しんでん}を{建|た}てました。'})
fix('s.vägnät.1', explanation={
    'sv': 'Ett nät är något som består av många linjer som går över varandra, som ett fisknät. Vägnät betyder därför alla vägar som tillsammans gör det möjligt att resa mellan olika platser. På samma sätt kan man tala om ett nät av järnvägar.',
    'ja': '「nät」は{魚|さかな}をとる{網|あみ}のように、{交差|こうさ}するたくさんの{線|せん}でできたものです。そこで「vägnät」は、いろいろな{場所|ばしょ}の{間|あいだ}を{移動|いどう}できるようにする、すべての{道路|どうろ}のつながりを{表|あらわ}します。{同|おな}じように、{鉄道|てつどう}のつながりについても「nät」と{言|い}います。'})
fix('s.kristendom.1', explanation={
    'sv': 'Kristendomen är den religion som bygger på Jesus lära och på Bibeln. De som tror på Jesus firar till exempel jul och påsk. I dag är kristendomen den största religionen i världen.',
    'ja': 'キリスト{教|きょう}は、イエスの{教|おし}えと{聖書|せいしょ}にもとづく{宗教|しゅうきょう}です。キリスト{教徒|きょうと}は、たとえばクリスマスや{復活祭|ふっかつさい}を{祝|いわ}います。{今|いま}では{世界|せかい}で{最|もっと}も{信者|しんじゃ}の{多|おお}い{宗教|しゅうきょう}です。'})
fix('s.förföljelse.1', explanation={
    'sv': 'Förföljelse betyder att en stat eller en grupp gör livet farligt för vissa människor, till exempel för att de har en viss religion, tycker på ett visst sätt eller tillhör en viss folkgrupp. Den som har flytt från förföljelse kan ha rätt till skydd i ett annat land.',
    'ja': '「förföljelse」は、{国|くに}やある{集団|しゅうだん}が、{特定|とくてい}の{人々|ひとびと}の{生活|せいかつ}を{危険|きけん}にすることです。{例|たと}えば、ある{宗教|しゅうきょう}を{信|しん}じている、ある{意見|いけん}を{持|も}っている、ある{民族|みんぞく}に{属|ぞく}しているといった{理由|りゆう}です。{迫害|はくがい}から{逃|に}げてきた{人|ひと}は、ほかの{国|くに}で{保護|ほご}を{受|う}ける{権利|けんり}がある{場合|ばあい}があります。'})

reading = ('Det romerska riket under kejsarna', [
 'När Augustus blev kejsare, blev Rom ett kejsardöme. Senaten fanns kvar, men det var kejsaren som hade den verkliga makten. När en kejsare dog, tog ofta en släkting över tronen, men ibland tog någon makten med hjälp av soldater.',
 'Kejsarens bild fanns på mynten, så alla i riket kunde se vem som styrde. Efter sin död kunde en kejsare förklaras gudomlig. Då byggde man tempel åt honom, och folket skulle visa honom respekt.',
 'På 100-talet efter Kristus var riket som störst. Det gick från Britannien i norr till Egypten i söder. Längs gränsen fanns det soldater som skyddade riket. Många provinser styrdes av en ståthållare som kejsaren skickade dit.',
 'Ett stort vägnät band ihop provinserna. På vägarna kunde soldater, varor och nyheter snabbt resa från en del av riket till en annan.',
 'Kristendomen spreds långsamt i riket. Ibland var det hård förföljelse av dem som trodde på Jesus, eftersom de inte ville offra till kejsaren. Men på 300-talet blev det tillåtet att tro på Jesus, och till slut blev kristendomen den viktigaste religionen i riket.'],
 [tf('q1', 'detail', 'Kejsarens bild fanns på mynten.', True,
     'Kejsarens bild fanns på mynten, så alla i riket kunde se vem som styrde.', '{硬貨|こうか}には{皇帝|こうてい}の{像|ぞう}があったので、{国|くに}じゅうの{人|ひと}がだれが{治|おさ}めているかを{知|し}ることができました。'),
  ch('q2', 'inference', 'Varför var vägnätet viktigt för riket?', ['Soldater, varor och nyheter kunde resa snabbt', 'Kejsaren bodde längs vägarna', 'Det skyddade riket mot havet', 'Det gjorde kejsaren gudomlig'],
     'På vägarna kunde soldater, varor och nyheter snabbt resa från en del av riket till en annan.', '{道|みち}を{通|とお}って、{兵士|へいし}や{品物|しなもの}、ニュースが{国|くに}のある{場所|ばしょ}から{別|べつ}の{場所|ばしょ}へすばやく{移動|いどう}できたからです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Kejsaren skickade en … för att styra provinsen.”', ['ståthållare', 'tron', 'gräns', 'rike'],
     'Många provinser styrdes av en ståthållare som kejsaren skickade dit.', '{皇帝|こうてい}の{代|か}わりに{属州|ぞくしゅう}を{治|おさ}める{人|ひと}は「ståthållare（{総督|そうとく}）」です。'),
  ch('q4', 'detail', 'Varför var det förföljelse av dem som trodde på Jesus?', ['De ville inte offra till kejsaren', 'De ville inte betala skatt', 'De ville själva ta tronen', 'De bodde utanför gränsen'],
     'Ibland var det hård förföljelse av dem som trodde på Jesus, eftersom de inte ville offra till kejsaren.', 'キリスト{教徒|きょうと}は{皇帝|こうてい}に{捧|ささ}げものをしようとしなかったので、ときどき{厳|きび}しく{迫害|はくがい}されました。'),
  tf('q5', 'inference', 'Det var tillåtet att tro på Jesus i Rom från början.', False,
     'Men på 300-talet blev det tillåtet att tro på Jesus, och till slut blev kristendomen den viktigaste religionen i riket.', 'キリスト{教徒|きょうと}であることが{許|ゆる}されたのは300{年代|ねんだい}になってからです。')])
conv = ('Ni pratar om det romerska riket och om vad som höll ihop det.',
 ['Vad tror du var viktigast för att hålla ihop ett så stort rike?', 'Vems bild finns på mynten eller sedlarna i ditt land?',
  'Finns det spår av det romerska riket i dag, till exempel i språk eller vägar?', 'Varför tror du att kristendomen spreds trots förföljelse?'])
gk(107, 'det-romerska-riket-under-kejsarna', 'Det romerska riket under kejsarna', '{皇帝|こうてい}たちのローマ{帝国|ていこく}',
   'Lär dig hur kejsarna styrde det stora romerska riket, vad som höll ihop det och hur kristendomen gick från att vara förbjuden till att bli rikets viktigaste religion.',
   '{皇帝|こうてい}たちが{広|ひろ}いローマ{帝国|ていこく}をどのように{治|おさ}めたか、{何|なに}が{帝国|ていこく}をまとめていたか、そしてキリスト{教|きょう}が{禁|きん}じられた{宗教|しゅうきょう}から{帝国|ていこく}でもっとも{大切|たいせつ}な{宗教|しゅうきょう}になるまでを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'rom'],
   factSources=[('Romarriket var som störst i början av 100-talet e.Kr. och sträckte sig från Britannien till Egypten.', 'Nationalencyklopedin, ”Romerska riket”', 'aldrig'),
                ('Döda kejsare kunde förklaras gudomliga (divus); kristna förföljdes periodvis, men kristendomen blev tillåten 313 och statsreligion 380.', 'Nationalencyklopedin, ”kejsarkult”, ”kristendom”', 'aldrig')])
