import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan cirkel (före cirkel), geometrin, symbolen, diametern (före diameter)
fix('s.månghörning.1', explanation={
    'sv': 'Månghörning är ett samlingsnamn för alla figurer med raka sidor. Man räknar hörnen och sätter talet först, till exempel fyrhörning. En rund figur är ingen månghörning, eftersom den inte har några raka sidor.',
    'ja': 'månghörningは、まっすぐな{辺|へん}をもつ{図形|ずけい}をまとめて{呼|よ}ぶ{名前|なまえ}です。{角|かど}の{数|かず}を{前|まえ}につけて、fyrhörning（{四角形|しかくけい}）のように{言|い}います。{丸|まる}い{図形|ずけい}にはまっすぐな{辺|へん}がないので、{多角形|たかくけい}ではありません。'})
fix('s.regelbunden.2', explanation={
    'sv': 'I matematik betyder regelbunden att alla sidor är lika långa och alla vinklar lika stora. En liksidig triangel och en kvadrat är regelbundna. En regelbunden sexhörning kan man se i ett bo som bin har byggt.',
    'ja': '{数学|すうがく}のregelbundenは、すべての{辺|へん}が{等|ひと}しく、すべての{角|かく}も{等|ひと}しいという{意味|いみ}です。{正三角形|せいさんかくけい}や{正方形|せいほうけい}はregelbundenです。{正六角形|せいろっかくけい}は、ハチの{巣|す}に{見|み}られます。'})
fix('s.cirkel.1', examples=[{'sv': 'Rita en cirkel runt svaret.', 'ja': '{答|こた}えのまわりに{丸|まる}を{描|か}いてください。'}])
fix('s.radie.1', explanation={
    'sv': 'Radien är avståndet från medelpunkten ut till cirkeln. Den är hälften så lång som en sträcka rakt igenom cirkeln. Med en större radie blir cirkeln större.',
    'ja': '「radie（{半径|はんけい}）」は、{中心|ちゅうしん}から{円|えん}までの{距離|きょり}です。{円|えん}をまっすぐ{横切|よこぎ}る{線分|せんぶん}の{半分|はんぶん}の{長|なが}さです。{半径|はんけい}が{大|おお}きいほど、{円|えん}は{大|おお}きくなります。'})
reading = ('Från månghörning till cirkel', [
 'En månghörning är en figur med raka sidor och hörn. Trianglar och fyrhörningar är månghörningar, men det finns också många andra. En femhörning har fem sidor, en sexhörning har sex och en åttahörning har åtta. Man räknar alltså hörnen och sätter talet först.',
 'En månghörning är regelbunden om alla sidor är lika långa och alla vinklar lika stora. En kvadrat är en regelbunden fyrhörning, men en rektangel är det inte, eftersom sidorna inte är lika långa. Stoppskylten i Sverige är en regelbunden åttahörning, och i ett bo som bin har byggt ser man regelbundna sexhörningar.',
 'En cirkel har inga raka sidor och inga hörn. Mitt i cirkeln ligger medelpunkten. Alla punkter på cirkeln ligger lika långt från den. Det avståndet kallas radie. En sträcka rakt igenom cirkeln, genom medelpunkten, kallas diameter. Diametern är alltid dubbelt så lång som radien.',
 'När man ska rita en cirkel, använder man en passare. Man sätter spetsen i medelpunkten och vrider passaren runt. Avståndet mellan spetsen och pennan blir cirkelns radie. Om en cirkel ska ha diametern 10 centimeter, ska man alltså ställa passaren på 5 centimeter.'],
 [ch('q1', 'detail', 'Hur många hörn har en sexhörning?', ['Sex', 'Fem', 'Åtta', 'Fyra'],
     'En femhörning har fem sidor, en sexhörning har sex och en åttahörning har åtta.', '{六角形|ろっかくけい}には{辺|へん}が6{本|ほん}、{頂点|ちょうてん}が6つあります。'),
  tf('q2', 'inference', 'En rektangel med två långa och två korta sidor är regelbunden.', False,
     'En kvadrat är en regelbunden fyrhörning, men en rektangel är det inte, eftersom sidorna inte är lika långa.', '{辺|へん}の{長|なが}さが{等|ひと}しくないので、{正多角形|せいたかくけい}ではありません。'),
  ch('q3', 'inference', 'En cirkel har radien 4 centimeter. Hur lång är diametern?', ['8 centimeter', '4 centimeter', '2 centimeter', '16 centimeter'],
     'Diametern är alltid dubbelt så lång som radien.', '{直径|ちょっけい}は{半径|はんけい}の2{倍|ばい}なので、4 × 2 = 8センチです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Man ritar en cirkel med en …”', ['passare', 'medelpunkt', 'radie', 'femhörning'],
     'När man ska rita en cirkel, använder man en passare.', '{円|えん}をかく{道具|どうぐ}は「passare（コンパス）」です。'),
  ch('q5', 'detail', 'Vilken form har stoppskylten i Sverige?', ['En åttahörning', 'En sexhörning', 'En femhörning', 'En cirkel'],
     'Stoppskylten i Sverige är en regelbunden åttahörning, och i ett bo som bin har byggt ser man regelbundna sexhörningar.', 'スウェーデンの「{止|と}まれ」の{標識|ひょうしき}は{正八角形|せいはっかくけい}です。')])
conv = ('Ni letar efter former i staden och i naturen.',
 ['Vilken form har stoppskylten i Japan? Är den samma som i Sverige?', 'Var har du sett sexhörningar eller andra regelbundna figurer?',
  'Vilka runda saker använder du varje dag?', 'Hur skulle du rita en cirkel om du inte hade en passare?'])
gk(190, 'manghorningar-och-cirklar', 'Månghörningar och cirklar', '{多角形|たかくけい}と{円|えん}',
   'Lär dig namnge figurer efter antalet hörn, förstå vad som gör en figur regelbunden och beskriva och rita en cirkel.',
   '{角|かど}の{数|かず}によって{図形|ずけい}を{呼|よ}び{分|わ}け、{正多角形|せいたかくけい}とは{何|なに}かを{理解|りかい}し、{円|えん}を{説明|せつめい}したりかいたりできるようになります。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
