import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bryta-isen.1', explanation={'sv': 'I början kan det vara tyst och lite svårt bland nya människor. En fråga, ett skämt eller en lek kan bryta isen, så att alla börjar prata.',
                                   'ja': '{初|はじ}めて{会|あ}う{人|ひと}たちの{間|あいだ}では、{最初|さいしょ}は{静|しず}かで、{少|すこ}し{気|き}まずいことがあります。{質問|しつもん}や{冗談|じょうだん}、ゲームで{場|ば}がなごむと、みんなが{話|はな}し{始|はじ}めます。'})

reading = ('Klockan tre i fikarummet', [
 'Varje dag klockan tre har Kenjis kontor fikarast. Då samlas alla i fikarummet och småpratar. I början tyckte Kenji att småprat var svårt. Vad ska man prata om, och hur länge?',
 'En kollega gav honom ett tips: prata om vädret. – Vilket väder! sa Kenji en grå måndag, och alla började genast prata. Ett annat bra sätt att bryta isen är att fråga: – Hur var helgen? I maj frågar alla varandra om sommarplaner.',
 'Kenji lärde sig också att ”Hur mår du?” ofta bara är en artighetsfras. Man svarar ”Bra, tack” och fortsätter. För att hålla igång samtalet kan man ställa en fråga till eller berätta något kort om sig själv.',
 'Det finns också ämnen som man ska vara försiktig med. Svenskar pratar sällan om lön eller religion med kollegor som de inte känner så väl. Bra ämnen är mat, resor, sport och film.',
 'En dag blev det tyst, för Kenji visste inte vad han skulle säga. Men Lars pratade på om sin nya cykel, och snart skrattade alla. Kenji förstår nu att småprat är viktigt. Det visar att man vill vara en del av gruppen.',
 ], [
  ch('q1', 'detail', 'När har Kenjis kontor fikarast?', ['Klockan tre varje dag', 'På måndagar', 'I maj', 'Efter jobbet'],
     'Varje dag klockan tre har Kenjis kontor fikarast.', 'ケンジの{職場|しょくば}では、{毎日|まいにち}3{時|じ}にコーヒー{休憩|きゅうけい}があります。'),
  ch('q2', 'usage', 'Vad betyder det att ”Hur mår du?” ofta är en artighetsfras?', ['Att man inte väntar sig ett långt svar', 'Att frågan är oartig', 'Att man bara frågar sin läkare', 'Att man måste svara ärligt och länge'],
     'Man svarar ”Bra, tack” och fortsätter.', '「{元気|げんき}？」はたいてい{社交辞令|しゃこうじれい}なので、「{元気|げんき}だよ、ありがとう」と{答|こた}えて{話|はなし}を{続|つづ}けます。'),
  ch('q3', 'detail', 'Vilket ämne pratar svenskar sällan om med kollegor?', ['Lön', 'Vädret', 'Mat', 'Resor'],
     'Svenskar pratar sällan om lön eller religion med kollegor som de inte känner så väl.', 'スウェーデン{人|じん}は、よく{知|し}らない{同僚|どうりょう}と{給料|きゅうりょう}や{宗教|しゅうきょう}の{話|はなし}をあまりしません。'),
  tf('q4', 'detail', 'Lars hjälpte till när det blev tyst.', True,
     'Men Lars pratade på om sin nya cykel, och snart skrattade alla.', 'ラーシュが{新|あたら}しい{自転車|じてんしゃ}の{話|はなし}をして、みんなが{笑|わら}いました。'),
  tf('q5', 'inference', 'Kenji tycker att småprat är onödigt och vill sluta med det.', False,
     'Kenji förstår nu att småprat är viktigt.', 'ケンジは、{世間話|せけんばなし}が{大切|たいせつ}だとわかりました。'),
 ])
conv = ('Ni pratar om småprat på jobbet och i skolan, i Sverige och i Japan.',
 ['Vad brukar du prata om på fikarasten eller i pausen?', 'Hur bryter du isen med någon som du inte känner?',
  'Vilka artighetsfraser finns på japanska?', 'Vilka ämnen pratar man inte om med kollegor i Japan?'])
v2(136, 'smaprata-pa-fikarasten', 'Småprata', '{世間話|せけんばなし}をする',
   'Lär dig småprata med kollegor och bekanta: börja ett samtal, hålla igång det och välja bra ämnen.',
   '{同僚|どうりょう}や{知|し}り{合|あ}いと{世間話|せけんばなし}ができるようになります。{会話|かいわ}を{始|はじ}め、{続|つづ}け、いい{話題|わだい}を{選|えら}べるようになります。',
   'B1', reading, conv, tags=['artighet', 'samtal', 'småprat'])
