import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Med bussen till jobbet', [
 'Naoko har inte bil. Hon åker kollektivtrafik varje dag, oftast buss. Hållplatsen ligger bara två minuter från hennes hus.',
 'I dag regnar det mycket, så hon väntar i busskuren. Där står redan en man med en barnvagn och en flicka med en stor väska.',
 'När bussen kommer får Naoko stiga på först. Hon går in genom framdörren och visar sitt busskort i mobilen. Busschauffören säger hej. Mannen med barnvagnen går på genom mittdörren, för där finns det plats för vagnar.',
 'Det är mycket folk på bussen i dag. Alla stolar är upptagna, så Naoko får en ståplats vid fönstret. Hon håller sig fast, för bussen svänger mycket.',
 'Efter tjugo minuter ser hon att hennes hållplats är nästa. Hon trycker på stoppknappen, och en röd lampa lyser längst fram.',
 'Hon stiger av och går den sista biten till jobbet. Regnet har slutat, och solen kommer fram.',
 ], [
  ch('q1', 'detail', 'Var väntar Naoko på bussen?', ['I busskuren', 'I en affär', 'Hemma', 'På jobbet'],
     'I dag regnar det mycket, så hon väntar i busskuren.', '{雨|あめ}がたくさん{降|ふ}っているので、バス{停|てい}の{待合|まちあい}{小屋|ごや}で{待|ま}ちます。'),
  ch('q2', 'usage', 'Varför går mannen på genom mittdörren?', ['Där finns det plats för barnvagnen.', 'Framdörren är trasig.', 'Han har ingen biljett.', 'Busschauffören säger det.'],
     'Mannen med barnvagnen går på genom mittdörren, för där finns det plats för vagnar.', '{真|ま}ん{中|なか}のドアのところにベビーカーを{置|お}く{場所|ばしょ}があるからです。'),
  tf('q3', 'detail', 'Naoko får sitta på bussen.', False,
     'Alla stolar är upptagna, så Naoko får en ståplats vid fönstret.', 'いすが{全部|ぜんぶ}{埋|う}まっているので、ナオコは{立|た}っています。'),
  ch('q4', 'detail', 'Vad gör Naoko innan hon ska stiga av?', ['Hon trycker på stoppknappen.', 'Hon ringer jobbet.', 'Hon pratar med busschauffören.', 'Hon sätter sig.'],
     'Hon trycker på stoppknappen, och en röd lampa lyser längst fram.', 'ナオコは{降車|こうしゃ}ボタンを{押|お}し、{前|まえ}に{赤|あか}いランプがつきます。'),
  tf('q5', 'inference', 'Vädret blir bättre när Naoko kommer fram.', True,
     'Regnet har slutat, och solen kommer fram.', '{雨|あめ}がやんで{太陽|たいよう}が{出|で}てきたので、{天気|てんき}がよくなりました。'),
 ])
conv = ('Ni pratar om att åka buss i staden där ni bor.',
 ['Hur ofta åker du buss?', 'Var går man på bussen i din stad?', 'Vad gör du om bussen är full?', 'Hur skiljer sig bussar i Japan och i Sverige?'])
v2(198, 'buss-och-hallplats', 'Buss och hållplats', 'バスと{停留所|ていりゅうじょ}',
   'Lär dig åka buss i Sverige: vänta på rätt ställe, gå på genom rätt dörr och säga till när du vill stiga av.',
   'スウェーデンでバスに{乗|の}れるようになります。{正|ただ}しい{場所|ばしょ}で{待|ま}ち、{正|ただ}しいドアから{乗|の}り、{降|お}りたいときに{知|し}らせることができます。',
   'A2', reading, conv, tags=['kollektivtrafik', 'buss', 'resor'])
