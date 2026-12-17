import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När vädret slår om', [
 'Ett väderomslag är när vädret plötsligt ändras mycket. På morgonen kan det vara milt och grått, och på eftermiddagen kallt, klart och blåsigt. Den vanligaste orsaken i Sverige är en kallfront.',
 'Vid en kallfront kommer kall luft, som är tyngre än varm luft. Den tränger undan den varma luften och tvingar upp den snabbt. Då bildas höga, mörka moln. Det blir kraftiga skurar, ibland åska, och vinden blir byig: den kommer i hårda stötar och blir sedan lugnare en stund. När fronten har passerat kommer ett temperaturfall, ofta på flera grader under bara någon timme.',
 'En kallfront rör sig oftast snabbare än en varmfront. Till slut når den fram till varmfronten, och den varma luften mellan dem lyfts upp från marken. Den nya fronten kallas en ocklusion. På väderkartan ritas den som en lila linje, och den ger moln och regn.',
 'Hur hårt det blåser mäter man i meter per sekund. Till sjöss talar man om kuling när vinden är mellan 14 och 24 meter per sekund. Då kan det vara farligt att åka ut med en liten båt. Den allra hårdaste vinden, 33 meter per sekund eller mer, kallas orkan. I Sverige är orkan ovanligt, men det händer vid kusterna och högt uppe på fjället.',
 'I januari 2005 drog stormen Gudrun in över södra Sverige. Ovädret var så kraftigt att miljontals träd föll, och många hus var utan el i flera veckor. Forskare tror att det kommer att bli mer extremväder när klimatet blir varmare, till exempel fler perioder av stark hetta och mer regn på kort tid.'],
 [ch('q1', 'detail', 'Vad händer med temperaturen när en kallfront har passerat?', ['Den sjunker', 'Den stiger', 'Den är densamma', 'Den stiger först och sjunker sedan'],
     'När fronten har passerat kommer ett temperaturfall, ofta på flera grader under bara någon timme.', '{寒冷前線|かんれいぜんせん}が{通|とお}ったあと、{気温|きおん}が{下|さ}がります。'),
  ch('q2', 'usage', 'Vad betyder det att vinden är byig?', ['Den kommer i hårda stötar', 'Den blåser jämnt hela dagen', 'Den kommer från havet', 'Den är mycket varm'],
     'Det blir kraftiga skurar, ibland åska, och vinden blir byig: den kommer i hårda stötar och blir sedan lugnare en stund.', '「byig」な{風|かぜ}は、{強|つよ}い{突風|とっぷう}が{吹|ふ}いて、そのあとしばらく{弱|よわ}くなります。'),
  tf('q3', 'detail', 'En ocklusion bildas när en kallfront når fram till en varmfront.', True,
     'Till slut når den fram till varmfronten, och den varma luften mellan dem lyfts upp från marken.', '{寒冷前線|かんれいぜんせん}が{温暖前線|おんだんぜんせん}に{追|お}いつくと、{閉塞前線|へいそくぜんせん}ができます。'),
  tf('q4', 'detail', 'Kuling är en hårdare vind än orkan.', False,
     'Den allra hårdaste vinden, 33 meter per sekund eller mer, kallas orkan.', 'いちばん{強|つよ}い{風|かぜ}は「orkan」で、「kuling」はそれより{弱|よわ}い{風|かぜ}です。'),
  ch('q5', 'inference', 'Varför kan det bli mer extremväder i framtiden, enligt texten?', ['Klimatet blir varmare', 'Det blir fler kallfronter', 'Skogarna blir större', 'Vinden mäts på ett nytt sätt'],
     'Forskare tror att det kommer att bli mer extremväder när klimatet blir varmare, till exempel fler perioder av stark hetta och mer regn på kort tid.', '{研究者|けんきゅうしゃ}は、{気候|きこう}が{暖|あたた}かくなると{異常気象|いじょうきしょう}が{増|ふ}えると{考|かんが}えています。')])
conv = ('Ni pratar om stormar och oväder.',
 ['Har du varit med om en storm eller en tyfon? Vad hände?', 'Hur förbereder man sig för ett oväder i Japan och i Sverige?',
  'Har du märkt ett plötsligt väderomslag någon gång? Hur kändes det?', 'Tror du att extremväder blir vanligare där du bor?'])
fd(406, 'kallfronter-och-harda-vindar', 'Kallfronter och hårda vindar', '{寒冷前線|かんれいぜんせん}と{強|つよ}い{風|かぜ}',
   'Lär dig förklara vad som händer när en kallfront passerar och hur man beskriver hårda vindar och oväder.',
   '{寒冷前線|かんれいぜんせん}が{通|とお}るときに{何|なに}が{起|お}こるかを{説明|せつめい}し、{強|つよ}い{風|かぜ}や{悪天候|あくてんこう}を{言|い}い{表|あらわ}せるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'])
