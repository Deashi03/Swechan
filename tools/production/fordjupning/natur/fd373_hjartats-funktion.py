import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En pump som aldrig vilar', [
 'Hjärtat är ungefär lika stort som en knuten hand, och det slår omkring 100 000 gånger varje dygn. Det är byggt av hjärtmuskeln, en stark muskel som arbetar av sig själv. Vi kan inte bestämma att den ska slå, och den blir inte trött på samma sätt som musklerna i armar och ben.',
 'Inuti är hjärtat delat i fyra rum. Högst upp finns två förmak, dit blodet först kommer. Under dem finns två kammare, som pumpar ut blodet. Mellan rummen sitter hjärtklaffar, små luckor som gör att blodet bara kan gå åt ett håll. Det ljud man hör när hjärtat slår kommer från klaffarna när de stänger sig.',
 'Blodet går i två kretslopp. Från vänster kammare pumpas syrerikt blod ut i aortan, kroppens största pulsåder. Från aortan går mindre pulsådror ut till hela kroppen. Längst ut blir blodkärlen så tunna att de kallas kapillärer. Genom kapillärernas tunna väggar går syre och näring ut till cellerna, och koldioxid kommer in i blodet.',
 'Sedan går blodet tillbaka till hjärtat i venerna. Det kommer in i höger förmak och går vidare till höger kammare. Därifrån pumpas det till lungorna, där det lämnar koldioxid och tar upp nytt syre. Det syrerika blodet går sedan tillbaka till vänster förmak, och allt börjar om igen.',
 'Vänster kammare har den tjockaste väggen, eftersom den måste pumpa blodet ut i hela kroppen. Varje gång den drar ihop sig, trycks blodet ut med kraft. Därför kan man känna pulsen där en pulsåder går nära huden, till exempel på handleden eller på halsen.'],
 [ch('q1', 'detail', 'Hur många gånger slår hjärtat ungefär varje dygn?', ['Omkring 100 000 gånger', 'Omkring 1 000 gånger', 'Omkring 10 000 gånger', 'Omkring en miljon gånger'],
     'Hjärtat är ungefär lika stort som en knuten hand, och det slår omkring 100 000 gånger varje dygn.', '{心臓|しんぞう}は1{日|にち}に{約|やく}10{万回|まんかい}{打|う}ちます。'),
  ch('q2', 'usage', 'Vad gör hjärtklaffarna?', ['De gör att blodet bara går åt ett håll', 'De pumpar ut blodet', 'De ger blodet syre', 'De bestämmer när hjärtat ska slå'],
     'Mellan rummen sitter hjärtklaffar, små luckor som gör att blodet bara kan gå åt ett håll.', '{心臓弁|しんぞうべん}は、{血|ち}が{一方向|いっぽうこう}にだけ{流|なが}れるようにする{小|ちい}さなふたです。'),
  tf('q3', 'detail', 'Syre och näring går ut till cellerna genom aortans vägg.', False,
     'Genom kapillärernas tunna väggar går syre och näring ut till cellerna, och koldioxid kommer in i blodet.', '{酸素|さんそ}と{栄養|えいよう}は、{毛細血管|もうさいけっかん}の{薄|うす}い{壁|かべ}を{通|とお}って{細胞|さいぼう}に{届|とど}きます。'),
  tf('q4', 'detail', 'Från höger kammare pumpas blodet till lungorna.', True,
     'Därifrån pumpas det till lungorna, där det lämnar koldioxid och tar upp nytt syre.', '{右心室|うしんしつ}から{血|ち}は{肺|はい}へ{送|おく}られます。'),
  ch('q5', 'inference', 'Varför har vänster kammare den tjockaste väggen?', ['Den måste pumpa blodet ut i hela kroppen', 'Den tar emot blodet från venerna', 'Den skickar blodet till lungorna', 'Den har flest hjärtklaffar'],
     'Vänster kammare har den tjockaste väggen, eftersom den måste pumpa blodet ut i hela kroppen.', '{左心室|さしんしつ}は{血|ち}を{全身|ぜんしん}に{送|おく}らなければならないので、{壁|かべ}がいちばん{厚|あつ}いのです。')])
conv = ('Ni pratar om hjärtat och om hur man håller det friskt.',
 ['Hur brukar du känna efter din puls?', 'Vad gör du för att hålla hjärtat friskt?',
  'Varför tror du att hjärtat har blivit en symbol för kärlek i många kulturer?', 'Har du lyssnat på någons hjärta? Hur lät det?'])
fd(373, 'hjartats-funktion', 'Hjärtats funktion', '{心臓|しんぞう}のはたらき',
   'Lär dig beskriva hur hjärtat är byggt och hur blodet går genom hjärtat, lungorna och resten av kroppen.',
   '{心臓|しんぞう}のつくりと、{血液|けつえき}が{心臓|しんぞう}、{肺|はい}、{体|からだ}のほかの{部分|ぶぶん}をどのように{流|なが}れるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'kroppen'])
