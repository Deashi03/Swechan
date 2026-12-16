import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Vad kostar en bulle?', [
 'Ali köper två kaffe och en bulle för 85 kronor. Elsa köper en kaffe och två bullar för 80 kronor. Vad kostar en kaffe, och vad kostar en bulle? Man kan skriva det som ett ekvationssystem med två obekanta: 2k + b = 85 och k + 2b = 80.',
 'Med substitutionsmetoden löser man ut b ur den första ekvationen, b = 85 − 2k, och sätter in uttrycket i den andra. Då får man en ekvation med bara k, och lösningen är k = 30. Med additionsmetoden räknar man i stället den andra ekvationen gånger 2 och subtraherar den första. Då eliminerar man k och får 3b = 75, alltså b = 25.',
 'Om man ritar ekvationerna som två linjer, ligger skärningspunkten vid k = 30 och b = 25. Ett system där linjerna är parallella saknar lösning. Om de ligger på varandra finns det oändligt många lösningar.',
 'Större system skriver man ofta med matriser. Varje rad i matrisen innehåller talen framför de obekanta. När man räknar en rad gånger en kolumn får man en skalärprodukt: (2, 1) och (30, 25) ger 2 · 30 + 1 · 25 = 85. Om matrisen har en invers kan man lösa systemet genom att räkna inversen gånger högerledet.',
 'Man måste vara noga med ordningen, eftersom matrismultiplikation inte är kommutativ: A gånger B blir oftast inte samma sak som B gånger A. Ibland behöver man också transponera en matris, alltså låta rader och kolumner byta plats.'],
 [ch('q1', 'detail', 'Vad kostar en bulle?', ['25 kronor', '30 kronor', '80 kronor', '85 kronor'],
     'Då eliminerar man k och får 3b = 75, alltså b = 25.', '3b = 75 なので、パンは25クローナです。'),
  ch('q2', 'usage', 'Vad gör man i substitutionsmetoden?', ['Löser ut en obekant och sätter in den i den andra ekvationen', 'Adderar de två ekvationerna', 'Ritar två linjer', 'Transponerar en matris'],
     'Med substitutionsmetoden löser man ut b ur den första ekvationen, b = 85 − 2k, och sätter in uttrycket i den andra.', '{代入法|だいにゅうほう}では、{一|ひと}つの{未知数|みちすう}を{表|あらわ}して、もう{一方|いっぽう}の{方程式|ほうていしき}に{代入|だいにゅう}します。'),
  tf('q3', 'inference', 'Om två linjer är parallella finns det en enda lösning.', False,
     'Ett system där linjerna är parallella saknar lösning.', '{平行|へいこう}な{直線|ちょくせん}は{交|まじ}わらないので、{解|かい}がありません。'),
  ch('q4', 'detail', 'Vilken skalärprodukt ger (2, 1) och (30, 25)?', ['85', '80', '55', '60'],
     'När man räknar en rad gånger en kolumn får man en skalärprodukt: (2, 1) och (30, 25) ger 2 · 30 + 1 · 25 = 85.', '2 · 30 + 1 · 25 ＝ 85 です。'),
  tf('q5', 'detail', 'Matrismultiplikation är kommutativ.', False,
     'Man måste vara noga med ordningen, eftersom matrismultiplikation inte är kommutativ: A gånger B blir oftast inte samma sak som B gånger A.', '{行列|ぎょうれつ}の{掛|か}け{算|ざん}では、ふつう AB と BA は{同|おな}じになりません。')])
conv = ('Ni pratar om problem i vardagen som man kan lösa med ekvationssystem.',
 ['Kan du hitta på ett problem om priser som man löser med två ekvationer?', 'Vilken metod tycker du bäst om: substitutionsmetoden eller additionsmetoden? Varför?',
  'Kan du komma på något i vardagen där ordningen spelar roll, som i matrismultiplikation?', 'Hur skulle du förklara för en vän att ett system kan sakna lösning?'])
fo(80, 'linjara-ekvationssystem', 'Linjära ekvationssystem', '{連立一次方程式|れんりついちじほうていしき}',
   'Lär dig lösa ekvationssystem med två obekanta på olika sätt, förklara när ett system saknar lösning och hur man kan skriva större system med matriser.',
   '2つの{未知数|みちすう}をもつ{連立方程式|れんりつほうていしき}をいろいろな{方法|ほうほう}で{解|と}き、{解|かい}がない{場合|ばあい}や、{大|おお}きな{連立方程式|れんりつほうていしき}を{行列|ぎょうれつ}で{書|か}く{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'algebra'])
