import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.spindeldjur.1', examples=[{'sv': 'Fästingar är också spindeldjur.', 'ja': 'マダニもクモ{類|るい}の{仲間|なかま}です。'}])
reading = ('Åtta ben i stället för sex', [
 'Kenji har flyttat från Japan till Sverige. En morgon i augusti hittar han ett stort spindelnät mellan två blommor i trädgården. I mitten sitter en brun spindel med ett vitt kors på ryggen. – Det är en korsspindel, säger hans granne Ida, som tycker om alla småkryp.',
 'Ida berättar att spindlar inte är insekter. De är spindeldjur och har åtta ben i stället för sex. De har inte heller några vingar. Korsspindeln spinner ett nytt nät nästan varje dag. När en mygga flyger in i nätet fastnar den, och spindeln kommer snabbt fram till sitt byte.',
 'På väggen går ett djur med mycket långa ben. – Det är en lockespindel, säger Ida. Den ser ut som en spindel, men den spinner inga nät. De spindlar som lever i Sverige är inte farliga för människor.',
 'Fästingar är också spindeldjur. De lever i högt gräs och i skogen, biter sig fast i huden och suger blod. Ett fästingbett kan ge två allvarliga sjukdomar. Mot den ena kan man vaccinera sig, men inte mot den andra. – Titta efter fästingar på kroppen när du har varit i skogen, säger Ida. Ta bort dem så snabbt som möjligt.',
 'På kvällen kommer Idas pappa hem från västkusten, där han har fiskat hela dagen. Han fick en knaggrocka, men den släppte han tillbaka i havet. De andra fiskarna rensar han vid diskbänken. – Här är det i alla fall inga åtta ben, skrattar Kenji.'],
 [ch('q1', 'detail', 'Hur känner man igen en korsspindel?', ['Den har ett vitt kors på ryggen', 'Den har mycket långa ben', 'Den är röd med svarta prickar', 'Den har vingar'],
     'I mitten sitter en brun spindel med ett vitt kors på ryggen.', '{背中|せなか}に{白|しろ}い{十字|じゅうじ}の{模様|もよう}があります。'),
  ch('q2', 'usage', 'Vad är skillnaden mellan spindeldjur och insekter?', ['Spindeldjur har åtta ben och inga vingar', 'Spindeldjur har sex ben och vingar', 'Spindeldjur lever bara i vatten', 'Det finns ingen skillnad'],
     'De är spindeldjur och har åtta ben i stället för sex.', 'クモ{類|るい}は{脚|あし}が{八本|はっぽん}で、{羽|はね}もありません。{昆虫|こんちゅう}の{脚|あし}は{六本|ろっぽん}です。'),
  ch('q3', 'detail', 'Vad gör lockespindeln inte?', ['Den spinner inga nät', 'Den går inte på väggar', 'Den har inga ben', 'Den lever inte i Sverige'],
     'Den ser ut som en spindel, men den spinner inga nät.', 'ザトウムシはクモに{似|に}ていますが、{巣|す}をかけません。'),
  tf('q4', 'detail', 'Man kan vaccinera sig mot alla sjukdomar som fästingar kan ge.', False,
     'Mot den ena kan man vaccinera sig, men inte mot den andra.', 'マダニがうつす{二|ふた}つの{病気|びょうき}のうち、ワクチンがあるのは{一|ひと}つだけです。'),
  tf('q5', 'inference', 'Idas pappa ska äta knaggrockan.', False,
     'Han fick en knaggrocka, men den släppte han tillbaka i havet.', 'お{父|とう}さんはソーンバックレイを{海|うみ}に{返|かえ}したので、{食|た}べません。')])
conv = ('Ni pratar om spindlar, fästingar och andra småkryp.',
 ['Är du rädd för spindlar? Varför eller varför inte?', 'Finns det farliga spindlar där du kommer ifrån?',
  'Hur skyddar du dig mot fästingar när du är i skogen?', 'Har du fiskat någon gång? Vad fick du?'])
v3(262, 'spindlar-och-fastingar', 'Spindlar och fästingar', 'クモとマダニ',
   'Lär dig skilja spindeldjur från insekter, berätta om spindlar du ser i trädgården och veta hur man skyddar sig mot fästingar.',
   'クモ{類|るい}と{昆虫|こんちゅう}のちがいを{学|まな}び、{庭|にわ}で{見|み}かけるクモについて{話|はな}し、マダニからどう{身|み}を{守|まも}るかがわかるようになります。',
   'B1', reading, conv, tags=['natur', 'djur', 'spindeldjur'])
