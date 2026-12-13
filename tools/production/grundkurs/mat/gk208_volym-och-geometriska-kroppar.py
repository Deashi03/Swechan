import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan kartong, burk, konservburk, glasstruten
fix('s.volym.2', examples=[{'sv': 'Lådan har en volym på 50 liter.', 'ja': 'その{箱|はこ}の{容積|ようせき}は50リットルです。'}],
    explanation={'sv': 'Volym är hur mycket plats något tar eller hur mycket som får plats i det. Man mäter volym till exempel i liter. En stor låda har större volym än en liten.',
                 'ja': '「volym（{体積|たいせき}）」は、ものがどれだけ{場所|ばしょ}をとるか、またはどれだけ{中|なか}に{入|はい}るかです。たとえばリットルで{測|はか}ります。{大|おお}きい{箱|はこ}は{小|ちい}さい{箱|はこ}より{体積|たいせき}が{大|おお}きいです。'})
fix('s.rätblock.1', defSv='En kropp med sex sidor som alla är rektanglar, som en låda.',
    defJa='{箱|はこ}のように、6つの{面|めん}がすべて{長方形|ちょうほうけい}の{立体|りったい}。',
    explanation={'sv': 'Ett rätblock ser ut som en vanlig låda. Alla hörn är räta vinklar, och sidorna mitt emot varandra är lika stora. En kub är en särskild sorts rätblock där alla kanter är lika långa. Volymen får man om man tar längden gånger bredden gånger höjden.',
                 'ja': '{直方体|ちょくほうたい}は、ふつうの{箱|はこ}のような{形|かたち}です。すべての{角|かど}が{直角|ちょっかく}で、{向|む}かい{合|あ}う{面|めん}は{同|おな}じ{大|おお}きさです。{立方体|りっぽうたい}は、すべての{辺|へん}が{等|ひと}しい{特別|とくべつ}な{直方体|ちょくほうたい}です。{体積|たいせき}は{縦|たて}×{横|よこ}×{高|たか}さで{求|もと}めます。'})
fix('s.cylinder.1', defSv='En kropp med två lika stora cirklar som botten och topp, och en böjd yta runt om, som ett rör som är stängt i båda ändarna.',
    defJa='{両端|りょうはし}がふさがった{管|くだ}のように、{底|そこ}と{上|うえ}が{同|おな}じ{大|おお}きさの{円|えん}で、まわりが{曲|ま}がった{面|めん}になっている{立体|りったい}。',
    examples=[{'sv': 'Ett ljus har ofta formen av en cylinder.', 'ja': 'ろうそくはよく{円柱|えんちゅう}の{形|かたち}をしています。'}])
fix('s.kon.1', examples=[{'sv': 'Taket på ett runt torn har ofta formen av en kon.', 'ja': '{丸|まる}い{塔|とう}の{屋根|やね}は、よく{円錐|えんすい}の{形|かたち}をしています。'}])
reading = ('Från platta figurer till kroppar', [
 'En sammansatt figur består av flera enkla figurer. En trädgård kan till exempel ha formen av en rektangel med en halvcirkel i ena änden. Om man vill sätta ett staket runt trädgården, behöver man veta omkretsen. Om man vill veta hur stor trädgården är, behöver man arean. Då räknar man ut arean för varje del och lägger ihop dem.',
 'En figur på ett papper är platt. En geometrisk kropp är inte platt: den har längd, bredd och höjd. En kub har sex sidor som alla är lika stora kvadrater, som en tärning. Ett rätblock har sex sidor som är rektanglar, som en vanlig låda. Både en kub och ett rätblock har tolv kanter och åtta hörn.',
 'Volymen visar hur mycket plats det finns inuti en kropp. Volymen av ett rätblock får man om man tar längden gånger bredden gånger höjden. En låda som är 5 decimeter lång, 4 decimeter bred och 3 decimeter hög har volymen 5 · 4 · 3 = 60 liter. En liter är nämligen lika mycket som en kub där varje kant är en decimeter.',
 'Alla geometriska kroppar har inte raka kanter. En cylinder har två lika stora cirklar som botten och topp, och en böjd yta runt om. En kon har en cirkel som botten och en spets högst upp. Ett klot är helt runt åt alla håll, som en boll. Jorden är nästan ett klot.'],
 [ch('q1', 'usage', 'Vilket ord passar? ”Runt trädgården står ett högt …”', ['staket', 'klot', 'rätblock', 'kon'],
     'Om man vill sätta ett staket runt trädgården, behöver man veta omkretsen.', '{庭|にわ}のまわりに{立|た}てるものは「staket（{柵|さく}）」です。'),
  ch('q2', 'detail', 'Hur många kanter har en kub?', ['Tolv', 'Sex', 'Åtta', 'Fyra'],
     'Både en kub och ett rätblock har tolv kanter och åtta hörn.', '{立方体|りっぽうたい}には{辺|へん}が12{本|ほん}、{頂点|ちょうてん}が8つあります。'),
  ch('q3', 'inference', 'En låda är 2 decimeter lång, 3 decimeter bred och 4 decimeter hög. Hur stor är volymen?', ['24 liter', '9 liter', '14 liter', '12 liter'],
     'Volymen av ett rätblock får man om man tar längden gånger bredden gånger höjden.', '2 × 3 × 4 = 24で、1{立方|りっぽう}デシメートルは1リットルなので24リットルです。'),
  tf('q4', 'detail', 'En kon har två cirklar, en i botten och en högst upp.', False,
     'En kon har en cirkel som botten och en spets högst upp.', '{円錐|えんすい}の{円|えん}は{底|そこ}の1つだけで、{上|うえ}はとがっています。'),
  tf('q5', 'inference', 'En kvadrat som man ritar på ett papper är en geometrisk kropp.', False,
     'En figur på ett papper är platt.', '{紙|かみ}にかいた{正方形|せいほうけい}は{平|たい}らなので、{立体|りったい}ではありません。')])
conv = ('Ni letar efter geometriska kroppar hemma och i affären.',
 ['Vilka saker i ditt kök har formen av en cylinder eller ett rätblock?', 'Varför tror du att de flesta lådor har formen av ett rätblock?',
  'Hur vet man hur mycket som får plats i ett kylskåp eller en resväska?', 'Vilka byggnader har du sett som har formen av en kon eller ett klot?'])
gk(208, 'volym-och-geometriska-kroppar', 'Volym och geometriska kroppar', '{体積|たいせき}と{立体|りったい}',
   'Lär dig dela upp en sammansatt figur, känna igen och beskriva vanliga geometriska kroppar och räkna ut volymen av en låda.',
   '{複合図形|ふくごうずけい}を{分|わ}けて{考|かんが}え、よくある{立体|りったい}を{見分|みわ}けて{説明|せつめい}し、{箱|はこ}の{体積|たいせき}を{計算|けいさん}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
