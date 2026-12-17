import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.moms.1 (från m.prislappar-och-jamforpriser): bruksanteckningen utan exklusive
fix('s.moms.1', usageNote={
    'sv': 'På prislappar står det ofta att priset är med moms. Det betyder att momsen redan finns i priset. Moms är namnet på pengarna som går till staten.',
    'ja': '{値札|ねふだ}にはよく、{値段|ねだん}は{税込|ぜいこ}みだと{書|か}いてあります。{税金|ぜいきん}がもう{値段|ねだん}に{含|ふく}まれているという{意味|いみ}です。「moms」は{国|くに}に{納|おさ}めるお{金|かね}の{名前|なまえ}です。'})
fix('s.öresavrundning.1',
    defSv='När man betalar kontant och priset avrundas till hela kronor, eftersom man inte kan betala med öre i kontanter.',
    defJa='エーレは{現金|げんきん}で{払|はら}えないので、{現金|げんきん}で{払|はら}うとき、{値段|ねだん}をクローナ{単位|たんい}に{四捨五入|ししゃごにゅう}すること。',
    explanation={'sv': 'I Sverige kan man inte längre betala med öre i kontanter. Därför avrundar man till hela kronor när man betalar kontant: under 50 öre avrundar man nedåt, och från 50 öre avrundar man uppåt. Betalar man med kort eller Swish betalar man det exakta priset.',
                 'ja': 'スウェーデンでは、もうエーレを{現金|げんきん}で{払|はら}うことはできません。そのため{現金|げんきん}で{払|はら}うときはクローナ{単位|たんい}にします：50エーレ{未満|みまん}は{切|き}り{捨|す}て、50エーレ{以上|いじょう}は{切|き}り{上|あ}げです。カードやスウィッシュで{払|はら}う{場合|ばあい}は、{正確|せいかく}な{値段|ねだん}を{払|はら}います。'})
# s.frekvenstabell.1: utan relativa
fix('s.frekvenstabell.1', explanation={
    'sv': 'En frekvenstabell har ofta tre kolumner: värdet, streck för varje gång värdet förekommer och frekvensen, alltså antalet. Ibland finns en fjärde kolumn som visar frekvensen i procent.',
    'ja': '{度数分布表|どすうぶんぷひょう}には、ふつう3つの{列|れつ}があります。{値|あたい}、その{値|あたい}が{出|で}るたびに{引|ひ}く{線|せん}、そして{度数|どすう}（{回数|かいすう}）です。{度数|どすう}をパーセントで{表|あらわ}した4つ{目|め}の{列|れつ}が{加|くわ}わることもあります。'})
reading = ('Procent i vardagen', [
 'En procent är en hundradel. Man skriver det med tecknet %. Om man har en helhet, är hela helheten hundra procent. Hälften är femtio procent, och en fjärdedel är 25 procent.',
 'Samma tal kan skrivas på olika sätt. 1/4 är 0,25 i decimalform och 25 % i procentform. För att få procentform tar man talet i decimalform gånger hundra: 0,25 × 100 = 25.',
 'Procent finns överallt i vardagen. På mjölk står det vilken fetthalt den har, till exempel 3 %. Det betyder att tre hundradelar av mjölken är fett. I priset på det man köper finns också moms, en skatt som går till staten. Och om var tredje person i en klass cyklar till skolan, är det ungefär 33 procent.',
 'När man betalar kontant i Sverige blir det öresavrundning, eftersom man inte kan betala med öre i kontanter. Om priset är 47,60 kronor, betalar man 48 kronor. Om man har jämna pengar, alltså precis 48 kronor, behöver man inte få några pengar tillbaka.',
 'I naturvetenskap skriver man ofta svar med ett visst antal värdesiffror. Talet 3,1 har två värdesiffror, och 3,14 har tre. Och när man frågar många personer om något, till exempel hur de tar sig till skolan, kan man göra en frekvenstabell. Den visar hur många som har gett varje svar.'],
 [ch('q1', 'detail', 'Hur mycket är en fjärdedel i procent?', ['25 %', '4 %', '40 %', '75 %'],
     'Hälften är femtio procent, och en fjärdedel är 25 procent.', '4{分|ぶん}の1は25パーセントです。'),
  ch('q2', 'inference', 'Vad är 0,4 i procentform?', ['40 %', '4 %', '0,4 %', '400 %'],
     'För att få procentform tar man talet i decimalform gånger hundra: 0,25 × 100 = 25.', '0,4 × 100 = 40なので、40パーセントです。'),
  tf('q3', 'detail', 'Om mjölken har fetthalten 3 %, är tre hundradelar av den fett.', True,
     'Det betyder att tre hundradelar av mjölken är fett.', '{脂肪分|しぼうぶん}3パーセントとは、{牛乳|ぎゅうにゅう}の100{分|ぶん}の3が{脂肪|しぼう}だという{意味|いみ}です。'),
  ch('q4', 'inference', 'Man betalar kontant för något som kostar 31,20 kronor. Hur mycket betalar man?', ['31 kronor', '32 kronor', '31,20 kronor', '30 kronor'],
     'När man betalar kontant i Sverige blir det öresavrundning, eftersom man inte kan betala med öre i kontanter.', '20エーレは50エーレより{少|すく}ないので{切|き}り{捨|す}てて、31クローナを{払|はら}います。'),
  ch('q5', 'usage', 'Vilket uttryck passar? ”Ungefär 33 procent cyklar, alltså … person.”', ['var tredje', 'hundra procent', 'jämna pengar', 'var sin'],
     'Och om var tredje person i en klass cyklar till skolan, är det ungefär 33 procent.', '33パーセントはだいたい3{人|にん}に1{人|にん}なので、「var tredje」です。')],
 )
conv = ('Ni pratar om var man ser procent i vardagen, i affären, på banken och i nyheterna.',
 ['Var har du sett procent den senaste veckan?', 'Hur mycket är skatten på det man köper i Japan, och hur skriver man det på en prislapp?',
  'Betalar du ofta kontant, eller med kort och mobil?', 'Kan du säga hundra procent säker om något du vet? Vad?'])
gk(103, 'procent-i-vardagen', 'Procent i vardagen', '{日常|にちじょう}の{中|なか}のパーセント',
   'Lär dig vad procent betyder, skriva samma tal i procentform och känna igen procent i priser, i mat och när man betalar.',
   'パーセントの{意味|いみ}を{学|まな}び、{同|おな}じ{数|かず}をパーセントで{書|か}き、{値段|ねだん}や{食品|しょくひん}、{支払|しはら}いの{中|なか}のパーセントに{気|き}づけるようになります。',
   'B1', reading, conv, tags=['matematik', 'procent'],
   factSources=[('I Sverige finns det inga mynt för öre, och när man betalar kontant avrundas priset till hela kronor.', 'Sveriges riksbank (riksbank.se), ”Öresavrundning”', 'årligen')])
