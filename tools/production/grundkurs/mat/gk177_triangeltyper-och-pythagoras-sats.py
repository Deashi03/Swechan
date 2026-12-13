import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan spetsiga (som adjektiv), grekiskan
fix('s.rätvinklig.1', examples=[{'sv': 'En rätvinklig triangel har en rät vinkel, alltså 90 grader.', 'ja': '{直角三角形|ちょっかくさんかくけい}には、90{度|ど}の{角|かく}、つまり{直角|ちょっかく}が{一|ひと}つあります。'}],
    explanation={'sv': 'En rätvinklig triangel har en rät vinkel på 90 grader, alltså ett hörn som på ett papper. De andra två vinklarna är tillsammans 90 grader. Den längsta sidan ligger mitt emot den räta vinkeln.',
                 'ja': '「rätvinklig」な{三角形|さんかくけい}には90{度|ど}の{直角|ちょっかく}、つまり{紙|かみ}の{角|かど}のような{角|かく}があります。ほかの2つの{角|かく}を{合|あ}わせると90{度|ど}です。いちばん{長|なが}い{辺|へん}は{直角|ちょっかく}の{向|む}かい{側|がわ}にあります。'})
fix('s.trubbvinklig.1', explanation={
    'sv': 'En trubbvinklig triangel har en trubbig vinkel, alltså en som är större än 90 grader. Den kan bara ha en trubbig vinkel, eftersom alla tre vinklarna tillsammans är 180 grader. De två andra är då spetsiga vinklar.',
    'ja': '{鈍角三角形|どんかくさんかくけい}には、90{度|ど}より{大|おお}きい{角|かく}が{一|ひと}つあります。3つの{角|かく}の{合計|ごうけい}は180{度|ど}なので、そういう{角|かく}は{一|ひと}つしかありえず、ほかの2つの{角|かく}は{鋭角|えいかく}になります。'})
fix('s.hypotenusa.1', explanation={
    'sv': 'Hypotenusan finns bara i rätvinkliga trianglar. Den ligger mitt emot den räta vinkeln och är alltid den längsta sidan. Ordet används nästan bara i matematiken.',
    'ja': 'hypotenusaは{直角三角形|ちょっかくさんかくけい}にだけあり、{直角|ちょっかく}の{向|む}かいにある、いちばん{長|なが}い{辺|へん}です。ほとんど{数学|すうがく}でしか{使|つか}わない{言葉|ことば}です。'})
reading = ('Olika sorters trianglar', [
 'Man kan dela in trianglar efter sidorna. I en liksidig triangel är alla sidor lika långa, och i en likbent triangel är två sidor lika långa. Om alla tre sidor är olika långa, är triangeln oliksidig.',
 'Man kan också dela in trianglar efter vinklarna. Vinkelsumman i en triangel är alltid 180 grader. Om man vet två vinklar, kan man alltså räkna ut den tredje. Om två vinklar är 40 och 60 grader, är den tredje 180 − 40 − 60 = 80 grader. Alla tre är då spetsiga vinklar, så triangeln är spetsvinklig. En triangel med en trubbig vinkel kallas trubbvinklig, och en triangel med en rät vinkel kallas rätvinklig.',
 'I en rätvinklig triangel har sidorna egna namn. De två sidor som bildar den räta vinkeln kallas kateter. Den längsta sidan, mitt emot den räta vinkeln, kallas hypotenusa.',
 'Pythagoras sats gäller för alla rätvinkliga trianglar: a² + b² = c². Här är a och b kateterna och c hypotenusan. Om kateterna är 6 och 8 centimeter, blir c² = 36 + 64 = 100. Hypotenusan är alltså 10 centimeter, eftersom 10 · 10 = 100.',
 'Två trianglar är kongruenta om de har exakt samma form och storlek. Man kan lägga den ena på den andra, så att de täcker varandra helt. Om trianglarna bara har samma form, är de likformiga. En triangel med sidorna 3, 4 och 5 centimeter är likformig med en triangel med sidorna 6, 8 och 10 centimeter, eftersom alla sidor är dubbelt så långa.'],
 [ch('q1', 'inference', 'Två vinklar i en triangel är 30 och 90 grader. Hur stor är den tredje?', ['60 grader', '90 grader', '120 grader', '180 grader'],
     'Om man vet två vinklar, kan man alltså räkna ut den tredje.', '{内角|ないかく}の{和|わ}は180{度|ど}なので、180 − 30 − 90 = 60{度|ど}です。'),
  ch('q2', 'detail', 'Vad kallas den längsta sidan i en rätvinklig triangel?', ['Hypotenusa', 'Katet', 'Bas', 'Vinkelsumma'],
     'Den längsta sidan, mitt emot den räta vinkeln, kallas hypotenusa.', '{直角|ちょっかく}の{向|む}かいにあるいちばん{長|なが}い{辺|へん}は{斜辺|しゃへん}です。'),
  ch('q3', 'inference', 'Kateterna är 3 och 4 centimeter. Hur lång är hypotenusan?', ['5 centimeter', '7 centimeter', '12 centimeter', '25 centimeter'],
     'Pythagoras sats gäller för alla rätvinkliga trianglar: a² + b² = c².', '3² + 4² = 9 + 16 = 25で、5 × 5 = 25なので、{斜辺|しゃへん}は5センチです。'),
  tf('q4', 'usage', 'Två trianglar som har samma form men olika storlek är kongruenta.', False,
     'Om trianglarna bara har samma form, är de likformiga.', '{形|かたち}だけが{同|おな}じなら「likformig（{相似|そうじ}）」で、「kongruent（{合同|ごうどう}）」ではありません。'),
  tf('q5', 'detail', 'En triangel där alla tre sidor är olika långa kallas oliksidig.', True,
     'Om alla tre sidor är olika långa, är triangeln oliksidig.', '3{辺|へん}の{長|なが}さがすべて{違|ちが}う{三角形|さんかくけい}は{不等辺三角形|ふとうへんさんかくけい}です。')])
conv = ('Ni pratar om trianglar och om hur man kan använda Pythagoras sats.',
 ['Lärde du dig Pythagoras sats i skolan i Japan? Vad kallades den där?', 'Hur kan man använda Pythagoras sats i vardagen, till exempel när man bygger något?',
  'Vilka saker är likformiga men inte kongruenta, till exempel en karta och en stad?', 'Vilken sorts triangel tycker du är lättast att rita? Varför?'])
gk(177, 'triangeltyper-och-pythagoras-sats', 'Triangeltyper och Pythagoras sats', '{三角形|さんかくけい}の{種類|しゅるい}とピタゴラスの{定理|ていり}',
   'Lär dig namnge trianglar efter sidor och vinklar, räkna ut en saknad vinkel och en saknad sida, och jämföra figurers form och storlek.',
   '{辺|へん}と{角|かく}によって{三角形|さんかくけい}を{呼|よ}び{分|わ}け、わからない{角|かく}や{辺|へん}を{計算|けいさん}し、{図形|ずけい}の{形|かたち}と{大|おお}きさを{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['matematik', 'geometri'])
