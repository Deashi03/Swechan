import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Alis första vecka', [
 'Ali har börjat på ett nytt jobb. Den första dagen frågar hans kollega Ida: – Ska vi fika? Klockan tre har alla kafferast.',
 'I köket står det kaffe och kaffebröd på bordet: bullar och småkakor. Ali tar en kopp kaffe och en bulle och sätter sig med de andra.',
 'Till lunch har Ali med sig mat hemifrån. Han värmer den i mikrovågsugnen. Det står alltid kö där klockan tolv.',
 'På fredag går Ali och Ida till ett konditori, ett litet kafé med tårtor och kakor som de bakar själva. Ali dricker sin kopp snabbt. – Vill du ha påtår? frågar Ida. Här är den gratis.',
 '– Fikar man varje dag i Sverige? frågar Ali. – Ja, nästan, säger Ida och skrattar. Men mina barn får frukt till mellanmål, inte kakor.'],
 [ch('q1', 'detail', 'När har man kafferast på Alis jobb?', ['Klockan tre', 'Klockan tolv', 'Klockan nio', 'Bara på fredag'],
     'Klockan tre har alla kafferast.', '3{時|じ}にみんなでコーヒー{休憩|きゅうけい}をします。'),
  tf('q2', 'detail', 'Det står ofta kö till mikrovågsugnen vid lunch.', True,
     'Det står alltid kö där klockan tolv.', '12{時|じ}には、{電子|でんし}レンジの{前|まえ}にいつも{列|れつ}ができています。'),
  ch('q3', 'usage', 'Ida frågar om Ali vill ha påtår. Vad erbjuder hon?', ['En kopp kaffe till', 'En kaka till', 'Ett glas vatten', 'Mer mat'],
     'Vill du ha påtår? frågar Ida.', 'コーヒーのおかわりをすすめています。'),
  ch('q4', 'detail', 'Vad får Idas barn till mellanmål?', ['Frukt', 'Småkakor', 'Bullar', 'Tårta'],
     'Men mina barn får frukt till mellanmål, inte kakor.', 'イーダの{子|こ}どもたちは、おやつにお{菓子|かし}ではなく{果物|くだもの}を{食|た}べます。'),
  tf('q5', 'inference', 'Ali är inte van vid att fika varje dag.', True,
     'Fikar man varje dag i Sverige? frågar Ali.', '{毎日|まいにち}フィーカするのかと{聞|き}いているので、アリにはまだ{慣|な}れない{習慣|しゅうかん}だとわかります。')])
conv = ('Ni pratar om fika, pauser på jobbet och om kaféer och konditorier i Sverige och i Japan.',
 ['Har ni kafferast på ditt jobb eller i din skola?', 'Vad tycker du om att äta till kaffe eller te?',
  'Finns det något som liknar fika i Japan?', 'Vad äter du till mellanmål?'])
vd(62, 'fika-pa-jobbet-och-pa-konditori', 'Fika på jobbet och på konditori', '{職場|しょくば}とケーキ{屋|や}でのフィーカ',
   'Lär dig bjuda in till fika och prata om pauser på jobbet, om vad man äter till kaffet och om kaféer.',
   'フィーカに{誘|さそ}い、{職場|しょくば}の{休憩|きゅうけい}やコーヒーといっしょに{食|た}べるもの、カフェについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'fika'])
