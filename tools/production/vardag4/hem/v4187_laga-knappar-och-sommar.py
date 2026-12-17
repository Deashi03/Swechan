import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En knapp och en söm', [
 'En knapp på Eriks kavaj hänger löst, och på morgonen lossnar den helt. Sömmen i Leos byxor har också gått upp.',
 '”Nu lär ni er att sy”, säger farmor och hämtar sin sylåda.',
 'Först väljer hon en sytråd i samma färg som kavajen. Leo får trä på tråden, men nålsögat är så litet. Till slut går det. Sedan gör farmor en knut i änden.',
 'Erik ska sy i knappen. Han hittar en reservknapp på insidan av kavajen. Han syr några stygn genom knapphålen och använder en fingerborg.',
 '”Fäst tråden ordentligt och klipp av den nära knappen”, säger farmor.',
 'Leo syr fast tyget för hand där sömmen har gått upp. Det blir ingen fin handsöm, men den håller. ”Nu kan ni klara er själva”, säger farmor.'],
 [ch('q1', 'detail', 'Vad har hänt med Leos byxor?', ['Sömmen har gått upp.', 'En knapp har lossnat.', 'De har krympt.', 'De har fått en fläck.'],
     'Sömmen i Leos byxor har också gått upp.', 'レオのズボンは{縫|ぬ}い{目|め}がほつれて{開|ひら}いてしまいました。'),
  ch('q2', 'detail', 'Varför är det svårt för Leo att trä på tråden?', ['Nålsögat är så litet.', 'Tråden är för tjock.', 'Han har ingen nål.', 'Det är mörkt.'],
     'Leo får trä på tråden, men nålsögat är så litet.', '{針穴|はりあな}がとても{小|ちい}さいので、レオはなかなか{糸|いと}を{通|とお}せません。'),
  ch('q3', 'usage', 'Vad är en reservknapp?', ['En extra knapp som följer med plagget', 'En knapp som hänger löst', 'En stor knapp på en kavaj', 'En knapp av metall'],
     'Han hittar en reservknapp på insidan av kavajen.', '「reservknapp」は{服|ふく}についてくる{予備|よび}のボタンです。エリックのジャケットでは{内側|うちがわ}についていました。'),
  ch('q4', 'detail', 'Vad ska man göra med tråden till sist?', ['Fästa den och klippa av den', 'Göra en knut och dra', 'Trä på den igen', 'Tvätta den'],
     '”Fäst tråden ordentligt och klipp av den nära knappen”, säger farmor.', '{最後|さいご}に{糸|いと}をしっかり{留|と}めて、ボタンの{近|ちか}くで{切|き}ります。'),
  tf('q5', 'inference', 'Leos söm är perfekt.', False,
     'Det blir ingen fin handsöm, men den håller.', 'レオの{手縫|てぬ}いはきれいではありませんが、ちゃんともちます。')])
conv = ('Ni pratar om att sy i knappar och laga sömmar själv.',
 ['Kan du sy i en knapp?', 'Vem lärde dig att sy?', 'Har du en sylåda hemma?', 'Lär man sig sy i skolan i Japan?'])
v4(187, 'laga-knappar-och-sommar', 'Laga knappar och sömmar', 'ボタンつけと{縫|ぬ}い{目|め}の{修理|しゅうり}',
   'Lär dig berätta hur du syr i en knapp och lagar en söm som har gått upp.',
   'ボタンのつけ{方|かた}や、ほつれた{縫|ぬ}い{目|め}の{直|なお}し{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kläder', 'hemmet'])
