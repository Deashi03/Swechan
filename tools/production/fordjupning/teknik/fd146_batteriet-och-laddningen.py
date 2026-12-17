import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Inne i batteriet', [
 'Ett batteri i en elbil består av många celler. Varje cell har två sidor. Anoden är minuspolen och är ofta gjord av kol. Katoden är pluspolen och innehåller ofta metaller som nickel och kobolt. Mellan dem finns elektrolyten, som joner kan röra sig genom.',
 'När man laddar bilen flyttar sig joner genom elektrolyten från katoden till anoden. När man kör går de tillbaka, och samtidigt går elektroner genom bilen och driver motorn. I vanliga batterier är elektrolyten en vätska som kan brinna. Därför försöker forskare ta fram batterier med fast elektrolyt.',
 'Två egenskaper är extra viktiga. Energitäthet visar hur mycket energi ett batteri kan lagra i förhållande till hur mycket det väger. Med hög energitäthet kan bilen köra längre utan att bli tyngre. Antalet laddcykler visar hur många gånger batteriet kan laddas fullt och användas tills det är tomt innan det börjar bli sämre.',
 'Litium och kobolt är dyra, och därför testar man andra material. Ett natriumjonbatteri använder natrium, samma ämne som finns i vanligt salt. Det är billigare och klarar kyla bra, men har lägre energitäthet. I Europa byggs nya batterifabriker, och de placeras gärna där det finns billig och förnybar el.',
 'För föraren är laddningen enklare än kemin. Man öppnar laddluckan på bilen och sätter i laddkontakten. Om man laddar hemma i ett vanligt uttag ska uttaget vara jordat, så att strömmen inte går genom en människa om något blir fel. Gamla uttag utan jord ska man inte använda.'],
 [ch('q1', 'detail', 'Vad finns mellan anoden och katoden?', ['Elektrolyten', 'Laddluckan', 'Laddkontakten', 'Ett jordat uttag'],
     'Mellan dem finns elektrolyten, som joner kan röra sig genom.', 'その{間|あいだ}には、イオンが{通|とお}る{電解質|でんかいしつ}があります。'),
  tf('q2', 'detail', 'Natriumjonbatterier har högre energitäthet än vanliga batterier.', False,
     'Det är billigare och klarar kyla bra, men har lägre energitäthet.', 'ナトリウムイオン{電池|でんち}は{安|やす}くて{寒|さむ}さに{強|つよ}いですが、エネルギー{密度|みつど}は{低|ひく}いです。'),
  ch('q3', 'usage', 'Vad visar antalet laddcykler?', ['Hur många gånger batteriet kan laddas fullt och användas innan det blir sämre', 'Hur mycket batteriet väger', 'Hur snabbt bilen kan köra', 'Hur många celler batteriet har'],
     'Antalet laddcykler visar hur många gånger batteriet kan laddas fullt och användas tills det är tomt innan det börjar bli sämre.', '{充放電|じゅうほうでん}サイクルの{数|かず}は、{電池|でんち}が{劣化|れっか}し{始|はじ}めるまでに{何回|なんかい}{満|まん}タンにして{使|つか}い{切|き}れるかを{示|しめ}します。'),
  ch('q4', 'inference', 'Varför vill forskarna ha batterier med fast elektrolyt?', ['För att den vanliga vätskan kan brinna', 'För att kobolt är för billigt', 'För att anoden är gjord av kol', 'För att laddluckan blir mindre'],
     'I vanliga batterier är elektrolyten en vätska som kan brinna.', 'ふつうの{電池|でんち}では、{電解質|でんかいしつ}は{燃|も}えることのある{液体|えきたい}です。'),
  tf('q5', 'inference', 'Det spelar ingen roll vilket uttag man använder för att ladda bilen hemma.', False,
     'Gamla uttag utan jord ska man inte använda.', 'アースのない{古|ふる}いコンセントは{使|つか}ってはいけません。')])
conv = ('Ni pratar om batterier i bilar, mobiler och andra saker.',
 ['Hur länge håller batteriet i din mobil? Har det blivit sämre?', 'Vad tycker du är viktigast i ett batteri: pris, vikt eller hur länge det håller?',
  'Finns det batterifabriker där du kommer ifrån?', 'Hur skulle du ladda en elbil om du inte har ett eget garage?'])
fd(146, 'batteriet-och-laddningen', 'Batteriet och laddningen', '{電池|でんち}と{充電|じゅうでん}',
   'Lär dig förklara hur ett batteri i en elbil fungerar inuti, jämföra olika sorters batterier och beskriva hur man laddar bilen säkert.',
   '{電気自動車|でんきじどうしゃ}の{電池|でんち}の{中|なか}のしくみを{説明|せつめい}し、いろいろな{種類|しゅるい}の{電池|でんち}を{比|くら}べ、{安全|あんぜん}な{充電|じゅうでん}の{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fordon', 'energi'])
