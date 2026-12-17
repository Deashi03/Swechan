import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Hos slaktaren', [
 'Varje fredag går Lars till saluhallen. Där finns en slaktare som han tycker mycket om. Han kan alltid berätta var köttet kommer ifrån.',
 '– Allt vårt nötkött och fläsk kommer från gårdar i närheten, säger slaktaren. Djuren går ute på sommaren, och vi slaktar dem här i landet. Det är bättre för djuren när de inte behöver åka långt.',
 'Lars ska laga middag till sina barnbarn på söndag. De vill ha köttbullar, så han köper ett kilo köttfärs. Till efterrätt ska han baka en kaka i en form i ugnen.',
 'Sedan tittar han på biffarna. De är tjocka och fina, men ganska dyra. – Ta en bit kalv i stället, säger slaktaren. Den är mör och ljus, och i dag är den billigare än vanligt.',
 'Till sist köper Lars två kotletter till sig själv. Dem steker han i kväll, med potatis och sås.',
 'När han går hem är väskan tung. – Nu blir det kött hela helgen, tänker han. På måndag får det bli fisk.',
 ], [
  ch('q1', 'detail', 'Var kommer slaktarens kött ifrån?', ['Från gårdar i närheten', 'Från andra länder', 'Från affären', 'Från havet'],
     '– Allt vårt nötkött och fläsk kommer från gårdar i närheten, säger slaktaren.', '{牛肉|ぎゅうにく}も{豚肉|ぶたにく}も{近|ちか}くの{農場|のうじょう}のものです。'),
  ch('q2', 'detail', 'Vad vill barnbarnen äta?', ['Köttbullar', 'Kotletter', 'Biff', 'Fisk'],
     'De vill ha köttbullar, så han köper ett kilo köttfärs.', '{孫|まご}たちはミートボールを{食|た}べたがっています。'),
  ch('q3', 'usage', 'Vad gör Lars med formen?', ['Han bakar en kaka i den.', 'Han gör köttbullar i den.', 'Han steker biffar i den.', 'Han bär hem köttet i den.'],
     'Till efterrätt ska han baka en kaka i en form i ugnen.', 'ラーシュはデザートに、{型|かた}を{使|つか}ってオーブンでケーキを{焼|や}くつもりです。'),
  tf('q4', 'detail', 'I dag är kalven dyrare än vanligt.', False,
     'Den är mör och ljus, och i dag är den billigare än vanligt.', '{今日|きょう}の{子牛肉|こうしにく}はいつもより{安|やす}いです。'),
  tf('q5', 'inference', 'Lars äter kotletterna själv.', True,
     'Till sist köper Lars två kotletter till sig själv.', 'ラーシュは{自分|じぶん}のためにポークチョップを2{枚|まい}{買|か}います。'),
 ])
conv = ('Ni pratar om kött och om att handla mat hos en slaktare eller i affären.',
 ['Vilket kött äter du oftast?', 'Har du handlat hos en slaktare? Hur var det?', 'Har du ätit svenska köttbullar? Vad tyckte du?', 'Är det viktigt för dig var köttet kommer ifrån?'])
v2(93, 'styckningsdelar-och-kottsorter', 'Styckningsdelar och köttsorter', '{肉|にく}の{部位|ぶい}と{種類|しゅるい}',
   'Lär dig handla kött hos en slaktare, säga vilken sorts kött du vill ha och prata om vad du ska laga av det.',
   '{肉屋|にくや}で{肉|にく}を{買|か}い、どんな{種類|しゅるい}の{肉|にく}がほしいかを{言|い}って、それで{何|なに}を{作|つく}るかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'kött', 'handla'])
