import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När sommaren blir för varm', [
 'Sommaren i Sverige är oftast mild, men ibland blir den mycket varm. SMHI talar om en värmebölja när maxtemperaturen är minst 25 grader fem dagar i sträck. Det högsta värmerekordet i Sverige är 38 grader, men vanligare är att det blir 30–33 grader under en värmebölja.',
 'Under en värmebölja blir det också varmt på natten. En natt när temperaturen inte går under 20 grader kallas tropisk natt. I Japan är tropiska nätter vanliga på sommaren, men i Sverige är de ovanliga. De flesta svenska hus är byggda för att hålla värmen inne på vintern, och få har luftkonditionering. Därför kan det bli mycket varmt inomhus.',
 'Värmen kan vara farlig för hälsan. Om man svettas mycket och dricker för lite, kan man få uttorkning. Man blir trött, får huvudvärk och kissar mindre. Små barn och äldre människor är mest känsliga, och därför ska man se till att de dricker ofta.',
 'En lång värmebölja ger ofta torka. Gräset slutar växa, och bönderna kan inte göra tillräckligt med hö till vintern. Den varma och torra sommaren 2018 blev det foderbrist på många gårdar, och en del bönder fick sälja djur.',
 'Efter värmen kommer ibland kraftiga skurar med åska. Den torra marken tar inte upp vattnet så snabbt, och på kort tid kan källare och gator översvämmas. Då kan man lägga sandsäckar framför dörrarna för att stoppa vattnet. Har vattnet redan kommit in, får man länsa källaren med en pump eller en hink.'],
 [ch('q1', 'detail', 'När talar SMHI om en värmebölja?', ['När maxtemperaturen är minst 25 grader fem dagar i sträck', 'När det är 20 grader på natten', 'När det inte regnar på en vecka', 'När det blir 38 grader en dag'],
     'SMHI talar om en värmebölja när maxtemperaturen är minst 25 grader fem dagar i sträck.', 'SMHIは、{最高気温|さいこうきおん}25{度|ど}{以上|いじょう}の{日|ひ}が{五日|いつか}{続|つづ}くと「{熱波|ねっぱ}」と{呼|よ}びます。'),
  ch('q2', 'usage', 'Vad kallas en natt när det är minst 20 grader hela tiden?', ['En tropisk natt', 'En värmebölja', 'Ett värmerekord', 'En maxtemperatur'],
     'En natt när temperaturen inte går under 20 grader kallas tropisk natt.', '{気温|きおん}が20{度|ど}より{下|さ}がらない{夜|よる}は「tropisk natt（{熱帯夜|ねったいや}）」です。'),
  tf('q3', 'inference', 'Många svenska hus blir varma inomhus under en värmebölja.', True,
     'De flesta svenska hus är byggda för att hålla värmen inne på vintern, och få har luftkonditionering.', 'スウェーデンの{家|いえ}の{多|おお}くは{冬|ふゆ}に{暖|あたた}かさを{保|たも}つように{作|つく}られ、エアコンがある{家|いえ}は{少|すく}ないからです。'),
  tf('q4', 'detail', 'Uttorkning gör att man kissar mer än vanligt.', False,
     'Man blir trött, får huvudvärk och kissar mindre.', '{脱水症状|だっすいしょうじょう}になると、{尿|にょう}の{量|りょう}は{少|すく}なくなります。'),
  ch('q5', 'inference', 'Varför blev det foderbrist på många gårdar 2018?', ['Gräset växte inte i torkan', 'Det regnade för mycket', 'Bönderna hade för få djur', 'Det var en kall vinter'],
     'Gräset slutar växa, och bönderna kan inte göra tillräckligt med hö till vintern.', '{干|かん}ばつで{草|くさ}が{育|そだ}たず、{冬|ふゆ}のための{干|ほ}し{草|くさ}を{十分|じゅうぶん}につくれなかったからです。')])
conv = ('Ni pratar om varmt väder i Sverige och i Japan.',
 ['Hur brukar du göra för att sova när det är en tropisk natt?', 'Har du luftkonditionering hemma? Vad tycker du om den?',
  'Hur varm tycker du att en perfekt sommardag är?', 'Vad borde man göra för att hjälpa äldre människor under en värmebölja?'])
F = [('SMHI definierar en värmebölja som en period med minst fem dagar i följd då dygnets högsta temperatur är minst 25 grader; tropisk natt är en natt då temperaturen inte går under 20 grader.', 'SMHI, ”Värmebölja” och ”Tropiska nätter”', 'aldrig'),
     ('Det högsta uppmätta värdet i Sverige är 38,0 grader (Ultuna 1933 och Målilla 1947).', 'SMHI, ”Temperaturrekord”', 'årligen'),
     ('Torkan sommaren 2018 gav stor foderbrist i svenskt lantbruk.', 'Jordbruksverket, ”Torkan 2018”', 'aldrig')]
fd(449, 'varmeboljor', 'Värmeböljor', '{熱波|ねっぱ}',
   'Lär dig beskriva vad som händer under en värmebölja, hur man skyddar sig mot hettan och vad man gör när kraftigt regn översvämmar en källare.',
   '{熱波|ねっぱ}のときに{何|なに}が{起|お}こるか、{暑|あつ}さからどう{身|み}を{守|まも}るか、そして{大雨|おおあめ}で{地下室|ちかしつ}が{浸水|しんすい}したときに{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'], factSources=F)
