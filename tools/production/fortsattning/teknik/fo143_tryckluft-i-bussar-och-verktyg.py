import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.tryckmätare.1', defSv='En liten mätare med en visare eller en skärm som visar hur högt trycket är.')
fix('s.pysa.1', defSv='Om luft eller gas: komma ut långsamt med ett svagt ljud.',
    defJa='{空気|くうき}やガスが、{小|ちい}さな{音|おと}を{立|た}てて、ゆっくり{出|で}ていく。')
fix('s.spikpistol.1', explanation={'sv': 'En spikpistol används på byggen och i fabriker som gör trähus. Man trycker den mot träet och trycker på en knapp, och spiken åker in på en gång. Den är farlig, så man ska aldrig hålla den mot en människa. Med en hammare slår man in spiken själv, men en spikpistol gör det åt en.',
    'ja': '{釘打|くぎう}ち{機|き}は{建築現場|けんちくげんば}や{木造住宅|もくぞうじゅうたく}の{工場|こうじょう}で{使|つか}われます。{木|き}に{押|お}し{当|あ}ててボタンを{押|お}すと、{釘|くぎ}が{一瞬|いっしゅん}で{入|はい}ります。{危険|きけん}なので、{決|けっ}して{人|ひと}に{向|む}けてはいけません。ハンマーでは{自分|じぶん}で{釘|くぎ}を{打|う}ちますが、{釘打|くぎう}ち{機|き}は{代|か}わりに{打|う}ってくれます。'})
fix('s.sugkopp.1', examples=[{'sv': 'Djuret har armar som är fulla av sugkoppar.', 'ja': 'その{動物|どうぶつ}の{腕|うで}は{吸盤|きゅうばん}だらけです。'}])
fix('s.luftbroms.1', defSv='En broms på bussar, tåg och tunga bilar som fungerar med tryckluft.',
    defJa='バスや{列車|れっしゃ}、{重|おも}い{車|くるま}についている、{圧縮空気|あっしゅくくうき}で{働|はたら}くブレーキ。',
    examples=[{'sv': 'Bussens luftbromsar pyste när den stannade.', 'ja': 'バスが{止|と}まると、エアブレーキがシューッと{鳴|な}りました。'},
              {'sv': 'Föraren testade luftbromsen innan bussen körde ut.', 'ja': 'バスが{出発|しゅっぱつ}する{前|まえ}に、{運転手|うんてんしゅ}はエアブレーキを{点検|てんけん}しました。'}],
    explanation={'sv': 'Bussar och tåg är tunga och behöver mycket kraft för att stanna, och därför har de ofta luftbromsar. En kompressor pressar ihop luft, och när föraren bromsar går tryckluften till bromsarna. Ljudet som pyser när en buss stannar kommer från luften. En vanlig broms i en personbil fungerar i stället med bromsvätska.',
                 'ja': 'バスや{列車|れっしゃ}は{重|おも}く、{止|と}まるのに{大|おお}きな{力|ちから}が{必要|ひつよう}なので、たいていエアブレーキがついています。コンプレッサーが{空気|くうき}を{圧縮|あっしゅく}し、{運転手|うんてんしゅ}がブレーキをかけると、その{圧縮空気|あっしゅくくうき}がブレーキに{送|おく}られます。バスが{止|と}まるときのシューッという{音|おと}は、この{空気|くうき}の{音|おと}です。ふつうの{乗用車|じょうようしゃ}のブレーキは、{空気|くうき}ではなくブレーキ{液|えき}で{働|はたら}きます。'})
fix('s.luftfjädring.1', examples=[{'sv': 'Tack vare luftfjädringen kan bussen sänka sig vid hållplatsen.', 'ja': 'エアサスペンションのおかげで、バスは{停留所|ていりゅうじょ}で{車体|しゃたい}を{低|ひく}くできます。'},
    {'sv': 'Den dyra bilen har luftfjädring, så den går mjukt även på dåliga vägar.', 'ja': 'その{高級車|こうきゅうしゃ}はエアサスペンションなので、{悪|わる}い{道|みち}でもやわらかく{走|はし}ります。'}])
