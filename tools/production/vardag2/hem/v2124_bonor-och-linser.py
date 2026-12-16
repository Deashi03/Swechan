import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En middag utan kött', [
 'Kenji och Sara har bestämt att de ska äta mindre kött. På onsdagar lagar de bara mat av bönor, linser och grönsaker.',
 'Den här veckan ska Kenji göra en puré av kikärtor. Han köper torkade kikärtor, för de är billiga. På tisdag kväll blötlägger han dem i en stor skål med vatten. De måste ligga där över natten.',
 'På onsdagen kokar han kikärtorna tills de är mjuka. Sedan mosar han dem med lite olja och citron. Han kryddar purén med salt och vitlök.',
 'Sara gör en soppa av röda linser. – Röda linser är så bra, säger hon. Man behöver inte blötlägga dem, och de blir mjuka på tjugo minuter.',
 'Till sist tar Kenji ut ett varmt bröd ur ugnen. Han glömmer ugnshandsken och bränner sig lite på fingret. – Aj! Sara skrattar och ger honom ett glas kallt vatten.',
 'Medan de äter berättar Kenji att man i Japan gör mycket mat av soja. Efteråt är båda mätta. – Jag trodde inte att man kunde bli så mätt utan kött, säger Kenji.',
 ], [
  ch('q1', 'detail', 'Varför köper Kenji torkade kikärtor?', ['De är billiga.', 'De är mjuka.', 'De är gröna.', 'Sara tycker om dem.'],
     'Han köper torkade kikärtor, för de är billiga.', '{乾燥|かんそう}したひよこ{豆|まめ}は{安|やす}いからです。'),
  ch('q2', 'usage', 'Vad gör Kenji med kikärtorna på tisdag kväll?', ['Han blötlägger dem.', 'Han kokar dem.', 'Han mosar dem.', 'Han kryddar dem.'],
     'På tisdag kväll blötlägger han dem i en stor skål med vatten.', '{火曜日|かようび}の{夜|よる}、ひよこ{豆|まめ}を{大|おお}きなボウルの{水|みず}につけておきます。'),
  tf('q3', 'detail', 'Röda linser måste ligga i vatten över natten.', False,
     'Man behöver inte blötlägga dem, och de blir mjuka på tjugo minuter.', '{赤|あか}いレンズ{豆|まめ}は{水|みず}につける{必要|ひつよう}がありません。'),
  ch('q4', 'inference', 'Varför bränner sig Kenji på fingret?', ['Han glömmer ugnshandsken.', 'Soppan är för varm.', 'Han lagar mat för fort.', 'Sara ger honom varmt vatten.'],
     'Han glömmer ugnshandsken och bränner sig lite på fingret.', 'オーブンミトンを{使|つか}うのを{忘|わす}れたので、{指|ゆび}を{少|すこ}しやけどします。'),
  tf('q5', 'detail', 'Kenji berättar att man gör mycket mat av soja i Japan.', True,
     'Medan de äter berättar Kenji att man i Japan gör mycket mat av soja.', 'ケンジは、{日本|にほん}では{大豆|だいず}からたくさんの{食|た}べ{物|もの}を{作|つく}ると{話|はな}します。'),
 ])
conv = ('Ni pratar om bönor, linser och mat utan kött.',
 ['Äter du ofta bönor eller linser? Vilka?', 'Vad gör man av soja i Japan?', 'Kan man bli mätt utan kött, tycker du?', 'Har du bränt dig när du lagade mat?'])
v2(124, 'bonor-och-linser', 'Bönor och linser', '{豆|まめ}とレンズ{豆|まめ}',
   'Lär dig prata om bönor och linser och förklara hur man gör när man lagar mat av dem, från torra bönor till färdig mat.',
   '{豆|まめ}やレンズ{豆|まめ}について{話|はな}し、{乾燥|かんそう}した{豆|まめ}からできあがった{料理|りょうり}まで、どうやって{作|つく}るかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'vegetariskt'])
