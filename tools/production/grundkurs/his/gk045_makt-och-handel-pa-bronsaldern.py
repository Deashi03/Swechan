import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.bärnsten.1', examples=[
    {'sv': 'Hon bar ett halsband av bärnsten.', 'ja': '{彼女|かのじょ}は{琥珀|こはく}のネックレスをつけていました。'},
    {'sv': 'Man kan hitta bärnsten vid havet i Skåne.', 'ja': 'スコーネの{海辺|うみべ}では{琥珀|こはく}が{見|み}つかります。'}],
    explanation={'sv': 'Bärnsten har bildats av träd som växte för miljontals år sedan. Den har blivit hård som sten. Den är gul, orange eller brun, och ofta kan ljuset gå igenom den. Man hittar bärnsten vid havet i Norden, mest i söder. Under bronsåldern var bärnsten en värdefull vara i handeln med andra delar av Europa.',
                 'ja': '「bärnsten」は、{何百万年|なんびゃくまんねん}も{前|まえ}に{生|は}えていた{木|き}の{樹脂|じゅし}が{固|かた}まったものです。{黄色|きいろ}、オレンジ、{茶色|ちゃいろ}で、{光|ひかり}を{通|とお}すことが{多|おお}いです。{北欧|ほくおう}の{海岸|かいがん}、{特|とく}に{南|みなみ}のほうで{見|み}つかります。{青銅器時代|せいどうきじだい}には、ヨーロッパのほかの{地域|ちいき}との{交易|こうえき}で{価値|かち}の{高|たか}い{品|しな}でした。'})
fix('s.hövding.1', defSv='En person som styr och bestämmer över en grupp eller ett område.',
    examples=[{'sv': 'Hövdingen bodde i det största huset.', 'ja': '{首長|しゅちょう}はいちばん{大|おお}きな{家|いえ}に{住|す}んでいました。'},
              {'sv': 'Man tror att de största husen byggdes åt hövdingar.', 'ja': 'いちばん{大|おお}きな{家|いえ}は{首長|しゅちょう}のために{建|た}てられたと{考|かんが}えられています。'}])
fix('s.hövding.2', defSv='En person som har mycket makt inom ett område, till exempel bland stora företag.',
    defJa='{大企業|だいきぎょう}の{世界|せかい}など、ある{分野|ぶんや}で{大|おお}きな{力|ちから}を{持|も}つ{人|ひと}。',
    examples=[{'sv': 'Flera hövdingar från stora företag var med på mötet.', 'ja': 'その{会議|かいぎ}には、{大企業|だいきぎょう}の{大物|おおもの}が{何人|なんにん}も{出席|しゅっせき}していました。'}])
fix('s.offra.2', defSv='Ge bort något värdefullt i en ceremoni, för att få hjälp eller för att tacka.',
    defJa='{助|たす}けを{願|ねが}ったり{感謝|かんしゃ}したりするために、{儀式|ぎしき}で{価値|かち}のあるものを（{神|かみ}などに）{差|さ}し{出|だ}す。',
    explanation={'sv': 'Förr offrade människor för att få hjälp, till exempel en god skörd eller att vinna ett krig. Man kunde offra djur, mat eller dyra saker. På bronsåldern lade man ofta fina föremål av brons i sjöar och i blöt mark. Man hittar dem fortfarande i dag.',
                 'ja': '{昔|むかし}の{人々|ひとびと}は、{豊作|ほうさく}や{戦|いくさ}での{勝利|しょうり}などの{助|たす}けを{得|え}るために、{捧|ささ}げものをしました。{動物|どうぶつ}や{食|た}べ{物|もの}、{高価|こうか}な{品|しな}を{捧|ささ}げることがありました。{青銅器時代|せいどうきじだい}には、{青銅|せいどう}の{美|うつく}しい{品|しな}を{湖|みずうみ}や{湿地|しっち}に{沈|しず}めることがよくありました。それらは{今|いま}でも{発掘|はっくつ}されています。'})
fix('s.gravhög.1', defSv='En stor hög av jord eller sten som man har byggt över en död person.',
    defJa='{亡|な}くなった{人|ひと}を{葬|ほうむ}った{場所|ばしょ}の{上|うえ}に、{土|つち}や{石|いし}を{積|つ}み{上|あ}げて{作|つく}った{大|おお}きな{山|やま}。',
    explanation={'sv': 'En gravhög byggde man över en viktig person som hade dött. Ju större hög, desto viktigare var personen troligen. I Sverige finns tusentals gravhögar från bronsåldern och järnåldern. Man ser dem ofta som stora, runda högar i landskapet.',
                 'ja': '「gravhög」は、{亡|な}くなった{重要|じゅうよう}な{人物|じんぶつ}の{上|うえ}に{作|つく}られました。{塚|つか}が{大|おお}きいほど、その{人|ひと}はおそらく{重要|じゅうよう}な{人|ひと}でした。スウェーデンには、{青銅器時代|せいどうきじだい}や{鉄器時代|てっきじだい}の{墳丘|ふんきゅう}が{何千|なんぜん}もあります。{風景|ふうけい}の{中|なか}に、{丸|まる}い{丘|おか}のように{見|み}えることがよくあります。'})

fix('s.offra.1', examples=[
 {'sv': 'Hon offrade sin fritid för jobbet.', 'ja': '{彼女|かのじょ}は{仕事|しごと}のために{自由|じゆう}な{時間|じかん}を{犠牲|ぎせい}にしました。'}])
