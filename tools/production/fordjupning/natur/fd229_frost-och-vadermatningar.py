import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kalla nätter och noggranna mätningar', [
 'En klar och stilla natt i oktober förlorar marken sin värme upp mot himlen. Den kalla luften lägger sig längst ner. Därför kan det bli markfrost, fast termometern två meter upp visar några plusgrader. På morgonen är gräset vitt, och man går över en frostig äng.',
 'Den som ska köra bil får ta fram isskrapan och skrapa rutorna. Förr såg man också isblommor på insidan av fönstren. De bildades när fuktig luft inne i huset mötte det kalla glaset. Med dagens tjocka fönster är isblommor ovanliga.',
 'Särskilt farligt är underkylt regn. Det är regn som är kallare än noll grader men ändå flytande. När det träffar marken eller bilen fryser det till is på en sekund, och vägarna blir mycket hala. Sjöar fryser till långsammare. Först bildas tunn is längs stranden, och först efter flera kalla dygn kan man gå ut på isen.',
 'För att veta hur vädret faktiskt har varit behövs mätningar. SMHI har väderstationer över hela Sverige som mäter temperatur, vind och nederbörd. Nederbördsmängden mäts i millimeter. En millimeter betyder en liter vatten på varje kvadratmeter.',
 'En mycket enkel apparat är en regnmätare, ett kärl som samlar regnet. Redan år 1441 ställde man ut regnmätare i hela Korea, och de hör till de äldsta i världen. På vintern mäter man också snödjupet i centimeter. I fjällen kan det vara mer än en meter snö i mars.'],
 [ch('q1', 'detail', 'När blir det oftast markfrost?', ['En klar och stilla natt', 'En molnig natt med mycket vind', 'En varm dag i juli', 'När det regnar mycket'],
     'En klar och stilla natt i oktober förlorar marken sin värme upp mot himlen.', '{晴|は}れて{風|かぜ}のない{夜|よる}に、{地面|じめん}の{熱|ねつ}が{空|そら}へ{逃|に}げて{地面|じめん}の{霜|しも}ができます。'),
  tf('q2', 'detail', 'Isblommor bildas på utsidan av fönstret.', False,
     'Förr såg man också isblommor på insidan av fönstren.', '{窓|まど}の{氷|こおり}の{花|はな}は、{窓|まど}の{内側|うちがわ}にできます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det kom … regn i natt, och vägarna blev isiga.”', ['underkylt', 'frostigt', 'tunt', 'varmt'],
     'Särskilt farligt är underkylt regn.', '{当|あ}たるとすぐ{凍|こお}る{雨|あめ}は「underkylt regn（{着氷性|ちゃくひょうせい}の{雨|あめ}）」です。'),
  ch('q4', 'inference', 'Det har regnat 5 millimeter. Hur mycket vatten har kommit på en kvadratmeter?', ['5 liter', '1 liter', '50 liter', '5 centimeter'],
     'En millimeter betyder en liter vatten på varje kvadratmeter.', '{降水量|こうすいりょう}1ミリは1{平方|へいほう}メートルあたり1リットルなので、5ミリなら5リットルです。'),
  tf('q5', 'inference', 'Man kan inte gå ut på en sjö dagen efter att den har börjat frysa till.', True,
     'Först bildas tunn is längs stranden, och först efter flera kalla dygn kan man gå ut på isen.', '{湖|みずうみ}が{凍|こお}り{始|はじ}めても、{氷|こおり}の{上|うえ}を{歩|ある}けるのは{寒|さむ}い{日|ひ}が{何日|なんにち}も{続|つづ}いてからです。')])
conv = ('Ni pratar om kalla nätter och hur man mäter vädret.',
 ['Hur förbereder du dig för en frostig morgon?', 'Har du sett isblommor på ett fönster?',
  'Hur mycket snö kommer det där du har bott?', 'Varför tror du att man mätte regnet redan för flera hundra år sedan?'])
fd(229, 'frost-och-vadermatningar', 'Frost och vädermätningar', '{霜|しも}と{気象観測|きしょうかんそく}',
   'Lär dig beskriva frost och is på vintern, förstå varningar om halka och förklara hur man mäter regn och snö.',
   '{冬|ふゆ}の{霜|しも}や{氷|こおり}を{描写|びょうしゃ}し、{路面凍結|ろめんとうけつ}の{注意報|ちゅういほう}を{理解|りかい}し、{雨|あめ}や{雪|ゆき}の{量|りょう}をどう{測|はか}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'])
