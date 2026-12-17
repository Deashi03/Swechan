import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bröstsim.1', defSv='Ett sätt att simma där man ligger på magen och rör båda armarna och båda benen samtidigt och på samma sätt.',
    defJa='うつぶせになって、{両腕|りょううで}と{両足|りょうあし}を{同時|どうじ}に、{左右|さゆう}{同|おな}じように{動|うご}かす{泳|およ}ぎ{方|かた}。')
fix('s.andas.2', defSv='Om tyg: släppa igenom luft, så att det inte blir för varmt.',
    defJa='{布|ぬの}について：{空気|くうき}を{通|とお}して、{暑|あつ}くなりすぎないようにする。')

reading = ('Yuki tränar inför Vansbro', [
 'Yuki har alltid tyckt om simning. Som barn i Japan simmade hon i skolans bassäng varje sommar. Nu bor hon i Sverige och simmar längder i simhallen två morgnar i veckan, med badmössa och simglasögon.',
 'I höstas började hon simma i en grupp för vuxna. Tränaren hjälpte henne att simma crawl bättre. – Du gör för många simtag, sa han. Dra längre med armarna och andas åt sidan. Nu simmar hon crawl och bröstsim, och ibland lite ryggsim när hon vill vila.',
 'I varje pass simmar de en stund med simplatta. Då håller man plattan med händerna och tränar bara bensparkar. Yuki övar också på att vända vid bassängkanten. Fjärilsim har hon inte vågat prova än.',
 'Yukis mål är Vansbrosimningen i juli: tre kilometer i öppet vatten i Dalarna. Det är något helt annat än att simma i en bassäng. Det finns inga linjer på botten, och vattnet kan vara kallt. Därför ska hon ha våtdräkt.',
 'I maj simmar hon i en sjö för första gången, tillsammans med gruppen. Vattnet är bara femton grader, men våtdräkten håller henne varm. – Det var som att simma i ett stort, tyst rum, säger hon efteråt.',
 ], [
  ch('q1', 'detail', 'Hur ofta simmar Yuki längder i simhallen?', ['Två morgnar i veckan', 'Varje dag', 'En gång i månaden', 'Bara på helgerna'],
     'Nu bor hon i Sverige och simmar längder i simhallen två morgnar i veckan, med badmössa och simglasögon.', 'ユキは{週|しゅう}に{二回|にかい}、{朝|あさ}に{屋内|おくない}プールで{泳|およ}いでいます。'),
  ch('q2', 'detail', 'Vilket råd gav tränaren om crawl?', ['Att dra längre med armarna', 'Att sparka mer med benen', 'Att simma med huvudet ovanför vattnet', 'Att simma långsammare'],
     'Dra längre med armarna och andas åt sidan.', 'コーチは、{腕|うで}で{長|なが}く{水|みず}をかき、{横|よこ}を{向|む}いて{呼吸|こきゅう}するように{言|い}いました。'),
  ch('q3', 'usage', 'Vad använder man simplattan till i texten?', ['Att träna bara bensparkar', 'Att träna bara armarna', 'Att vila på efter passet', 'Att mäta tiden'],
     'Då håller man plattan med händerna och tränar bara bensparkar.', 'ビート{板|ばん}を{手|て}で{持|も}って、キックだけを{練習|れんしゅう}します。'),
  tf('q4', 'detail', 'Vansbrosimningen simmas i en bassäng.', False,
     'Yukis mål är Vansbrosimningen i juli: tre kilometer i öppet vatten i Dalarna.', 'ヴァンスブロの{水泳大会|すいえいたいかい}は、ダーラナ{地方|ちほう}の{自然|しぜん}の{水|みず}の{中|なか}で3キロ{泳|およ}ぎます。'),
  tf('q5', 'inference', 'Yuki har inte simmat fjärilsim än.', True,
     'Fjärilsim har hon inte vågat prova än.', 'ユキはまだバタフライを{試|ため}す{勇気|ゆうき}がありません。'),
 ])
conv = ('Ni pratar om simning och om att simma i bassäng eller i sjöar och hav.',
 ['Hur lärde du dig simma?', 'Vilket simsätt tycker du bäst om? Varför?', 'Simmar du hellre i en bassäng eller i en sjö?', 'Skulle du vilja simma ett lopp i öppet vatten?'])
v2(26, 'simtraning', 'Simträning', '{水泳|すいえい}のトレーニング',
   'Lär dig berätta hur du tränar simning, vilka simsätt du kan och vad som är annorlunda när man simmar i öppet vatten.',
   '{水泳|すいえい}の{練習|れんしゅう}の{仕方|しかた}や、できる{泳|およ}ぎ{方|かた}、{自然|しぜん}の{水|みず}の{中|なか}で{泳|およ}ぐときに{何|なに}が{違|ちが}うかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'simning'])
