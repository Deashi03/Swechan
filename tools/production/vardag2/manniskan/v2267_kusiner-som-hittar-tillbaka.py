import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Anna och Maja', [
 'Anna och hennes kusin Maja växte upp nära varandra och var nästan som systrar. Som barn fick de dela rum, och Anna ärvde alla Majas gamla kläder.',
 'Sedan flyttade Maja till Göteborg för att studera. Kontakten glesnade, och efter några år hade de bara sporadisk kontakt. De skickade ett sms på födelsedagar, men det var långt mellan gångerna.',
 'En dag i våras fick Maja ett brev. Anna och Johan skulle gifta sig! Maja blev glad men också lite ledsen. – Hur kunde vi tappa kontakten så? tänkte hon.',
 'På bröllopet satt Maja längst fram. När Anna och Johan dansade brudvalsen grät hon av glädje. Senare på kvällen berättade Anna att de skulle ta ett dubbelnamn, med både hennes och Johans efternamn.',
 'Ett år senare fick Anna och Johan en dotter. De valde att uppkalla henne efter kusinernas mormor Ingrid. – Att du kom till bröllopet betydde mycket för mig, sa Anna till Maja. Nu ses kusinerna minst en gång i månaden.'],
 [ch('q1', 'detail', 'Vad fick Anna av Maja när de var barn?', ['Majas gamla kläder', 'Majas rum', 'Majas cykel', 'Ett brev'],
     'Som barn fick de dela rum, och Anna ärvde alla Majas gamla kläder.', '{子|こ}どものころ、アンナはマイヤの{古|ふる}い{服|ふく}を{全部|ぜんぶ}お{下|さ}がりでもらいました。'),
  ch('q2', 'usage', 'Vad betyder det att kontakten glesnade?', ['De hördes mer sällan', 'De bråkade', 'De träffades oftare', 'De flyttade ihop'],
     'Kontakten glesnade, och efter några år hade de bara sporadisk kontakt.', '{連絡|れんらく}が{間遠|まどお}になり、たまにしか{連絡|れんらく}を{取|と}らなくなりました。'),
  tf('q3', 'detail', 'Maja kom inte till bröllopet.', False,
     'När Anna och Johan dansade brudvalsen grät hon av glädje.', 'マイヤは{結婚式|けっこんしき}に{来|き}て、ファーストダンスを{見|み}て{泣|な}きました。'),
  ch('q4', 'usage', 'Varför fick dottern namnet Ingrid?', ['Hon uppkallades efter kusinernas mormor', 'Det var Johans favoritnamn', 'Maja valde namnet', 'Det är ett dubbelnamn'],
     'De valde att uppkalla henne efter kusinernas mormor Ingrid.', 'いとこたちの{祖母|そぼ}イングリッドにちなんで{名|な}づけられました。'),
  tf('q5', 'inference', 'Anna blev glad att Maja kom till bröllopet.', True,
     '– Att du kom till bröllopet betydde mycket för mig, sa Anna till Maja.', 'アンナにとって、マイヤが{来|き}てくれたことは{大|おお}きな{意味|いみ}がありました。'),
 ])
conv = ('Ni pratar om släkt, kontakt och viktiga händelser i livet.',
 ['Har du någon gång tappat kontakten med en släkting eller vän?', 'Delade du rum med någon när du var barn?',
  'Är du uppkallad efter någon?', 'Vad tycker du om dubbelnamn?'])
v2(267, 'kusiner-som-hittar-tillbaka', 'Kusiner som hittar tillbaka', '{再|ふたた}び{近|ちか}づくいとこ',
   'Lär dig prata om hur kontakten med släkt kan bli sämre och bättre igen, och om bröllop och namn.',
   '{親戚|しんせき}との{関係|かんけい}が{遠|とお}くなったり{近|ちか}くなったりすることや、{結婚式|けっこんしき}と{名前|なまえ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['relationer', 'familj', 'släkt'])
