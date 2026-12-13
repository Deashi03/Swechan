import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan geometrin, vinkel, linjal (lärs ut senare på vägen)
fix('s.sträcka.2', explanation={
    'sv': 'I matematik är en sträcka en rak linje mellan två punkter. Den har en början och ett slut, och man kan mäta hur lång den är. En linje utan slut kallas i stället rät linje.',
    'ja': '{数学|すうがく}の「sträcka（{線分|せんぶん}）」は、{二|ふた}つの{点|てん}の{間|あいだ}のまっすぐな{線|せん}です。{始|はじ}まりと{終|お}わりがあり、{長|なが}さを{測|はか}れます。{終|お}わりのない{線|せん}は「rät linje（{直線|ちょくせん}）」と{言|い}います。'})
fix('s.stråle.1', examples=[
    {'sv': 'En stråle har en startpunkt men ingen slutpunkt.', 'ja': '{半直線|はんちょくせん}には{始|はじ}まりの{点|てん}がありますが、{終|お}わりの{点|てん}はありません。'},
    {'sv': 'Om man ritar två strålar från samma punkt, ser det ut som ett V.', 'ja': '{同|おな}じ{点|てん}から{二本|にほん}の{半直線|はんちょくせん}をかくと、Vのような{形|かたち}になります。'}],
    explanation={'sv': 'I matematik är en stråle en del av en rät linje. Den börjar i en punkt och går åt ett håll utan att ta slut, ungefär som ljuset från en lampa. I vardagen betyder stråle just ljus eller vatten som går ut i en smal rad, till exempel en solstråle eller en vattenstråle.',
                 'ja': '{数学|すうがく}のstråleは{直線|ちょくせん}の{一部|いちぶ}で、{一|ひと}つの{点|てん}から{始|はじ}まり、{一方向|いっぽうこう}に{終|お}わりなく{続|つづ}きます。ランプから{出|で}る{光|ひかり}のようなものです。{日常|にちじょう}では、solstråle（{太陽|たいよう}の{光線|こうせん}）やvattenstråle（{水|みず}の{噴射|ふんしゃ}）のように、{細|ほそ}く{出|で}る{光|ひかり}や{水|みず}を{指|さ}します。'})
fix('s.förlänga.3', explanation={
    'sv': 'Att förlänga en linje betyder att man gör den längre åt samma håll. Man kan förlänga en sträcka tills den når en annan linje. I vardagen kan man också förlänga en väg.',
    'ja': '{線|せん}を「förlänga（{延長|えんちょう}する）」とは、{同|おな}じ{方向|ほうこう}に{長|なが}くすることです。{線分|せんぶん}を{別|べつ}の{線|せん}に{届|とど}くまで{延|の}ばすことができます。{日常|にちじょう}では{道|みち}を{延長|えんちょう}するときにも{使|つか}います。'})
reading = ('Punkter, linjer och strålar', [
 'En punkt är en plats som inte har någon storlek. På papperet ritar man den som en liten prick och ger den en stor bokstav, till exempel A. En linje kan vara rak eller böjd. En böjd linje kallas kurva. En kurva i ett diagram kan visa hur något ändras, till exempel temperaturen under en dag.',
 'Det finns tre sorters raka linjer. En rät linje fortsätter utan slut åt båda hållen. En sträcka har en början och ett slut. De två punkterna där den slutar kallas ändpunkter. En stråle börjar i en punkt och fortsätter utan slut åt ett håll, ungefär som ljuset från en lampa.',
 'Mittpunkten på en sträcka ligger precis i mitten, lika långt från båda ändpunkterna. Om en sträcka går från A till B och är 10 centimeter lång, ligger mittpunkten 5 centimeter från A och 5 centimeter från B.',
 'Man kan förlänga en sträcka åt ena eller båda hållen. Då ser man ibland att den skär en annan linje, alltså går över den i en punkt. Två räta linjer som aldrig skär varandra, hur långt man än förlänger dem, är parallella. De vita linjerna på en rak väg är ett exempel.',
 'Om två linjer skär varandra så att det blir fyra hörn som på ett papper, är linjerna vinkelräta. En vägg står vinkelrätt mot golvet. Även två gator som skär varandra kan vara vinkelräta.'],
 [ch('q1', 'detail', 'Vad kallas en böjd linje?', ['En kurva', 'En stråle', 'En sträcka', 'En rät linje'],
     'En böjd linje kallas kurva.', '{曲|ま}がった{線|せん}は「kurva（{曲線|きょくせん}）」と{言|い}います。'),
  ch('q2', 'detail', 'Vilken linje har en början men inget slut?', ['En stråle', 'En sträcka', 'En rät linje', 'En kurva'],
     'En stråle börjar i en punkt och fortsätter utan slut åt ett håll, ungefär som ljuset från en lampa.', '{半直線|はんちょくせん}は{一|ひと}つの{点|てん}から{始|はじ}まり、{一方向|いっぽうこう}に{終|お}わりなく{続|つづ}きます。'),
  ch('q3', 'inference', 'En sträcka går från C till D och är 8 centimeter lång. Hur långt från C ligger mittpunkten?', ['4 centimeter', '8 centimeter', '2 centimeter', '16 centimeter'],
     'Mittpunkten på en sträcka ligger precis i mitten, lika långt från båda ändpunkterna.', '{中点|ちゅうてん}は{両端|りょうはし}から{同|おな}じ{距離|きょり}なので、8の{半分|はんぶん}の4センチです。'),
  tf('q4', 'inference', 'Två parallella linjer skär varandra om man förlänger dem mycket långt.', False,
     'Två räta linjer som aldrig skär varandra, hur långt man än förlänger dem, är parallella.', '{平行|へいこう}な{直線|ちょくせん}は、どこまで{延長|えんちょう}しても{交|まじ}わりません。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Väggen står … mot golvet.”', ['vinkelrätt', 'parallellt', 'böjt', 'utan slut'],
     'En vägg står vinkelrätt mot golvet.', '{壁|かべ}と{床|ゆか}は{垂直|すいちょく}に{交|まじ}わるので「vinkelrätt」です。')])
conv = ('Ni tittar på er omgivning och letar efter punkter och linjer.',
 ['Vilka parallella linjer kan du se i rummet just nu?', 'Var i staden ser du linjer som är vinkelräta mot varandra?',
  'Vilka kurvor har du sett i diagram, till exempel i nyheterna?', 'Hur skulle du förklara skillnaden mellan en sträcka och en stråle för en vän?'])
gk(159, 'punkt-och-linje', 'Punkt och linje', '{点|てん}と{線|せん}',
   'Lär dig skilja mellan olika sorters linjer och beskriva hur två linjer kan ligga i förhållande till varandra.',
   'いろいろな{種類|しゅるい}の{線|せん}を{区別|くべつ}し、{二本|にほん}の{線|せん}がおたがいにどのような{位置|いち}にあるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'geometri'])
