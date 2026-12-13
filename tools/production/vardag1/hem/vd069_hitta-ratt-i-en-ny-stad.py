import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett besök i Malmö', [
 'Takeshi ska hälsa på sin vän Nils i Malmö. Nils bor i södra delen av stan. Han skickar en vägbeskrivning: ”Ta buss 5 från centrum och gå av vid parken.”',
 'Takeshi kommer fram till en hållplats. På en stor karta står det ”Du är här”. Han ser att parken ligger söder om hållplatsen. Han öppnar också kartappen i mobilen.',
 'På kvällen går de till en fest i norra Malmö. Festen är hos en kompis till Nils. Hon bor norr om centrum, nära havet.',
 'Klockan är mycket när de ska åka hem. – Sista bussen har redan gått, säger Nils. Men det är lördag, och då går det nattbussar.',
 'De tittar i appen. På helgen är det helgtrafik, och nattbussen går en gång i timmen. De får vänta i fyrtio minuter, men till sist kommer de hem.'],
 [ch('q1', 'detail', 'Var bor Nils?', ['I södra delen av Malmö', 'I norra Malmö', 'Mitt i centrum', 'Nära havet'],
     'Nils bor i södra delen av stan.', 'ニルスはマルメの{南部|なんぶ}に{住|す}んでいます。'),
  ch('q2', 'usage', 'Vad visar ”Du är här” på kartan?', ['Var man står just nu', 'Var bussen går', 'Var Nils bor', 'Var festen är'],
     'På en stor karta står det ”Du är här”.', '「Du är här（{現在地|げんざいち}）」は、{地図|ちず}の{上|うえ}で{今|いま}{自分|じぶん}がいる{場所|ばしょ}を{示|しめ}します。'),
  tf('q3', 'detail', 'Festen är söder om centrum.', False,
     'Hon bor norr om centrum, nära havet.', 'パーティーは{中心部|ちゅうしんぶ}の{北|きた}、{海|うみ}の{近|ちか}くです。'),
  ch('q4', 'detail', 'Varför kan de inte ta en vanlig buss hem?', ['Sista bussen har redan gått.', 'Det regnar.', 'Bussen är full.', 'De har inga pengar.'],
     'Sista bussen har redan gått, säger Nils.', '{終|しゅう}バスがもう{出|で}てしまったからです。'),
  tf('q5', 'inference', 'Nils menar att det inte går nattbussar alla dagar.', True,
     'Men det är lördag, och då går det nattbussar.', '「{土曜日|どようび}だから{深夜|しんや}バスがある」と{言|い}っているので、{毎日|まいにち}{走|はし}っているわけではないと{考|かんが}えられます。')])
conv = ('Ni pratar om att hitta rätt i en stad som man inte känner och om att åka hem sent på kvällen.',
 ['Använder du kartappen eller frågar du någon om vägen?', 'Har du gått vilse i en ny stad? Vad hände?',
  'Hur kommer man hem sent på natten där du bor?', 'Ge en vägbeskrivning från ditt hem till en affär.'])
vd(69, 'kartor-och-orientering', 'Hitta rätt i en ny stad', '{知|し}らない{町|まち}で{道|みち}を{見|み}つける',
   'Lär dig följa en vägbeskrivning, säga var något ligger på kartan och planera hur du kommer hem sent på kvällen.',
   '{道順|みちじゅん}の{説明|せつめい}に{従|したが}い、{地図|ちず}で{場所|ばしょ}がどこにあるかを{言|い}い、{夜遅|よるおそ}くに{帰|かえ}る{方法|ほうほう}を{考|かんが}えられるようになります。',
   'A2', reading, conv, tags=['resor', 'kollektivtrafik'])
