import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Var ska maten stå?', [
 'Aiko har handlat mycket mat. Nu måste hon förvara allt rätt. Erik hjälper henne.',
 'Mjölk, ost och kött lägger de i kylskåpet. Temperaturen där ska vara ungefär fyra grader. Det som är kvar av osten lägger de i folie. Kycklingen och fisken ska de inte äta förrän nästa vecka, så de fryser in dem. Frysen är redan full av frysta bär.',
 '”Var ska bananerna stå?” frågar Erik. ”I rumstemperatur”, säger Aiko. ”De blir bruna i kylan.” Kaffet lägger hon i en lufttät burk.',
 'Erik hittar en mjölk där det står bäst före i förrgår. ”Ska vi slänga den?” Aiko luktar och smakar. ”Den är fin. Mat med kort hållbarhet håller ofta längre än man tror.”',
 'På kvällen lagar de en stor gryta. Aiko ställer grytan på bordet, och alla får ta för sig. Det som blir kvar lägger de i matlådor till lunch på jobbet. Det blir fyra lådor. Två lägger de i frysen. ”Det är hållbart att inte slänga mat”, säger Erik.',
 'Kvällen innan han ska äta en fryst matlåda, låter han den tina i kylskåpet. På fredag tar de med sig mat i en kylväska och åker till sjön.',
 ], [
  ch('q1', 'inference', 'Varför fryser de in kycklingen och fisken?', ['De ska inte äta dem förrän nästa vecka.', 'De är för gamla.', 'Kylskåpet är trasigt.', 'De tycker om fryst mat.'],
     'De ska inte äta dem förrän nästa vecka, så de fryser in dem.', '{来週|らいしゅう}まで{食|た}べないので{冷凍|れいとう}します。'),
  ch('q2', 'detail', 'Var ska bananerna stå?', ['I rumstemperatur', 'I kylskåpet', 'I frysen', 'I en kylväska'],
     '”I rumstemperatur”, säger Aiko.', 'バナナは{室温|しつおん}に{置|お}きます。'),
  tf('q3', 'detail', 'Aiko slänger mjölken, för att datumet har gått ut.', False,
     'Aiko luktar och smakar.', 'アイコはにおいをかいで{味|あじ}をみて、まだ{大丈夫|だいじょうぶ}だと{判断|はんだん}しました。'),
  ch('q4', 'usage', '”Låter han den tina i kylskåpet.” Vad händer med matlådan?', ['Den slutar vara fryst.', 'Den blir kallare.', 'Den blir varm och kokar.', 'Den blir gammal.'],
     'Kvällen innan han ska äta en fryst matlåda, låter han den tina i kylskåpet.', 'tina は{凍|こお}ったものが{解|と}けてやわらかくなることです。'),
  tf('q5', 'inference', 'Erik tycker att matlådor är ett sätt att inte slänga mat.', True,
     '”Det är hållbart att inte slänga mat”, säger Erik.', '{食|た}べ{物|もの}を{捨|す}てないのは{持続可能|じぞくかのう}だと{言|い}っています。'),
 ])
conv = ('Ni pratar om hur man förvarar mat: kylskåp och frys, bäst före-datum, matlådor och hur man undviker att slänga mat.',
 ['Vad har du alltid i kylskåpet eller frysen?', 'Slänger du mat när bäst före-datumet har gått ut?', 'Tar du med dig matlåda eller bento till jobbet eller skolan?', 'Vad gör du för att inte slänga mat?'])
v2(18, 'hallbarhet-och-forvaring', 'Hållbarhet och förvaring', '{食品|しょくひん}の{保存|ほぞん}と{日|ひ}もち',
   'Lär dig berätta hur du förvarar mat i kylskåp och frys, förstå vad bäst före betyder och prata om hur man slänger mindre mat.',
   '{冷蔵庫|れいぞうこ}や{冷凍庫|れいとうこ}での{食品|しょくひん}の{保存|ほぞん}を{説明|せつめい}し、{賞味期限|しょうみきげん}の{意味|いみ}を{理解|りかい}して、{食|た}べ{物|もの}を{捨|す}てずにすむ{工夫|くふう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat'], factSources=[{'text': 'Kylskåpet bör hålla ungefär 4 grader.', 'source': 'Livsmedelsverket: Förvara maten rätt', 'checked': '2026-11-28', 'recheck': 'årligen'}, {'text': 'Bäst före-datum handlar om kvalitet, inte om säkerhet: titta, lukta och smaka på maten. Sista förbrukningsdag ska däremot följas.', 'source': 'Livsmedelsverket: Bäst före och sista förbrukningsdag', 'checked': '2026-11-28', 'recheck': 'årligen'}, {'text': 'Fryst mat tinas helst i kylskåpet.', 'source': 'Livsmedelsverket: Förvara maten rätt', 'checked': '2026-11-28', 'recheck': 'årligen'}])
