import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Fisk från hav och sjö', [
 'Sverige har en lång kust och många sjöar. Därför äter svenskar mycket fisk. Lax och torsk kommer från havet. I sjöarna kan man fiska abborre.',
 'Aiko och Erik åker till västkusten. I hamnen säljer man skaldjur: räkor, musslor och hummer. – Hummer är för dyrt, säger Erik. De köper ett kilo räkor och skalar dem på en sten i solen.',
 'På ostkusten vid Östersjön äter man strömming. Den är en sorts sill, men mindre. – Stekt strömming är min mormors bästa mat, säger Erik.',
 'På kvällen äter de ute. Där finns rökt lax, gravad lax och inlagd sill. Aiko väljer makrill som har grillats. – I Japan äter vi mycket rå fisk, säger hon. Erik berättar om kräftor, som svenskar äter i augusti.',
 'Hemma igen har de inte tid att laga mat. – Fiskpinnar! säger Erik. Det tycker nästan alla svenska barn om.'],
 [ch('q1', 'detail', 'Varför äter svenskar mycket fisk, enligt texten?', ['Sverige har en lång kust och många sjöar.', 'Fisk är billigare än bröd.', 'Det finns inget kött.', 'Det är en ny vana.'],
     'Sverige har en lång kust och många sjöar.', 'スウェーデンには{長|なが}い{海岸|かいがん}と{多|おお}くの{湖|みずうみ}があるからです。'),
  ch('q2', 'detail', 'Vad köper de i hamnen?', ['Räkor', 'Hummer', 'Musslor', 'Lax'],
     'De köper ett kilo räkor och skalar dem på en sten i solen.', 'エビを1キロ{買|か}って、{日|ひ}なたの{石|いし}の{上|うえ}で{殻|から}をむきます。'),
  ch('q3', 'usage', 'Vilket av de här djuren är ett skaldjur?', ['Hummer', 'Torsk', 'Abborre', 'Makrill'],
     'I hamnen säljer man skaldjur: räkor, musslor och hummer.', 'ロブスターは{殻|から}のある{甲殻類|こうかくるい}です。タラ、パーチ、サバは{魚|さかな}です。'),
  tf('q4', 'inference', 'Erik tycker att hummer kostar för mycket.', True,
     '– Hummer är för dyrt, säger Erik.', 'エリックはロブスターは{高|たか}すぎると{言|い}っています。'),
  tf('q5', 'detail', 'De lagar en stor fiskmiddag när de kommer hem.', False,
     'Hemma igen har de inte tid att laga mat.', '{家|いえ}に{帰|かえ}ると{料理|りょうり}をする{時間|じかん}がないので、フィッシュスティックを{食|た}べます。')])
conv = ('Ni pratar om fisk och skaldjur: vilka arter som är vanliga i Japan och i Sverige, hur man lagar dem, och svenska traditioner som sill och kräftor.',
 ['Vilken fisk äter du oftast?', 'Vad tycker du om svensk sill eller gravad lax?',
  'Äter man rå fisk i Sverige? Varför inte så ofta, tror du?', 'Har du fiskat själv någon gång?'])
vd(104, 'fiskarter-och-skaldjur', 'Fiskarter och skaldjur', '{魚|さかな}の{種類|しゅるい}と{魚介類|ぎょかいるい}',
   'Lär dig känna igen vanliga fiskar och skaldjur i Sverige och prata om var de kommer ifrån och hur man äter dem.',
   'スウェーデンでよく{食|た}べる{魚|さかな}や{魚介類|ぎょかいるい}がわかり、どこでとれるか、どう{食|た}べるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'fisk'])
