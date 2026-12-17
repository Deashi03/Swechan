import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Körlektion i stan', [
 'Kenji tar körkort och har sin femte körlektion i dag. Hans lärare Per sitter bredvid honom. Innan de åker öppnar Per motorhuven och visar var man fyller på vatten och olja.',
 'Först kör de på små gator där folk bor. – Här finns inga skyltar, så högerregeln gäller, säger Per. Bilen som kommer från höger har företräde. Kenji stannar och släpper fram en röd bil.',
 'Sedan kommer de till en rondell. Där står en skylt som är en triangel med spetsen nedåt. – Det betyder väjningsplikt, säger Per. Du måste släppa fram bilarna som redan är i rondellen.',
 'Efter rondellen blir gatan mer trafikerad. Vid ett obevakat övergångsställe står en kvinna med en barnvagn. Kenji stannar, och hon går över till refugen mitt i gatan. Där väntar hon tills bilarna på andra sidan har kört förbi.',
 'Nära stationen går folk inte över gatan alls. De tar gångtunneln under vägen eller gångbron över spåren.',
 'Till sist kör en bil alldeles för nära bakom dem och blinkar med ljuset. Per skriver upp registreringsskylten. – Bra kört, Kenji. Du gjorde allt rätt, säger han.'],
 [ch('q1', 'detail', 'Vad visar Per när han öppnar motorhuven?', ['Var man fyller på vatten och olja', 'Var registreringsskylten sitter', 'Hur man byter däck', 'Hur man startar bilen'],
     'Innan de åker öppnar Per motorhuven och visar var man fyller på vatten och olja.', '{出発|しゅっぱつ}する{前|まえ}に、ペールはボンネットを{開|あ}けて、{水|みず}とオイルをどこに{入|い}れるかを{見|み}せます。'),
  ch('q2', 'usage', 'Vad betyder det att högerregeln gäller?', ['Bilen som kommer från höger har företräde.', 'Man ska alltid köra till höger i rondellen.', 'Bilen som kommer från vänster har företräde.', 'Man får bara svänga till höger.'],
     'Bilen som kommer från höger har företräde.', '{標識|ひょうしき}がないところでは{右方優先|うほうゆうせん}のルールが{適用|てきよう}され、{右|みぎ}から{来|く}る{車|くるま}が{先|さき}に{進|すす}めます。'),
  tf('q3', 'detail', 'I rondellen måste Kenji släppa fram bilarna som redan kör där.', True,
     'Du måste släppa fram bilarna som redan är i rondellen.', '「{譲|ゆず}れ」の{標識|ひょうしき}があるので、ケンジはロータリーの{中|なか}にいる{車|くるま}を{先|さき}に{通|とお}さなければなりません。'),
  tf('q4', 'inference', 'Kvinnan går över hela gatan på en gång.', False,
     'Där väntar hon tills bilarna på andra sidan har kört förbi.', '{女性|じょせい}は{道|みち}の{真|ま}ん{中|なか}の{安全地帯|あんぜんちたい}でいったん{止|と}まり、{反対側|はんたいがわ}の{車|くるま}が{通|とお}り{過|す}ぎるのを{待|ま}ちます。'),
  ch('q5', 'inference', 'Varför skriver Per upp registreringsskylten?', ['Bilen bakom körde för nära.', 'Han vill köpa bilen.', 'Kenji körde fel.', 'Bilen stod på fel plats.'],
     'Till sist kör en bil alldeles för nära bakom dem och blinkar med ljuset.', '{後|うし}ろの{車|くるま}が{近|ちか}づきすぎてライトを{点滅|てんめつ}させたので、ペールはその{車|くるま}のナンバーを{書|か}き{留|と}めます。')])
conv = ('Ni pratar om trafikregler: vem som får köra först och hur man går över en trafikerad gata säkert.',
 ['Har du körkort, eller vill du ta körkort?', 'Vad är svårast i trafiken i Sverige?',
  'Finns det högerregel eller något liknande i Japan?', 'Hur går man över stora gator där du bor?'])
v4(135, 'foretrade-i-trafiken', 'Företräde i trafiken', '{交通|こうつう}の{優先権|ゆうせんけん}',
   'Lär dig förstå vem som får köra eller gå först i svensk trafik och hur man går över en stor gata på ett säkert sätt.',
   'スウェーデンの{交通|こうつう}で、{誰|だれ}が{先|さき}に{進|すす}めるかを{理解|りかい}し、{大|おお}きな{道路|どうろ}を{安全|あんぜん}に{渡|わた}る{方法|ほうほう}が{分|わ}かるようになります。',
   'B2', reading, conv, tags=['trafik', 'bil'])
