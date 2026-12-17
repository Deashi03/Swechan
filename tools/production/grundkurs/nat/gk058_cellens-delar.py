import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.cell.1', examples=[{'sv': 'Människans kropp består av väldigt många celler.', 'ja': '{人|ひと}の{体|からだ}は、とてもたくさんの{細胞|さいぼう}でできています。'}])
fix('s.cell.2', defSv='En liten fyrkant i en tabell, där man skriver en siffra eller en text.',
    defJa='{表|ひょう}の{中|なか}の{一|ひと}つのマス。そこに{数字|すうじ}や{文字|もじ}を{入|い}れる。')
fix('s.cell.3', defSv='Ett litet rum där en fånge bor.', defJa='{囚人|しゅうじん}が{住|す}む{小|ちい}さな{部屋|へや}。')
fix('s.cell.4',
    defSv='En liten del som kan lagra el, till exempel i en mobil eller i en bil som går på el. Många celler tillsammans kan lagra mycket el.',
    defJa='{携帯電話|けいたいでんわ}や{電気|でんき}で{走|はし}る{車|くるま}などに{入|はい}っている、{電気|でんき}をためることができる{小|ちい}さな{部品|ぶひん}。たくさんのセルが{集|あつ}まると、{多|おお}くの{電気|でんき}をためられる。',
    examples=[{'sv': 'En bil som går på el har tusentals små celler.', 'ja': '{電気|でんき}で{走|はし}る{車|くるま}には、{何千|なんぜん}もの{小|ちい}さなセルが{入|はい}っています。'},
              {'sv': 'Varje cell i bilen kontrolleras av en dator.', 'ja': '{車|くるま}の{中|なか}のセルは、{一|ひと}つ{一|ひと}つコンピューターで{管理|かんり}されています。'}],
    explanation={'sv': 'En cell är den minsta delen som lagrar el i till exempel en mobil eller en bil som går på el. Den kan vara rund eller se ut som en tunn platta. I en bil som går på el sitter tusentals celler ihop. Om en cell går sönder kan man ibland byta bara den delen.',
                 'ja': 'セルは、{携帯電話|けいたいでんわ}や{電気|でんき}で{走|はし}る{車|くるま}などで{電気|でんき}をためる、いちばん{小|ちい}さな{部分|ぶぶん}です。{丸|まる}い{形|かたち}のものや、{薄|うす}い{板|いた}のような{形|かたち}のものがあります。{電気|でんき}で{走|はし}る{車|くるま}では{何千|なんぜん}ものセルがつながっています。セルが{一|ひと}つ{壊|こわ}れたときは、その{部分|ぶぶん}だけを{交換|こうかん}できることもあります。'})
fix('s.mikroskop.1', defSv='Ett verktyg med linser som gör mycket små saker stora, så att man kan se dem.')
fix('s.mikroskopisk.1',
    examples=[{'sv': 'Cellerna i kroppen är mikroskopiska.', 'ja': '{体|からだ}の{細胞|さいぼう}は、{顕微鏡|けんびきょう}でしか{見|み}えないほど{小|ちい}さいです。'},
              {'sv': 'Bakterier är mikroskopiska, så man kan inte se dem med bara ögonen.', 'ja': '{細菌|さいきん}は{顕微鏡|けんびきょう}でしか{見|み}えないので、{目|め}だけでは{見|み}えません。'}],
    explanation={'sv': 'Mikroskopisk betyder att något är så litet att man inte kan se det med bara ögonen. Man behöver ett mikroskop, en sak som gör att man ser allt mycket större. Bakterier och de flesta celler är mikroskopiska. I vardagen kan ordet också betyda mycket liten.',
                 'ja': '「mikroskopisk」は、{目|め}だけでは{見|み}えないほど{小|ちい}さいという{意味|いみ}です。{見|み}るには、ものをとても{大|おお}きく{見|み}せる{顕微鏡|けんびきょう}（mikroskop）が{必要|ひつよう}です。{細菌|さいきん}やほとんどの{細胞|さいぼう}は「mikroskopiska」です。ふだんの{会話|かいわ}では「ごく{小|ちい}さい」という{意味|いみ}でも{使|つか}います。'})
fix('s.mikroskopisk.2', examples=[{'sv': 'Maten på tallriken var nästan mikroskopisk.', 'ja': 'お{皿|さら}の{料理|りょうり}は、ほんのわずかでした。'}])
fix('s.flercellig.1', examples=[{'sv': 'Människor, djur och träd är flercelliga.', 'ja': '{人間|にんげん}も{動物|どうぶつ}も{木|き}も{多細胞|たさいぼう}です。'},
                                {'sv': 'Svamparna som man plockar i skogen är flercelliga.', 'ja': '{森|もり}でとるきのこは{多細胞|たさいぼう}です。'}])
fix('s.organell.1', explanation={
    'sv': 'Organell betyder ungefär ”litet organ”. Precis som kroppen har organ, till exempel hjärtat och magen, har cellen organeller med olika uppgifter. Några organeller gör energi, andra bygger nya ämnen eller lagrar vatten.',
    'ja': '「organell」は「{小|ちい}さな{器官|きかん}」という{意味|いみ}です。{体|からだ}に{心臓|しんぞう}や{胃|い}などの{器官|きかん}があるように、{細胞|さいぼう}にもいろいろな{働|はたら}きをする{細胞小器官|さいぼうしょうきかん}があります。エネルギーをつくるもの、{新|あたら}しい{物質|ぶっしつ}をつくるもの、{水|みず}をためるものなどがあります。'})
