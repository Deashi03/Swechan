import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.matkasse.1', defSv='En påse med mat och recept som man får hem varje vecka.')
fix('s.matkasse.2', defSv='En påse med mat som man har köpt i affären.')

reading = ('Nya skor till vintern', [
 'Maria har fått ett presentkort till en skoaffär i födelsedagspresent. En lördag åker hon till stan för att använda det.',
 'I affären är det mycket folk. Hon vill fråga om råd, men alla i personalen är upptagna. Hon får vänta på sin tur.',
 'Till slut kommer en ung kille fram. – Jag vill ha varma skor till vintern, säger Maria. – Då kan jag rekommendera de här, säger han. De är varma och håller länge.',
 'Skorna är fina, men de är för små. – Tyvärr har vi inte din storlek just nu, säger han. Men vi kan beställa hem dem till nästa vecka. När de kommer kan vi hålla undan dem i tre dagar.',
 'Maria tycker att det låter bra. Hon lämnar också tillbaka ett par skor som hon köpte förra månaden. De var för hårda. Hon får inga pengar tillbaka, men hon får ett tillgodokvitto.',
 'Killen visar vägen till kassan. På vägen hem läser Maria ett mejl: hennes uppsägning av matkassen har gått igenom. Nu får hon laga sin egen mat igen.',
 ], [
  ch('q1', 'detail', 'Vad har Maria fått i födelsedagspresent?', ['Ett presentkort', 'Ett par skor', 'En matkasse', 'Ett tillgodokvitto'],
     'Maria har fått ett presentkort till en skoaffär i födelsedagspresent.', 'マリアは{誕生日|たんじょうび}プレゼントに{靴屋|くつや}のギフトカードをもらいました。'),
  tf('q2', 'detail', 'Någon i personalen hjälper Maria direkt.', False,
     'Hon får vänta på sin tur.', 'スタッフはみんな{忙|いそが}しく、マリアは{自分|じぶん}の{番|ばん}を{待|ま}たなければなりません。'),
  ch('q3', 'usage', 'Vad betyder det att affären kan hålla undan skorna?', ['De sparar skorna åt Maria en kort tid.', 'De säljer skorna billigare.', 'De skickar skorna hem till Maria.', 'De slänger skorna.'],
     'När de kommer kan vi hålla undan dem i tre dagar.', '「hålla undan」は、ほかの{人|ひと}に{売|う}らないように、{短|みじか}い{間|あいだ}{取|と}っておくことです。'),
  ch('q4', 'detail', 'Vad får Maria när hon lämnar tillbaka de gamla skorna?', ['Ett tillgodokvitto', 'Pengar', 'Ett presentkort', 'Ett par nya skor'],
     'Hon får inga pengar tillbaka, men hon får ett tillgodokvitto.', 'お{金|かね}は{返|かえ}ってきませんが、{店|みせ}で{使|つか}える{預|あず}かり{証|しょう}をもらいます。'),
  tf('q5', 'inference', 'Maria kommer inte att få någon matkasse längre.', True,
     'Nu får hon laga sin egen mat igen.', 'ミールキットの{解約|かいやく}が{済|す}んだので、これからは{自分|じぶん}で{料理|りょうり}をします。'),
 ])
conv = ('Ni pratar om att handla och om att få hjälp i en butik.',
 ['Brukar du fråga personalen om råd när du handlar?', 'Har du lämnat tillbaka något? Fick du pengar eller ett tillgodokvitto?', 'Vad tycker du om presentkort som present?', 'Hur är servicen i butikerna i Japan jämfört med Sverige?'])
v2(84, 'service-i-butiken', 'Service i butiken', '{店|みせ}のサービス',
   'Lär dig be om hjälp i en butik, beställa en vara som inte finns, lämna tillbaka något och förstå vad du får i stället för pengar.',
   '{店|みせ}で{助|たす}けを{求|もと}め、{在庫|ざいこ}のない{商品|しょうひん}を{取|と}り{寄|よ}せてもらい、{返品|へんぴん}をして、お{金|かね}の{代|か}わりに{何|なに}をもらえるかを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['handla', 'butik', 'service'])
