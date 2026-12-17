import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Färre men bättre kläder', [
 'Maja har bestämt sig för att minska sina klädköp. Hennes garderob är full, men många tröjor ser gamla ut. De har börjat noppa sig efter bara några månader.',
 '– Nu vill jag köpa färre saker, men bättre, säger hon till sin vän Elin. De går till en liten butik i stan som säljer kläder av god kvalitet. Försäljaren berättar om tillverkningen och visar vilka tyger som är slitstarka.',
 'Maja tittar på en blus av silke. Den känns mjuk och lyxig. – Silke kommer från silkesmasken, berättar försäljaren. Den gör en kokong av en enda lång tråd runt sig själv. Av tråden gör man sedan tyget.',
 'Blusen är för dyr för Maja. Men det finns en annan blus med en liten skavank vid kragen, och den kostar mycket mindre. Ingen kommer att se felet, tänker hon och köper den.',
 'Elin köper ett par kängor av läder. De är hårda och inte sköna än. – Vänta bara, säger försäljaren. När skorna har gått in kommer du att ha dem i många år.'],
 [ch('q1', 'detail', 'Varför vill Maja ha bättre kläder?', ['Hennes tröjor har börjat noppa sig.', 'Hon har inga kläder.', 'Hon ska på bröllop.', 'Hon har fått nytt jobb.'],
     'De har börjat noppa sig efter bara några månader.', 'セーターが{数|すう}か{月|げつ}で{毛玉|けだま}だらけになったからです。'),
  tf('q2', 'detail', 'Silke kommer från en växt.', False,
     '– Silke kommer från silkesmasken, berättar försäljaren.', 'シルクは{植物|しょくぶつ}ではなく、{蚕|かいこ}からとれます。'),
  ch('q3', 'usage', 'Vad är en skavank?', ['Ett litet fel', 'En dyr blus', 'En sorts tyg', 'En stor fläck'],
     'Ingen kommer att se felet, tänker hon och köper den.', '「skavank」は{小|ちい}さな{欠点|けってん}やきずのことです。'),
  ch('q4', 'inference', 'Varför kostar den andra blusen mindre?', ['Den har ett litet fel.', 'Den är inte av silke.', 'Den är för stor.', 'Den är gammal.'],
     'Men det finns en annan blus med en liten skavank vid kragen, och den kostar mycket mindre.', '{襟|えり}に{小|ちい}さなきずがあるので{安|やす}くなっています。'),
  tf('q5', 'usage', 'Elins nya kängor kommer att bli skönare med tiden.', True,
     'När skorna har gått in kommer du att ha dem i många år.', '{靴|くつ}がなじむ（gå in）と、{柔|やわ}らかく{楽|らく}になります。')])
conv = ('Ni pratar om kvalitet på kläder och om att köpa kläder.',
 ['Hur ofta köper du nya kläder?', 'Hur ser du att en tröja eller en jacka har god kvalitet?',
  'Skulle du köpa något med en liten skavank om det var billigare?', 'Har du något plagg av silke eller något annat lyxigt material?'])
v4(18, 'silke-och-kvalitet-pa-klader', 'Silke och kvalitet på kläder', 'シルクと{服|ふく}の{品質|ひんしつ}',
   'Lär dig prata om kvalitet på kläder: vad som håller länge, vad som är ett fel och var silke kommer ifrån.',
   '{服|ふく}の{品質|ひんしつ}について、{長持|ながも}ちするもの、{欠点|けってん}、シルクがどこから{来|く}るかなどを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kläder', 'kvalitet'])
