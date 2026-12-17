import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vind som snurrar', [
 'All vind som snurrar runt kan kallas virvelvind. En varm sommardag kan en liten virvel lyfta torra löv eller damm från en åker. Löven virvlar upp i luften en stund och faller sedan ner igen. Sådana små virvlar är ofarliga.',
 'En tromb är något annat. Den är en smal pelare av luft som snurrar mycket fort och går från ett åskmoln ner till marken. Ofta ser man först ett trattformat moln som hänger ner under det stora molnet, brett upptill och smalt nedtill. Tromber bildas oftast på sommaren, när luften är varm och fuktig. En tromb som bildas över en sjö eller över havet kallas skydrag. Den ser ut som ett rör mellan molnet och vattnet.',
 'I Sverige är tromberna för det mesta små, men de kan ändå ta tak från hus och få träd att blåsa omkull. Mycket större är de tornador som bildas i mitten av USA. Där händer det ungefär 1 200 gånger om året. I de starkaste tornadorna kan vinden bli starkare än i någon annan storm på jorden.',
 'De stormar som gör mest skada i Sverige är ändå de stora höst- och vinterstormarna, som drar in över landet från Atlanten. De är inte lika kraftiga som en tornado, men de täcker ett mycket större område. Efter en sådan storm kan det ligga tusentals rotvältor i skogen, träd som har fallit med roten kvar, så att jorden står upp som en vägg.',
 'Vid kusten kan en storm också ge stormflod. Vinden pressar in havet mot land, och vattnet stiger, ibland flera meter. Då kan gator och hus nära hamnen hamna under vatten. Stormfloder är vanliga när tyfoner når land i Japan.'],
 [ch('q1', 'detail', 'Vad kallas en tromb som bildas över vatten?', ['Ett skydrag', 'En virvelvind', 'En stormflod', 'En tornado'],
     'En tromb som bildas över en sjö eller över havet kallas skydrag.', '{湖|みずうみ}や{海|うみ}の{上|うえ}でできる{竜巻|たつまき}は「skydrag（{水上竜巻|すいじょうたつまき}）」と{呼|よ}ばれます。'),
  ch('q2', 'usage', 'Hur ser ett trattformat moln ut?', ['Brett upptill och smalt nedtill', 'Smalt upptill och brett nedtill', 'Platt och runt', 'Lika brett överallt'],
     'Ofta ser man först ett trattformat moln som hänger ner under det stora molnet, brett upptill och smalt nedtill.', 'じょうご{形|がた}の{雲|くも}は、{上|うえ}が{広|ひろ}く、{下|した}が{細|ほそ}くなっています。'),
  tf('q3', 'detail', 'Det bildas ungefär 1 200 tornador om året i USA.', True,
     'Där händer det ungefär 1 200 gånger om året.', 'アメリカでは、{一年|いちねん}に{約|やく}1,200{回|かい}トルネードが{発生|はっせい}します。'),
  ch('q4', 'inference', 'Varför gör de stora vinterstormarna mest skada i Sverige?', ['De täcker ett mycket större område', 'De har starkare vind än tornador', 'De bildas över vatten', 'De kommer bara på sommaren'],
     'De är inte lika kraftiga som en tornado, men de täcker ett mycket större område.', 'トルネードほど{強|つよ}くはありませんが、ずっと{広|ひろ}い{範囲|はんい}に{及|およ}ぶからです。'),
  tf('q5', 'detail', 'Vid en stormflod sjunker havet vid kusten.', False,
     'Vinden pressar in havet mot land, och vattnet stiger, ibland flera meter.', '{高潮|たかしお}では、{風|かぜ}が{海水|かいすい}を{陸|りく}に{押|お}し{寄|よ}せ、{水位|すいい}が{上|あ}がります。')])
conv = ('Ni pratar om stormar, tromber och tyfoner.',
 ['Har du sett en tromb eller ett skydrag, i verkligheten eller på film?', 'Hur förbereder man sig när en tyfon drar in över Japan?',
  'Har du sett skador efter en storm, till exempel träd som har blåst omkull?', 'Vad skulle du göra om du var ute i en båt och såg ett skydrag?'])
fd(421, 'tromber-och-tornador', 'Tromber och tornador', '{竜巻|たつまき}とトルネード',
   'Lär dig beskriva hur tromber och andra virvlar bildas och vilka skador stormar kan göra i skogen och vid kusten.',
   '{竜巻|たつまき}などの{渦|うず}がどのようにできるか、そして{嵐|あらし}が{森|もり}や{海岸|かいがん}でどんな{被害|ひがい}をもたらすかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'])
