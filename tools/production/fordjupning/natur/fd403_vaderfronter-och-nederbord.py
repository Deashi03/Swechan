import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.luftmassa.1', explanation={'sv': 'En luftmassa kan vara tusentals kilometer bred. Den får sin temperatur och fuktighet från platsen där den bildas: luft från Arktis är kall och torr, och luft från Atlanten är mild och fuktig. När två olika luftmassor möts blir det en tydlig gräns, och där ändras vädret.',
  'ja': '「luftmassa（{気団|きだん}）」は{幅|はば}が{何千|なんぜん}キロメートルにもなることがあります。できた{場所|ばしょ}によって{温度|おんど}や{湿度|しつど}が{決|き}まり、{北極|ほっきょく}からの{空気|くうき}は{冷|つめ}たく{乾|かわ}いていて、{大西洋|たいせいよう}からの{空気|くうき}は{穏|おだ}やかで{湿|しめ}っています。{性質|せいしつ}のちがう{二|ふた}つの{気団|きだん}が{出会|であ}うと、はっきりした{境目|さかいめ}ができ、そこで{天気|てんき}が{変|か}わります。'})
fix('s.front.1', examples=[
 {'sv': 'Soldaterna stod i en front som var flera hundra meter bred.', 'ja': '{兵士|へいし}たちは、{幅|はば}{何百|なんびゃく}メートルにも{及|およ}ぶ{正面|しょうめん}をつくって{立|た}っていました。'},
 {'sv': 'Fiendens front var mycket bred.', 'ja': '{敵|てき}の{前線|ぜんせん}はとても{広|ひろ}かったです。'}])
reading = ('När luftmassor möts', [
 'Vädret i Sverige ändras ofta, och en viktig orsak är att olika luftmassor möts över landet. En luftmassa är en mycket stor mängd luft med ungefär samma temperatur och fuktighet. Kalluft kommer ofta från Arktis i norr, och varmluft kommer från söder eller från Atlanten i väster.',
 'Gränsen mellan två luftmassor kallas en front. Luften blandas inte så lätt, och därför ändras vädret när en front passerar. På en väderkarta ritas fronterna som linjer. En varmfront är en röd linje med halvcirklar. Där glider varm luft långsamt upp över den kalla luften, och det blir ofta regn som håller på länge. Efter fronten blir det varmare.',
 'En kallfront är en blå linje med trekanter. Den kalla luften är tyngre och tränger sig in under den varma luften. Då kan det bli kraftiga skurar och stark vind, men efter fronten blir det ofta klart och kallare.',
 'Fronterna förklarar också varför nederbörden är olika i olika delar av landet. De flesta fronter kommer från väster, och när den fuktiga luften når fjällen tvingas den uppåt och ger regn och snö. Därför är västra Sverige och fjällen mer nederbördsrika än östra Sverige. Årsnederbörden är på många ställen mellan 500 och 800 millimeter, men på Öland och Gotland är den lägre.',
 'Ibland kommer det inga fronter alls på flera veckor. Ett stort högtryck kan ligga kvar över landet, och då blir det en torrperiod. Under sådana somrar har SMHI uppmätt över 30 grader på många platser, och marken och gräset blir torra.'],
 [ch('q1', 'detail', 'Hur ritas en varmfront på en väderkarta?', ['Som en röd linje med halvcirklar', 'Som en blå linje med trekanter', 'Som en grön linje', 'Som en blå linje med halvcirklar'],
     'En varmfront är en röd linje med halvcirklar.', '{温暖前線|おんだんぜんせん}は、{半円|はんえん}のついた{赤|あか}い{線|せん}で{描|か}かれます。'),
  tf('q2', 'detail', 'Efter en varmfront blir det oftast kallare.', False,
     'Efter fronten blir det varmare.', '{温暖前線|おんだんぜんせん}が{通|とお}ったあとは、{暖|あたた}かくなります。'),
  ch('q3', 'inference', 'Varför är västra Sverige mer nederbördsrikt än östra?', ['Fuktig luft från väster ger regn när den når fjällen', 'Det är varmare i väster', 'Det finns fler sjöar i väster', 'Kalluft från Arktis ger mest regn i väster'],
     'De flesta fronter kommer från väster, och när den fuktiga luften når fjällen tvingas den uppåt och ger regn och snö.', '{前線|ぜんせん}の{多|おお}くは{西|にし}から{来|き}て、{湿|しめ}った{空気|くうき}が{山|やま}にぶつかって{上|のぼ}り、{雨|あめ}や{雪|ゆき}を{降|ふ}らせるからです。'),
  ch('q4', 'usage', 'Vad kallas en tid med mycket lite regn?', ['En torrperiod', 'En årsnederbörd', 'En luftmassa', 'En varmfront'],
     'Ett stort högtryck kan ligga kvar över landet, och då blir det en torrperiod.', '{大|おお}きな{高気圧|こうきあつ}がとどまると、{雨|あめ}の{少|すく}ない{乾燥期|かんそうき}になります。'),
  tf('q5', 'detail', 'Kall luft är tyngre än varm luft.', True,
     'Den kalla luften är tyngre och tränger sig in under den varma luften.', '{冷|つめ}たい{空気|くうき}は{重|おも}く、{暖|あたた}かい{空気|くうき}の{下|した}にもぐり{込|こ}みます。')])
conv = ('Ni pratar om väder och väderprognoser.',
 ['Brukar du titta på väderkartor? Vad tittar du mest på?', 'Hur skiljer sig vädret i Sverige från vädret där du kommer ifrån?',
  'Har du varit med om en lång torrperiod eller en mycket regnig period?', 'Vilken årstid tycker du har det bästa vädret i Sverige?'])
fd(403, 'vaderfronter-och-nederbord', 'Väderfronter och nederbörd', '{前線|ぜんせん}と{降水|こうすい}',
   'Lär dig förklara vad som händer när varm och kall luft möts och varför det regnar mer i vissa delar av Sverige än i andra.',
   '{暖|あたた}かい{空気|くうき}と{冷|つめ}たい{空気|くうき}が{出会|であ}うと{何|なに}が{起|お}こるか、そしてスウェーデンのある{地域|ちいき}でほかより{雨|あめ}が{多|おお}いのはなぜかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'])
