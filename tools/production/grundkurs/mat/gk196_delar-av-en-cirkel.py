import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.cirkelsektor.1: utan begränsas
fix('s.cirkelsektor.1', explanation={
    'sv': 'En cirkelsektor är en bit av ytan i en cirkel. Den ligger mellan två radier och en cirkelbåge, precis som en tårtbit. I ett cirkeldiagram är varje färgad del en cirkelsektor.',
    'ja': 'cirkelsektorは{円|えん}の{面|めん}の{一部|いちぶ}で、ケーキの{一切|ひとき}れのように、2{本|ほん}の{半径|はんけい}と{弧|こ}の{間|あいだ}にあります。{円|えん}グラフの{色分|いろわ}けされた{部分|ぶぶん}も{扇形|おうぎがた}です。'})
reading = ('Delar av en cirkel', [
 'I matematik säger man ofta att man slår en cirkel, när man ritar den med en passare. Man sätter spetsen i medelpunkten och vrider passaren ett helt varv. Då blir cirkeln helt rund.',
 'En cirkel kan delas på olika sätt. Ett streck genom medelpunkten delar den i två halvcirklar. Två sådana streck som är vinkelräta mot varandra delar den i fyra kvartscirklar. En bit som ser ut som en tårtbit kallas cirkelsektor. Den ligger mellan två radier. Den runda linjen på biten är en cirkelbåge, alltså en del av själva cirkeln.',
 'Man kan också dra raka linjer över en cirkel. En korda är en sträcka mellan två punkter på cirkeln. Den längsta kordan går genom medelpunkten, och den är en diameter. En tangent är en rät linje som bara rör vid cirkeln i en enda punkt. I den punkten är tangenten vinkelrät mot radien.',
 'Om man kastar en sten i vatten, bildas ringar som har samma medelpunkt men olika radie. Sådana cirklar är koncentriska. Ett ägg är inte helt runt. Det har ungefär formen av en ellips, som är längre åt ena hållet. Jorden går också runt solen i en ellips, men den är nästan helt rund.'],
 [ch('q1', 'detail', 'Vad kallas en bit av en cirkel som ser ut som en tårtbit?', ['En cirkelsektor', 'En cirkelbåge', 'En korda', 'En tangent'],
     'En bit som ser ut som en tårtbit kallas cirkelsektor.', 'ケーキの{一切|ひとき}れのような{形|かたち}は{扇形|おうぎがた}です。'),
  ch('q2', 'inference', 'Hur många kvartscirklar blir en hel cirkel?', ['Fyra', 'Två', 'Tre', 'Åtta'],
     'Två sådana streck som är vinkelräta mot varandra delar den i fyra kvartscirklar.', '{円|えん}は4つの4{分|ぶん}の1{円|えん}に{分|わ}けられます。'),
  tf('q3', 'detail', 'En tangent går genom medelpunkten i cirkeln.', False,
     'En tangent är en rät linje som bara rör vid cirkeln i en enda punkt.', '{接線|せっせん}は{円|えん}に1つの{点|てん}でふれるだけで、{中心|ちゅうしん}は{通|とお}りません。'),
  tf('q4', 'inference', 'Den längsta kordan i en cirkel är lika lång som diametern.', True,
     'Den längsta kordan går genom medelpunkten, och den är en diameter.', 'いちばん{長|なが}い{弦|げん}は{中心|ちゅうしん}を{通|とお}るので、{直径|ちょっけい}そのものです。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Ringarna på vattnet är …”', ['koncentriska', 'regelbundna', 'rektangulära', 'vinkelräta'],
     'Sådana cirklar är koncentriska.', '{中心|ちゅうしん}が{同|おな}じ{円|えん}なので「koncentriska（{同心|どうしん}の）」です。')])
conv = ('Ni pratar om runda former i vardagen.',
 ['Vilka saker i köket har formen av en cirkel eller en halvcirkel?', 'Hur delar ni en pizza eller en tårta så att alla får lika stora bitar?',
  'Var har du sett koncentriska cirklar, till exempel i naturen?', 'Vilka saker har formen av en ellips?'])
gk(196, 'delar-av-en-cirkel', 'Delar av en cirkel', '{円|えん}の{部分|ぶぶん}',
   'Lär dig namnen på de delar som man kan dela en cirkel i, och på de linjer som går genom eller rör vid den.',
   '{円|えん}を{分|わ}けてできる{部分|ぶぶん}や、{円|えん}を{通|とお}ったり{円|えん}にふれたりする{線|せん}の{名前|なまえ}を{学|まな}びます。',
   'B2', reading, conv, tags=['matematik', 'geometri'])
