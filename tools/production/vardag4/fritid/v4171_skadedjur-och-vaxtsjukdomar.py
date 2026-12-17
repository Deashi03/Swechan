import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.nyttodjur.1', explanation={'sv': 'Nyttodjur är motsatsen till skadedjur. I trädgården är till exempel nyckelpigor nyttodjur, eftersom de äter bladlöss. Igelkottar och fåglar äter sniglar. Bin och humlor är också nyttiga, eftersom de hjälper blommorna att bli frukt. Många som odlar försöker locka nyttodjur till trädgården i stället för att använda gift.',
    'ja': '「nyttodjur」は「skadedjur（{害虫|がいちゅう}）」の{反対|はんたい}です。たとえばテントウムシはアブラムシを{食|た}べるので、{庭|にわ}の{益虫|えきちゅう}です。ハリネズミや{鳥|とり}はナメクジを{食|た}べます。ミツバチやマルハナバチも、{花|はな}が{実|み}になるのを{助|たす}けるので{役|やく}に{立|た}ちます。{毒|どく}を{使|つか}う{代|か}わりに、{益虫|えきちゅう}を{庭|にわ}に{呼|よ}ぼうとする{人|ひと}も{多|おお}いです。'})

reading = ('Vem äter mina grönsaker?', [
 'Naoko har odlat på sin kolonilott i två år. I år har hon fått problem med skadedjur. Först angrep bladlöss hennes bönor. Sedan kom mördarsniglarna. En morgon hade de ätit upp nästan all sallad.',
 'Kålen klarade sig bättre, eftersom Naoko hade lagt fiberduk över den. Då kunde kålfjärilarna inte lägga ägg på bladen.',
 'Naoko vill inte använda gift. I stället sprutar hon såpvatten på bladlössen. Hon försöker också få fler nyttodjur till kolonilotten. Nyckelpigorna äter massor av bladlöss, och en igelkott äter sniglar på natten.',
 'I juli blev det varmt och fuktigt. Då kom också växtsjukdomarna. Gurkorna fick mjöldagg, och bladen blev vita. Jordgubbarna fick gråmögel, och många bär blev missfärgade och bruna.',
 '– Det är normalt, säger grannen. Alla som odlar har sådana år. Naoko tar bort de sjuka bladen och lägger dem i soporna, inte på komposten. Nästa år ska hon plantera med mer avstånd mellan växterna.',
 'Men allt gick inte dåligt. Morötterna i hennes pallkrage blev stora och fina. Hon lägger dem i en låda i källaren, där de håller sig länge. När en geting stack henne i handen, gav grannen henne en salva. – Odling är inte bara roligt, skrattar Naoko.',
 ],
 [
  ch('q1', 'detail', 'Vad hände med salladen?', ['Mördarsniglarna åt upp den', 'Bladlössen angrep den', 'Den fick mjöldagg', 'Ett rådjur åt den'],
     'En morgon hade de ätit upp nästan all sallad.', 'スペインナメクジがほとんど{食|た}べてしまいました。', correct=2),
  ch('q2', 'detail', 'Varför klarade sig kålen bättre?', ['Den låg under fiberduk', 'Naoko sprutade gift på den', 'Den växte inne i huset', 'Kålfjärilarna tycker inte om kål'],
     'Kålen klarade sig bättre, eftersom Naoko hade lagt fiberduk över den.', '{不織布|ふしょくふ}をかけていたからです。', correct=2),
  ch('q3', 'usage', 'Vad gör Naoko i stället för att använda gift?', ['Hon sprutar såpvatten och lockar nyttodjur', 'Hon flyttar till en annan stad', 'Hon köper nya plantor varje vecka', 'Hon slutar odla'],
     'I stället sprutar hon såpvatten på bladlössen. Hon försöker också få fler nyttodjur till kolonilotten.', 'せっけん{水|すい}を{使|つか}い、{益虫|えきちゅう}を{増|ふ}やそうとしています。', correct=2),
  tf('q4', 'detail', 'Växtsjukdomarna kom när det var varmt och fuktigt.', True,
     'I juli blev det varmt och fuktigt. Då kom också växtsjukdomarna.', '{暑|あつ}くて{湿|しめ}った7{月|がつ}に{病気|びょうき}が{出|で}ました。'),
  tf('q5', 'inference', 'Naoko lägger de sjuka bladen på komposten.', False,
     'Naoko tar bort de sjuka bladen och lägger dem i soporna, inte på komposten.', '{病気|びょうき}の{葉|は}は{堆肥|たいひ}ではなく、ごみに{捨|す}てます。'),
 ])
conv = ('Ni pratar om skadedjur och sjukdomar i trädgården och hur man kan skydda växterna.',
 ['Vilka skadedjur finns där du bor?', 'Tycker du att det är okej att använda gift mot skadedjur? Varför eller varför inte?', 'Vilka nyttodjur känner du till?', 'Vad kan man göra för att växter inte ska bli sjuka?'])
v4(171, 'skadedjur-och-vaxtsjukdomar', 'Skadedjur och växtsjukdomar', '{害虫|がいちゅう}と{植物|しょくぶつ}の{病気|びょうき}',
   'Du lär dig prata om djur och sjukdomar som skadar växterna i trädgården, och om sätt att skydda växterna utan gift.',
   '{庭|にわ}の{植物|しょくぶつ}を{傷|いた}める{動物|どうぶつ}や{病気|びょうき}、そして{毒|どく}を{使|つか}わずに{植物|しょくぶつ}を{守|まも}る{方法|ほうほう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['växter', 'natur', 'trädgård'], factSources=[('Nyckelpigor och deras larver äter bladlöss, och igelkottar äter sniglar.', 'Nationalencyklopedin (nyckelpigor, igelkott)', 'aldrig'), ('Fiberduk skyddar kål mot kålfjärilar och unga plantor mot kyla.', 'Riksförbundet Svensk Trädgård (fiberduk)', 'aldrig'), ('Mjöldagg och gråmögel är svampsjukdomar som gynnas av fukt och dålig luftcirkulation. Sjuka växtdelar bör inte läggas i en vanlig trädgårdskompost.', 'Jordbruksverket (växtskydd); Riksförbundet Svensk Trädgård', 'aldrig')])
