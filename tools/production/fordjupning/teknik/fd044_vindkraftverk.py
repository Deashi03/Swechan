import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.rotorblad.1', explanation={
 'sv': 'Ett vindkraftverk har oftast tre rotorblad som sitter högst upp på tornet. När vinden tar tag i dem går de runt, och då kan verket göra el. Rotorbladen är mycket långa och ska vara både lätta och starka. Ett problem är att det är svårt att göra något nytt av gamla rotorblad när de inte längre används.',
 'ja': '{風力発電機|ふうりょくはつでんき}にはふつう{三枚|さんまい}のブレードがあり、タワーのいちばん{上|うえ}についています。{風|かぜ}を{受|う}けるとブレードが{回|まわ}り、{発電|はつでん}できます。ブレードはとても{長|なが}く、{軽|かる}くて{丈夫|じょうぶ}でなければなりません。{使|つか}わなくなった{古|ふる}いブレードを{別|べつ}のものに{作|つく}り{直|なお}すのが{難|むずか}しいことが{問題|もんだい}になっています。'})
reading = ('El från vinden', [
 'Ett vindkraftverk gör el av vind. Det består av ett högt torn med oftast tre rotorblad högst upp. Ett nytt vindkraftverk kan bli högre än 200 meter, och ett enda rotorblad kan vara längre än 70 meter. När det blåser tar vinden tag i rotorbladen, och de börjar snurra. Rörelsen förs vidare till en generator, som gör el.',
 'Hur mycket el ett verk ger beror på vindstyrkan. Vid låg vindstyrka kan verket stå still, och vid mycket hård vind stängs det av för att inte gå sönder. Vindkraft är alltså väderberoende: man kan inte själv bestämma när det ska blåsa. När det är stilla behövs el från andra källor, till exempel vattenkraft. I Sverige blåser det ofta mest på vintern, när man behöver mest el.',
 'Ofta står många vindkraftverk tillsammans i en vindpark. En vindpark kan ligga i skogen, på ett fält eller ute i havet. Havsbaserad vindkraft har flera fördelar: det blåser mer och jämnare över havet, och verken stör färre människor. Nackdelen är att det kostar mer att bygga och laga verk som står i vattnet.',
 'När en ny vindpark ska byggas på land blir det ofta debatt. De som är emot den talar om buller och om att naturen ändras. De som är för den talar om förnybar el, om pengar till dem som bor där och om nya jobb. Kommunen måste säga ja innan parken får byggas.',
 'Ett vindkraftverk måste kontrolleras och lagas ibland. Det gör en vindkrafttekniker, som ofta arbetar högt upp i tornet. Den som vill bli vindkrafttekniker måste kunna både el och maskiner och får inte vara rädd för höjder. Det finns många jobb, eftersom det byggs fler vindparker.'],
 [ch('q1', 'detail', 'Vad kan hända med verket vid låg vindstyrka?', ['Det kan stå still', 'Det stängs av för att inte gå sönder', 'Det snurrar snabbare', 'Det gör mer el'],
     'Vid låg vindstyrka kan verket stå still, och vid mycket hård vind stängs det av för att inte gå sönder.', '{風|かぜ}が{弱|よわ}いと{発電機|はつでんき}は{止|と}まったままになることがあります。{止|と}めるのは{風|かぜ}がとても{強|つよ}いときです。'),
  tf('q2', 'detail', 'Ett rotorblad kan vara längre än 70 meter.', True,
     'Ett nytt vindkraftverk kan bli högre än 200 meter, och ett enda rotorblad kan vara längre än 70 meter.', 'ブレード{一枚|いちまい}の{長|なが}さが70メートルを{超|こ}えることもあります。'),
  ch('q3', 'usage', 'Vad betyder det att vindkraft är väderberoende?', ['Att verken bara gör el när det blåser', 'Att verken går sönder när det regnar', 'Att det alltid blåser på vintern', 'Att man inte får bygga verk i skogen'],
     'Vindkraft är alltså väderberoende: man kan inte själv bestämma när det ska blåsa.', '「väderberoende」は{天候|てんこう}に{左右|さゆう}されるという{意味|いみ}です。{風|かぜ}が{吹|ふ}くときしか{発電|はつでん}できません。'),
  tf('q4', 'inference', 'Havsbaserad vindkraft är billigare än vindkraft på land.', False,
     'Nackdelen är att det kostar mer att bygga och laga verk som står i vattnet.', '{海|うみ}の{上|うえ}の{発電機|はつでんき}は、{建|た}てたり{修理|しゅうり}したりするのにより{多|おお}くのお{金|かね}がかかります。'),
  ch('q5', 'inference', 'Varför finns det många jobb för vindkrafttekniker?', ['Det byggs fler vindparker', 'Verken går sällan sönder', 'Det blåser mest på vintern', 'Verken står ute i havet'],
     'Det finns många jobb, eftersom det byggs fler vindparker.', 'ウインドファームが{増|ふ}えているので、{技術者|ぎじゅつしゃ}の{仕事|しごと}もたくさんあります。')])
conv = ('Ni pratar om vindkraft och om var man ska bygga nya vindkraftverk.',
 ['Har du sett ett vindkraftverk på nära håll?', 'Skulle du vilja bo nära en vindpark? Varför eller varför inte?',
  'Vilka fördelar och nackdelar har vindkraft?', 'Är havsbaserad vindkraft en bättre idé?'])
fd(44, 'vindkraftverk', 'Vindkraftverk', '{風力発電機|ふうりょくはつでんき}',
   'Lär dig förklara hur ett vindkraftverk gör el, varför vindkraften beror på vädret och vilka för- och nackdelar som tas upp när en ny vindpark ska byggas.',
   '{風力発電機|ふうりょくはつでんき}がどのように{電気|でんき}を{作|つく}るか、{風力発電|ふうりょくはつでん}がなぜ{天候|てんこう}に{左右|さゆう}されるか、そして{新|あたら}しいウインドファームを{作|つく}るときに{話|はな}し{合|あ}われる{利点|りてん}と{欠点|けってん}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'vindkraft'])
