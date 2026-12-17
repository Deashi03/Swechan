import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.hörn.1', examples=[{'sv': 'En triangel har tre hörn och tre vinklar.', 'ja': '{三角形|さんかくけい}には{頂点|ちょうてん}が3つと{角|かく}が3つあります。'}])
# utan varv, snickaren
fix('s.kvartsvarv.1', defSv='En fjärdedel av en full vinkel, alltså 90 grader.',
    defJa='{周角|しゅうかく}の4{分|ぶん}の1、つまり90{度|ど}。',
    explanation={'sv': 'Ett kvartsvarv är en fjärdedel av en full vinkel. Det är 90 grader, lika mycket som en rät vinkel. Om man vrider sig ett kvartsvarv åt höger, tittar man åt sidan i stället för framåt.',
                 'ja': '「kvartsvarv」は{周角|しゅうかく}の4{分|ぶん}の1で、90{度|ど}、つまり{直角|ちょっかく}と{同|おな}じです。{右|みぎ}に4{分|ぶん}の1{回転|かいてん}すると、{前|まえ}ではなく{横|よこ}を{向|む}きます。'})
fix('s.vinkelhake.1', examples=[{'sv': 'Han kontrollerar hörnet på bordet med en vinkelhake.', 'ja': '{彼|かれ}は{直角定規|ちょっかくじょうぎ}で{机|つくえ}の{角|かど}を{確|たし}かめます。'}])
reading = ('Vinklar och trianglar', [
 'När två räta linjer skär varandra, bildas fyra vinklar. De vinklar som ligger mitt emot varandra kallas vertikalvinklar, och de är alltid lika stora. Två vinklar som ligger bredvid varandra på samma linje kallas sidovinklar. De blir alltid 180 grader tillsammans, eftersom de bildar en rak vinkel.',
 'Om en av de fyra vinklarna är 50 grader, kan man räkna ut alla de andra. Vertikalvinkeln är också 50 grader. Sidovinklarna är 180 − 50 = 130 grader var.',
 'Om linjerna är vinkelräta, blir alla fyra vinklarna räta vinklar. Var och en av vinklarna är då ett kvartsvarv, alltså 90 grader. Man kan kontrollera en rät vinkel med en vinkelhake. Man lägger den i hörnet och ser om sidorna passar.',
 'En triangel är en figur med tre sidor och tre hörn. Den sida som man räknar från kallas bas, och man ritar den oftast längst ner. Höjden mäter man från basen upp till hörnet mitt emot.',
 'Man kan dela in trianglar efter sidorna. I en liksidig triangel är alla tre sidor lika långa, och alla vinklar är 60 grader. I en likbent triangel är två sidor lika långa. Vinklarna vid basen är då lika stora. Många tak ser ut som en likbent triangel.'],
 [tf('q1', 'detail', 'Vertikalvinklar är alltid lika stora.', True,
     'De vinklar som ligger mitt emot varandra kallas vertikalvinklar, och de är alltid lika stora.', '{向|む}かい{合|あ}う{対頂角|たいちょうかく}は、いつも{等|ひと}しい{大|おお}きさです。'),
  ch('q2', 'inference', 'Två linjer skär varandra, och en av vinklarna är 70 grader. Hur stor är sidovinkeln?', ['110 grader', '70 grader', '90 grader', '290 grader'],
     'De blir alltid 180 grader tillsammans, eftersom de bildar en rak vinkel.', '{隣|とな}り{合|あ}う{角|かく}は{合|あ}わせて180{度|ど}なので、180 − 70 = 110{度|ど}です。'),
  ch('q3', 'detail', 'Vad använder man för att kontrollera en rät vinkel?', ['En vinkelhake', 'En klocka', 'En karta', 'En triangel av papper'],
     'Man kan kontrollera en rät vinkel med en vinkelhake.', '{直角|ちょっかく}は{直角定規|ちょっかくじょうぎ}で{確|たし}かめられます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”En triangel med tre lika långa sidor är …”', ['liksidig', 'likbent', 'vinkelrät', 'parallell'],
     'I en liksidig triangel är alla tre sidor lika långa, och alla vinklar är 60 grader.', '3{辺|へん}が{等|ひと}しい{三角形|さんかくけい}は「liksidig（{正三角形|せいさんかくけい}）」です。'),
  ch('q5', 'inference', 'Hur många grader är två kvartsvarv?', ['180 grader', '90 grader', '45 grader', '360 grader'],
     'Var och en av vinklarna är då ett kvartsvarv, alltså 90 grader.', '1つの4{分|ぶん}の1{回転|かいてん}が90{度|ど}なので、2つで180{度|ど}です。')])
conv = ('Ni letar efter trianglar och vinklar i vardagen.',
 ['Var ser du trianglar i staden eller i naturen?', 'Vilka saker hemma har räta vinklar? Hur vet du det?',
  'Har du använt en vinkelhake eller ett annat redskap för att rita? När?', 'Vilka former tycker du är vackra i hus och tak?'])
gk(171, 'vinklar-och-trianglar', 'Vinklar och trianglar', '{角|かく}と{三角形|さんかくけい}',
   'Lär dig räkna ut vinklar där två linjer skär varandra och beskriva en triangel med dess sidor, hörn och bas.',
   '{二本|にほん}の{線|せん}が{交|まじ}わるところの{角|かく}を{計算|けいさん}し、{三角形|さんかくけい}を{辺|へん}・{頂点|ちょうてん}・{底辺|ていへん}を{使|つか}って{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'geometri'])