fix('s.cytoplasma.1', explanation={
    'sv': 'Cytoplasma är den vätska som fyller cellen. Den består mest av vatten, men också av salter, socker och proteiner, och den är lite tjock. Organellerna ligger i cytoplasman, och där gör cellen mycket av sitt arbete.',
    'ja': '「cytoplasma」は、{細胞|さいぼう}の{中|なか}を{満|み}たしている{液体|えきたい}です。ほとんどが{水|みず}ですが、{塩類|えんるい}や{糖|とう}、たんぱく{質|しつ}も{含|ふく}み、{少|すこ}しとろりとしています。{細胞小器官|さいぼうしょうきかん}はその{中|なか}にあり、{細胞|さいぼう}の{働|はたら}きの{多|おお}くもそこで{行|おこな}われます。'})
fix('s.cellvägg.1', explanation={
    'sv': 'En cellvägg finns utanför cellerna hos växter, svampar och många bakterier, men inte hos djur och människor. Hos växter är den gjord av ett starkt ämne som också finns i trä och papper. Cellväggen ger cellen form och stöd, och därför kan ett träd bli högt och en morot vara hård.',
    'ja': '「cellvägg」は、{植物|しょくぶつ}、{菌類|きんるい}、{多|おお}くの{細菌|さいきん}の{細胞|さいぼう}の{外側|そとがわ}にありますが、{動物|どうぶつ}や{人間|にんげん}の{細胞|さいぼう}にはありません。{植物|しょくぶつ}の{細胞壁|さいぼうへき}は、{木|き}や{紙|かみ}にも{含|ふく}まれる{丈夫|じょうぶ}な{物質|ぶっしつ}（セルロース）でできています。{細胞|さいぼう}に{形|かたち}と{支|ささ}えを{与|あた}えるので、{木|き}は{高|たか}く{育|そだ}ち、ニンジンは{硬|かた}いのです。'})
reading = ('Det minsta som lever', [
 'Alla växter, djur och människor är byggda av celler. En cell är den minsta levande delen av en organism. De flesta celler är mikroskopiska. Man kan alltså bara se dem med ett mikroskop.',
 'För att titta på celler lägger man något tunt på ett objektglas. Det kan vara en droppe vatten från en sjö eller en tunn bit av en lök. Sedan lägger man objektglaset under mikroskopet och tittar.',
 'I en droppe vatten från en sjö kan man se små organismer som rör sig. Många av dem är encelliga. De består bara av en enda cell, men de kan ändå äta och röra sig. En amöba är ett exempel. Den har ingen fast form, utan ändrar form hela tiden när den rör sig.',
 'Människor, djur och träd är flercelliga. De består av väldigt många celler som arbetar tillsammans. Inne i varje cell finns cytoplasman, en tjock vätska som består mest av vatten. I cytoplasman ligger organellerna. Det är små delar som har olika uppgifter, ungefär som kroppens organ.',
 'Celler hos växter har något som celler hos djur saknar: en cellvägg. Det är ett fast lager runt cellen. I mikroskopet ser cellerna i en lök därför ut som små rum med väggar. Cellväggen gör att växter kan stå raka.'],
 [ch('q1', 'detail', 'Vad lägger man det man vill titta på i mikroskopet på?', ['Ett objektglas', 'En amöba', 'En cellvägg', 'En organell'],
     'För att titta på celler lägger man något tunt på ett objektglas.', '{細胞|さいぼう}を{見|み}るには、{薄|うす}いものをスライドガラスにのせます。'),
  tf('q2', 'detail', 'En amöba har en fast form.', False,
     'Den har ingen fast form, utan ändrar form hela tiden när den rör sig.', 'アメーバには{決|き}まった{形|かたち}がなく、{動|うご}くときにいつも{形|かたち}を{変|か}えます。'),
  ch('q3', 'inference', 'Vilken av de här cellerna har en cellvägg?', ['En cell i en lök', 'En cell i en människas hud', 'En cell i en hund', 'En amöba'],
     'Celler hos växter har något som celler hos djur saknar: en cellvägg.', '{植物|しょくぶつ}の{細胞|さいぼう}には{細胞壁|さいぼうへき}がありますが、{動物|どうぶつ}の{細胞|さいぼう}にはありません。タマネギは{植物|しょくぶつ}です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”En bakterie består bara av en cell. Den är …”', ['encellig', 'flercellig', 'fast', 'flytande'],
     'Många av dem är encelliga.', '{一|ひと}つの{細胞|さいぼう}だけでできている{生物|せいぶつ}は「encellig（{単細胞|たんさいぼう}の）」です。'),
  tf('q5', 'inference', 'Man kan se de flesta celler med bara ögonen.', False,
     'De flesta celler är mikroskopiska.', 'ほとんどの{細胞|さいぼう}は{顕微鏡|けんびきょう}でしか{見|み}えないほど{小|ちい}さいので、{目|め}だけでは{見|み}えません。')])
conv = ('Ni pratar om celler och om vad man kan se i ett mikroskop.',
 ['Har du tittat i ett mikroskop någon gång? Vad såg du?', 'Vad skulle du vilja titta på i ett mikroskop?',
  'Varför tror du att växter behöver en cellvägg, men inte djur?', 'Vilka encelliga organismer känner du till?'])
gk(58, 'cellens-delar', 'Cellens delar', '{細胞|さいぼう}のつくり',
   'Lär dig beskriva vad en cell är, hur man undersöker celler i mikroskop och hur celler hos växter och djur skiljer sig åt.',
   '{細胞|さいぼう}とは{何|なに}か、{顕微鏡|けんびきょう}で{細胞|さいぼう}をどう{調|しら}べるか、そして{植物|しょくぶつ}と{動物|どうぶつ}の{細胞|さいぼう}がどう{違|ちが}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'naturvetenskap'])
