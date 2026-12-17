import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.hålla-god-min.1', explanation={'sv': 'Att hålla god min betyder att man låter ansiktet se glatt eller lugnt ut, fast man egentligen inte tycker om det som händer. Min betyder här hur ansiktet ser ut. Man håller god min för att slippa bråk, men om man gör det för ofta kan man må dåligt. Hela uttrycket är hålla god min i elakt spel.',
 'ja': '「hålla god min」は、{本当|ほんとう}は{起|お}きていることが{気|き}に{入|い}らないのに、{顔|かお}はうれしそうに、または{落|お}ち{着|つ}いているように{見|み}せることです。ここでの「min」は「{顔|かお}つき、{表情|ひょうじょう}」という{意味|いみ}です。けんかを{避|さ}けるためにそうしますが、あまり{何度|なんど}もすると{気分|きぶん}が{落|お}ち{込|こ}むことがあります。{元|もと}の{表現|ひょうげん}は「hålla god min i elakt spel（{嫌|いや}なゲームでもいい{顔|かお}をする）」です。'})
fix('s.tåla.1', examples=[{'sv': 'Jag tål inte mjölk.', 'ja': '{私|わたし}は{牛乳|ぎゅうにゅう}が{体|からだ}に{合|あ}いません。'}])

reading = ('Inte bara ett skämt', [
 'Aiko har en vän som heter Johan. Han skämtar ofta om hennes uttal när de är med andra. Aiko tycker inte om det, men hon brukar tiga och hålla god min. Hon är konflikträdd och vill inte förstöra stämningen.',
 'På jobbet har Aiko samma problem. Hon säger alltid ja, fast hon inte hinner. – Jag är en jasägare, säger hon till sin vän Sara. Sara tycker inte att Aiko är mesig. – Du är snäll, men du måste säga ifrån. Man ska inte finna sig i att någon gör en ledsen.',
 'På lördagen äter gänget middag tillsammans. Johan härmar Aikos uttal igen, och alla skrattar. Men nu markerar Aiko tydligt. – Nu får det vara nog. Jag tål inte de här skämten längre, säger hon.',
 'Johan blir förvånad och börjar protestera. – Det var ju bara ett skämt! Men Aiko står på sig. Sara reagerar också och står upp för henne: – Ett skämt är bara roligt om alla kan skratta.',
 'Johan ber om ursäkt, och Aiko är glad att hon har satt stopp för skämten. Nu vill hon lära sig att hävda sig på jobbet också. – Det är svårt att säga ifrån, men det blir lättare varje gång, säger hon.'],
 [ch('q1', 'detail', 'Vad skämtar Johan om?', ['Aikos uttal', 'Aikos kläder', 'Aikos jobb', 'Aikos mat'],
     'Han skämtar ofta om hennes uttal när de är med andra.', 'ヨハンはよく、ほかの{人|ひと}がいるところでアイコの{発音|はつおん}をからかいます。'),
  ch('q2', 'inference', 'Varför brukar Aiko tiga?', ['Hon är konflikträdd och vill inte förstöra stämningen', 'Hon tycker att skämten är roliga', 'Hon förstår inte vad Johan säger', 'Hon är arg på Sara'],
     'Hon är konflikträdd och vill inte förstöra stämningen.', '{対立|たいりつ}が{怖|こわ}くて、{雰囲気|ふんいき}を{壊|こわ}したくないからです。'),
  ch('q3', 'usage', 'Vad betyder det att Aiko står på sig?', ['Hon ändrar sig inte fast Johan protesterar', 'Hon reser sig från stolen', 'Hon går hem', 'Hon börjar skratta'],
     'Men Aiko står på sig.', 'ヨハンが{反論|はんろん}しても、{考|かんが}えを{曲|ま}げないという{意味|いみ}です。'),
  tf('q4', 'detail', 'Sara hjälper Aiko på middagen.', True,
     'Sara reagerar också och står upp för henne: – Ett skämt är bara roligt om alla kan skratta.', 'サラもアイコをかばいました。'),
  tf('q5', 'inference', 'Aiko tycker att det är lätt att säga ifrån nu.', False,
     '– Det är svårt att säga ifrån, men det blir lättare varje gång, säger hon.', 'まだ{難|むずか}しいけれど、だんだん{楽|らく}になると{言|い}っています。'),
 ])
conv = ('Ni pratar om när och hur man säger ifrån.',
 ['Har du någon gång hållit god min fast du ville säga ifrån?', 'Är det lättare att säga ifrån till en vän, en kollega eller en släkting?',
  'Hur kan man stå upp för någon annan?', 'Säger man ifrån på olika sätt i Sverige och i Japan?'])
v2(170, 'saga-ifran', 'Säga ifrån', 'はっきり{言|い}う',
   'Lär dig säga ifrån lugnt och tydligt när någon går för långt, och stå upp för dig själv och för andra.',
   '{誰|だれ}かが{度|ど}を{越|こ}したときに{落|お}ち{着|つ}いてはっきり{意見|いけん}を{言|い}うこと、そして{自分|じぶん}やほかの{人|ひと}を{守|まも}ることを{学|まな}びます。',
   'B1', reading, conv, tags=['relationer', 'säga ifrån', 'konflikt'])
