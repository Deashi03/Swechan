import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Det står ”smoking” på inbjudan', [
 'På lördag ska Anna och Per gå på Karins bröllop. På inbjudan står det ”smoking”. – Det betyder att det är mycket fint, säger Anna. Per har ingen smoking, så han hyr en.',
 'På lördag morgon vaknar Anna tidigt. Hon går runt i nattlinne en stund. Sedan dricker hon kaffe, klär på sig och går till frisören.',
 'På eftermiddagen är det dags att byta om. Per tar på sig den vita skjortan och stoppar in den i byxorna. Till smokingen ska han ha en svart fluga, inte en vanlig slips.',
 'Men flugan är svår. – Jag kan bara knyta en slips, säger han efter tio minuter. Anna skrattar och hjälper honom.',
 'På bröllopet har många gäster mörka kostymer och långa klänningar. Karins mormor har folkdräkt från Dalarna, med en röd kjol och en vit blus. Alla tycker att hon är finast.',
 'Sent på natten kommer de hem. Per klär av sig och lägger smokingen på en stol. – Den ska tillbaka i morgon, säger han trött.',
 ], [
  ch('q1', 'detail', 'Varför hyr Per en smoking?', ['Han har ingen egen.', 'Hans egen är för liten.', 'Anna vill det.', 'Den är billig.'],
     'Per har ingen smoking, så han hyr en.', 'ペールはタキシードを{持|も}っていないので、{借|か}ります。'),
  ch('q2', 'usage', 'Vad ska Per ha vid halsen till smokingen?', ['En svart fluga', 'En röd slips', 'En vit slips', 'Ingenting'],
     'Till smokingen ska han ha en svart fluga, inte en vanlig slips.', 'タキシードには、ふつうのネクタイではなく{黒|くろ}い{蝶|ちょう}ネクタイをします。'),
  tf('q3', 'detail', 'Per kan knyta flugan själv.', False,
     'Jag kan bara knyta en slips, säger han efter tio minuter.', 'ペールはネクタイしか{結|むす}べないので、アンナが{手伝|てつだ}います。'),
  ch('q4', 'detail', 'Vad har Karins mormor på sig?', ['Folkdräkt', 'En lång klänning', 'En mörk kostym', 'Nattlinne'],
     'Karins mormor har folkdräkt från Dalarna, med en röd kjol och en vit blus.', 'カリンのおばあさんは、ダーラナ{地方|ちほう}の{民族衣装|みんぞくいしょう}を{着|き}ています。'),
  tf('q5', 'inference', 'Per äger inte smokingen.', True,
     'Den ska tillbaka i morgon, säger han trött.', 'タキシードは{借|か}りたものなので、{明日|あした}{返|かえ}さなければなりません。'),
 ])
conv = ('Du är bjuden på en fin fest och måste välja kläder.',
 ['Vad har du på dig när du går på en fin fest?', 'Kan du knyta en slips?', 'Har du sett någon i folkdräkt? När?', 'Vad har man på sig på ett bröllop i Japan?'])
v2(183, 'kla-sig-fint-till-fest', 'Klä sig fint till fest', 'パーティーのために{正装|せいそう}する',
   'Lär dig förstå vad det står på en inbjudan, prata om vad du har på dig och berätta hur du gör dig i ordning inför en fin fest.',
   '{招待状|しょうたいじょう}の{服装|ふくそう}の{指定|してい}を{理解|りかい}し、{着|き}る{服|ふく}について{話|はな}し、{格式|かくしき}の{高|たか}いパーティーの{準備|じゅんび}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kläder', 'fest', 'bröllop'])
