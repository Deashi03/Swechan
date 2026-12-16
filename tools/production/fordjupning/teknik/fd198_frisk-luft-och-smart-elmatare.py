import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Luften och elen i en bostad', [
 'Ett hus behöver ny luft hela tiden. Människor andas, lagar mat och duschar, och då blir luften fuktig och smutsig. Om den gamla luften inte kommer ut, kan det bli mögel och dålig luft. Därför har alla hus någon form av ventilation.',
 'Många äldre hus har självdrag. Då finns det ingen fläkt. Varm luft är lättare än kall, så den stiger och går ut genom kanaler i taket, medan ny luft kommer in genom en ventil i väggen eller vid fönstret. Självdrag fungerar bra på vintern men sämre på sommaren, när det är lika varmt ute som inne. Den som vill byta luft snabbt kan öppna fönster på två sidor och skapa korsdrag i några minuter.',
 'I nya hus finns oftast fläktar som suger ut luften från kök och badrum. Luften går i luftkanaler genom huset. Om huset har värmeåtervinning går den varma luften som ska ut förbi den kalla luften som kommer in, och värmer den. Då behöver man inte värma upp den nya luften lika mycket.',
 'Elen kommer till bostaden genom ledningar som ägs av ett elnätsföretag. Det finns bara ett sådant företag i varje område, så man kan inte välja. Själva elen köper man däremot av ett elbolag som man kan byta. Till elnätsföretaget betalar man en nätavgift, och den står ofta på en egen räkning.',
 'Hur mycket el en bostad använder mäts av en elmätare. I dag är nästan alla elmätare i Sverige smarta. De skickar mätvärden till elnätsföretaget varje timme eller oftare, och man kan se sin förbrukning i en app. På så sätt kan man till exempel se hur mycket el fläktarna drar.'],
 [ch('q1', 'detail', 'När fungerar självdrag sämst?', ['På sommaren', 'På vintern', 'På natten', 'När det blåser'],
     'Självdrag fungerar bra på vintern men sämre på sommaren, när det är lika varmt ute som inne.', '{自然換気|しぜんかんき}は{冬|ふゆ}にはよく{働|はたら}きますが、{外|そと}と{中|なか}が{同|おな}じくらい{暖|あたた}かい{夏|なつ}にはあまり{働|はたら}きません。'),
  tf('q2', 'detail', 'Man kan själv välja vilket elnätsföretag man vill ha.', False,
     'Det finns bara ett sådant företag i varje område, så man kan inte välja.', 'そのような{会社|かいしゃ}は{各地域|かくちいき}に{一社|いっしゃ}しかないので、{選|えら}ぶことはできません。'),
  ch('q3', 'usage', 'Vad gör fläktarna i köket och badrummet i ett nytt hus?', ['De suger ut luften', 'De mäter elen', 'De skapar korsdrag', 'De skickar räkningen'],
     'I nya hus finns oftast fläktar som suger ut luften från kök och badrum.', '{新|あたら}しい{家|いえ}には、たいてい{台所|だいどころ}や{浴室|よくしつ}から{空気|くうき}を{吸|す}い{出|だ}すファンがついています。'),
  ch('q4', 'inference', 'Vad sparar man på med värmeåtervinning?', ['Energi för att värma den nya luften', 'Nätavgiften', 'Antalet ventiler', 'Luftkanaler'],
     'Då behöver man inte värma upp den nya luften lika mycket.', 'そのため、{新|あたら}しい{空気|くうき}をそれほど{温|あたた}める{必要|ひつよう}がありません。'),
  tf('q5', 'inference', 'Med en smart elmätare kan man följa sin förbrukning av el nästan direkt.', True,
     'De skickar mätvärden till elnätsföretaget varje timme eller oftare, och man kan se sin förbrukning i en app.', 'スマートメーターは1{時間|じかん}ごとか、それより{頻繁|ひんぱん}に{測定値|そくていち}を{送配電事業者|そうはいでんじぎょうしゃ}に{送|おく}り、{使用量|しようりょう}をアプリで{見|み}ることができます。')])
conv = ('Ni pratar om luften inomhus och om hur elen kommer till bostaden.',
 ['Hur vädrar du hemma? Använder du korsdrag?', 'Har du märkt dålig luft i en bostad? Vad berodde det på?',
  'Följer du din elförbrukning i en app? Varför eller varför inte?', 'Vad är skillnaden mellan elbolag och elnätsföretag där du kommer ifrån?'])
fd(198, 'frisk-luft-och-smart-elmatare', 'Frisk luft och smart elmätare', '{新鮮|しんせん}な{空気|くうき}とスマートメーター',
   'Lär dig förklara hur ett hus får ny luft och hur elen kommer till bostaden, mäts och betalas.',
   '{家|いえ}に{新|あたら}しい{空気|くうき}が{入|はい}るしくみと、{電気|でんき}が{住|す}まいにどう{届|とど}き、{測|はか}られ、{支払|しはら}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'bostad'])
