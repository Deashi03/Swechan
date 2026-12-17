import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.söka-skydd.1', examples=[{'sv': 'Vi sökte skydd i en stuga när åskvädret kom.', 'ja': '{雷雨|らいう}が{来|き}たので、{私|わたし}たちは{小屋|こや}に{避難|ひなん}しました。'}])
reading = ('Farligt väder på sommaren och våren', [
 'En varm sommardag kan himlen snabbt bli mörk. Höga bymoln växer upp, och snart börjar det blixtra. En blixt är en stor elektrisk urladdning mellan molnet och marken eller inne i molnet. Luften runt blixten blir så het att den utvidgar sig mycket snabbt, och det är det som hörs som åska.',
 'Hur åskan låter beror på hur långt bort blixten är. Nära blixten hör man en kort, hög knall. Längre bort mullrar åskan i stället, eftersom ljudet kommer från olika delar av blixten på olika avstånd. Ljudet går långsammare än ljuset, ungefär en kilometer på tre sekunder. Räknar man sekunderna mellan blixten och åskmullret kan man alltså räkna ut ungefär hur långt bort åskvädret är.',
 'Ur samma moln kan det också hagla. Ibland är hagelkornen små som ärtor, men de kan bli mycket större och skada bilar och tak. När det är åska ska man söka skydd i ett hus eller en bil. Man ska inte stå under ett ensamt träd eller bada. Om en blixt startar en brand kan räddningstjänsten behöva evakuera människor från området.',
 'På våren och hösten är det ett annat väder som skapar problem. Efter en varm dag kan det bli nattfrost, särskilt en klar natt utan moln. Många växter är frostkänsliga, till exempel tomater, potatis och unga blommor. När SMHI går ut med en frostvarning brukar många täcka över sina växter eller ta in krukorna.'],
 [ch('q1', 'detail', 'Vad är det som hörs som åska?', ['Luften runt blixten som utvidgar sig snabbt', 'Molnen som slår ihop', 'Hagelkorn som faller', 'Regnet som slår mot marken'],
     'Luften runt blixten blir så het att den utvidgar sig mycket snabbt, och det är det som hörs som åska.', '{稲妻|いなずま}のまわりの{空気|くうき}がとても{熱|あつ}くなって{急|きゅう}に{広|ひろ}がり、それが{雷|かみなり}の{音|おと}として{聞|き}こえます。'),
  tf('q2', 'detail', 'Långt från blixten hör man en kort, hög knall.', False,
     'Nära blixten hör man en kort, hög knall.', '{短|みじか}く{大|おお}きな{音|おと}が{聞|き}こえるのは、{稲妻|いなずま}の{近|ちか}くです。{遠|とお}くではゴロゴロと{鳴|な}ります。'),
  ch('q3', 'inference', 'Det går nio sekunder mellan blixten och åskmullret. Hur långt bort är åskvädret ungefär?', ['Tre kilometer', 'Nio kilometer', 'En kilometer', 'Trettio kilometer'],
     'Ljudet går långsammare än ljuset, ungefär en kilometer på tre sekunder.', '{音|おと}は3{秒|びょう}で{約|やく}1キロメートル{進|すす}むので、9{秒|びょう}なら{約|やく}3キロメートルです。'),
  ch('q4', 'usage', 'Vad ska man göra när det är åska?', ['Söka skydd i ett hus eller en bil', 'Ställa sig under ett ensamt träd', 'Gå och bada', 'Räkna hagelkornen'],
     'När det är åska ska man söka skydd i ett hus eller en bil.', '{雷|かみなり}のときは、{家|いえ}や{車|くるま}の{中|なか}に{避難|ひなん}するべきです。'),
  tf('q5', 'inference', 'Det är större risk för nattfrost när det är klart än när det är molnigt.', True,
     'Efter en varm dag kan det bli nattfrost, särskilt en klar natt utan moln.', '{雲|くも}のない{晴|は}れた{夜|よる}は、{夜|よる}の{霜|しも}が{降|お}りやすいです。')])
conv = ('Ni pratar om åska, hagel och frost.',
 ['Är du rädd för åska? Varför eller varför inte?', 'Har du varit med om stora hagelkorn?',
  'Odlar du något som är frostkänsligt? Hur skyddar du det?', 'Har du någon gång behövt evakuera från en plats?'])
fd(225, 'aska-hagel-och-frost', 'Åska, hagel och frost', '{雷|かみなり}、ひょう、{霜|しも}',
   'Lär dig beskriva ett åskväder, räkna ut hur långt bort det är och förstå varningar om farligt väder, till exempel frost.',
   '{雷雨|らいう}を{描写|びょうしゃ}し、それがどのくらい{遠|とお}くにあるかを{計算|けいさん}し、{霜|しも}など{危険|きけん}な{天気|てんき}についての{注意報|ちゅういほう}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['geografi', 'väder'])
