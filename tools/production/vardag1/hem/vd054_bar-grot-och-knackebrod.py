import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.pressa.1', examples=[{'sv': 'Erik pressar frukt till saft.', 'ja': 'エリックは{果物|くだもの}をしぼってジュースにします。'}], frame={'complement': 'frukten'})
reading = ('En helg med bär', [
 'En lördag i augusti går Anna och hennes vän Kenji till skogen. De letar efter blåbär och lingon och hittar mycket. Kenji har aldrig smakat lingon förut. – De är ju sura! säger han.',
 'Hemma i Annas trädgård växer också hallon. De är söta och mjuka, och Kenji äter dem direkt i trädgården.',
 'På söndagsmorgonen kokar Anna gröt. Hon har blåbär på sin gröt, och Kenji vill ha lingon. Hon pressar också några äpplen och gör saft. Kenji tar lite flingor med mjölk också.',
 'Efter frukosten tittar de i köksskåpet. Där finns ris, pasta och knäckebröd. – Knäckebröd håller länge, säger Anna. Det finns i nästan alla svenska hem.',
 'Till middag kokar Anna potatis med dill och steker fisk. Kenji lagar ris. – Ris är det viktigaste i ett japanskt kök, säger han.'],
 [ch('q1', 'detail', 'Vad hittar Anna och Kenji i skogen?', ['Blåbär och lingon', 'Hallon och blåbär', 'Bara lingon', 'Hallon och lingon'],
     'De letar efter blåbär och lingon och hittar mycket.', '{森|もり}でブルーベリーとコケモモをたくさん{見|み}つけます。'),
  tf('q2', 'usage', 'Kenji tycker att lingon är söta.', False,
     'De är ju sura!', 'ケンジはコケモモが{酸|す}っぱいと{言|い}っています。'),
  ch('q3', 'detail', 'Vad har Anna på sin gröt?', ['Blåbär', 'Lingon', 'Hallon', 'Mjölk'],
     'Hon har blåbär på sin gröt, och Kenji vill ha lingon.', 'アンナはおかゆにブルーベリーを、ケンジはコケモモをのせます。'),
  ch('q4', 'detail', 'Vad säger Anna om knäckebröd?', ['Det håller länge.', 'Det är nytt i Sverige.', 'Det är dyrt.', 'Man äter det bara till fisk.'],
     'Knäckebröd håller länge, säger Anna.', 'クネッケは{長|なが}く{保存|ほぞん}できるとアンナは{言|い}います。'),
  tf('q5', 'inference', 'Kenji tycker om hallonen.', True,
     'De är söta och mjuka, och Kenji äter dem direkt i trädgården.', 'ケンジはラズベリーを{庭|にわ}でそのまま{摘|つ}んで{食|た}べています。')])
conv = ('Ni pratar om bär, frukost och vad man har hemma i skafferiet i Sverige och i Japan.',
 ['Vad äter du till frukost?', 'Har du plockat bär i skogen? Vilka?',
  'Vad har du alltid hemma i skafferiet?', 'Har du smakat knäckebröd eller lingon? Vad tyckte du?'])
vd(54, 'bar-grot-och-knackebrod', 'Bär, gröt och knäckebröd', 'ベリー、おかゆ、クネッケ',
   'Lär dig prata om bär från skogen, vad du äter till frukost och vad du har hemma i skafferiet.',
   '{森|もり}のベリー、{朝|あさ}ごはんに{食|た}べるもの、{家|いえ}の{食料|しょくりょう}{棚|だな}にあるものについて{話|はな}せるようになります。',
   'A2', reading, conv, tags=['mat'])
