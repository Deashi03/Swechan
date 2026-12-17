import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan romber (före romb), rombformat, geometrin, tum, spegelbilder, cirkel
fix('s.parallellogram.1', explanation={
    'sv': 'En parallellogram har två par parallella sidor. Sidorna mitt emot varandra är också lika långa. Rektanglar och kvadrater är egentligen särskilda sorters parallellogrammer. Ordet börjar som parallell: parallellogram.',
    'ja': '{平行四辺形|へいこうしへんけい}には、{平行|へいこう}な{辺|へん}が{二組|ふたくみ}あります。{向|む}かい{合|あ}う{辺|へん}の{長|なが}さも{等|ひと}しいです。{長方形|ちょうほうけい}と{正方形|せいほうけい}は、{実|じつ}は{特別|とくべつ}な{平行四辺形|へいこうしへんけい}です。{単語|たんご}は「parallell（{平行|へいこう}な）」で{始|はじ}まります：parallellogram。'})
fix('s.romb.1', explanation={
    'sv': 'En romb har fyra lika långa sidor, men vinklarna behöver inte vara räta. Om alla vinklar är räta är romben en kvadrat. I vardagen ser man ofta romber i mönster, till exempel på en tröja.',
    'ja': 'ひし{形|がた}は4{本|ほん}の{辺|へん}が{等|ひと}しい{四角形|しかくけい}ですが、{角|かく}は{直角|ちょっかく}でなくてもかまいません。すべての{角|かく}が{直角|ちょっかく}なら{正方形|せいほうけい}です。{日常|にちじょう}では、セーターの{模様|もよう}などでよくひし{形|がた}を{見|み}かけます。'})
fix('s.motstående.1', explanation={
    'sv': 'Motstående betyder att två saker ligger mitt emot varandra. I matematik talar man om motstående sidor och motstående vinklar i en fyrhörning. Ordet är lite formellt; i en bok är motstående sida sidan mitt emot.',
    'ja': '「motstående」は、2つのものが{向|む}かい{合|あ}っていることです。{数学|すうがく}では、{四角形|しかくけい}の{向|む}かい{合|あ}う{辺|へん}や{角|かく}について{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、{本|ほん}では「motstående sida」は{向|む}かいのページのことです。'})
fix('s.diagonal.1', usageNote={'sv': 'Skärmar på tv och datorer mäts ofta längs diagonalen.',
    'ja': 'テレビやパソコンの{画面|がめん}の{大|おお}きさは、よく{対角線|たいかくせん}の{長|なが}さで{表|あらわ}します。'})
fix('s.symmetrilinje.1', defSv='En linje som delar en figur i två lika delar, så att delarna hamnar exakt på varandra om man viker figuren längs linjen.',
    defJa='{図形|ずけい}を{二|ふた}つの{等|ひと}しい{部分|ぶぶん}に{分|わ}け、その{線|せん}で{折|お}ると{二|ふた}つがぴったり{重|かさ}なるような{線|せん}。',
    explanation={'sv': 'Om man viker en figur längs en symmetrilinje hamnar de två halvorna exakt på varandra. En rektangel har två symmetrilinjer, och en kvadrat har fyra.',
                 'ja': '{対称|たいしょう}の{軸|じく}で{図形|ずけい}を{折|お}ると、{二|ふた}つの{半分|はんぶん}がぴったり{重|かさ}なります。{長方形|ちょうほうけい}には2{本|ほん}、{正方形|せいほうけい}には4{本|ほん}あります。'})
reading = ('Fyrhörningar', [
 'En fyrhörning är en figur med fyra raka sidor och fyra hörn. Vinkelsumman i en fyrhörning är alltid 360 grader. Det ser man om man drar en diagonal, alltså en linje mellan två hörn som inte ligger bredvid varandra. Då delas fyrhörningen i två trianglar, och 180 + 180 = 360.',
 'Fyrhörningar har olika namn beroende på sidorna. I en parallelltrapets är två av sidorna parallella. I en parallellogram är båda paren av motstående sidor parallella. De motstående sidorna är då också lika långa. En parallellogram ser ut som en rektangel som har lutat åt sidan.',
 'En rektangel är en parallellogram med fyra räta vinklar. En dörr och ett papper är rektangulära. En romb har fyra lika långa sidor, men vinklarna behöver inte vara räta. En kvadrat är både en rektangel och en romb: den har fyra lika långa sidor och fyra räta vinklar.',
 'En symmetrilinje delar en figur i två delar som är lika. Om man viker figuren längs linjen, hamnar delarna exakt på varandra. En rektangel har två symmetrilinjer. En kvadrat har fyra: två som går genom mitten av sidorna och två som är diagonaler. En parallellogram som inte är en rektangel eller en romb har ingen symmetrilinje alls.'],
 [ch('q1', 'detail', 'Hur många grader är vinkelsumman i en fyrhörning?', ['360 grader', '180 grader', '90 grader', '540 grader'],
     'Vinkelsumman i en fyrhörning är alltid 360 grader.', '{四角形|しかくけい}の{内角|ないかく}の{和|わ}はいつも360{度|ど}です。'),
  ch('q2', 'detail', 'I vilken fyrhörning är bara två av sidorna parallella?', ['En parallelltrapets', 'En parallellogram', 'En rektangel', 'En kvadrat'],
     'I en parallelltrapets är två av sidorna parallella.', '{台形|だいけい}では、{平行|へいこう}な{辺|へん}は{一組|ひとくみ}だけです。'),
  tf('q3', 'inference', 'En kvadrat är också en romb.', True,
     'En kvadrat är både en rektangel och en romb: den har fyra lika långa sidor och fyra räta vinklar.', '{正方形|せいほうけい}は4{本|ほん}の{辺|へん}が{等|ひと}しいので、ひし{形|がた}でもあります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Vi köpte ett … bord till köket.”', ['rektangulärt', 'motstående', 'parallellt', 'vinkelrätt'],
     'En dörr och ett papper är rektangulära.', '{長方形|ちょうほうけい}の{形|かたち}のテーブルなので「rektangulärt」です。'),
  ch('q5', 'detail', 'Vad händer om man viker en figur längs en symmetrilinje?', ['Delarna hamnar exakt på varandra', 'Figuren blir en triangel', 'Sidorna blir parallella', 'Vinkelsumman blir 180 grader'],
     'Om man viker figuren längs linjen, hamnar delarna exakt på varandra.', '{対称|たいしょう}の{軸|じく}で{折|お}ると、{二|ふた}つの{部分|ぶぶん}がぴったり{重|かさ}なります。')])
conv = ('Ni letar efter fyrhörningar runt omkring er.',
 ['Vilka rektangulära saker finns i rummet där du är nu?', 'Var har du sett romber eller andra mönster med fyrhörningar?',
  'Varför tror du att de flesta dörrar och fönster är rektangulära?', 'Vilka bokstäver eller tecken har en symmetrilinje?'])
gk(183, 'fyrhorningar', 'Fyrhörningar', '{四角形|しかくけい}',
   'Lär dig namnen på olika fyrhörningar, vad som skiljer dem åt och hur man hittar deras diagonaler och symmetrilinjer.',
   'いろいろな{四角形|しかくけい}の{名前|なまえ}と、それらの{違|ちが}い、そして{対角線|たいかくせん}や{対称|たいしょう}の{軸|じく}の{見|み}つけ{方|かた}を{学|まな}びます。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
