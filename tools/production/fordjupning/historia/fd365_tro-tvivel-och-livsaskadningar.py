import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.nyandlighet.1', defSv='Nya former av andlighet, där man blandar idéer från olika religioner och traditioner, till exempel mindfulness och yoga.',
    defJa='マインドフルネスやヨガなど、さまざまな{宗教|しゅうきょう}や{伝統|でんとう}の{考|かんが}えを{混|ま}ぜ{合|あ}わせた、{新|あたら}しい{形|かたち}の{精神性|せいしんせい}。')
reading = ('Vad tror du på?', [
 'Förr hade nästan alla i Sverige samma tro, och den som tänkte annorlunda kunde anklagas för kätteri och straffas hårt. I dag är Sverige ett sekulärt land. Staten och religionen är skilda åt, och var och en väljer själv sin livsåskådning.',
 'En del är ateister. Ateism betyder att man inte tror att det finns någon gud, men det betyder inte att man saknar värderingar. Många ateister har en livsåskådning som kallas sekulär humanism. Den bygger på förnuftet, vetenskapen och alla människors lika värde. En agnostiker menar i stället att man inte kan veta om Gud finns.',
 'Andra säger att de inte är religiösa, men att de är andliga. Andlighet kan vara att vara i naturen och känna att man hör ihop med något större. Inom nyandligheten blandar man idéer från olika religioner, ofta från Asien, och var och en väljer det som känns rätt.',
 'Religionerna och traditionerna i Asien har också påverkat många. Buddhismen lär ut medelvägen: man ska varken leva i lyx eller vara för hård mot sig själv. Den lär också ut medkänsla med allt levande. I konfucianismen är lojalitet mot familjen och mot den som styr en viktig dygd, och samurajerna i Japan var kända för sin lojalitet mot sin herre.',
 'Många religioner har också regler för vardagen. I judendomen ska maten vara kosher. Man äter till exempel inte fläsk, och man blandar inte kött och mjölk i samma måltid. Så olika svar finns det på frågan om vad man tror på, och alla finns i dagens Sverige.',
 ], [
  ch('q1', 'detail', 'Vad kunde hända förr med den som tänkte annorlunda?', ['Den kunde anklagas för kätteri', 'Den fick bli präst', 'Den fick pengar av staten', 'Ingenting särskilt'],
     'Förr hade nästan alla i Sverige samma tro, och den som tänkte annorlunda kunde anklagas för kätteri och straffas hårt.', '{昔|むかし}は、{違|ちが}う{考|かんが}えを{持|も}つ{人|ひと}は{異端|いたん}として{訴|うった}えられ、{厳|きび}しく{罰|ばっ}せられることがありました。'),
  tf('q2', 'usage', 'En ateist saknar alltid värderingar.', False,
     'Ateism betyder att man inte tror att det finns någon gud, men det betyder inte att man saknar värderingar.', '{無神論|むしんろん}は、{価値観|かちかん}を{持|も}たないという{意味|いみ}ではありません。'),
  ch('q3', 'usage', 'Vad gör man inom nyandligheten?', ['Blandar idéer från olika religioner', 'Följer en enda helig bok', 'Lyder en präst', 'Äter bara kosher mat'],
     'Inom nyandligheten blandar man idéer från olika religioner, ofta från Asien, och var och en väljer det som känns rätt.', '{新|しん}スピリチュアリティでは、さまざまな{宗教|しゅうきょう}の{考|かんが}えを{混|ま}ぜ{合|あ}わせ、{一人一人|ひとりひとり}が{合|あ}うと{感|かん}じるものを{選|えら}びます。'),
  ch('q4', 'inference', 'Vad betyder medelvägen i buddhismen?', ['Man ska inte leva för hårt eller för lyxigt', 'Man ska alltid gå mitt på vägen', 'Man ska bo mitt i staden', 'Man ska äta mycket'],
     'Buddhismen lär ut medelvägen: man ska varken leva i lyx eller vara för hård mot sig själv.', '{仏教|ぶっきょう}は{中道|ちゅうどう}を{説|と}きます。ぜいたくな{生活|せいかつ}も、{自分|じぶん}を{苦|くる}しめる{生活|せいかつ}もしない、ということです。'),
  tf('q5', 'detail', 'Mat som är kosher får innehålla både kött och mjölk.', False,
     'Man äter till exempel inte fläsk, och man blandar inte kött och mjölk i samma måltid.', 'たとえば{豚肉|ぶたにく}は{食|た}べず、{一度|いちど}の{食事|しょくじ}で{肉|にく}と{牛乳|ぎゅうにゅう}を{混|ま}ぜません。'),
 ])
conv = ('Ni pratar om olika livsåskådningar och vad som är viktigt i livet.',
 ['Vilken livsåskådning står dig närmast? Varför?', 'Vad betyder andlighet för dig?', 'Är lojalitet viktigare i Japan än i Sverige, tycker du?', 'Har du regler för vad du äter? Varför eller varför inte?'])
fd(365, 'tro-tvivel-och-livsaskadningar', 'Tro, tvivel och livsåskådningar', '{信仰|しんこう}、{懐疑|かいぎ}、{人生観|じんせいかん}',
   'Lär dig hur människor i dagens Sverige svarar på de stora livsfrågorna, med eller utan religion. Du kan också berätta om några viktiga tankar i religionerna i Asien och om regler för vardagen i judendomen.',
   '{今|いま}のスウェーデンの{人々|ひとびと}が、{宗教|しゅうきょう}とともに、あるいは{宗教|しゅうきょう}なしで、{人生|じんせい}の{大|おお}きな{問|と}いにどう{答|こた}えているかを{学|まな}びます。また、アジアの{宗教|しゅうきょう}の{大切|たいせつ}な{考|かんが}え{方|かた}や、ユダヤ{教|きょう}の{日常|にちじょう}のきまりについても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'livsåskådning'])
