import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tempel.1', defSv='En byggnad där man ber och har ceremonier i en religion.',
    defJa='{宗教|しゅうきょう}で{祈|いの}ったり{儀式|ぎしき}を{行|おこな}ったりするための{建物|たてもの}。',
    examples=[{'sv': 'På berget stod ett stort, vitt tempel av sten.', 'ja': '{山|やま}の{上|うえ}に、{石|いし}でできた{大|おお}きな{白|しろ}い{神殿|しんでん}が{建|た}っていました。'}])
fix('s.gudinna.1', defSv='En kvinnlig makt som människor tror på och ber till i en religion.',
    defJa='{宗教|しゅうきょう}で{人々|ひとびと}が{信|しん}じて{祈|いの}る、{女性|じょせい}の{神|かみ}。')
fix('s.rivalitet.1', explanation={
    'sv': 'Rivalitet betyder att två grupper eller personer under lång tid försöker vara bättre än varandra, till exempel två städer, två lag eller två syskon. Rivalitet kan vara ganska vänlig, men den kan också leda till bråk och krig.',
    'ja': '「rivalitet」は、{二|ふた}つの{都市|とし}、{二|ふた}つのチーム、{兄弟|きょうだい}など、{二者|にしゃ}が{長|なが}い{間|あいだ}{互|たが}いに{相手|あいて}より{上|うえ}になろうとすることです。わりあい{友好的|ゆうこうてき}なこともありますが、{争|あらそ}いや{戦争|せんそう}につながることもあります。'})
fix('s.allians.1', defSv='Ett avtal mellan länder eller grupper om att hjälpa varandra, till exempel i krig.',
    defJa='{戦争|せんそう}のときなどに{互|たが}いに{助|たす}け{合|あ}うという、{国|くに}やグループの{間|あいだ}の{取|と}り{決|き}め。',
    explanation={'sv': 'En allians är när länder lovar att stå på samma sida och hjälpa varandra. Oftast menar man att länderna lovar att skydda varandra i krig. Men ordet kan också användas om partier eller företag som samarbetar.',
                 'ja': '「allians」は、{国|くに}どうしが{同|おな}じ{側|がわ}に{立|た}ち、{互|たが}いに{助|たす}け{合|あ}うと{約束|やくそく}することです。たいていは、{戦争|せんそう}のときに{互|たが}いを{守|まも}ると{約束|やくそく}することを{指|さ}します。{協力|きょうりょく}し{合|あ}う{政党|せいとう}や{企業|きぎょう}についても{使|つか}います。'})
fix('s.tyrann.1', explanation={
    'sv': 'I det gamla Grekland var en tyrann en man som hade tagit makten i en stad på egen hand, ofta med våld. Alla tyranner var inte dåliga ledare; en del var populära. I dag betyder tyrann en ledare som är mycket hård och elak, och man kan också säga om en person som bestämmer över alla hemma att han eller hon är en tyrann.',
    'ja': '{古代|こだい}ギリシャの「tyrann（{僭主|せんしゅ}）」は、{多|おお}くの{場合|ばあい}{武力|ぶりょく}を{使|つか}って、{自分|じぶん}の{力|ちから}で{都市|とし}の{権力|けんりょく}を{奪|うば}った{男|おとこ}のことでした。すべての{僭主|せんしゅ}が{悪人|あくにん}だったわけではなく、{人気|にんき}のある{人|ひと}もいました。{今|いま}では「tyrann」は{残酷|ざんこく}で{厳|きび}しい{支配者|しはいしゃ}を{意味|いみ}し、{家|いえ}で{何|なん}でも{自分|じぶん}で{決|き}めてしまう{人|ひと}のことを{言|い}うこともあります。'})
fix('s.reform.1', defSv='En stor förändring av lagar eller av hur något i samhället fungerar, som man har tänkt ut noga.',
    defJa='{法律|ほうりつ}や{社会|しゃかい}のしくみを、よく{考|かんが}えたうえで{大|おお}きく{変|か}えること。',
    examples=[{'sv': 'Landet har gjort en stor reform av skolan.', 'ja': 'その{国|くに}は{学校|がっこう}の{大|おお}きな{改革|かいかく}を{行|おこな}いました。'}],
    explanation={'sv': 'En reform är en förändring som man har tänkt ut noga och som ska göra något bättre, till exempel skolan eller vården. En reform sker steg för steg och utan våld.',
                 'ja': '「reform」は、{学校|がっこう}や{医療|いりょう}などをよりよくするための、よく{考|かんが}えられた{変化|へんか}です。{少|すこ}しずつ、{暴力|ぼうりょく}なしに{進|すす}められます。'})
fix('s.direkt-demokrati.1', explanation={
    'sv': 'I en direkt demokrati bestämmer folket själva, till exempel på stora möten eller genom folkomröstningar. Motsatsen är en demokrati där man väljer politiker som bestämmer åt en. Sverige har en sådan demokrati, men ibland har man folkomröstningar.',
    'ja': '「direkt demokrati」では、たとえば{大|おお}きな{集会|しゅうかい}や{国民投票|こくみんとうひょう}によって、{国民|こくみん}が{自分|じぶん}たちで{決|き}めます。{反対|はんたい}は、{国民|こくみん}が{政治家|せいじか}を{選|えら}び、その{政治家|せいじか}が{決|き}める{民主主義|みんしゅしゅぎ}（{代議制|だいぎせい}）です。スウェーデンは{代議制|だいぎせい}ですが、ときどき{国民投票|こくみんとうひょう}が{行|おこな}われます。'})

