import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.genteknik.1', defSv='Metoder där man studerar, ändrar eller flyttar gener.')
reading = ('Människan formar arterna', [
 'I tusentals år har människor valt ut vilka djur som ska få ungar tillsammans. Det kallas avel. Genom avel har vi fått kor som ger mycket mjölk och hundar som är snälla och lätta att träna. Alla hundar kommer från vargen, men i dag finns det hundratals hundraser som ser mycket olika ut.',
 'En hund med stamtavla har papper som visar vilka föräldrar och förfäder den har. Man vill att valparna ska bli lika sina föräldrar. Men om man bara använder få hundar i aveln, blir det inavel: djur som är nära släkt får ungar tillsammans. Då minskar den genetiska variationen, och ärftliga sjukdomar blir vanligare. En blandras, en hund med föräldrar av olika hundraser, är därför ofta frisk.',
 'Samma sak har man gjort med växter. Genom växtförädling har tomater, som i naturen bara är lika stora som ärtor, blivit stora och söta. Vetet har fått större korn.',
 'I dag kan forskare också ändra generna direkt. Det kallas genteknik. Många människor med diabetes tar till exempel insulin som görs av genmodifierade bakterier. Bakterierna har fått den mänskliga genen för insulin och fungerar som små fabriker.',
 'Sedan några år finns det också en gensax. Med den kan forskarna klippa i DNA på exakt rätt ställe och ändra en enda bas i en gen. Två forskare fick Nobelpriset i kemi 2020 för metoden. Den gör gentekniken enklare, men många diskuterar vad man ska få ändra hos människor.'],
 [ch('q1', 'detail', 'Vilket djur kommer alla hundar från?', ['Vargen', 'Räven', 'Katten', 'Björnen'],
     'Alla hundar kommer från vargen, men i dag finns det hundratals hundraser som ser mycket olika ut.', 'すべての{犬種|けんしゅ}はオオカミから{来|き}ています。'),
  ch('q2', 'usage', 'Vad är inavel?', ['När djur som är nära släkt får ungar tillsammans', 'När man korsar olika växter', 'När man ändrar en gen', 'När en hund får en stamtavla'],
     'Men om man bara använder få hundar i aveln, blir det inavel: djur som är nära släkt får ungar tillsammans.', '{近親交配|きんしんこうはい}とは、{血縁|けつえん}の{近|ちか}い{動物|どうぶつ}どうしが{子|こ}どもをつくることです。'),
  tf('q3', 'inference', 'En blandras har ofta större genetisk variation än en hund som har fötts efter inavel.', True,
     'En blandras, en hund med föräldrar av olika hundraser, är därför ofta frisk.', '{雑種|ざっしゅ}は{親|おや}の{犬種|けんしゅ}が{違|ちが}うので{遺伝的|いでんてき}な{多様性|たようせい}が{大|おお}きく、{丈夫|じょうぶ}なことが{多|おお}いです。'),
  tf('q4', 'detail', 'Tomater i naturen är stora och söta.', False,
     'Genom växtförädling har tomater, som i naturen bara är lika stora som ärtor, blivit stora och söta.', '{野生|やせい}のトマトはエンドウ{豆|まめ}くらいの{大|おお}きさしかありません。'),
  ch('q5', 'detail', 'Vad gör de genmodifierade bakterierna i texten?', ['De gör insulin', 'De gör vete', 'De klipper i DNA', 'De föder valpar'],
     'Många människor med diabetes tar till exempel insulin som görs av genmodifierade bakterier.', '{遺伝子組|いでんしく}み{換|か}えの{細菌|さいきん}がインスリンをつくります。')])
conv = ('Ni pratar om avel, husdjur och genteknik.',
 ['Har du eller någon du känner en hund? Vilken hundras?', 'Vad tycker du om genmodifierad mat?',
  'Vilka grönsaker eller frukter tror du har ändrats mest genom växtförädling?', 'Vad ska man få ändra med gensaxen, tycker du?'])
fo(239, 'fran-avel-till-genteknik', 'Från avel till genteknik', '{品種改良|ひんしゅかいりょう}から{遺伝子工学|いでんしこうがく}へ',
   'Lär dig förklara hur människor har förändrat djur och växter, först genom avel och sedan genom genteknik.',
   '{人間|にんげん}がまず{品種改良|ひんしゅかいりょう}によって、そして{遺伝子工学|いでんしこうがく}によって、{動物|どうぶつ}や{植物|しょくぶつ}をどのように{変|か}えてきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'biologi', 'genetik'],
   factSources=[('Två forskare fick Nobelpriset i kemi 2020 för gensaxen (CRISPR/Cas9).', 'Nobelpriset i kemi 2020, nobelprize.org', 'aldrig')])
