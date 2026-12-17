import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Oskar övningskör', [
 'Oskar är sjutton år och ska ta körkort. I dag övningskör han med sin mamma Ingrid. Hon sitter bredvid och säger vart han ska köra.',
 'Först kommer de till en stor korsning med trafikljus. Det lyser rött ljus, så Oskar stannar. Sedan blir det grönt ljus, och han kör rakt fram.',
 'Vid nästa trafikljus slår det om till gult ljus precis när de kommer fram. – Stanna om du kan, säger Ingrid. Oskar bromsar lugnt, och de väntar.',
 'Efter en stund kommer de till en rondell. – I boken heter det cirkulationsplats, säger Oskar. – Ja, men alla säger rondell, svarar Ingrid. Låt bilarna som redan kör runt åka först. Ta sedan andra avfarten.',
 'Efter rondellen kör de på små gator. Vid en fyrvägskorsning utan skyltar kommer en bil från höger. Oskar stannar och släpper fram den, för det är högerregeln som gäller.',
 'Till slut kommer de till en T-korsning nära deras hus. Där måste man svänga, och Oskar svänger vänster. – Bra kört! säger Ingrid. Snart kan du köra själv.',
 ], [
  ch('q1', 'detail', 'Vad gör Oskar vid rött ljus?', ['Han stannar.', 'Han kör fort.', 'Han svänger.', 'Han kör rakt fram.'],
     'Det lyser rött ljus, så Oskar stannar.', '{赤信号|あかしんごう}なので、オスカルは{止|と}まります。'),
  ch('q2', 'usage', 'Vad säger Ingrid om gult ljus?', ['Stanna om du kan.', 'Kör fortare.', 'Sväng höger.', 'Vänta på rött.'],
     'Stanna om du kan, säger Ingrid.', '{黄信号|きしんごう}では、できれば{止|と}まるようにとイングリッドは{言|い}います。'),
  tf('q3', 'usage', 'Cirkulationsplats är ett annat ord för rondell.', True,
     'I boken heter det cirkulationsplats, säger Oskar.', '「cirkulationsplats」は「rondell」の{正式|せいしき}な{言|い}い{方|かた}です。'),
  ch('q4', 'inference', 'Varför släpper Oskar fram bilen i fyrvägskorsningen?', ['Den kommer från höger.', 'Den är stor.', 'Den kör fort.', 'Ingrid känner föraren.'],
     'Oskar stannar och släpper fram den, för det är högerregeln som gäller.', '{右|みぎ}から{来|く}る{車|くるま}が{優先|ゆうせん}という{規則|きそく}があるので、{先|さき}に{行|い}かせます。'),
  tf('q5', 'detail', 'Vid T-korsningen kan Oskar köra rakt fram.', False,
     'Där måste man svänga, och Oskar svänger vänster.', 'T{字路|じろ}では{曲|ま}がらなければならないので、オスカルは{左|ひだり}に{曲|ま}がります。'),
 ])
conv = ('Ni pratar om trafik och om att köra bil.',
 ['Har du körkort? Hur var det att lära sig köra?', 'Vad tycker du om rondeller?', 'Vad gör du när det slår om till gult ljus?', 'Finns det många rondeller i Japan?'])
v2(220, 'trafikljus-och-rondeller', 'Trafikljus och rondeller', '{信号|しんごう}とロータリー',
   'Lär dig förstå och ge instruktioner om hur man kör genom korsningar, vid trafikljus och i rondeller i Sverige.',
   'スウェーデンで{交差点|こうさてん}や{信号|しんごう}、ロータリーをどう{通|とお}るかを{理解|りかい}し、{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['trafik', 'bil', 'körkort'])
