import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.domkraft.1', synonyms=[{'senseId': 's.reservhjul.1', 'relation': 'related'}], explanation={
    'sv': 'En domkraft är ett verktyg som man använder för att lyfta upp ena sidan av bilen en liten bit. Då kan man ta av hjulet och sätta på ett annat hjul. Det finns oftast en domkraft i bagageluckan på en bil. Man ska alltid dra åt handbromsen först.',
    'ja': '「domkraft」は、{車|くるま}の{片側|かたがわ}を{少|すこ}し{持|も}ち{上|あ}げるための{道具|どうぐ}です。そうすると{車輪|しゃりん}を{外|はず}して{別|べつ}のタイヤをつけられます。たいていトランクに{入|はい}っています。{必|かなら}ず{先|さき}にハンドブレーキを{引|ひ}きましょう。'})
fix('s.press.3', examples=[{'sv': 'Pressen i fabriken gör bildörrar av plåt.', 'ja': 'その{工場|こうじょう}のプレス{機|き}は、{金属板|きんぞくばん}から{車|くるま}のドアを{作|つく}ります。'},
                           {'sv': 'Han lade metallbiten i pressen och tryckte på knappen.', 'ja': '{彼|かれ}は{金属片|きんぞくへん}をプレス{機|き}に{入|い}れて、ボタンを{押|お}しました。'}],
    explanation={'sv': 'En press trycker med en mycket stor kraft och används i fabriker för att forma plåt, till exempel till bildelar. Många pressar fungerar med hydraulik. Ordet press kan också betyda stress eller tidningar, men i en verkstad är det en maskin. En domkraft lyfter något, medan en press trycker ihop något.',
                 'ja': 'プレス{機|き}はとても{大|おお}きな{力|ちから}で{押|お}す{機械|きかい}で、{工場|こうじょう}で{金属板|きんぞくばん}を{車|くるま}の{部品|ぶひん}などの{形|かたち}にするのに{使|つか}います。{多|おお}くのプレス{機|き}は{油圧|ゆあつ}で{動|うご}きます。「press」には{重圧|じゅうあつ}や{新聞|しんぶん}・マスコミという{意味|いみ}もありますが、{工場|こうじょう}では{機械|きかい}のことです。「domkraft（ジャッキ）」は{物|もの}を{持|も}ち{上|あ}げ、プレス{機|き}は{物|もの}を{押|お}しつぶします。'})
fix('s.kompressor.1', examples=[{'sv': 'Kompressorn i kylskåpet surrar när den startar.', 'ja': '{冷蔵庫|れいぞうこ}のコンプレッサーは、{動|うご}き{出|だ}すとブーンと{音|おと}がします。'},
                                {'sv': 'Verkstaden använder en kompressor för att pumpa däcken.', 'ja': '{修理工場|しゅうりこうじょう}では、タイヤに{空気|くうき}を{入|い}れるのにコンプレッサーを{使|つか}います。'}])

reading = ('Tryck i olja och luft', [
 'Både vätskor och luft kan användas för att flytta och lyfta saker. I en grävmaskin eller en press är det olja som gör jobbet. En press i en fabrik trycker så hårt att den kan ge en platt bit plåt formen av en bildörr. Grävmaskinens skopa lyfts på samma sätt, med olja som trycks in i cylindrar. Även en domkraft, som lyfter en bil när man ska byta hjul, fungerar ofta med olja.',
 'Tryckluft fungerar på ett liknande sätt, men med luft. En kompressor suger in luft och komprimerar den, alltså trycker ihop den så att den tar mindre plats. Då blir trycket högre. Den komprimerade luften kan sedan driva verktyg i en verkstad eller öppna och stänga dörrarna på en buss.',
 'Skillnaden är att luft går att trycka ihop, men olja gör det nästan inte. Därför ger luft en mjukare rörelse, medan olja är bättre när något mycket tungt ska stå helt stilla. Luft är också ren: om en slang går sönder kommer det bara ut luft.',
 'Med olja är det annorlunda. Mellan delarna i en maskin sitter packningar av gummi som gör att oljan stannar inne. När en packning blir gammal och hård kan maskinen börja läcka. Ett vanligt tecken är en oljefläck på marken under maskinen. Då ska man hitta och byta den trasiga delen så snabbt som möjligt, eftersom olja är dåligt för naturen.'],
 [ch('q1', 'detail', 'Vad gör en kompressor?', ['Den trycker ihop luft', 'Den lyfter bilar', 'Den släpper ut olja', 'Den gör plåt platt'],
     'En kompressor suger in luft och komprimerar den, alltså trycker ihop den så att den tar mindre plats.', 'コンプレッサーは{空気|くうき}を{吸|す}い{込|こ}んで{圧縮|あっしゅく}し、{体積|たいせき}を{小|ちい}さくします。'),
  tf('q2', 'detail', 'Olja går lättare att trycka ihop än luft.', False,
     'Skillnaden är att luft går att trycka ihop, men olja gör det nästan inte.', '{空気|くうき}は{押|お}し{縮|ちぢ}められますが、オイルはほとんど{押|お}し{縮|ちぢ}められません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det droppar olja från motorn. Den ___.”', ['läcker', 'komprimerar', 'pressar', 'lyfter'],
     'När en packning blir gammal och hård kan maskinen börja läcka.', 'オイルが{外|そと}に{出|で}てくることを「läcka（もれる）」と{言|い}います。'),
  tf('q4', 'inference', 'En oljefläck under en grävmaskin kan betyda att en packning är sliten.', True,
     'Ett vanligt tecken är en oljefläck på marken under maskinen.', 'パッキンが{古|ふる}くなるとオイルがもれ、{機械|きかい}の{下|した}に{油|あぶら}のしみができます。'),
  ch('q5', 'detail', 'Vad kan tryckluft göra på en buss?', ['Öppna och stänga dörrarna', 'Lyfta hela bussen', 'Byta hjul', 'Laga packningar'],
     'Den komprimerade luften kan sedan driva verktyg i en verkstad eller öppna och stänga dörrarna på en buss.', '{圧縮空気|あっしゅくくうき}は、バスのドアを{開|あ}けたり{閉|し}めたりできます。')])
conv = ('Ni pratar om maskiner som arbetar med olja och luft.',
 ['Har du hört det pysande ljudet från en buss som stannar? Vad tror du att det är?', 'Har du bytt hjul på en bil med en domkraft?',
  'Har något hemma hos dig börjat läcka? Vad gjorde du?', 'Var i vardagen finns det en kompressor, tror du?'])
fo(56, 'tryck-i-olja-och-luft', 'Tryck i olja och luft', 'オイルと{空気|くうき}の{圧力|あつりょく}',
   'Lär dig jämföra maskiner som arbetar med olja och med tryckluft, och förklara varför en maskin läcker och vad man gör då.',
   'オイルで{動|うご}く{機械|きかい}と{圧縮空気|あっしゅくくうき}で{動|うご}く{機械|きかい}を{比|くら}べ、{機械|きかい}がもれる{理由|りゆう}とそのときの{対処|たいしょ}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'maskiner'])
