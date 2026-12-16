import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.legosoldat.1', explanation={'sv': 'En legosoldat strider för den som betalar, inte för sitt eget land. I antiken var legosoldater mycket vanliga. Rika städer och kungar betalade för legosoldater när de inte hade tillräckligt många egna soldater. Ett problem var att legosoldater kunde byta sida om någon annan betalade mer.',
    'ja': '「legosoldat」は、{自分|じぶん}の{国|くに}のためではなく、お{金|かね}を{払|はら}う{人|ひと}のために{戦|たたか}う{兵士|へいし}です。{古代|こだい}には{傭兵|ようへい}がとても{多|おお}くいました。{豊|ゆた}かな{都市|とし}や{王|おう}は、{自分|じぶん}の{兵士|へいし}が{足|た}りないときにお{金|かね}を{払|はら}って{傭兵|ようへい}を{雇|やと}いました。ほかの{誰|だれ}かがもっと{多|おお}く{払|はら}えば、{寝返|ねがえ}ることがあるのが{問題|もんだい}でした。'})
reading = ('Soldaterna som gick till fots', [
 'Redan på stenåldern fanns det vapen som bara var gjorda för strid. I många gravar har man hittat en stridsyxa av sten, och på bronsåldern började man göra sådana yxor av metall. Men de stora arméerna kom först med de tidiga staterna i Mesopotamien, Egypten och senare Grekland och Rom.',
 'I antikens arméer var infanteriet nästan alltid den största delen. En fotsoldat gick ofta flera mil om dagen och bar själv sina vapen, sin mat och sina kläder. Hästar var dyra, och därför var det bara rika män som kunde kämpa till häst.',
 'Fotsoldaterna var beväpnade på olika sätt. De tungt beväpnade hade hjälm, sköld, långt spjut och svärd, och de stod tätt ihop i långa rader. De lätt beväpnade hade bara ett enkelt vapen och sprang snabbt fram och tillbaka. Vissa hade kastspjut, som de kastade mot fienden innan arméerna möttes. Andra hade en slunga och kunde kasta stenar mycket långt. Bågskyttarna stod ofta längst bak och sköt pilar över de egna soldaterna.',
 'Hur fick en stad eller en kung tag på soldater? I många grekiska städer var det männens plikt att kämpa för sin stad, och de betalade själva för sina vapen. Kungar kunde i stället värva män från hela landet genom att lova dem lön eller jord.',
 'När det inte fanns tillräckligt många egna män, betalade man legosoldater. Det kunde vara skickliga bågskyttar från en ö i Grekland eller män med slunga från öarna i västra Medelhavet. En trupp legosoldater kunde vara mycket bra i strid, men den var dyr. Och om fienden betalade mer kunde legosoldaterna byta sida.',
 ], [
  ch('q1', 'detail', 'Vilken del av antikens arméer var störst?', ['Infanteriet', 'Soldaterna till häst', 'Bågskyttarna', 'Legosoldaterna'],
     'I antikens arméer var infanteriet nästan alltid den största delen.', '{古代|こだい}の{軍隊|ぐんたい}では、{歩兵|ほへい}がほとんどいつも{最大|さいだい}の{部分|ぶぶん}でした。', correct=2),
  ch('q2', 'usage', 'När använde soldaterna sina kastspjut?', ['Innan arméerna möttes', 'Efter striden', 'När de åt', 'När de red på hästar'],
     'Vissa hade kastspjut, som de kastade mot fienden innan arméerna möttes.', '{両軍|りょうぐん}がぶつかる{前|まえ}に、{投|な}げ{槍|やり}を{敵|てき}に{投|な}げました。', correct=1),
  tf('q3', 'detail', 'Bågskyttarna stod ofta längst fram.', False,
     'Bågskyttarna stod ofta längst bak och sköt pilar över de egna soldaterna.', '{弓兵|きゅうへい}はたいてい{一番|いちばん}{後|うし}ろに{立|た}っていました。'),
  ch('q4', 'inference', 'Varför kämpade de flesta soldaterna till fots?', ['Hästar var dyra', 'De tyckte inte om hästar', 'Det fanns inga hästar i antiken', 'Kungen förbjöd hästar'],
     'Hästar var dyra, och därför var det bara rika män som kunde kämpa till häst.', '{馬|うま}は{高価|こうか}だったので、{馬|うま}に{乗|の}って{戦|たたか}えるのは{豊|ゆた}かな{男|おとこ}だけでした。', correct=0),
  tf('q5', 'inference', 'Legosoldater var alltid trogna mot den som först betalade dem.', False,
     'Och om fienden betalade mer kunde legosoldaterna byta sida.', '{敵|てき}がもっと{多|おお}く{払|はら}えば、{傭兵|ようへい}は{寝返|ねがえ}ることがありました。'),
 ])
conv = ('Ni pratar om hur arméerna i antiken var organiserade.',
 ['Hur tror du att livet var för en fotsoldat i antiken?', 'Vad är bra och dåligt med att betala legosoldater?', 'Finns det vapen från gamla tider på museer i ditt land?', 'Varför tror du att det var en plikt för männen att strida för sin stad?'])
fd(192, 'antikens-infanteri', 'Antikens infanteri', '{古代|こだい}の{歩兵|ほへい}',
   'Lär dig hur antikens arméer var uppbyggda och hur soldaterna till fots stred. Du kan beskriva olika slags vapen och förklara hur kungar och städer fick tag på soldater.',
   '{古代|こだい}の{軍隊|ぐんたい}がどのように{組織|そしき}され、{歩兵|ほへい}がどう{戦|たたか}ったかを{学|まな}びます。さまざまな{武器|ぶき}を{説明|せつめい}し、{王|おう}や{都市|とし}がどのように{兵士|へいし}を{集|あつ}めたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'antiken', 'krig'])
