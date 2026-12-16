import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.variationsbredd.1', explanation={
 'sv': 'Variationsbredden räknar man ut genom att ta det största värdet minus det minsta värdet. Den är ett enkelt sätt att visa hur mycket värdena skiljer sig åt. Men den bygger bara på två värden, så ett enda mycket stort eller mycket litet värde kan göra den mycket stor.',
 'ja': '「variationsbredd」は、{最大値|さいだいち}から{最小値|さいしょうち}を{引|ひ}いて{求|もと}めます。{値|あたい}がどのくらいばらついているかを{示|しめ}す{簡単|かんたん}な{方法|ほうほう}ですが、{二|ふた}つの{値|あたい}だけをもとにしているので、とても{大|おお}きい{値|あたい}や{小|ちい}さい{値|あたい}が{一|ひと}つあるだけで、とても{大|おお}きくなることがあります。'})
reading = ('Hur hög är lönen egentligen?', [
 'På ett litet företag arbetar fem personer. Fyra av dem har 30 000, 32 000, 33 000 och 35 000 kronor i lön i månaden. Chefen har 120 000 kronor. För att räkna ut medelvärdet lägger man ihop alla löner och delar summan med antalet personer. Summan är 250 000 kronor, så medellönen blir 50 000 kronor. Men fyra av fem personer får mycket mindre än så.',
 'Medianen ger en annan bild. Man ställer lönerna i storleksordning och tar det mittersta värdet: 30 000, 32 000, 33 000, 35 000, 120 000. Medianen är alltså 33 000 kronor. Chefens höga lön drar upp medelvärdet mycket, men medianen påverkas nästan inte alls. Därför använder man ofta medianen när man talar om löner.',
 'Ett tredje lägesmått är typvärdet, alltså det värde som förekommer flest gånger. Om tio studenter svarar hur många syskon de har, och svaret ett kommer fyra gånger, är typvärdet ett. Om två svar förekommer lika ofta finns det två typvärden.',
 'Lägesmåtten säger inget om hur olika värdena är. Därför räknar man ofta också ut variationsbredden, skillnaden mellan det största och det minsta värdet. På företaget är den 120 000 − 30 000 = 90 000 kronor.',
 'Samma sak gäller vädret. Om en vecka har en enda mycket varm dag kan medeltemperaturen hamna över genomsnittet, fast de flesta dagarna låg under genomsnittet. Det är alltså bra att titta på flera mått innan man drar slutsatser.'],
 [ch('q1', 'detail', 'Hur hög är medellönen på företaget?', ['50 000 kronor', '33 000 kronor', '120 000 kronor', '90 000 kronor'],
     'Summan är 250 000 kronor, så medellönen blir 50 000 kronor.', '{合計|ごうけい}は25{万|まん}クローナなので、{平均給与|へいきんきゅうよ}は5{万|まん}クローナです。'),
  tf('q2', 'inference', 'Medianen visar bättre än medelvärdet vad de flesta på företaget får i lön.', True,
     'Därför använder man ofta medianen när man talar om löner.', '{社長|しゃちょう}の{高|たか}い{給料|きゅうりょう}は{中央値|ちゅうおうち}にほとんど{影響|えいきょう}しないので、{多|おお}くの{人|ひと}の{給料|きゅうりょう}に{近|ちか}い{値|あたい}になります。'),
  ch('q3', 'usage', 'Vad kallas det värde som förekommer flest gånger?', ['Typvärde', 'Median', 'Medelvärde', 'Variationsbredd'],
     'Ett tredje lägesmått är typvärdet, alltså det värde som förekommer flest gånger.', 'いちばん{多|おお}く{出|で}てくる{値|あたい}は{最頻値|さいひんち}です。'),
  ch('q4', 'detail', 'Hur stor är variationsbredden för lönerna?', ['90 000 kronor', '50 000 kronor', '33 000 kronor', '120 000 kronor'],
     'På företaget är den 120 000 − 30 000 = 90 000 kronor.', '{最大値|さいだいち}12{万|まん}から{最小値|さいしょうち}3{万|まん}を{引|ひ}いて9{万|まん}クローナです。'),
  tf('q5', 'detail', 'En enda varm dag kan göra att medeltemperaturen hamnar över genomsnittet.', True,
     'Om en vecka har en enda mycket varm dag kan medeltemperaturen hamna över genomsnittet, fast de flesta dagarna låg under genomsnittet.', 'とても{暑|あつ}い{日|ひ}が{一日|いちにち}あるだけで、{平均気温|へいきんきおん}が{平年|へいねん}より{高|たか}くなることがあります。')])
conv = ('Ni pratar om medelvärden och medianer i nyheter och i vardagen.',
 ['Har du sett en medellön eller en medianlön i en nyhet? Vilken tycker du säger mest?', 'Vilket lägesmått skulle du använda för att beskriva priset på lägenheter? Varför?',
  'Hur skulle du räkna ut typvärdet för klassens favoritmat?', 'Var det en varm eller kall månad, under eller över genomsnittet, där du bor senast?'])
fo(18, 'medelvarde-och-median', 'Medelvärde och median', '{平均値|へいきんち}と{中央値|ちゅうおうち}',
   'Lär dig räkna ut och jämföra olika lägesmått och förklara varför ett enda mycket högt värde kan ge en missvisande bild av vad som är typiskt.',
   'いろいろな{代表値|だいひょうち}を{計算|けいさん}して{比|くら}べ、とても{高|たか}い{値|あたい}が{一|ひと}つあるだけで{典型的|てんけいてき}な{値|あたい}のイメージがゆがむ{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'statistik'])