reading = ('Aten och demokrati', [
 'Aten var en av de största stadsstaterna i det gamla Grekland. Stadens gudinna hette Athena. På ett berg mitt i staden byggde invånarna ett stort tempel åt henne.',
 'Länge styrdes Aten av en liten grupp rika familjer. Ibland tog en tyrann makten, alltså en ledare som inte hade rätt till makten. Men omkring år 500 före Kristus gjorde man en stor reform. Därefter fick folket själva bestämma. Det kallas folkstyre, eller demokrati.',
 'Aten hade en direkt demokrati. Medborgarna valde inte politiker som bestämde åt dem, utan de röstade själva. Folkförsamlingen var ett stort möte där alla medborgare fick komma, lyssna och rösta genom att räcka upp handen. Men bara fria män med föräldrar från Aten var medborgare.',
 'Mellan Aten och Sparta fanns det en stark rivalitet. Båda städerna ville vara starkast i Grekland. Aten var starkast i en allians av många städer, och Sparta var starkast i en annan. Till slut blev det ett långt krig, som Sparta vann.',
 'Men grekerna gjorde också saker tillsammans. Vart fjärde år samlades män från många stadsstater i Olympia för de olympiska spelen. Där visade de vad de kunde i idrott, och de som reste dit skulle få resa i fred.'],
 [ch('q1', 'detail', 'Åt vem byggde invånarna i Aten ett stort tempel?', ['Gudinnan Athena', 'En tyrann', 'Folkförsamlingen', 'Sparta'],
     'På ett berg mitt i staden byggde invånarna ett stort tempel åt henne.', '{町|まち}の{真|ま}ん{中|なか}の{山|やま}の{上|うえ}に、{女神|めがみ}アテナのための{大|おお}きな{神殿|しんでん}を{建|た}てました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”En ledare som har tagit makten utan att ha rätt till den är en …”', ['tyrann', 'gudinna', 'allians', 'reform'],
     'Ibland tog en tyrann makten, alltså en ledare som inte hade rätt till makten.', '{権利|けんり}がないのに{権力|けんりょく}を{握|にぎ}った{支配者|しはいしゃ}は「tyrann（{僭主|せんしゅ}）」です。'),
  tf('q3', 'detail', 'I Aten valde medborgarna politiker som bestämde åt dem.', False,
     'Medborgarna valde inte politiker som bestämde åt dem, utan de röstade själva.', '{市民|しみん}は{政治家|せいじか}を{選|えら}ばず、{自分|じぶん}たちで{投票|とうひょう}しました。'),
  tf('q4', 'inference', 'Alla som bodde i Aten fick rösta i folkförsamlingen.', False,
     'Men bara fria män med föräldrar från Aten var medborgare.', '{市民|しみん}になれたのは、アテネ{出身|しゅっしん}の{親|おや}を{持|も}つ{自由|じゆう}な{男性|だんせい}だけでした。'),
  ch('q5', 'inference', 'Varför blev det krig mellan Aten och Sparta?', ['Båda ville vara starkast i Grekland', 'De ville vinna i de olympiska spelen', 'Sparta ville ha demokrati', 'Aten ville ha en kung'],
     'Båda städerna ville vara starkast i Grekland.', 'どちらの{都市|とし}もギリシャでいちばん{強|つよ}くなりたかったからです。')])
conv = ('Ni pratar om demokratin i det gamla Aten och om demokrati i dag.',
 ['Vad är likt och olikt mellan demokratin i Aten och demokratin i ditt land?', 'Skulle direkt demokrati fungera i ett stort land i dag? Varför eller varför inte?',
  'Känner du till en rivalitet mellan två städer eller två lag?', 'Varför tror du att de olympiska spelen fortfarande är så populära?'])
gk(76, 'aten-och-demokrati', 'Aten och demokrati', 'アテネと{民主政|みんしゅせい}',
   'Lär dig hur demokratin växte fram i det gamla Aten, hur folket bestämde och vilka som inte fick vara med, och hur Aten och Sparta tävlade om makten.',
   '{古代|こだい}アテネでどのように{民主政|みんしゅせい}が{生|う}まれたか、{人々|ひとびと}がどう{決|き}め、だれが{参加|さんか}できなかったか、そしてアテネとスパルタがどのように{権力|けんりょく}を{争|あらそ}ったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'grekland', 'demokrati'],
   factSources=[('Kleisthenes reformer omkring 508/507 f.Kr. räknas som början på demokratin i Aten.', 'Nationalencyklopedin, ”Kleisthenes”', 'aldrig'),
                ('Det peloponnesiska kriget mellan Aten och Sparta med deras förbund varade 431–404 f.Kr. och slutade med Spartas seger.', 'Nationalencyklopedin, ”peloponnesiska kriget”', 'aldrig'),
                ('De antika olympiska spelen hölls vart fjärde år i Olympia, och en helig vapenvila skyddade dem som reste dit.', 'Nationalencyklopedin, ”olympiska spel”', 'aldrig')])
