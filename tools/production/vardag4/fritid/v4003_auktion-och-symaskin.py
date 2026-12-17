import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.sprätta-upp.1', frame={'subject': 'Han', 'complement': 'sömmen'})
reading = ('Karins gamla symaskin', [
 'I lördags var Karin på en auktion på en gård utanför byn. Där fanns möbler, lampor och lådor med böcker. Karin ville bara titta, men sedan såg hon en gammal symaskin.',
 'Ingen annan ville ha den. Karin lade ett bud på 200 kronor och ropade in maskinen. – Du gjorde en bra affär, sa mannen bredvid henne. – Den fungerar säkert i tjugo år till.',
 'Hemma ställde hon maskinen vid fönstret och började öva. Först sydde hon en raksöm på en gammal handduk. Sedan sydde hon sicksack längs kanten, så att tyget inte skulle gå sönder.',
 'Sedan tog hon fram ett par byxor som var för små. Hon sprättade upp sömmen på sidan och tittade på insidan. Där fanns lite sömsmån, så byxorna kunde göras lite större.',
 'Fönstret stod öppet, och ute i trädgården kvittrade fåglarna. Plötsligt hörde Karin ett läte som hon inte kände igen. Hon stängde av maskinen och lyssnade. ”Nästa gång köper jag en bok om fåglar”, tänkte hon.'],
 [ch('q1', 'detail', 'Hur mycket betalade Karin för symaskinen?', ['200 kronor', '20 kronor', '2 000 kronor', 'Ingenting'],
     'Karin lade ett bud på 200 kronor och ropade in maskinen.', 'カリンは200クローナで{入札|にゅうさつ}し、ミシンを{競|せ}り{落|お}としました。'),
  tf('q2', 'detail', 'Karin åkte till auktionen för att köpa en symaskin.', False,
     'Karin ville bara titta, men sedan såg hon en gammal symaskin.', 'カリンは{見|み}るだけのつもりでしたが、{古|ふる}いミシンを{見|み}つけました。'),
  ch('q3', 'usage', 'Vad menar mannen med ”Du gjorde en bra affär”?', ['Hon fick något bra för lite pengar.', 'Hon sålde något dyrt.', 'Hon öppnade en ny affär.', 'Hon betalade för mycket.'],
     '– Du gjorde en bra affär, sa mannen bredvid henne.', '「göra en bra affär」は{得|とく}な{買|か}い{物|もの}をすることです。{安|やす}い{値段|ねだん}で{長|なが}く{使|つか}えるミシンを{買|か}ったという{意味|いみ}です。'),
  tf('q4', 'inference', 'Karin kan göra byxorna större.', True,
     'Där fanns lite sömsmån, så byxorna kunde göras lite större.', '{縫|ぬ}い{代|しろ}が{少|すこ}し{残|のこ}っているので、ズボンを{大|おお}きくすることができます。'),
  ch('q5', 'inference', 'Varför vill Karin köpa en bok om fåglar?', ['Hon vill veta vilken fågel hon hörde.', 'Hon vill sy en fågel.', 'Hon vill sälja boken på auktion.', 'Hon tycker inte om fåglar.'],
     'Plötsligt hörde Karin ett läte som hon inte kände igen.', '{知|し}らない{鳴|な}き{声|ごえ}が{聞|き}こえたので、どの{鳥|とり}か{知|し}りたいのです。')])
conv = ('Ni pratar om att köpa begagnat och om att sy och laga kläder.',
 ['Har du varit på en auktion eller köpt något på en nätauktion?', 'När gjorde du en bra affär senast?',
  'Kan du sy? Vad har du sytt eller lagat?', 'Vilka fåglar hör du där du bor?'])
v4(3, 'auktion-och-symaskin', 'Auktion och symaskin', 'オークションとミシン',
   'Lär dig berätta om att köpa något på auktion, om att sy och laga kläder och om fåglarnas ljud.',
   'オークションで{物|もの}を{買|か}うこと、{服|ふく}を{縫|ぬ}ったり{直|なお}したりすること、{鳥|とり}の{鳴|な}き{声|ごえ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'sömnad'])
