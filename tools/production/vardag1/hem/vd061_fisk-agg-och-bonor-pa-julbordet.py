import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.rökt.1', examples=[{'sv': 'Jag tycker om rökt fisk.', 'ja': '{燻製|くんせい}の{魚|さかな}が{好|す}きです。'}])
fix('s.gravad.1', examples=[{'sv': 'Han gör gravad fisk med mycket dill.', 'ja': '{彼|かれ}はディルをたくさん{使|つか}って{魚|さかな}をマリネします。'}])
fix('s.inlagd.1', defSv='Som man har lagt i en sur och söt sås så att det håller länge, till exempel fisk eller gurka.',
    defJa='{魚|さかな}やきゅうりなどを、{長|なが}くもつように{甘酢|あまず}に{漬|つ}けた。',
    examples=[{'sv': 'Inlagd fisk är vanlig på julbordet.', 'ja': '{魚|さかな}の{酢漬|すづ}けはクリスマスの{食卓|しょくたく}でよく{見|み}かけます。'}])
reading = ('Emmas första jul utan kött', [
 'Emma har slutat äta kött. – Jag vill inte att djur ska lida, säger hon. I jul åker hon hem till sina föräldrar, Per och Maria.',
 'På julbordet finns mycket fisk: rökt fisk, gravad fisk och tre sorters inlagd fisk. Det finns också mycket kött.',
 'Emma avstår från köttet, men hon äter fisk. Hon tar också hårdkokta ägg. Hon tycker om när äggulan är hård, inte mjuk.',
 '– Äter du musslor? frågar Per. Han har kokat en stor gryta med musslor. – Ja, säger Emma. Jag tror inte att musslor kan lida.',
 'Maria har gjort en sallad med bönor och ärtor. – Baljväxter har mycket protein, säger hon. Emmas lillebror Oskar vill bara ha fiskpinnar. – Det är min julmat, säger han.'],
 [ch('q1', 'detail', 'Varför äter Emma inte kött?', ['Hon vill inte att djur ska lida.', 'Hon tycker inte om smaken.', 'Kött är för dyrt.', 'Hon är sjuk.'],
     'Jag vill inte att djur ska lida, säger hon.', '{動物|どうぶつ}が{苦|くる}しむのを{望|のぞ}まないからです。'),
  ch('q2', 'detail', 'Vilken fisk finns på julbordet?', ['Rökt, gravad och inlagd fisk', 'Bara rökt fisk', 'Bara fiskpinnar', 'Ingen fisk'],
     'På julbordet finns mycket fisk: rökt fisk, gravad fisk och tre sorters inlagd fisk.', '{燻製|くんせい}の{魚|さかな}、マリネした{魚|さかな}、3{種類|しゅるい}の{酢漬|すづ}けの{魚|さかな}があります。'),
  tf('q3', 'detail', 'Emma vill ha ägg med mjuk äggula.', False,
     'Hon tycker om när äggulan är hård, inte mjuk.', 'エマは{黄身|きみ}がやわらかいのではなく、{固|かた}いのが{好|す}きです。'),
  ch('q4', 'usage', 'Emma avstår från köttet. Vad betyder det?', ['Hon väljer att inte äta det.', 'Hon äter mycket av det.', 'Hon lagar det.', 'Hon ger det till Oskar.'],
     'Emma avstår från köttet, men hon äter fisk.', '{肉|にく}は{食|た}べないことにしていますが、{魚|さかな}は{食|た}べます。'),
  tf('q5', 'inference', 'Emma äter musslor fast hon inte äter kött.', True,
     'Jag tror inte att musslor kan lida.', '{貝|かい}は{苦|くる}しまないと{思|おも}うので、エマはムール{貝|がい}を{食|た}べます。')])
conv = ('Ni pratar om att äta fisk, ägg och baljväxter i stället för kött, och om mat på högtider i Sverige och i Japan.',
 ['Känner du någon som inte äter kött? Varför?', 'Vilken fisk äter man på högtider i Japan?',
  'Tycker du om rökt eller inlagd fisk?', 'Vill du ha ditt ägg hårdkokt eller med mjuk äggula?'])
vd(61, 'fisk-agg-och-bonor-pa-julbordet', 'Fisk, ägg och bönor på julbordet', 'クリスマスの{食卓|しょくたく}の{魚|さかな}、{卵|たまご}、{豆|まめ}',
   'Lär dig prata om fisk och annan mat som man äter i stället för kött, och berätta varför man väljer bort något.',
   '{肉|にく}の{代|か}わりに{食|た}べる{魚|さかな}などについて{話|はな}し、なぜ{何|なに}かを{食|た}べないことにしたのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'fisk', 'vegetariskt'])
