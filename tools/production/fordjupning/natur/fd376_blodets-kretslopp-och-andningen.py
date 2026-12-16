import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från luften till cellerna', [
 'Varje cell i kroppen behöver syre. Syret kommer från luften som vi andas in, och det är blodet som för det vidare. Därför arbetar lungorna och hjärtat tätt tillsammans.',
 'När vi andas in, går luften genom näsan eller munnen och ner i luftstrupen, ett rör av brosk i halsen. Längre ner delar sig luftstrupen i två luftrör, ett till varje lunga. Inne i lungorna delar sig luftrören många gånger och blir allt smalare. I luftvägarna sitter flimmerhår, mycket små hår som rör sig hela tiden och för upp slem med damm och bakterier mot halsen. Rök från cigaretter skadar flimmerhåren.',
 'Längst in slutar luftrören i lungblåsor, mycket små blåsor som ser ut ungefär som druvor. Det finns flera hundra miljoner av dem. Runt varje lungblåsa finns ett nät av kapillärer. Här går syret från luften över till blodet, och koldioxid går från blodet ut i luften som vi andas ut.',
 'Blodet går i två kretslopp. I lilla kretsloppet pumpar höger kammare syrefattigt blod till lungorna, där det tar upp syre. Det syrerika blodet går tillbaka till hjärtat. Sedan pumpar vänster kammare ut det i stora kretsloppet, till alla organ i kroppen. Där lämnar blodet syret, och det syrefattiga blodet går tillbaka till hjärtat. Även hjärtat självt får blod genom egna små blodkärl, kranskärlen.',
 'Hur fort hjärtat slår kallas puls. När man springer, behöver musklerna mer syre. Då andas man snabbare och pulsen blir högre. Läkaren kan lyssna på både hjärtat och lungorna med ett stetoskop och höra om något är fel.'],
 [ch('q1', 'detail', 'Vad gör flimmerhåren?', ['De för upp slem med damm och bakterier mot halsen', 'De tar upp syre ur luften', 'De pumpar blodet till lungorna', 'De ger hjärtat blod'],
     'I luftvägarna sitter flimmerhår, mycket små hår som rör sig hela tiden och för upp slem med damm och bakterier mot halsen.', '{繊毛|せんもう}は、ほこりや{細菌|さいきん}を{含|ふく}む{痰|たん}をのどのほうへ{運|はこ}び{上|あ}げます。'),
  ch('q2', 'detail', 'Var går syret över till blodet?', ['I lungblåsorna', 'I luftstrupen', 'I hjärtat', 'I kranskärlen'],
     'Här går syret från luften över till blodet, och koldioxid går från blodet ut i luften som vi andas ut.', '{肺胞|はいほう}で、{酸素|さんそ}が{空気|くうき}から{血液|けつえき}に{移|うつ}ります。'),
  tf('q3', 'detail', 'I lilla kretsloppet går blodet ut till alla organ i kroppen.', False,
     'I lilla kretsloppet pumpar höger kammare syrefattigt blod till lungorna, där det tar upp syre.', '{肺循環|はいじゅんかん}では、{血液|けつえき}は{肺|はい}へ{送|おく}られます。{全身|ぜんしん}へ{行|い}くのは{体循環|たいじゅんかん}です。'),
  ch('q4', 'usage', 'Vad är kranskärlen?', ['Blodkärl som ger hjärtat självt blod', 'Rör som för luft till lungorna', 'Små blåsor i lungorna', 'Hår i luftvägarna'],
     'Även hjärtat självt får blod genom egna små blodkärl, kranskärlen.', '{冠動脈|かんどうみゃく}は、{心臓|しんぞう}そのものに{血|ち}を{送|おく}る{血管|けっかん}です。'),
  tf('q5', 'inference', 'Pulsen blir högre när musklerna behöver mer syre.', True,
     'När man springer, behöver musklerna mer syre. Då andas man snabbare och pulsen blir högre.', '{走|はし}ると{筋肉|きんにく}がもっと{酸素|さんそ}を{必要|ひつよう}とするので、{脈|みゃく}が{速|はや}くなります。')])
conv = ('Ni pratar om andning, puls och hälsa.',
 ['Vad är din puls när du vilar, tror du? Och efter träning?', 'Varför tror du att så många fortfarande röker, fast det är farligt?',
  'Har du varit högt uppe i bergen och känt att det var svårt att andas?', 'När lyssnade en läkare senast på dina lungor med ett stetoskop?'])
fd(376, 'blodets-kretslopp-och-andningen', 'Blodets kretslopp och andningen', '{血液|けつえき}の{循環|じゅんかん}と{呼吸|こきゅう}',
   'Lär dig förklara hur luften går ner i lungorna, hur syret kommer över till blodet och hur blodet för syret runt i kroppen.',
   '{空気|くうき}がどのように{肺|はい}に{入|はい}り、{酸素|さんそ}がどう{血液|けつえき}に{移|うつ}り、{血液|けつえき}が{酸素|さんそ}を{体中|からだじゅう}にどう{運|はこ}ぶかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'kroppen'])
