import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att läsa ett hus: stil och material', [
 'Den som har lärt sig några enkla tecken kan ofta se ungefär när ett hus byggdes. Varje tid har haft sin stil, och en arkitekt har nästan alltid följt eller brutit mot stilen i sin egen tid.',
 'De äldsta stenkyrkorna i Sverige är från 1100-talet och byggdes i romansk stil. Väggarna är tjocka, fönstren är små, och över dörrar och fönster finns rundbågar, bågar som har formen av en halv cirkel. Domkyrkan i Lund är ett känt exempel. De tjocka väggarna behövdes för att bära det tunga taket.',
 'Under 1200-talet kom den gotiska stilen till Sverige. Nu byggde man med spetsbågar, bågar som slutar i en spets upptill. Spetsbågen leder trycket från taket mer rakt ner, och därför kunde kyrkorna bli högre och få större fönster. Domkyrkan i Uppsala är byggd i gotisk stil.',
 'På 1600-talet, när Sverige var en stormakt, ville kungen och adeln visa sin makt. Då kom barocken, med stora och rika former, mycket guld och starka kontraster mellan ljus och mörker. Slottet i Stockholm är ett exempel på barock.',
 'Men det är inte bara formerna som berättar om tiden. Också materialen gör det. Förr strök man kalkputs på väggar av sten och tegel. Den släpper ut fukt, så att väggen kan torka. Trähus och fönster målades med linoljefärg, som tränger in i träet och skyddar det. I gamla fönster delar spröjsar av trä upp glaset i små rutor, eftersom man förr inte kunde göra stora glas. Runt glaset finns kitt, som håller fast rutan och stoppar vatten så att det inte kommer in. Den som renoverar ett gammalt hus gör därför klokt i att använda samma material som förr.'],
 [ch('q1', 'detail', 'Hur ser en rundbåge ut?', ['Som en halv cirkel', 'Den slutar i en spets', 'Den är helt rak', 'Den har formen av ett kryss'],
     'Väggarna är tjocka, fönstren är små, och över dörrar och fönster finns rundbågar, bågar som har formen av en halv cirkel.', '{半円|はんえん}アーチは、{円|えん}を{半分|はんぶん}にした{形|かたち}のアーチです。'),
  ch('q2', 'inference', 'Varför kunde gotiska kyrkor bli högre än romanska?', ['Spetsbågen leder trycket mer rakt ner', 'Man byggde dem av trä', 'De hade tjockare väggar', 'De hade inget tak'],
     'Spetsbågen leder trycket från taket mer rakt ner, och därför kunde kyrkorna bli högre och få större fönster.', '{尖頭|せんとう}アーチは{天井|てんじょう}の{重|おも}さをよりまっすぐ{下|した}に{伝|つた}えるので、{教会|きょうかい}を{高|たか}くし、{窓|まど}を{大|おお}きくできました。'),
  tf('q3', 'detail', 'Barocken kom till Sverige under medeltiden.', False,
     'På 1600-talet, när Sverige var en stormakt, ville kungen och adeln visa sin makt.', 'バロックが{来|き}たのは{中世|ちゅうせい}ではなく、スウェーデンが{大国|たいこく}だった1600{年代|ねんだい}です。'),
  ch('q4', 'usage', 'Vad gör kittet i ett gammalt fönster?', ['Håller fast rutan och stoppar vatten så att det inte kommer in', 'Delar upp glaset i små rutor', 'Ger fönstret färg', 'Släpper ut fukt från väggen'],
     'Runt glaset finns kitt, som håller fast rutan och stoppar vatten så att det inte kommer in.', 'パテはガラスの{周|まわ}りにあり、ガラスを{固定|こてい}して{水|みず}が{入|はい}るのを{防|ふせ}ぎます。'),
  tf('q5', 'inference', 'Man använde spröjsar i gamla fönster för att det var svårt att göra stora glas.', True,
     'I gamla fönster delar spröjsar av trä upp glaset i små rutor, eftersom man förr inte kunde göra stora glas.', '{昔|むかし}は{大|おお}きなガラスを{作|つく}れなかったので、{木|き}の{桟|さん}でガラスを{小|ちい}さく{区切|くぎ}っていました。')])
conv = ('Ni pratar om byggstilar och om gamla hus som ni har sett.',
 ['Vilken stil tycker du bäst om: romansk, gotisk eller barock? Varför?', 'Har du sett en gammal kyrka med rundbågar eller spetsbågar?',
  'Vilka material använde man i gamla hus i Japan?', 'Tycker du att man ska använda gamla material när man renoverar? Varför?'])
fd(448, 'byggstilar-och-gamla-material', 'Byggstilar och gamla material', '{建築様式|けんちくようしき}と{昔|むかし}の{材料|ざいりょう}',
   'Lär dig känna igen några stora byggstilar i Sverige och förklara vad som skiljer dem åt. Du kan också beskriva vilka material man använde i gamla hus och varför de fortfarande är viktiga.',
   'スウェーデンのいくつかの{主|おも}な{建築様式|けんちくようしき}を{見分|みわ}け、その{違|ちが}いを{説明|せつめい}できるようになります。また、{古|ふる}い{家|いえ}にどんな{材料|ざいりょう}が{使|つか}われ、なぜそれが{今|いま}も{大切|たいせつ}なのかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'arkitektur', 'byggnadsvård'])
