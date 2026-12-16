import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Vilket kaffe är billigast?', [
 'Erik står framför kaffet. Det finns många olika paket. Priserna står på en prisskylt på hyllkanten.',
 'Ett stort paket kostar 89 kronor och ett litet 49 kronor. Men vilket är billigast? Erik tittar på jämförpriset, kilopriset, som står på skylten. Det stora paketet är mer prisvärt.',
 'Bananerna kostar tre kronor per styck. På kryddhyllan finns ett erbjudande på kanel, men man får köpa högst två paket per hushåll.',
 'Erik har en kupong i appen som ger tjugo kronor rabatt på ost. Han får också bonus varje gång han handlar i butiken. Alla priser i butiken är inklusive moms. I en butik som säljer till företag står priserna ofta exklusive moms.',
 'När Erik betalar läser kassan av streckkoden på osten. Men den kostar 89 kronor, inte 79 som på skylten! Det är ett prisfel. Erik pratar med personalen, och han får betala det pris som stod på skylten.'],
 [ch('q1', 'detail', 'Var står priserna?', ['På hyllkanten', 'På dörren', 'I tidningen', 'På golvet'],
     'Priserna står på en prisskylt på hyllkanten.', '{値段|ねだん}は{棚|たな}の{縁|ふち}にある{価格表示|かかくひょうじ}に{書|か}いてあります。'),
  tf('q2', 'detail', 'Det lilla kaffepaketet är mest prisvärt.', False,
     'Det stora paketet är mer prisvärt.', '{大|おお}きいパックのほうがお{買|か}い{得|どく}です。'),
  ch('q3', 'usage', 'Vad betyder ”högst två paket per hushåll”?', ['Varje familj får bara köpa två paket.', 'Man måste köpa två paket.', 'Två paket kostar lika mycket som ett.', 'Paketen räcker för två personer.'],
     'På kryddhyllan finns ett erbjudande på kanel, men man får köpa högst två paket per hushåll.', '{一世帯|いっせたい}につき{二|ふた}つまでしか{買|か}えないという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad är det för fel på osten?', ['Den kostar mer i kassan än på skylten.', 'Den är för gammal.', 'Den har ingen streckkod.', 'Den är exklusive moms.'],
     'Men den kostar 89 kronor, inte 79 som på skylten!', 'レジでは、{表示|ひょうじ}より{高|たか}い89クローナになっていました。'),
  tf('q5', 'inference', 'Erik betalar till slut 79 kronor för osten, före rabatten.', True,
     'Erik pratar med personalen, och han får betala det pris som stod på skylten.', '{表示|ひょうじ}の{値段|ねだん}は79クローナだったので、エリックはその{値段|ねだん}を{払|はら}います。')])
conv = ('Ni pratar om priser i butiken: hur man läser en prisskylt, varför jämförpris är bra och hur det är med moms och erbjudanden i Japan.',
 ['Tittar du på jämförpriset när du handlar?', 'Har du någon gång hittat ett prisfel?', 'Använder du kuponger eller bonus när du handlar?', 'Vilken vara tycker du är mest prisvärd?'])
v3(24, 'prislappar-och-jamforpriser', 'Prislappar och jämförpriser', '{値札|ねふだ}と{単位|たんい}{価格|かかく}',
   'Lär dig läsa prisskyltar i butiken: jämföra varor med kilopris och styckpris, förstå erbjudanden och moms och säga till när priset i kassan är fel.',
   '{店|みせ}の{値段|ねだん}の{表示|ひょうじ}が{読|よ}めるようになります。キロあたりや{一個|いっこ}あたりの{値段|ねだん}で{商品|しょうひん}を{比|くら}べ、{特売|とくばい}や{付加価値税|ふかかちぜい}を{理解|りかい}し、レジの{値段|ねだん}が{違|ちが}うときに{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['handel', 'butik', 'pengar'],
   factSources=[{'text': 'Butiker som säljer till konsumenter ska ange priset inklusive moms och andra skatter, och för varor ska de också ange jämförpris, till exempel kilopris.', 'source': 'Prisinformationslag (2004:347), 2 § och 7 §', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Priser till företag får stå exklusive moms; prisinformationslagen gäller bara när man säljer till konsumenter.', 'source': 'Prisinformationslag (2004:347), 1 § och 3 §', 'checked': '2026-12-02', 'recheck': 'årligen'}])
