import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.vinka-till-sig.1', examples=[{'sv': 'Hon vinkade till sig sin dotter.', 'ja': '{彼女|かのじょ}は{娘|むすめ}を{手招|てまね}きしました。'}])
reading = ('Samma gest, olika betydelse', [
 'Aiko går en kurs om kulturskillnader på jobbet. Läraren, Ingrid, säger att många gester är kulturbundna. Bara några få betyder samma sak överallt, till exempel ett leende.',
 'Aiko visar hur man vinkar till sig någon i Japan, med handen nedåt. Ingrid skrattar: – I Sverige tror vi att du vill att vi ska gå! Aiko visar också hur hon pekar på sig själv: på näsan. Svenskarna pekar på bröstet.',
 'Många japaner gör V-tecken på foton, men i London kan gesten vara otrevlig om man vänder handen fel. – Och tummen ner betyder att något är dåligt nästan överallt, säger Ingrid.',
 'Då vill en kollega, Johan, säga emot. – Jag har en invändning. Jag tror inte att någon gest betyder samma sak överallt. Han får mothugg från Lena. – Men ett leende förstår alla! säger hon. Johan svarar: – Ett leende är ingen gest. Det är att jämföra äpplen och päron.',
 'Efter kursen säger Aiko på skämt att den var bäst i test av alla kurser hon har gått på jobbet. Johan ger den inte tummen ner, men han säger att han vill ha mer tid för diskussion. – Det är aldrig fel att fråga vad en gest betyder, säger Ingrid till sist.'],
 [ch('q1', 'detail', 'Hur pekar Aiko på sig själv?', ['På näsan', 'På bröstet', 'På huvudet', 'På magen'],
     'Aiko visar också hur hon pekar på sig själv: på näsan.', 'アイコは{自分|じぶん}の{鼻|はな}を{指|ゆび}さします。'),
  tf('q2', 'inference', 'En svensk kan tro att Aiko vill att hen ska gå när hon vinkar som i Japan.', True,
     'Aiko visar hur man vinkar till sig någon i Japan, med handen nedåt.', '{手|て}のひらを{下|した}に{向|む}ける{日本|にほん}の{手招|てまね}きは、スウェーデンでは「あっちへ{行|い}って」という{意味|いみ}に{見|み}えることがあります。'),
  ch('q3', 'usage', 'Vad menar Johan när han säger att det är att jämföra äpplen och päron?', ['Ett leende och en gest är för olika för att jämföras.', 'Han vill ha frukt.', 'Alla gester är lika.', 'Lena har rätt.'],
     'Ett leende är ingen gest.', 'ジョハンは、{笑顔|えがお}はジェスチャーではないので、{比|くら}べられないものを{比|くら}べていると{言|い}っています。'),
  tf('q4', 'detail', 'Lena håller med Johan.', False,
     'Han får mothugg från Lena.', 'レーナはジョハンに{反対|はんたい}しました。'),
  ch('q5', 'detail', 'Vad vill Johan ha mer av på kursen?', ['Tid för diskussion', 'Kaffe', 'Gester', 'Läxor'],
     'Johan ger den inte tummen ner, men han säger att han vill ha mer tid för diskussion.', 'ジョハンは、もっと{話|はな}し{合|あ}いの{時間|じかん}がほしいと{言|い}っています。')])
conv = ('Ni pratar om gester i olika länder och om hur man säger emot på ett trevligt sätt.',
 ['Vilka gester betyder olika saker i Japan och i Sverige?', 'Hur pekar du på dig själv?',
  'Hur säger du emot en kollega utan att det blir otrevligt?', 'Har du gjort en gest som någon har missförstått?'])
v3(72, 'gester-och-invandningar', 'Gester och invändningar', 'ジェスチャーと{反対意見|はんたいいけん}',
   'Lär dig förstå gester som betyder olika saker i Sverige och Japan och säga emot eller göra en invändning i en diskussion.',
   'スウェーデンと{日本|にほん}で{意味|いみ}が{違|ちが}うジェスチャーを{理解|りかい}し、{話|はな}し{合|あ}いで{反対|はんたい}したり{異議|いぎ}を{唱|とな}えたりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'kommunikation', 'gester'])
