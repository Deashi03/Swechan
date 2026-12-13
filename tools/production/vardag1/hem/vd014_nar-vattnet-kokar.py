import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.tårta.1', defSv='En stor och fin kaka med något gott ovanpå, till exempel jordgubbar. Man äter den vid fester.',
    defJa='{上|うえ}にいちごなどのおいしいものをのせた、{大|おお}きくて{立派|りっぱ}なケーキ。パーティーで{食|た}べる。')
reading = ('Oskar lär sig koka', [
 'Oskar är tolv år och vill lära sig laga mat. I dag hjälper han sin mamma Lisa med middagen. De ska äta kokt potatis och fisk.',
 'Först fyller Oskar en stor kastrull med vatten och ställer den på spisen. – Lägg på locket, säger Lisa. Då kokar vattnet fortare. Efter en stund kommer det små bubblor, och sedan stora. Nu kokar vattnet.',
 '– Varför kokar vattnet alltid vid hundra grader? frågar Oskar. – Det är vattnets kokpunkt, säger Lisa. Men uppe på ett högt berg är kokpunkten lägre.',
 'Oskar saltar vattnet och lägger i potatisen. Efter en stund kommer det vitt skum på vattnet, och vattnet kokar nästan över. Lisa tar snabbt av locket. När potatisen är klar silar Oskar den.',
 'Efter maten tar Lisa fram en tårta. Hon har köpt den, för det är första gången Oskar lagar middag. – Nästa gång kokar jag ägg, säger Oskar stolt.'],
 [ch('q1', 'detail', 'Varför ska Oskar lägga på locket?', ['Då kokar vattnet fortare.', 'Då blir det inget skum.', 'Då behöver man inte salta.', 'Då blir potatisen godare.'],
     'Då kokar vattnet fortare.', 'ふたをすると、お{湯|ゆ}が{早|はや}く{沸|わ}くからです。'),
  tf('q2', 'detail', 'Uppe på ett högt berg är kokpunkten högre.', False,
     'Men uppe på ett högt berg är kokpunkten lägre.', '{高|たか}い{山|やま}の{上|うえ}では、{沸点|ふってん}は{低|ひく}くなります。'),
  ch('q3', 'usage', 'Oskar silar potatisen. Vad gör han?', ['Han tar bort vattnet från potatisen.', 'Han lägger salt på potatisen.', 'Han skär potatisen.', 'Han lägger potatisen i kastrullen.'],
     'När potatisen är klar silar Oskar den.', '「sila」は{食|た}べ{物|もの}からお{湯|ゆ}を{切|き}ることです。'),
  ch('q4', 'inference', 'Varför tar Lisa snabbt av locket?', ['Kastrullen håller på att koka över.', 'Potatisen är klar.', 'Oskar vill se bubblorna.', 'Vattnet är för kallt.'],
     'Efter en stund kommer det vitt skum på vattnet, och vattnet kokar nästan över.', '{泡|あわ}が{出|で}て、{鍋|なべ}がふきこぼれそうになったからです。'),
  tf('q5', 'detail', 'Lisa har gjort tårtan själv.', False,
     'Hon har köpt den, för det är första gången Oskar lagar middag.', 'リサはケーキを{買|か}ってきました。{自分|じぶん}で{作|つく}ったのではありません。')])
conv = ('Ni pratar om att koka mat och om att lära sig laga mat.',
 ['Vad kan du koka eller laga själv?', 'Vem lärde dig att laga mat?',
  'Saltar du vattnet när du kokar potatis, pasta eller ris?', 'Vid vilka fester äter man tårta i Sverige och i Japan?'])
vd(14, 'nar-vattnet-kokar', 'När vattnet kokar', 'お{湯|ゆ}が{沸|わ}いたら',
   'Lär dig beskriva hur man kokar vatten och mat på spisen, steg för steg.',
   'コンロでお{湯|ゆ}を{沸|わ}かし、{食|た}べ{物|もの}をゆでる{手順|てじゅん}を{一|ひと}つずつ{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'matlagning'])
