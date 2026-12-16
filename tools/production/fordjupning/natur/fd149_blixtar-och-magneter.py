import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Blixtar och magneter', [
 'En varm sommardag kan ett stort åskmoln växa upp på himlen. Inne i molnet rör sig små bitar av is upp och ner. De gnuggas mot varandra, och molnet får positiv laddning upptill och negativ laddning nedtill. Mellan molnet och marken uppstår ett starkt elektriskt fält.',
 'Till slut blir fältet så starkt att laddningen hoppar genom luften. Det är en blixt. När en blixt träffar marken eller något på marken kallas det ett blixtnedslag. Ett blixtnedslag kan starta en brand i ett träd eller ett hus. Därför har många hus och kyrkor en åskledare på taket. Den leder strömmen genom metallen och ner i jorden.',
 'Om man är ute i en bil under ett åskväder, är det bäst att stanna kvar i bilen. Bilen fungerar som en Faradays bur: laddningen går bara på utsidan av metallen. Det är alltså metallen som skyddar, inte att hjulen är av gummi.',
 'Elektriska fält finns runt laddningar, men runt magneter finns magnetfält. Varje magnet har en nordpol och en sydpol. Om en magnet kan snurra fritt, vänder sig nordpolen mot norr. En nordpol och en sydpol drar till sig varandra, men två nordpoler trycker bort varandra.',
 'En stavmagnet är rak, med nordpolen i ena änden och sydpolen i den andra. Om man lägger ett papper ovanpå den och strör små bitar av järn på papperet, kan man se fältlinjerna. En hästskomagnet är böjd, så att nordpolen och sydpolen ligger nära varandra. Den är starkare än en stavmagnet av samma storlek, och den kan lyfta många gem på en gång.'],
 [ch('q1', 'detail', 'Vad leder en åskledare ner i jorden?', ['Strömmen från blixten', 'Regnet från åskmolnet', 'Isen i molnet', 'Magnetfältet'],
     'Den leder strömmen genom metallen och ner i jorden.', '{避雷針|ひらいしん}は、{電気|でんき}を{金属|きんぞく}を{通|とお}して{地面|じめん}に{流|なが}します。'),
  tf('q2', 'inference', 'Man är säker i bilen eftersom hjulen är av gummi.', False,
     'Det är alltså metallen som skyddar, inte att hjulen är av gummi.', '{守|まも}ってくれるのは{金属|きんぞく}で、タイヤがゴムだからではありません。'),
  ch('q3', 'usage', 'Vad kallas det när en blixt träffar något på marken?', ['Ett blixtnedslag', 'Ett åskmoln', 'En åskledare', 'En Faradays bur'],
     'När en blixt träffar marken eller något på marken kallas det ett blixtnedslag.', '{稲妻|いなずま}が{地面|じめん}や{地上|ちじょう}のものに{落|お}ちることを「blixtnedslag（{落雷|らくらい}）」と{言|い}います。'),
  tf('q4', 'detail', 'En nordpol och en sydpol drar till sig varandra.', True,
     'En nordpol och en sydpol drar till sig varandra, men två nordpoler trycker bort varandra.', 'N{極|きょく}とS{極|きょく}は{引|ひ}き{合|あ}いますが、N{極|きょく}どうしは{反発|はんぱつ}し{合|あ}います。'),
  ch('q5', 'inference', 'Varför kan en hästskomagnet lyfta fler gem än en stavmagnet av samma storlek?', ['Nordpolen och sydpolen ligger nära varandra', 'Den har bara en nordpol', 'Den är rak', 'Den är gjord av gummi'],
     'En hästskomagnet är böjd, så att nordpolen och sydpolen ligger nära varandra.', 'U{字形|じがた}{磁石|じしゃく}は{曲|ま}がっているので、{両方|りょうほう}の{極|きょく}が{近|ちか}くにあります。')])
conv = ('Ni pratar om åska och om magneter i vardagen.',
 ['Vad gör du när det blir åskväder?', 'Har du sett ett blixtnedslag på nära håll?',
  'Var använder du magneter hemma?', 'Varför tror du att man är säker i en bil men inte under ett högt träd under ett åskväder?'])
fd(149, 'blixtar-och-magneter', 'Blixtar och magneter', '{稲妻|いなずま}と{磁石|じしゃく}',
   'Lär dig förklara hur en blixt uppstår och hur man skyddar sig mot den, och hur magneternas poler påverkar varandra.',
   '{稲妻|いなずま}がどのように{生|う}まれ、どう{身|み}を{守|まも}るか、そして{磁石|じしゃく}の{極|きょく}がどのように{影響|えいきょう}し{合|あ}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'elektricitet', 'magnetism'])
