import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.navel.1', defSv='Den lilla runda platsen mitt på magen.', defJa='お{腹|なか}の{真|ま}ん{中|なか}にある{小|ちい}さな{丸|まる}い{部分|ぶぶん}。')

reading = ('Ont i ryggen', [
 'Erik sitter vid datorn hela dagarna. Nu har han ont i korsryggen och mellan skulderbladen. Han kan inte sova ordentligt.',
 'Han går till en läkare. Läkaren känner på hans buk och rygg. – Det är inget farligt, säger hon. Men du sitter fel vid datorn, och du rör dig för lite.',
 '– Du behöver träna bålen, inte bara överkroppen. Många glömmer underkroppen också, men höfterna och benen är viktiga för ryggen.',
 'Hon visar en övning. – Ligg på rygg med armarna längs sidorna. Lyft höfterna långsamt. Håll midjan stilla och räkna till tio.',
 'Erik försöker. Det gör lite ont i ljumsken. – Ta det lugnt, säger läkaren. Andas lugnt med bröstet och magen. Tänk på naveln: dra in den lite.',
 'Erik gör övningen varje kväll. Efter en månad har han mindre ont, och han tar en kort paus från datorn varje timme.'],
 [ch('q1', 'detail', 'Var har Erik ont?', ['I korsryggen och mellan skulderbladen', 'I halsen', 'I armarna', 'I fötterna'],
     'Nu har han ont i korsryggen och mellan skulderbladen.', '{腰|こし}と{肩甲骨|けんこうこつ}の{間|あいだ}が{痛|いた}いです。'),
  ch('q2', 'detail', 'Varför har Erik ont enligt läkaren?', ['Han sitter fel och rör sig för lite', 'Han springer för mycket', 'Han äter dåligt', 'Han har ramlat'],
     'Men du sitter fel vid datorn, och du rör dig för lite.', 'パソコンに{向|む}かう{姿勢|しせい}が{悪|わる}く、{体|からだ}を{動|うご}かさなさすぎるからです。'),
  ch('q3', 'usage', 'Vad betyder ”buk” när läkaren känner på Eriks buk?', ['Magen', 'Ryggen', 'Halsen', 'Benen'],
     'Läkaren känner på hans buk och rygg.', '「buk」はお{腹|なか}の{改|あらた}まった{言|い}い{方|かた}で、{医者|いしゃ}がよく{使|つか}います。'),
  tf('q4', 'detail', 'Läkaren säger att Erik bara ska träna överkroppen.', False,
     '– Du behöver träna bålen, inte bara överkroppen.', '{上半身|じょうはんしん}だけでなく、{体幹|たいかん}も{鍛|きた}える{必要|ひつよう}があります。'),
  tf('q5', 'inference', 'Övningarna hjälper Erik.', True,
     'Efter en månad har han mindre ont, och han tar en kort paus från datorn varje timme.', '１か{月|げつ}{後|ご}には{痛|いた}みが{減|へ}りました。'),
 ])
conv = ('Ni pratar om kroppen och om hur man håller ryggen frisk.',
 ['Har du någon gång haft ont i ryggen? Vad gjorde du då?', 'Hur sitter du när du arbetar vid datorn?',
  'Vilka övningar för bålen känner du till?', 'Tar du pauser när du sitter länge? Hur ofta?'])
v2(141, 'kroppens-mitt-och-ryggen', 'Bål och rygg', '{胴体|どうたい}と{背中|せなか}',
   'Lär dig säga var på bålen och ryggen det gör ont och förstå en läkare eller tränare som talar om kroppens mitt.',
   '{胴体|どうたい}や{背中|せなか}のどこが{痛|いた}いかを{言|い}い、{体|からだ}の{真|ま}ん{中|なか}について{話|はな}す{医者|いしゃ}やトレーナーの{言葉|ことば}がわかるようになります。',
   'B1', reading, conv, tags=['kroppen', 'hälsa', 'träning'])
