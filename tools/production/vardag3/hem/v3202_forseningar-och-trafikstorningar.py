import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.trafikinformation.1', explanation={
    'sv': 'Trafikinformation finns i appar, på skärmar och i högtalare på stationen. Där står det till exempel om ett tåg är sent eller inte går alls.',
    'ja': '{運行情報|うんこうじょうほう}は、アプリや{駅|えき}の{画面|がめん}、スピーカーで{知|し}ることができます。{例|たと}えば、{電車|でんしゃ}が{遅|おく}れているか、まったく{走|はし}らないかがわかります。'})

reading = ('En morgon med strul', [
 'Sofia bor i Uppsala och pendlar till jobbet i Stockholm. Varje morgon kollar hon trafikinformationen i appen innan hon går hemifrån.',
 'I dag står det att det är trafikstörningar. Först var det ett signalfel norr om Stockholm, och sedan ett växelfel på grund av snö och is. Nu är det stopp i trafiken, och ingen vet hur länge.',
 'På stationen hör Sofia att ersättningsbussar ska gå i stället. Det står också att det blir spårarbete i helgen, så då går inga tåg alls. Hon suckar och ställer sig i kön till bussen.',
 'Bussen kommer inte heller fram som vanligt. En gata i centrum är avstängd, och det står på en skärm i bussen att det blir en omledning runt torget. Vid en stoppskylt står bussen länge, eftersom det är mycket trafik.',
 'Sofia skickar ett meddelande till sin chef: ”Jag blir en timme sen, det är strul med tågen igen.” Chefen svarar snabbt: ”Ingen fara. Jag sitter själv på en ersättningsbuss.”',
 ], [
  ch('q1', 'detail', 'Vad gör Sofia innan hon går hemifrån?', ['Hon kollar trafikinformationen.', 'Hon ringer sin chef.', 'Hon köper en biljett.', 'Hon tar bilen.'],
     'Varje morgon kollar hon trafikinformationen i appen innan hon går hemifrån.', 'ソフィアは{毎朝|まいあさ}、{家|いえ}を{出|で}る{前|まえ}にアプリで{運行情報|うんこうじょうほう}を{確認|かくにん}します。'),
  ch('q2', 'detail', 'Varför blev det ett växelfel?', ['På grund av snö och is', 'På grund av spårarbete', 'På grund av en avstängd gata', 'På grund av ett signalfel'],
     'Först var det ett signalfel norr om Stockholm, och sedan ett växelfel på grund av snö och is.', 'ポイント{故障|こしょう}は{雪|ゆき}と{氷|こおり}のせいで{起|お}きました。'),
  tf('q3', 'inference', 'Sofia kan ta tåget till jobbet i helgen.', False,
     'Det står också att det blir spårarbete i helgen, så då går inga tåg alls.', '{週末|しゅうまつ}は{線路|せんろ}{工事|こうじ}があり、{電車|でんしゃ}はまったく{走|はし}りません。'),
  ch('q4', 'usage', 'Vad betyder det att bussen kör en omledning?', ['Den kör en annan väg än vanligt.', 'Den står still.', 'Den kör snabbare.', 'Den går inte alls.'],
     'En gata i centrum är avstängd, och det står på en skärm i bussen att det blir en omledning runt torget.', '「omledning」は、{道|みち}が{通行止|つうこうど}めなので、いつもと{違|ちが}う{道|みち}を{通|とお}るという{意味|いみ}です。'),
  tf('q5', 'inference', 'Chefen har också problem med trafiken.', True,
     'Jag sitter själv på en ersättningsbuss.', '{上司|じょうし}も{代行|だいこう}バスに{乗|の}っているので、{同|おな}じように{困|こま}っています。'),
 ])
conv = ('Ni pratar om förseningar i kollektivtrafiken.',
 ['Hur tar du dig till jobbet eller skolan?', 'Har du varit med om stopp i trafiken? Vad gjorde du?', 'Vad säger man till chefen eller läraren när man blir sen?', 'Är tågen oftare sena i Sverige eller i Japan, tror du?'])
v3(202, 'forseningar-och-trafikstorningar', 'Förseningar och trafikstörningar', '{遅延|ちえん}と{運行|うんこう}{障害|しょうがい}',
   'Lär dig förstå trafikinformation när tåg och bussar inte går som vanligt och berätta att du blir sen.',
   '{電車|でんしゃ}やバスがいつも{通|どお}りに{走|はし}らないときの{運行情報|うんこうじょうほう}を{理解|りかい}し、{遅|おく}れることを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'trafik', 'kollektivtrafik'])
