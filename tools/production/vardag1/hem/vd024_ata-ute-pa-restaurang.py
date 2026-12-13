import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ledig.1', defJa='{席|せき}や{場所|ばしょ}について：{誰|だれ}も{使|つか}っていない。')
fix('s.beställa.1', frame={'subject': 'Han', 'complement': 'fisk'})
fix('s.beställning.1', examples=[{'sv': 'Vår beställning kom efter tio minuter.', 'ja': '{注文|ちゅうもん}した{料理|りょうり}は10{分|ぷん}{後|ご}に{来|き}ました。'}])
reading = ('En middag ute', [
 'Kenji och Sara har varit gifta i fem år. De vill fira med en middag ute. På måndag ringer Kenji till en restaurang i centrum och bokar ett bord för två på lördag klockan sju.',
 'På lördag kommer de till restaurangen. – Hej, vi har en bokning i namnet Kenji, säger han. – Ja, precis. Vill ni sitta vid fönstret? Det bordet är ledigt.',
 'De får menyn och läser länge. Sara beställer fisk med potatis, och Kenji beställer en soppa och kött. Efter en kvart kommer deras beställning.',
 'Soppan är god, men köttet är kallt. Kenji tycker inte om att klaga, men Sara säger: – Det är okej att säga till. Kenji säger det till personalen, och han får ett nytt, varmt kött direkt.',
 'Efter maten ber de om notan. – Kan vi betala kontant? frågar Sara. – Tyvärr inte, vi tar bara kort som betalning, säger mannen. Det är vanligt i Sverige i dag. Kenji betalar med kort, och de går hem nöjda.'],
 [ch('q1', 'detail', 'När bokar Kenji bordet?', ['På måndag', 'På lördag', 'Samma kväll', 'Ett år innan'],
     'På måndag ringer Kenji till en restaurang i centrum och bokar ett bord för två på lördag klockan sju.', 'ケンジは{月曜日|げつようび}にレストランに{電話|でんわ}して、{土曜日|どようび}の{席|せき}を{予約|よやく}します。'),
  ch('q2', 'usage', 'Bordet vid fönstret är ledigt. Vad betyder det?', ['Ingen har tagit det.', 'Det är gratis.', 'Det är litet.', 'Det är smutsigt.'],
     'Det bordet är ledigt.', '「ledig」は{誰|だれ}も{使|つか}っていない、{空|あ}いているという{意味|いみ}です。'),
  tf('q3', 'detail', 'Kenji klagar på soppan.', False,
     'Soppan är god, men köttet är kallt.', 'スープはおいしかったです。ケンジが{苦情|くじょう}を{言|い}ったのは{冷|つめ}たい{肉|にく}のことです。'),
  ch('q4', 'inference', 'Varför säger Sara att det är okej att säga till?', ['Kenji tycker inte om att klaga.', 'Kenji vill ha mer soppa.', 'Sara vill betala kontant.', 'Maten är för dyr.'],
     'Kenji tycker inte om att klaga, men Sara säger: – Det är okej att säga till.', 'ケンジは{苦情|くじょう}を{言|い}うのが{好|す}きではないので、サラは{言|い}ってもいいと{励|はげ}まします。'),
  tf('q5', 'detail', 'Sara och Kenji betalar kontant.', False,
     '– Tyvärr inte, vi tar bara kort som betalning, säger mannen.', 'その{店|みせ}はカードしか{使|つか}えないので、ケンジはカードで{払|はら}います。')])
conv = ('Ni är på en restaurang: en av er arbetar där, och den andra är gäst som bokar, beställer och betalar.',
 ['Hur bokar du bord på en restaurang?', 'Vad beställer du helst när du äter ute?',
  'Har du någon gång klagat på en restaurang? Vad hände?', 'Betalar du hellre kontant eller med kort? Hur är det i Japan?'])
vd(24, 'ata-ute-pa-restaurang', 'Äta ute på restaurang', 'レストランで{外食|がいしょく}する',
   'Lär dig boka bord, beställa mat, säga till om något är fel och betala på en restaurang.',
   'レストランで{席|せき}を{予約|よやく}し、{料理|りょうり}を{注文|ちゅうもん}し、{問題|もんだい}があれば{伝|つた}え、{支払|しはら}いができるようになります。',
   'B1', reading, conv, tags=['mat', 'restaurang', 'pengar'])
