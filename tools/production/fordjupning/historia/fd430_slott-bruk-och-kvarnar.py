import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.gobeläng.1', defSv='En stor och tjock bit tyg med en bild i, som man hänger på väggen.')
reading = ('Makt på slottet och arbete vid bruket', [
 'Ett slott var inte bara ett hem. Det var också en plats där kungen visade sin makt. Därför var slotten på 1600- och 1700-talet fulla av rum som skulle göra gästerna imponerade. I dag är Drottningholm utanför Stockholm kungafamiljens residens, alltså den bostad där de bor och tar emot gäster.',
 'Det största rummet var ofta festsalen. Där höll man middagar och fester för många gäster. I taket fanns ofta en stor takmålning med moln, gudar och kungar, så att det såg ut som om taket öppnade sig mot himlen. På väggarna hängde gobelänger, stora bilder som var gjorda i tyget. De var vackra, men de höll också rummen lite varmare på vintern.',
 'Runt slottet låg slottsparken, med raka gångar, fontäner och träd som klipptes i exakta former. I parken fanns ofta ett orangeri, ett hus med stora fönster där man på vintern hade apelsinträd och andra växter från varma länder. Här och där stod också paviljonger, små och lätta byggnader för musik, te och vila. I parken vid Drottningholm finns en paviljong i kinesisk stil, som kallas Kina slott.',
 'Men det mesta av landets rikedom kom inte från slotten, utan från arbetet på landsbygden. Ett bruk var en industri på landet, till exempel för järn, glas eller papper. Bruket låg ofta vid en ström, där vattnet gav kraft åt maskinerna. Runt bruket växte det upp en bruksort, med bostäder för arbetarna, en herrgård för ägaren och ofta en kyrka och en skola.',
 'Vattnet var viktigt också för bönderna. Vid många små floder fanns förr en vattenkvarn, där ett stort hjul drevs av vattnet. Hjulet fick stenarna inne i kvarnen att snurra, så att säden blev till mjöl.'],
 [ch('q1', 'usage', 'Vad betyder det att Drottningholm är kungafamiljens residens?', ['Att de bor och tar emot gäster där', 'Att det är ett museum som de äger', 'Att de bara bodde där förr', 'Att det är deras kontor i staden'],
     'I dag är Drottningholm utanför Stockholm kungafamiljens residens, alltså den bostad där de bor och tar emot gäster.', '{今|いま}、ストックホルム{郊外|こうがい}のドロットニングホルムは{王室|おうしつ}の{公邸|こうてい}で、そこに{住|す}み、{客|きゃく}を{迎|むか}えています。'),
  tf('q2', 'detail', 'Gobelängerna var bara till för att rummen skulle se vackra ut.', False,
     'De var vackra, men de höll också rummen lite varmare på vintern.', 'タペストリーは{美|うつく}しいだけでなく、{冬|ふゆ}に{部屋|へや}を{少|すこ}し{暖|あたた}かく{保|たも}つ{役|やく}にも{立|た}ちました。'),
  ch('q3', 'detail', 'Vad hade man i orangeriet på vintern?', ['Apelsinträd och andra växter från varma länder', 'Hästar och vagnar', 'Gobelänger och möbler', 'Mjöl och säd'],
     'I parken fanns ofta ett orangeri, ett hus med stora fönster där man på vintern hade apelsinträd och andra växter från varma länder.', 'オランジェリーには、{冬|ふゆ}の{間|あいだ}オレンジの{木|き}や{暖|あたた}かい{国|くに}の{植物|しょくぶつ}が{置|お}かれていました。'),
  ch('q4', 'inference', 'Varför låg ett bruk ofta vid en ström?', ['Vattnet gav kraft åt maskinerna', 'Arbetarna ville kunna fiska', 'Man skickade järnet med båt till slottet', 'Det var vackert där'],
     'Bruket låg ofta vid en ström, där vattnet gav kraft åt maskinerna.', '{川|かわ}の{流|なが}れが{機械|きかい}を{動|うご}かす{力|ちから}になったからです。'),
  tf('q5', 'inference', 'På en bruksort fanns det bara bostäder för arbetarna.', False,
     'Runt bruket växte det upp en bruksort, med bostäder för arbetarna, en herrgård för ägaren och ofta en kyrka och en skola.', '{工業町|こうぎょうまち}には{労働者|ろうどうしゃ}の{家|いえ}だけでなく、{持|も}ち{主|ぬし}の{屋敷|やしき}や、{教会|きょうかい}、{学校|がっこう}もよくありました。')])
conv = ('Ni pratar om gamla slott, bruk och kvarnar.',
 ['Vilket rum på ett slott skulle du helst vilja se? Varför?', 'Varför tror du att kungarna ville att slotten skulle vara så fina?',
  'Har du sett en gammal bruksort eller en kvarn i Sverige eller Japan?', 'Hur tror du att livet på en bruksort var för en arbetare?'])
fd(430, 'slott-bruk-och-kvarnar', 'Slott, bruk och kvarnar', '{城|しろ}、{製鉄所|せいてつじょ}、{水車小屋|すいしゃごや}',
   'Lär dig beskriva vilka rum och byggnader som fanns på ett slott och varför de var så fina. Du kan också förklara hur ett bruk och en vattenkvarn fungerade och hur människorna levde runt dem.',
   '{城|しろ}にどんな{部屋|へや}や{建物|たてもの}があり、なぜそれほど{豪華|ごうか}だったのかを{説明|せつめい}できるようになります。また、{昔|むかし}の{工場|こうじょう}や{水車小屋|すいしゃごや}がどのように{動|うご}き、その{周|まわ}りで{人々|ひとびと}がどう{暮|く}らしていたかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'arkitektur', 'industri'])
