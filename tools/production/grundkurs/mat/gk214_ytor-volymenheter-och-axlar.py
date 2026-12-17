import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.kubikmeter.1', examples=[{'sv': 'Det får plats 20 kubikmeter i flyttbilen.', 'ja': 'その{引|ひ}っ{越|こ}しトラックには20{立方|りっぽう}メートル{入|はい}ります。'}])
# utan pyramid, korsar, ursprung
fix('s.basyta.1', explanation={
    'sv': 'Basytan är den yta som en kropp står på. För en cylinder är basytan en cirkel, och för en kub är den en kvadrat. När man räknar volym använder man ofta basytans area gånger höjden.',
    'ja': 'basytaは{立体|りったい}が{乗|の}っている{面|めん}です。{円柱|えんちゅう}では{円|えん}、{立方体|りっぽうたい}では{正方形|せいほうけい}になります。{体積|たいせき}を{計算|けいさん}するときは、よく{底面|ていめん}の{面積|めんせき}×{高|たか}さを{使|つか}います。'})
fix('s.sidoyta.1', examples=[
    {'sv': 'Ett rätblock som står på en av sina ytor har fyra sidoytor.', 'ja': '{一|ひと}つの{面|めん}を{下|した}にして{置|お}いた{直方体|ちょくほうたい}には、{側面|そくめん}が4つあります。'},
    {'sv': 'En kub har fyra sidoytor och två andra ytor, en nere och en uppe.', 'ja': '{立方体|りっぽうたい}には、{側面|そくめん}が4つと、{上|うえ}と{下|した}にほかの{面|めん}が2つあります。'}])
fix('s.origo.1', explanation={
    'sv': 'Origo är mitten av ett koordinatsystem, alltså punkten (0, 0) där de två axlarna skär varandra. Ordet kommer från latin och betyder början. Man använder det oftast utan artikel: i origo, genom origo.',
    'ja': '「origo」は{座標系|ざひょうけい}の{中心|ちゅうしん}、つまり{二|ふた}つの{軸|じく}が{交|まじ}わる{点|てん} (0, 0) のことです。ラテン{語|ご}から{来|き}た{言葉|ことば}で、「{始|はじ}まり」という{意味|いみ}です。ふつうは{冠詞|かんし}をつけずに「i origo（{原点|げんてん}に）」「genom origo（{原点|げんてん}を{通|とお}って）」のように{使|つか}います。'})
reading = ('Ytor, volym och axlar', [
 'En geometrisk kropp har flera ytor. Den yta som kroppen står på kallas basyta. De ytor som står på sidorna kallas sidoytor. Ett prisma har två likadana månghörningar som botten och topp, och rektanglar som sidoytor. Ett prisma med trianglar i båda ändarna ser ut som ett tält.',
 'Om man vill måla en låda, måste man veta begränsningsytan, alltså arean av alla ytor tillsammans. En kub med kanten 2 decimeter har sex ytor på 2 · 2 = 4 kvadratdecimeter. Begränsningsytan är alltså 6 · 4 = 24 kvadratdecimeter.',
 'Volym mäter man till exempel i kubikcentimeter, kubikdecimeter eller kubikmeter. En kubikdecimeter är lika mycket som en liter, och i den får 1 000 kubikcentimeter plats, eftersom 10 · 10 · 10 = 1 000. En kubikmeter är en kub där varje kant är en meter. I den får 1 000 liter plats.',
 'I ett koordinatsystem finns det två tallinjer. X-axeln är vågrät och går från vänster till höger. Y-axeln är lodrät och går nerifrån och upp. Den punkt där axlarna skär varandra kallas origo. Där är båda talen noll, och man skriver punkten (0, 0).'],
 [ch('q1', 'detail', 'Vad kallas den yta som en kropp står på?', ['Basyta', 'Sidoyta', 'Begränsningsyta', 'Origo'],
     'Den yta som kroppen står på kallas basyta.', '{立体|りったい}が{乗|の}っている{面|めん}は{底面|ていめん}です。'),
  ch('q2', 'inference', 'En kub har kanten 3 centimeter. Hur stor är begränsningsytan?', ['54 kvadratcentimeter', '9 kvadratcentimeter', '27 kvadratcentimeter', '36 kvadratcentimeter'],
     'Om man vill måla en låda, måste man veta begränsningsytan, alltså arean av alla ytor tillsammans.', '1つの{面|めん}は3 × 3 = 9{平方|へいほう}センチで、{面|めん}が6つあるので9 × 6 = 54{平方|へいほう}センチです。'),
  ch('q3', 'detail', 'Hur många kubikcentimeter är en kubikdecimeter?', ['1 000', '10', '100', '10 000'],
     'En kubikdecimeter är lika mycket som en liter, och i den får 1 000 kubikcentimeter plats, eftersom 10 · 10 · 10 = 1 000.', '10 × 10 × 10 = 1 000なので、1{立方|りっぽう}デシメートルは1 000{立方|りっぽう}センチメートルです。'),
  tf('q4', 'detail', 'Y-axeln är vågrät.', False,
     'Y-axeln är lodrät och går nerifrån och upp.', 'y{軸|じく}は{縦|たて}の{軸|じく}で、{下|した}から{上|うえ}へ{向|む}かいます。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Punkten (0, 0) kallas …”', ['origo', 'basyta', 'prisma', 'x-axeln'],
     'Den punkt där axlarna skär varandra kallas origo.', '2つの{軸|じく}が{交|まじ}わる{点|てん} (0, 0) は{原点|げんてん}です。')])
conv = ('Ni pratar om hur man mäter saker i tre dimensioner och om hur man ritar i ett koordinatsystem.',
 ['Hur mycket färg tror du att man behöver för att måla väggarna i ditt rum? Hur skulle du räkna?', 'Vilka saker hemma rymmer ungefär en liter? Och en kubikmeter?',
  'Var har du sett diagram med en x-axel och en y-axel?', 'Vilka saker har formen av ett prisma, till exempel ett tält?'])
gk(214, 'ytor-volymenheter-och-axlar', 'Ytor, volymenheter och axlar', '{面|めん}・{体積|たいせき}の{単位|たんい}・{座標軸|ざひょうじく}',
   'Lär dig namnen på ytorna i en kropp, räkna med olika enheter för volym och känna igen delarna i ett koordinatsystem.',
   '{立体|りったい}の{面|めん}の{名前|なまえ}を{学|まな}び、いろいろな{体積|たいせき}の{単位|たんい}で{計算|けいさん}し、{座標系|ざひょうけい}の{各部分|かくぶぶん}がわかるようになります。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