reading = ('Makt och handel på bronsåldern', [
 'På bronsåldern var brons en dyr metall. Den kom till Norden genom handel med andra delar av Europa. Människorna hade inga pengar, så det var en byteshandel: man gav en vara och fick en annan tillbaka. Från Norden kom bland annat bärnsten, ett gulbrunt och lätt material som man hittar vid havet.',
 'Av brons och guld gjorde man vackra smycken. Alla kunde inte äga sådana saker. En liten grupp familjer fick mer makt och rikedom än andra. Man tror att hövdingar bestämde över handeln och över stora områden.',
 'Religionen var viktig för människorna på bronsåldern. De offrade fina föremål av brons i sjöar och i blöt mark, kanske för att få hjälp eller en god skörd. Många av dessa föremål har man hittat i vår tid.',
 'På västkusten finns tusentals hällristningar från bronsåldern. Det är bilder som någon har knackat in i berget. De visar skepp, människor, djur och solar. Ingen vet säkert vad de betyder.',
 'Från bronsåldern finns också många gravhögar. En gravhög är en stor hög av jord eller sten över en död person. Ofta var det en viktig person, som fick med sig fina saker av brons. För ungefär 2 500 år sedan tog bronsåldern slut, och järnåldern började.'],
 [ch('q1', 'detail', 'Vad kom från Norden i handeln, enligt texten?', ['Bärnsten', 'Brons', 'Tenn', 'Pengar'],
     'Från Norden kom bland annat bärnsten, ett gulbrunt och lätt material som man hittar vid havet.', '{北欧|ほくおう}からは、{海辺|うみべ}で{見|み}つかる{黄褐色|おうかっしょく}の{軽|かる}い{琥珀|こはく}などが{送|おく}られました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Man betalar inte med pengar utan byter varor. Det kallas …”', ['byteshandel', 'rikedom', 'hällristning', 'gravhög'],
     'Människorna hade inga pengar, så det var en byteshandel: man gav en vara och fick en annan tillbaka.', 'お{金|かね}を{使|つか}わずに{品物|しなもの}を{交換|こうかん}することを「byteshandel（{物々交換|ぶつぶつこうかん}）」と{言|い}います。'),
  tf('q3', 'detail', 'Alla människor på bronsåldern hade lika mycket makt.', False,
     'En liten grupp familjer fick mer makt och rikedom än andra.', '{少数|しょうすう}の{家族|かぞく}が、ほかの{人|ひと}たちより{多|おお}くの{権力|けんりょく}と{富|とみ}を{手|て}に{入|い}れました。'),
  ch('q4', 'inference', 'Varför lade människorna föremål av brons i sjöar?', ['De offrade dem, kanske för att få hjälp', 'De ville gömma dem för hövdingen', 'Bronsen blev bättre i vatten', 'De behövde inte brons längre'],
     'De offrade fina föremål av brons i sjöar och i blöt mark, kanske för att få hjälp eller en god skörd.', '{助|たす}けや{豊作|ほうさく}を{願|ねが}って、{青銅|せいどう}の{品|しな}を{湖|みずうみ}や{湿地|しっち}に{捧|ささ}げたと{考|かんが}えられます。'),
  tf('q5', 'inference', 'Forskarna vet säkert vad hällristningarna betyder.', False,
     'Ingen vet säkert vad de betyder.', '{岩面彫刻|がんめんちょうこく}の{意味|いみ}は、だれにもはっきりわかっていません。')])
conv = ('Ni pratar om makt, handel och tro på bronsåldern.',
 ['Varför tror du att människorna gjorde hällristningar?', 'Vilka smycken är vanliga i ditt land, och vad visar de om den som bär dem?',
  'Skulle byteshandel fungera i dag? När kan det vara bra?', 'Finns det gamla gravhögar eller liknande platser där du kommer ifrån?'])
gk(45, 'makt-och-handel-pa-bronsaldern', 'Makt och handel på bronsåldern', '{青銅器時代|せいどうきじだい}の{権力|けんりょく}と{交易|こうえき}',
   'Lär dig hur människorna på bronsåldern handlade utan pengar, hur vissa familjer fick mer makt än andra och vad gamla bilder och gravar berättar om deras tro.',
   '{青銅器時代|せいどうきじだい}の{人々|ひとびと}がお{金|かね}を{使|つか}わずにどう{交易|こうえき}したか、なぜ{一部|いちぶ}の{家族|かぞく}がほかより{大|おお}きな{権力|けんりょく}を{持|も}ったか、そして{古|ふる}い{絵|え}や{墓|はか}が{彼|かれ}らの{信仰|しんこう}について{何|なに}を{伝|つた}えているかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'förhistoria', 'bronsåldern'],
   factSources=[('Under bronsåldern fanns inga mynt i Norden; brons fördes in genom handel, och bärnsten var en viktig vara från södra Skandinavien.', 'Statens historiska museer (historiska.se), ”Bronsåldern”', 'aldrig'),
                ('De flesta hällristningar i Sverige är från bronsåldern; Tanum i Bohuslän har tusentals figurer och är ett världsarv.', 'Riksantikvarieämbetet, ”Hällristningarna i Tanum”', 'aldrig'),
                ('Järnåldern i Norden började omkring 500 f.Kr.', 'Nationalencyklopedin, ”järnålder”', 'aldrig')])
