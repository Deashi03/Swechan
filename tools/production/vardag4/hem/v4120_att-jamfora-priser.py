import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Det lönar sig att jämföra', [
 'Aiko ska köpa en ny dammsugare. Hon är prismedveten och gör alltid en prisjämförelse först. På en jämförelsesajt ser hon att prisskillnaden mellan två butiker är 800 kronor.',
 'Den billigaste dammsugaren är dyr i drift, eftersom påsarna kostar mycket. Den dyrare har inga påsar och håller längre. ”Det blir billigare i längden”, säger hon.',
 '”Det lönar sig alltid att jämföra”, säger Aiko. ”Den dyra dammsugaren är värd pengarna.”',
 'Erik är inte lika noga. Förra veckan köpte han en ny mobil som kostade skjortan. Det var ett impulsköp.',
 'På flygplatsen kostar en kaffe sextio kronor. ”Det är ju ocker!” säger Erik. ”De säljer allt till överpris.” Prisnivån på flygplatsen är mycket högre än i stan. Kaféet är dessutom kontantfritt, så Erik måste betala med kort.',
 'Nu vill familjen spara in på kaffe och ta med sig hemifrån. På lördag ska de fynda på loppis.'],
 [ch('q1', 'detail', 'Hur stor är prisskillnaden mellan butikerna?', ['800 kronor', '80 kronor', '8 000 kronor', 'Ingen'],
     'På en jämförelsesajt ser hon att prisskillnaden mellan två butiker är 800 kronor.', '{価格比較|かかくひかく}サイトで、{二|ふた}つの{店|みせ}の{値段|ねだん}の{差|さ}が800クローナだとわかりました。'),
  ch('q2', 'detail', 'Varför är den billigaste dammsugaren dyr i drift?', ['Påsarna kostar mycket', 'Den drar mycket el', 'Den går ofta sönder', 'Den är tung'],
     'Den billigaste dammsugaren är dyr i drift, eftersom påsarna kostar mycket.', 'いちばん{安|やす}い{掃除機|そうじき}は、{紙|かみ}パックが{高|たか}いので{維持費|いじひ}が{高|たか}くなります。'),
  tf('q3', 'detail', 'Aiko tycker att den dyra dammsugaren är värd pengarna.', True,
     '”Den dyra dammsugaren är värd pengarna.”', 'アイコは、{高|たか}い{掃除機|そうじき}には{払|はら}うだけの{価値|かち}があると{言|い}っています。'),
  ch('q4', 'usage', 'Vad betyder det att Eriks mobil kostade skjortan?', ['Den var mycket dyr.', 'Den var gratis.', 'Den var billig.', 'Den kom med en skjorta.'],
     'Förra veckan köpte han en ny mobil som kostade skjortan.', '「kosta skjortan」はくだけた{言|い}い{方|かた}で、ものすごく{高|たか}いという{意味|いみ}です。'),
  tf('q5', 'inference', 'Erik tycker att kaffet på flygplatsen är billigt.', False,
     '”Det är ju ocker!” säger Erik.', '「ocker」と{言|い}っているので、エリックは{空港|くうこう}のコーヒーが{高|たか}すぎると{思|おも}っています。')])
conv = ('Ni pratar om att jämföra priser: om ni jämför innan ni köper, vad som lönar sig i längden och prisnivån i Sverige och Japan.',
 ['Gör du en prisjämförelse innan du köper något dyrt?', 'Vilket impulsköp ångrar du?', 'Vad tycker du är ocker i Sverige?', 'Är prisnivån högre i Sverige eller i Japan?'])
v4(120, 'att-jamfora-priser', 'Att jämföra priser', '{値段|ねだん}を{比|くら}べる',
   'Lär dig jämföra priser innan du köper något, tänka på vad en sak kostar över tid och säga vad du tycker om ett pris.',
   '{買|か}う{前|まえ}に{値段|ねだん}を{比|くら}べ、{物|もの}に{長|なが}い{目|め}で{見|み}てどのくらいお{金|かね}がかかるかを{考|かんが}え、{値段|ねだん}について{自分|じぶん}の{意見|いけん}を{言|い}えるようになります。',
   'B2', reading, conv, tags=['handel', 'pengar'])