fix('s.byggvaruhus.1', defSv='En stor butik som säljer verktyg, trä och annat som man behöver för att bygga och laga saker.')

reading = ('Tryckluft i bussar och verktyg', [
 'Luft kan pressas ihop. Då får man tryckluft, som kan användas för att få saker att röra sig. Tekniken kallas pneumatik. En kompressor pressar ihop luften, och sedan går luften genom slangar till cylindrar och verktyg. På kompressorn sitter en tryckmätare som visar hur högt trycket är.',
 'Många har mött pneumatik utan att tänka på det. När en buss stannar vid en hållplats hör man ofta att det pyser. Ljudet kommer från luftbromsarna. Bussar och tåg är tunga, och tryckluft ger bromsarna den stora kraft som behövs.',
 'Många bussar har också luftfjädring. Då sitter det påsar av gummi med luft i stället för fjädrar av metall. Föraren kan släppa ut lite luft, så att bussen sänker sig och det blir lättare att gå på med barnvagn.',
 'På byggen används tryckluft till verktyg. Med en spikpistol åker spiken in i träet på en gång. Fabriker använder robotar med sugkoppar som håller i och flyttar saker, till exempel glas.',
 'Även hemma behöver man ibland tryckluft. I ett byggvaruhus kan man köpa en liten kompressor eller en pump. Man sätter den på ventilen och pumpar tills lufttrycket i däcket är rätt. Om däcket ändå blir mjukt efter några dagar har det troligen ett litet hål. Ibland kan man höra att luften pyser ut. Då ska man laga eller byta däcket.'],
 [ch('q1', 'detail', 'Vad visar tryckmätaren?', ['Hur högt trycket är', 'Hur varmt det är', 'Hur fort bussen kör', 'Hur många spikar som finns kvar'],
     'På kompressorn sitter en tryckmätare som visar hur högt trycket är.', '{圧力計|あつりょくけい}は{圧力|あつりょく}がどのくらい{高|たか}いかを{示|しめ}します。'),
  tf('q2', 'detail', 'Ljudet när en buss stannar kommer från luftbromsarna.', True,
     'Ljudet kommer från luftbromsarna.', 'その{音|おと}はエアブレーキから{出|で}ています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det finns ett litet hål i däcket, så luften ___ ut.”', ['pyser', 'pumpar', 'sänker', 'flyttar'],
     'Ibland kan man höra att luften pyser ut.', '{空気|くうき}が{音|おと}を{立|た}てて{抜|ぬ}けることを「pysa」と{言|い}います。'),
  tf('q4', 'inference', 'Luftfjädringen gör det lättare för en person med barnvagn att ta bussen.', True,
     'Föraren kan släppa ut lite luft, så att bussen sänker sig och det blir lättare att gå på med barnvagn.', 'バスが{低|ひく}くなるので、ベビーカーでも{乗|の}りやすくなります。'),
  ch('q5', 'inference', 'Vad betyder det troligen om däcket blir mjukt igen efter några dagar?', ['Att det har ett litet hål', 'Att lufttrycket är för högt', 'Att ventilen är ny', 'Att pumpen är för stor'],
     'Om däcket ändå blir mjukt efter några dagar har det troligen ett litet hål.', '{数日|すうじつ}でまたやわらかくなるなら、たぶん{小|ちい}さな{穴|あな}があいています。')])
conv = ('Ni pratar om tryckluft och om verktyg som ni har använt.',
 ['Har du lagt märke till att det pyser när en buss stannar?', 'Hur ofta kollar du lufttrycket i däcken på din bil eller cykel?',
  'Vilka verktyg har du köpt i ett byggvaruhus?', 'Har du använt en spikpistol eller ett annat verktyg med tryckluft?'])
fo(143, 'handverktyg', 'Tryckluft i bussar och verktyg', '{空気圧|くうきあつ}で{動|うご}くバスと{工具|こうぐ}',
   'Lär dig förklara hur tryckluft används i bussar, i verktyg och när man pumpar däck.',
   'バスや{工具|こうぐ}、タイヤに{空気|くうき}を{入|い}れるときに、{圧縮空気|あっしゅくくうき}がどう{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'tryckluft', 'verktyg'])
