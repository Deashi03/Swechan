import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En dag med tre måltider', [
 'Karin arbetar på en skola i Uppsala. Varje dag klockan elva går barnen till matsalen. Skolmaten är gratis för alla barn, och det är självservering: barnen tar själva mat, sallad och bröd.',
 '– Ta lite av varje, säger Karin till en pojke som bara vill ha pasta. En balanserad måltid har både grönsaker och något som mättar.',
 'Själv äter Karin i personalrummet. Där står två mikrovågsugnar, och vid tolv är det ofta kö. Hon mikrar sin matlåda och sätter sig med Kenji, som också arbetar på skolan.',
 'Ibland går de i stället till en restaurang i närheten och äter dagens rätt. I dag är det fisk med potatis. Många svenskar äter lunch på det sättet.',
 'På kvällen äter Karin kvällsmat hemma, redan klockan sex, som många i Sverige. Kenji berättar om sin mamma i Kyoto, som visar teceremoni för turister. – Hos oss kan en kopp te ta en hel timme, skrattar han.',
 ], [
  ch('q1', 'detail', 'Vad kostar skolmaten för barnen?', ['Ingenting', 'Lite varje dag', 'Mer än en restaurang', 'Det står inte i texten'],
     'Skolmaten är gratis för alla barn, och det är självservering: barnen tar själva mat, sallad och bröd.', '{給食|きゅうしょく}はすべての{子|こ}どもにとって{無料|むりょう}です。'),
  ch('q2', 'usage', 'Vad betyder ”självservering” i texten?', ['Barnen tar maten själva.', 'Karin lagar maten.', 'Maten kommer till bordet.', 'Barnen tar med mat hemifrån.'],
     'Skolmaten är gratis för alla barn, och det är självservering: barnen tar själva mat, sallad och bröd.', '「självservering」は、{子|こ}どもたちが{自分|じぶん}で{料理|りょうり}を{取|と}るという{意味|いみ}です。'),
  tf('q3', 'inference', 'Många vill värma mat i personalrummet samtidigt.', True,
     'Där står två mikrovågsugnar, och vid tolv är det ofta kö.', '12{時|じ}ごろには{電子|でんし}レンジの{前|まえ}によく{列|れつ}ができるので、{同|おな}じ{時間|じかん}に{温|あたた}めたい{人|ひと}が{多|おお}いとわかります。'),
  ch('q4', 'detail', 'Vad är dagens rätt i dag?', ['Fisk med potatis', 'Pasta med sallad', 'Soppa och bröd', 'Kött och ris'],
     'I dag är det fisk med potatis.', '{今日|きょう}の{日替|ひが}わりは{魚|さかな}とじゃがいもです。'),
  tf('q5', 'detail', 'Kenjis mamma visar teceremoni för turister.', True,
     'Kenji berättar om sin mamma i Kyoto, som visar teceremoni för turister.', 'ケンジのお{母|かあ}さんは{京都|きょうと}で{観光客|かんこうきゃく}に{茶道|さどう}を{見|み}せています。'),
 ])
conv = ('Ni pratar om var och när ni äter era måltider.',
 ['Var äter du lunch på vardagarna?', 'Hur var skolmaten när du var barn?', 'Vad tycker du är en balanserad måltid?', 'När äter man kvällsmat i Japan och i Sverige?'])
v3(185, 'lunch-och-middag', 'Lunch och middag', '{昼食|ちゅうしょく}と{夕食|ゆうしょく}',
   'Lär dig berätta var och hur du äter lunch och middag, i skolan, på jobbet och hemma.',
   '{学校|がっこう}や{職場|しょくば}、{家|いえ}で、どこでどのように{昼食|ちゅうしょく}や{夕食|ゆうしょく}を{食|た}べるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'måltider'],
   factSources=[('Skolmaten är gratis för barn i grundskolan i Sverige.', 'Skollagen 10 kap. 10 §', 'aldrig')])
